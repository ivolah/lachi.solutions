#!/usr/bin/env python3
"""Backend del modulo di contatto di lachi.solutions.

Un solo processo, solo libreria standard + `altcha` (verifica della prova di lavoro, niente cookie, niente servizi terzi).
  GET  /api/contact/challenge  -> sfida Altcha firmata (PBKDF2/SHA-256)
  POST /api/contact            -> JSON {name, email, message, website, altcha}; verifica e inoltra via SMTP
Nessun dato viene scritto su disco: il messaggio parte per e-mail, in memoria restano solo i contatori anti-abuso.

Variabili d'ambiente (vedi deploy/contact.env.example):
  CONTACT_HMAC_SECRET   segreto per firmare le sfide (obbligatorio)
  CONTACT_MAIL_TO       destinatario (non compare mai nelle pagine)
  CONTACT_SMTP_HOST / _PORT / _USER / _PASSWORD, CONTACT_MAIL_FROM
  CONTACT_PORT (8802), CONTACT_ORIGIN (https://www.lachi.solutions), CONTACT_DRY_RUN=1 (stampa invece di inviare)
"""
import json
import os
import re
import secrets
import smtplib
import ssl
import sys
import threading
import time
from email.message import EmailMessage
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

import altcha

PORT = int(os.environ.get("CONTACT_PORT", "8802"))
ORIGIN = os.environ.get("CONTACT_ORIGIN", "https://www.lachi.solutions")
SECRET = os.environ.get("CONTACT_HMAC_SECRET", "")
MAIL_TO = os.environ.get("CONTACT_MAIL_TO", "")
MAIL_FROM = os.environ.get("CONTACT_MAIL_FROM", MAIL_TO)
SMTP_HOST = os.environ.get("CONTACT_SMTP_HOST", "")
SMTP_PORT = int(os.environ.get("CONTACT_SMTP_PORT", "587"))
SMTP_USER = os.environ.get("CONTACT_SMTP_USER", "")
SMTP_PASSWORD = os.environ.get("CONTACT_SMTP_PASSWORD", "")
DRY_RUN = os.environ.get("CONTACT_DRY_RUN") == "1"

COST = int(os.environ.get("CONTACT_COST", "2000"))   # iterazioni PBKDF2 per tentativo
KEY_PREFIX = os.environ.get("CONTACT_PREFIX", "000")  # ~4096 tentativi in media
CHALLENGE_TTL = 600        # secondi di validita' della sfida
MAX_BODY = 16 * 1024
PER_IP_HOUR = 5
PER_DAY = 40

EMAIL_RE = re.compile(r"^[^@\s<>]{1,64}@[^@\s<>]{1,190}\.[^@\s<>]{2,}$")
_lock = threading.Lock()
_used = {}      # nonce -> scadenza (anti-replay)
_hits = {}      # ip -> [timestamp]
_day = []       # timestamp degli invii nelle ultime 24 h


def _prune(now):
    for k in [k for k, exp in _used.items() if exp < now]:
        del _used[k]
    for ip in list(_hits):
        _hits[ip] = [t for t in _hits[ip] if t > now - 3600]
        if not _hits[ip]:
            del _hits[ip]
    _day[:] = [t for t in _day if t > now - 86400]


def new_challenge():
    ch = altcha.create_challenge(
        "PBKDF2/SHA-256", COST, key_prefix=KEY_PREFIX,
        expires_at=int(time.time()) + CHALLENGE_TTL, hmac_secret=SECRET)
    return ch.to_dict()


def check_solution(payload):
    """True se la prova e' valida, firmata da noi, non scaduta e non gia' usata."""
    try:
        res = altcha.verify_solution(payload, SECRET)
    except Exception:
        return False
    if not res.verified:
        return False
    try:
        import base64
        nonce = json.loads(base64.b64decode(payload).decode())["challenge"]["parameters"]["nonce"]
    except Exception:
        return False
    now = time.time()
    with _lock:
        _prune(now)
        if nonce in _used:
            return False
        _used[nonce] = now + CHALLENGE_TTL
    return True


def send_mail(name, email, message, lang):
    msg = EmailMessage()
    msg["Subject"] = "[lachi.solutions] Messaggio da " + name
    msg["From"] = f"Sito lachi.solutions <{MAIL_FROM}>"
    msg["To"] = MAIL_TO
    msg["Reply-To"] = f"{name} <{email}>"
    msg.set_content(f"Nome: {name}\nE-mail: {email}\nLingua della pagina: {lang}\n\n{message}\n")
    if DRY_RUN:
        print("---- MAIL (dry run) ----\n" + msg.as_string() + "\n------------------------", flush=True)
        return
    with smtplib.SMTP(SMTP_HOST, SMTP_PORT, timeout=20) as s:
        s.starttls(context=ssl.create_default_context())
        s.login(SMTP_USER, SMTP_PASSWORD)
        s.send_message(msg)


class Handler(BaseHTTPRequestHandler):
    server_version = "contact"
    sys_version = ""

    def log_message(self, fmt, *args):  # niente IP nei log
        sys.stderr.write("%s %s\n" % (self.command, self.path))

    def _json(self, code, obj):
        body = json.dumps(obj).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path.split("?")[0] == "/api/contact/challenge":
            return self._json(200, new_challenge())
        self._json(404, {"error": "not_found"})

    def do_POST(self):
        if self.path.split("?")[0] != "/api/contact":
            return self._json(404, {"error": "not_found"})
        origin = self.headers.get("Origin")
        if origin and origin != ORIGIN and not DRY_RUN:
            return self._json(403, {"error": "origin"})
        try:
            n = int(self.headers.get("Content-Length", "0"))
        except ValueError:
            n = 0
        if n <= 0 or n > MAX_BODY:
            return self._json(413, {"error": "invalid"})
        try:
            d = json.loads(self.rfile.read(n).decode())
            name = str(d.get("name", "")).strip()
            email = str(d.get("email", "")).strip()
            message = str(d.get("message", "")).strip()
            lang = str(d.get("lang", ""))[:2]
            honey = str(d.get("website", ""))
            payload = str(d.get("altcha", ""))
        except Exception:
            return self._json(400, {"error": "invalid"})
        if honey:  # i bot compilano il campo nascosto: rispondiamo "ok" senza inviare
            return self._json(200, {"ok": True})
        if not (1 <= len(name) <= 100 and EMAIL_RE.match(email) and 10 <= len(message) <= 5000) \
                or any(c in name + email for c in "\r\n"):
            return self._json(400, {"error": "invalid"})
        ip = (self.headers.get("X-Forwarded-For") or self.client_address[0]).split(",")[0].strip()
        now = time.time()
        with _lock:
            _prune(now)
            if len(_hits.get(ip, [])) >= PER_IP_HOUR or len(_day) >= PER_DAY:
                return self._json(429, {"error": "rate"})
        if not check_solution(payload):
            return self._json(400, {"error": "captcha"})
        with _lock:
            _hits.setdefault(ip, []).append(now)
            _day.append(now)
        try:
            send_mail(name, email, message, lang)
        except Exception as e:
            sys.stderr.write(f"smtp error: {type(e).__name__}\n")
            return self._json(502, {"error": "server"})
        self._json(200, {"ok": True})


def main():
    if not SECRET or not MAIL_TO or (not DRY_RUN and not (SMTP_HOST and SMTP_USER and SMTP_PASSWORD)):
        sys.exit("Configurazione incompleta: vedi deploy/contact.env.example")
    ThreadingHTTPServer(("127.0.0.1", PORT), Handler).serve_forever()


if __name__ == "__main__":
    main()
