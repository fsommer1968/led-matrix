#!/usr/bin/env python3
"""Wo die GIFs und Vorschauen im Repo liegen: gifs/THEMA/NAME_64x16.gif und vorschau/THEMA/NAME_64x16_vorschau.gif.

Auf dem Raspberry Pi bleibt alles flach in /opt/matrix/gifs – die Themenordner gibt es nur im Repo.

  python3 animationen/ablage.py gif NAME          Pfad des GIFs (vorhanden oder künftiger Platz)
  python3 animationen/ablage.py vorschau NAME     dasselbe für die Vorschau
  python3 animationen/ablage.py thema NAME        nur das Thema
  python3 animationen/ablage.py liste             alle GIFs mit Thema (Kurzname Thema)

Thema eines neuen Namens: zuerst die Wechsellisten in pi/plan_erzeugen.py, dann die Spalte „Liste“ in
ideen/IDEEN.md, dann die feste Zuordnung unten; was nirgends steht, kommt nach „sonstiges“.
"""
import glob
import importlib.util
import os
import re
import sys

LED = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GIFS = os.path.join(LED, "gifs")
VORSCHAU = os.path.join(LED, "vorschau")

THEMEN = {
    "advent": "Advent und Vorweihnachtszeit (läuft bis 24.12.)",
    "weihnachten": "Heiligabend und Weihnachtstage (25./26.12.)",
    "winter": "Winter ohne Weihnachtsmann (ab 27.12.)",
    "silvester": "Zwischen den Jahren, Silvester und Neujahr (ab 27.12.)",
    "heimat": "Schwarzwald und Erzgebirge",
    "szenen": "Kleine Szenen mit Figuren aus den Animationen (nicht im Wechselplan)",
    "sonstiges": "Hilfs- und Test-GIFs",
}
LISTE_THEMA = {"FEST_NEU": "advent", "ADVENT_EXTRA": "advent", "WEIHNACHT_NEU": "weihnachten",
               "WINTER_NEU": "winter", "SILVESTER_NEU": "silvester", "HEIMAT": "heimat"}
FEST = {  # nicht in den Wechsellisten
    "advent1": "advent", "advent2": "advent", "advent3": "advent", "advent4": "advent",
    "adventskalender": "advent", "nikolaus": "advent",
    "neujahr_2027": "silvester", "glueckskarpfen": "silvester", "mitternachtskuss": "silvester",
    "baer_winterschlaf": "winter", "raureif": "winter", "schindelmacher": "winter", "schneemann_urlaub": "winter",
    "smarthome_licht": "advent", "fragezeichen": "sonstiges", "test_app": "sonstiges",
}


def _vorhanden(ordner, datei):
    for p in [os.path.join(ordner, datei)] + glob.glob(os.path.join(ordner, "*", datei)):
        if os.path.exists(p):
            return p
    return None


_LISTEN = None


def _listen():
    """Die Wechsellisten aus pi/plan_erzeugen.py (nur gelesen, nicht ausgeführt)."""
    global _LISTEN
    if _LISTEN is None:
        _LISTEN = {}
        pfad = os.path.join(LED, "pi", "plan_erzeugen.py")
        if os.path.exists(pfad):
            text = open(pfad, encoding="utf-8").read()
            for k in ("ALLGEMEIN", "ADVENT_EXTRA", "WEIHNACHTEN", "SILVESTER", "HEIMAT", "SILVESTER_NEU",
                      "WINTER_NEU", "FEST_NEU", "WEIHNACHT_NEU", "VORBEI", "WINTER"):
                namen = set()
                for m in re.finditer(rf"^{k} (?:=|\+=) \[(.*?)\]", text, re.M | re.S):
                    namen |= set(re.findall(r'"([a-z0-9_]+)"', m.group(1)))
                _LISTEN[k] = namen
            _LISTEN["SILVESTER"] |= _LISTEN["SILVESTER_NEU"]
            _LISTEN["WINTER"] |= _LISTEN["WINTER_NEU"]
    return _LISTEN


def _ideen_liste(name):
    pfad = os.path.join(LED, "ideen", "IDEEN.md")
    if os.path.exists(pfad):
        for z in open(pfad, encoding="utf-8"):
            sp = [x.strip() for x in z.strip().strip("|").split("|")]
            if len(sp) >= 3 and sp[1] == name:
                return sp[2]
    return None


def thema(name):
    """Thema eines Namens – unabhängig davon, wo die Datei gerade liegt."""
    if name.startswith("szene_"):
        return "szenen"
    if name in FEST:
        return FEST[name]
    L = _listen()
    if name in L.get("HEIMAT", ()):
        return "heimat"
    if name in L.get("SILVESTER", ()):
        return "silvester"
    if name in L.get("WEIHNACHT_NEU", ()) or (name in L.get("WEIHNACHTEN", ()) and name not in L.get("ALLGEMEIN", ())):
        return "weihnachten"
    if name in L.get("WINTER", ()) and name not in L.get("VORBEI", ()) and name not in L.get("FEST_NEU", ()):
        return "winter"
    if any(name in L.get(k, ()) for k in ("ALLGEMEIN", "FEST_NEU", "ADVENT_EXTRA", "VORBEI", "WEIHNACHTEN")):
        return "advent"
    return LISTE_THEMA.get(_ideen_liste(name), "sonstiges")


def gif(name):
    datei = f"{name}_64x16.gif"
    return _vorhanden(GIFS, datei) or os.path.join(GIFS, thema(name), datei)


def vorschau(name):
    datei = f"{name}_64x16_vorschau.gif"
    return _vorhanden(VORSCHAU, datei) or os.path.join(VORSCHAU, thema(name), datei)


def alle_gifs():
    """Alle GIF-Pfade (Themenordner und, falls noch vorhanden, flach)."""
    return sorted(glob.glob(os.path.join(GIFS, "*_64x16.gif")) + glob.glob(os.path.join(GIFS, "*", "*_64x16.gif")))


def kurzname(pfad):
    return os.path.basename(pfad)[: -len("_64x16.gif")]


if __name__ == "__main__":
    was = sys.argv[1] if len(sys.argv) > 1 else ""
    if was in ("gif", "vorschau", "thema") and len(sys.argv) > 2:
        f = {"gif": gif, "vorschau": vorschau, "thema": thema}[was]
        for n in sys.argv[2:]:
            print(os.path.relpath(f(n), LED) if was != "thema" else f(n))
    elif was == "liste":
        for p in alle_gifs():
            print(kurzname(p), os.path.basename(os.path.dirname(p)) if os.path.dirname(p) != GIFS else thema(kurzname(p)))
    else:
        sys.exit(__doc__)
