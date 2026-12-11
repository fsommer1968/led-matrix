#!/usr/bin/env python3
"""Gemeinsamer Zugang zur KI für Blindtest, Szenen und Tagesregie.

Dieselben Einstellungen wie die Animation auf Anruf: WUNSCH_KI_… aus /etc/matrix-wunsch.env (OpenAI-artige
Schnittstelle, Schlüssel nur auf dem Pi). Auf einem Rechner ohne Schlüssel geht die Frage über SSH an den Pi
(MATRIX_KI_SSH = SSH-Ziel, setzen die Werkzeuge aus lokal/matrix.env); der Schlüssel verlässt den Pi nie.

Antworten der KI sind Daten: Sie werden als JSON gelesen und geprüft, nie ausgeführt.

Aufruf:  matrix_ki.py frage < anfrage.json     {"messages": […], "max_tokens": 1000} → Antworttext
"""
import base64
import json
import os
import re
import subprocess
import sys

import matrix_wunsch

KiFehler = matrix_wunsch.DienstFehler
FERN = ("systemd-run --quiet --pipe --wait --collect -p EnvironmentFile=/etc/matrix-wunsch.env "
        "-p WorkingDirectory=/opt/matrix /usr/bin/python3 /opt/matrix/matrix_ki.py frage")


def fragen(nachrichten, max_tokens=2000, zeit=180):
    """Antworttext der KI. Wirft KiFehler, wenn sie nicht erreichbar ist oder nichts antwortet."""
    if not os.environ.get("WUNSCH_KI_SCHLUESSEL") and os.environ.get("MATRIX_KI_SSH"):
        return _ueber_ssh(nachrichten, max_tokens, zeit)
    if not matrix_wunsch.KI_URL:
        raise KiFehler("KI: keine Adresse (WUNSCH_KI_URL)")
    daten = json.dumps({"model": matrix_wunsch.KI_MODELL, "max_tokens": max_tokens, "messages": nachrichten}).encode()
    kopf = {"Content-Type": "application/json", "User-Agent": matrix_wunsch.KI_KENNUNG,
            "Authorization": f"{matrix_wunsch.KI_ANMELDUNG} {os.environ.get('WUNSCH_KI_SCHLUESSEL', '')}"}
    d = matrix_wunsch._json_dienst("KI", matrix_wunsch.KI_URL + "/chat/completions", daten, kopf, zeit)
    try:
        text = d["choices"][0]["message"]["content"]
    except (KeyError, IndexError, TypeError):
        text = None
    if not isinstance(text, str) or not text.strip():
        raise KiFehler("KI: Antwort ohne Text")
    return text


def _ueber_ssh(nachrichten, max_tokens, zeit):
    try:
        r = subprocess.run(["ssh", "-o", "ConnectTimeout=8", "-o", "BatchMode=yes", os.environ["MATRIX_KI_SSH"], FERN],
                           input=json.dumps({"messages": nachrichten, "max_tokens": max_tokens}).encode(),
                           capture_output=True, timeout=zeit + 30)
    except (OSError, subprocess.SubprocessError) as e:
        raise KiFehler(f"KI über den Pi: {type(e).__name__}")
    if r.returncode:
        raise KiFehler("KI über den Pi: " + (r.stderr.decode(errors="replace").strip()[-200:] or "kein Zugang"))
    return r.stdout.decode()


def json_lesen(text):
    """Das JSON-Objekt aus einer Antwort (auch mit ```-Zaun oder einem Satz davor) oder None."""
    t = re.sub(r"^```(?:json)?\s*|\s*```$", "", (text or "").strip())
    zaun = re.findall(r"```(?:json)?\s*(\{.*?\})\s*```", text or "", re.S)
    for stueck in zaun[-1:] + [t, t[t.find("{"):t.rfind("}") + 1]]:
        try:
            d = json.loads(stueck)
        except ValueError:
            continue
        if isinstance(d, dict):
            return d
    return None


def bild(png):
    """Bildteil einer Nachricht."""
    return {"type": "image_url", "image_url": {"url": "data:image/png;base64," + base64.b64encode(png).decode()}}


def main(a):
    if a != ["frage"]:
        print(__doc__)
        return 2
    d = json.load(sys.stdin)
    try:
        sys.stdout.write(fragen(d["messages"], int(d.get("max_tokens", 2000))))
    except KiFehler as e:
        print(e, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
