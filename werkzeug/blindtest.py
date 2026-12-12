#!/usr/bin/env python3
"""Blindtest für fertige Animationen: Erkennt die KI das Motiv, ohne den Titel zu kennen?

  .venv/bin/python werkzeug/blindtest.py NAME …     diese
  .venv/bin/python werkzeug/blindtest.py --alle     alle beschriebenen (nur, was noch nicht geprüft ist)
  .venv/bin/python werkzeug/blindtest.py --liste    bisherige Ergebnisse, die schlechtesten zuerst
  … NAME --motiv "Was gemeint ist"                  für eine Animation, die noch nicht in gifs/README.md steht

Note 3 = Motiv und Handlung erkannt, 2 = Motiv erkannt, 1 = teilweise, 0 = nicht erkannt. Unter 2 lohnt sich
Nacharbeit. Gemeint ist, was in gifs/README.md steht. Die KI fragt der Raspberry Pi (lokal/matrix.env, PI=…);
Ergebnisse stehen in lokal/blindtest.json und gelten, solange sich das GIF nicht ändert.
"""
import hashlib
import json
import os
import sys

LED = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(LED, "pi"))
ABLAGE = os.path.join(LED, "lokal", "blindtest.json")


def ssh_ziel():
    with open(os.path.join(LED, "lokal", "matrix.env"), encoding="utf-8") as f:
        return next(z.strip()[3:] for z in f if z.startswith("PI="))


os.environ.setdefault("MATRIX_KI_SSH", ssh_ziel() if os.path.exists(os.path.join(LED, "lokal", "matrix.env")) else "")
import matrix_blindtest  # noqa: E402
import matrix_ki  # noqa: E402
import matrix_wunsch  # noqa: E402


def lesen():
    try:
        with open(ABLAGE, encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError):
        return {}


def main(a):
    gifs = os.path.join(LED, "gifs")
    sys.path.insert(0, os.path.join(LED, "animationen"))
    import ablage
    soll = matrix_wunsch.katalog(gifs, os.path.join(gifs, "README.md"), 600)
    ergebnisse = lesen()
    if "--liste" in a:
        for name, e in sorted(ergebnisse.items(), key=lambda p: (p[1]["note"], p[0])):
            print(f"{e['note']}  {name:26s} {e['fehlt'] or e['motiv']}")
        return 0
    motiv = None
    if "--motiv" in a:
        i = a.index("--motiv")
        motiv = a[i + 1]
        del a[i:i + 2]
    namen = list(soll) if "--alle" in a else [n for n in a if not n.startswith("--")]
    if not namen:
        print(__doc__)
        return 2
    schlecht = 0
    for name in namen:
        pfad = ablage.gif(name)
        gemeint = motiv or soll.get(name)
        if not os.path.exists(pfad) or not gemeint:
            print(f"-  {name}: GIF oder Beschreibung fehlt (gifs/README.md oder --motiv)")
            schlecht += 1
            continue
        with open(pfad, "rb") as f:
            pruefsumme = hashlib.sha256(f.read()).hexdigest()[:16]
        e = ergebnisse.get(name)
        if not e or e.get("gif") != pruefsumme or "--alle" not in a:
            try:
                e = {"gif": pruefsumme, **matrix_blindtest.blindtest(pfad, gemeint)}
            except matrix_ki.KiFehler as fehler:
                print(f"-  {name}: {fehler}")
                schlecht += 1
                continue
            ergebnisse[name] = e
            os.makedirs(os.path.dirname(ABLAGE), exist_ok=True)
            with open(ABLAGE + ".neu", "w", encoding="utf-8") as f:
                json.dump(ergebnisse, f, ensure_ascii=False, indent=1, sort_keys=True)
            os.replace(ABLAGE + ".neu", ABLAGE)
        print(f"{e['note']}  {name}: {matrix_blindtest.NOTEN[e['note']]}\n     gesehen: {e['motiv']} {e['ablauf']}"
              + (f"\n     fehlt:   {e['fehlt']}" if e["fehlt"] else ""), flush=True)
        schlecht += e["note"] < matrix_blindtest.BESTANDEN
    return 1 if schlecht else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
