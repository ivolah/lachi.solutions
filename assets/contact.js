// Modulo di contatto: widget Altcha (prova di lavoro nel browser, nessun cookie) + invio JSON a /api/contact.
import "./altcha/altcha.min.js";
$altcha.algorithms.set("PBKDF2/SHA-256", () => new Worker("../assets/altcha/workers/pbkdf2.js"));

const form = document.getElementById("contact-form");
if (form) {
  const status = form.querySelector(".form-status");
  const button = form.querySelector("button[type=submit]");
  const d = form.dataset;
  const show = (msg, ok) => { status.textContent = msg; status.dataset.state = ok ? "ok" : "error"; };

  form.addEventListener("submit", async (ev) => {
    ev.preventDefault();
    const data = new FormData(form);
    const body = {
      name: (data.get("name") || "").trim(), email: (data.get("email") || "").trim(),
      message: (data.get("message") || "").trim(), website: data.get("website") || "",
      altcha: data.get("altcha") || "", lang: d.lang,
    };
    if (!body.name || !body.email.includes("@") || body.message.length < 10) return show(d.invalid, false);
    if (!body.altcha) { form.querySelector("altcha-widget").verify?.(); return show(d.captcha, false); }
    button.disabled = true; show(d.sending, true);
    try {
      const r = await fetch("/api/contact", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(body) });
      const j = await r.json().catch(() => ({}));
      if (r.ok) { form.reset(); form.querySelector("altcha-widget").reset?.(); show(d.ok, true); }
      else { show(d[j.error] || d.server, false); form.querySelector("altcha-widget").reset?.(); }
    } catch (e) { show(d.server, false); }
    button.disabled = false;
  });
}
