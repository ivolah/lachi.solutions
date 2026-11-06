#!/bin/sh
# Installa il backend del modulo di contatto sul VPS. Lo lancia `deploy/publish.sh --contact` (come root, con sudo).
# Idempotente: si puo' rilanciare per aggiornare contact.py. Non tocca /etc/lachi-contact.env se esiste.
set -eu
SRC="${1:-$HOME/lachi.solutions-server}"
mkdir -p /opt/lachi-contact
cp "$SRC/contact.py" /opt/lachi-contact/contact.py
[ -d /opt/lachi-contact/venv ] || python3 -m venv /opt/lachi-contact/venv
/opt/lachi-contact/venv/bin/pip install -q -r "$SRC/requirements.txt"
cp "$SRC/lachi-contact.service" /etc/systemd/system/lachi-contact.service
if [ ! -f /etc/lachi-contact.env ]; then
  sed "s/genera-con-openssl-rand-hex-32/$(openssl rand -hex 32)/" "$SRC/contact.env.example" > /etc/lachi-contact.env
  chmod 600 /etc/lachi-contact.env
  echo ">> Compilare CONTACT_SMTP_PASSWORD in /etc/lachi-contact.env, poi: sudo systemctl enable --now lachi-contact"
  systemctl daemon-reload
  exit 0
fi
systemctl daemon-reload
systemctl enable --now lachi-contact
systemctl restart lachi-contact
systemctl --no-pager --lines=3 status lachi-contact || true
