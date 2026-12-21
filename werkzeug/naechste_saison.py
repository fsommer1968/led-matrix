#!/usr/bin/env python3
"""Fertige Motive als „nächste Saison“ ablegen: Stand in ideen/IDEEN.md, Zeilen in beiden READMEs, Commit und Push.

  python3 werkzeug/naechste_saison.py TEXTE.json

TEXTE.json: {"name": ["Inhalt deutsch", "content English"], …}. Jedes Motiv braucht eine IDEEN-Zeile, die auf
„| Opus 5.x | offen |“ endet (5.5 oder 5.6), ein Modul animationen/NAME.py und ein gebautes GIF mit Vorschau. Der Pi wird nicht berührt.

Vor dem Commit läuft eine Privat-Prüfung. Ihre Suchwörter stehen absichtlich nicht im Repo: sie kommen aus der
Umgebungsvariablen PRIVAT_MUSTER (grep -E) oder aus lokal/privat_muster.txt (eine Zeile, grep -E). Fehlt beides,
prüft sie nur allgemeine Spuren (lokale Pfade, Heimnetz-Adressen, Mailadressen).
"""
import json
import os
import re
import subprocess
import sys

LED = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(LED)
T = json.load(open(sys.argv[1], encoding="utf-8"))
GR = {"advent": ("Advent", "Advent"), "weihnachten": ("Weihnachten", "Christmas"), "winter": ("Winter", "Winter"),
      "silvester": ("Silvester", "New Year's Eve"), "heimat": ("Heimat", "Home region")}
ALLGEMEIN = r"/U[s]ers/|/home/[a-z]|192[.]168[.]|@gmail[.]|@web[.]de|@gmx[.]"


def lesen(p):
    return open(p, encoding="utf-8").read()


def schreiben(p, s):
    open(p, "w", encoding="utf-8").write(s)


def ablage(art, n):
    return subprocess.run([sys.executable, "animationen/ablage.py", art, n], capture_output=True, text=True, check=True).stdout.strip()


def muster():
    m = os.environ.get("PRIVAT_MUSTER", "").strip()
    if not m and os.path.exists("lokal/privat_muster.txt"):
        m = lesen("lokal/privat_muster.txt").strip()
    if not m:
        print("Hinweis: keine eigenen Privat-Suchwörter, nur allgemeine Prüfung")
        return ALLGEMEIN
    return m + "|" + ALLGEMEIN


idee = lesen("ideen/IDEEN.md").split("\n")
dateien = ["ideen/IDEEN.md", "README.md", "README.en.md"]
zeilen_de, zeilen_en = [], []
OFFEN = re.compile(r"\| (Opus 5\.[0-9]+) \| offen \|$")      # die Modellspalte nennt, wer das Motiv gebaut hat
modelle = set()
for n, (de, en) in T.items():
    for i, s in enumerate(idee):
        if f"| {n} |" in s and OFFEN.search(s):
            idee[i] = s[: -len("offen |")] + "nächste Saison |"
            modelle.add(OFFEN.search(s).group(1))
            break
    else:
        sys.exit("keine offene IDEEN-Zeile: " + n)
    gif, vor = ablage("gif", n), ablage("vorschau", n)
    if not (os.path.exists(gif) and os.path.exists(vor)):
        sys.exit("GIF oder Vorschau fehlt: " + n)
    thema = ablage("thema", n)
    zeilen_de.append(f"| [`{n}`]({vor}) | {GR[thema][0]} | {de} |")
    zeilen_en.append(f"| [`{n}`]({vor}) | {GR[thema][1]} | {en} |")
    dateien += [f"animationen/{n}.py", gif, vor]
schreiben("ideen/IDEEN.md", "\n".join(idee))
for p, neu, marke in (("README.md", zeilen_de, "**Schon fertig für die nächste Saison**"),
                      ("README.en.md", zeilen_en, "**Already finished for next season**")):
    z = lesen(p).split("\n")
    a = next(i for i, s in enumerate(z) if s.startswith(marke))
    e = next(i for i in range(a, len(z)) if z[i].startswith("|") and not z[i + 1].startswith("|"))
    z[e + 1:e + 1] = neu
    schreiben(p, "\n".join(z))
fund = subprocess.run(["grep", "-rIlnE", muster(), "--exclude-dir=.git", "--exclude-dir=lokal",
                       "--exclude-dir=__pycache__", "."], capture_output=True, text=True).stdout.strip()
if fund:
    sys.exit("PRIVATE DATEN, nichts committet: " + fund)
hilfen = [z[3:] for z in subprocess.run(["git", "status", "--porcelain", "animationen/"], capture_output=True, text=True).stdout.splitlines()
          if z.startswith("??") and os.path.basename(z[3:]).startswith("_") and z.endswith(".py")]
subprocess.run(["git", "add", "--"] + dateien + hilfen, check=True)
subprocess.run(["git", "commit", "-q", "-m", "Motive für die nächste Saison: " + ", ".join(T), "-m",
                "Aus ideen/IDEEN.md: Modul, GIF und Vorschau fertig, Stand „nächste Saison“, in den READMEs unter\n"
                "„Nächste Saison vorbereiten“. Nicht im Wechselplan dieser Saison, nicht auf der Matrix.",
                "-m", "\n".join(f"Co-Authored-By: Claude {m} <noreply@anthropic.com>" for m in sorted(modelle))], check=True)
subprocess.run(["git", "pull", "-q", "--rebase", "--autostash", "origin", "main"], check=True)
p = subprocess.run(["git", "push", "-q", "origin", "HEAD:main"], capture_output=True, text=True)
print("gepusht" if not p.returncode else "PUSH FEHLGESCHLAGEN " + p.stderr[-300:])
print(subprocess.run(["git", "log", "-1", "--format=%h %s"], capture_output=True, text=True).stdout)
