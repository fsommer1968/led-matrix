#!/usr/bin/env python3
"""Eine fertig gebaute und geprüfte Animation eintragen – ohne Raspberry Pi.

  python3 werkzeug/eintragen.py NAME

Liest Liste und Geschichte aus der Zeile von NAME in ideen/IDEEN.md und
  1. prüft die Größe (animationen/groesse.py muss „ok“ melden, also ≤ 76000 Bytes),
  2. trägt NAME in die Wechselliste (pi/plan_erzeugen.py) und in ANIMATIONEN (animationen/erzeugen.py) ein,
  3. hängt NAME an seine Geschichte in GESCHICHTEN an (fehlt die Geschichte, wird sie angelegt),
  4. erzeugt den Plan neu (pi/matrix-waechter.default) und lässt die Tests laufen,
  5. setzt in IDEEN.md Modell (aus MODELL im Modul) und Stand „gebaut“.
Committet nicht. Auf den Pi kommt es mit werkzeug/einspielen.sh.
"""
import os
import re
import subprocess
import sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PY = next((p for p in (os.path.join(REPO, ".venv", "bin", "python"),
                       os.path.join(REPO, "..", "..", ".venv", "bin", "python")) if os.path.exists(p)),
          sys.executable)
IDEEN = os.path.join(REPO, "ideen/IDEEN.md")
PLAN = os.path.join(REPO, "pi/plan_erzeugen.py")
ERZ = os.path.join(REPO, "animationen/erzeugen.py")


def lesen(p):
    with open(p, encoding="utf-8") as f:
        return f.read()


def schreiben(p, s):
    with open(p, "w", encoding="utf-8") as f:
        f.write(s)


def zeile(name):
    """(Liste, Geschichte) aus IDEEN.md; Geschichte ohne den Zusatz „(neu)“."""
    for z in lesen(IDEEN).splitlines():
        sp = [x.strip() for x in z.strip().strip("|").split("|")]
        if len(sp) >= 6 and sp[1] == name:
            return sp[2], re.sub(r"\s*\(neu\)$", "", sp[3])
    sys.exit(f"{name} steht nicht in ideen/IDEEN.md")


def main():
    name = sys.argv[1]
    liste, geschichte = zeile(name)
    m = re.search(r'^MODELL = "(.*)"', lesen(os.path.join(REPO, f"animationen/{name}.py")), re.M)
    modell = m.group(1) if m else "Fable xhigh"

    aus = subprocess.run([PY, os.path.join(REPO, "animationen/groesse.py"), name],
                         capture_output=True, text=True, cwd=REPO).stdout
    print(aus.strip())
    if not aus.strip().endswith(" ok"):
        sys.exit("zu groß oder fehlt – nicht eingetragen")

    s = lesen(PLAN)
    m = re.search(rf"^{liste} = \[(.*?)\]([^\n]*)$", s, re.M)
    if not m:
        sys.exit(f"Liste {liste} nicht gefunden")
    if f'"{name}"' not in m.group(1):
        neu = (m.group(1) + ", " if m.group(1) else "") + f'"{name}"'
        s = s[:m.start()] + f"{liste} = [{neu}]" + m.group(2) + s[m.end():]
    a = s.index("GESCHICHTEN = [")
    e = s.index("\n]", a)
    block = s[a:e]
    if f'"{name}"' not in block:
        m = re.search(rf'\("{re.escape(geschichte)}", \[(.*?)\]\)', block, re.S)
        if m:
            block = block[:m.end(1)] + f', "{name}"' + block[m.end(1):]
        else:
            block = block.rstrip() + f'\n    ("{geschichte}", ["{name}"]),'
        s = s[:a] + block + s[e:]
    schreiben(PLAN, s)

    s = lesen(ERZ)
    if f'"{name}"' not in s:
        s = s.replace("               # HEIMAT\n", f'               "{name}",\n               # HEIMAT\n', 1)
        schreiben(ERZ, s)

    subprocess.run([sys.executable, PLAN], check=True, cwd=REPO)
    t = subprocess.run([PY, "-m", "unittest", "pi/test_matrix.py"], capture_output=True, text=True, cwd=REPO)
    print(t.stderr.strip().splitlines()[-1])
    if t.returncode:
        sys.exit("Tests fehlgeschlagen")

    s = lesen(IDEEN)
    s = re.sub(rf"^(\| \d+ \| {name} \| [^|]*\| [^|]*\| [^|]*\| ) *\| offen \|$",
               rf"\g<1>{modell} | gebaut |", s, flags=re.M)
    schreiben(IDEEN, s)
    print(f"{name}: eingetragen in {liste} und „{geschichte}“, Modell {modell}, Stand gebaut")


if __name__ == "__main__":
    main()
