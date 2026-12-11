#!/usr/bin/env python3
"""Szenen-Baukasten: Hintergründe, Wetter, Effekte und Figuren für die kleinen Geschichten (szene.py).

Bahn einer Figur: Liste von Punkten mit t = Bild 0–254, x = Mitte der Figur, y = Zeile der Füße (fehlt: auf dem
Boden). Von Punkt zu Punkt läuft die Figur gleichmäßig; haltung/bewegung/blick/bogen gelten vom Punkt bis zum
nächsten. Vor dem ersten und nach dem letzten Punkt ist die Figur nicht da.

Aufruf:  python3 animationen/baukasten.py --katalog     zeigt alles, was es gibt
"""
import math
import sys

from basis import B, BUNT, GELB, GRUEN, HELLBRAUN, HELLGRUEN, NACHTBLAU, ORANGE, ROT, TUERKIS, WEISS, dimmen
from figuren import FIGUREN as _WENIGE
from szene_figuren import FIGUREN as _VIELE

FIGUREN = {**_WENIGE, **_VIELE}

BILDER = 255
BLENDE = 8                      # so viele Bilder blendet eine Szene am Anfang ein und am Ende aus
T = 2 * math.pi / BILDER                        # ein Umlauf je Runde: damit schließt sich jede Bewegung

KANTE = (215, 225, 250)                         # Schneekante
SCHNEE = (105, 118, 165)                        # Schneedecke
DUNKEL = (14, 22, 60)                           # ferne Berge und Hügel
WALD = (0, 52, 26)
TANNE = (0, 105, 40)
STERN = (255, 240, 200)
FENSTER = (255, 190, 40)


# ── Hintergründe ───────────────────────────────────────────────────
# Sparsam: waagerechte Flächen kosten im Speicher der Matrix fast nichts, senkrechte Kanten in jedem Bild.
def _sterne(bild, f, orte=((9, 1, 0), (22, 4, 1), (37, 2, 2), (51, 5, 0), (59, 1, 1))):
    for x, y, art in orte:
        hell = (f // 17 + art * 2) % 5 != 0     # 15 Wechsel je Runde, funkelt langsam
        bild.setze(x, y, STERN if hell else dimmen(STERN, 0.4))


def _schneeboden(bild):
    bild.rechteck(0, 14, B, 1, KANTE)
    bild.rechteck(0, 15, B, 1, SCHNEE)


def _tanne(bild, x, hoehe, fuss=13, farbe=TANNE, schnee=True):
    for k in range(hoehe):
        halb = k // 3 + k % 3
        y = fuss - hoehe + k
        bild.rechteck(x - halb, y, 2 * halb + 1, 1, farbe)
        if schnee and k % 3 == 2:
            bild.setze(x - halb, y, KANTE)
            bild.setze(x + halb, y, KANTE)
    bild.setze(x, fuss, HELLBRAUN)


def _haus(bild, x, breite, oben, wand, licht=FENSTER):
    """Haus mit verschneitem Dach; steht auf Zeile 13."""
    bild.rechteck(x, oben + 2, breite, 14 - oben - 2, wand)
    bild.rechteck(x + 2, oben, breite - 4, 1, KANTE)
    bild.rechteck(x - 1, oben + 1, breite + 2, 1, KANTE)
    bild.rechteck(x + 2, oben + 4, 3, 2, licht)
    bild.rechteck(x + breite - 5, oben + 4, 3, 2, licht)


def schneefeld(bild, f):
    _sterne(bild, f)
    bild.rechteck(0, 12, 22, 2, DUNKEL)
    bild.rechteck(40, 11, 24, 3, DUNKEL)
    _schneeboden(bild)


def wald(bild, f):
    _sterne(bild, f, ((22, 1, 0), (40, 2, 1)))
    bild.rechteck(0, 11, B, 3, WALD)
    for x, h in ((17, 4), (27, 3), (38, 4), (47, 3)):
        for k in range(h):
            bild.rechteck(x - k, 11 - h + k, 2 * k + 1, 1, WALD)
    _tanne(bild, 4, 11)
    _tanne(bild, 59, 11)
    _schneeboden(bild)


def dorf(bild, f):
    _sterne(bild, f, ((20, 1, 0), (44, 2, 1)))
    _haus(bild, 2, 12, 5, (60, 14, 10))
    _haus(bild, 49, 12, 5, (60, 14, 10))        # gleich wie links: kostet fast nichts
    bild.rechteck(30, 4, 4, 10, (40, 40, 62))   # Kirchturm
    bild.rechteck(31, 2, 2, 2, (120, 10, 20))
    bild.rechteck(31, 6, 2, 2, FENSTER)
    _schneeboden(bild)


def berge(bild, f):
    _sterne(bild, f, ((28, 1, 0), (58, 2, 1), (3, 3, 2)))
    for mitte, hoch in ((14, 9), (44, 11)):
        for k in range(0, hoch, 2):             # in Stufen zu zwei Zeilen: halb so viele Kanten
            bild.rechteck(mitte - k, 14 - hoch + k, 2 * k + 2, 2, KANTE if k < 2 else DUNKEL)
    _schneeboden(bild)


def stube(bild, f):
    bild.rechteck(0, 0, B, 14, (26, 5, 8))
    bild.rechteck(0, 14, B, 2, HELLBRAUN)
    bild.rechteck(3, 2, 10, 7, (70, 40, 14))    # Fenster mit Nachthimmel
    bild.rechteck(4, 3, 8, 5, (0, 0, 40))
    bild.rechteck(4, 7, 8, 1, KANTE)
    bild.rechteck(50, 5, 12, 9, (70, 70, 80))   # Kamin
    bild.rechteck(49, 4, 14, 1, KANTE)
    bild.rechteck(53, 8, 6, 6, (0, 0, 0))
    for k, x in enumerate(range(53, 59)):
        hoch = 2 + (f // 3 * 3 + k * 5) % 3
        bild.rechteck(x, 14 - hoch, 1, hoch, ORANGE)
        bild.setze(x, 13, GELB)


def kammer(bild, f):
    bild.rechteck(0, 0, B, 14, (42, 14, 34))     # glatte Wand: sparsam, gut für Schatten
    bild.rechteck(0, 13, B, 1, (120, 60, 14))
    bild.rechteck(0, 14, B, 2, (70, 32, 6))


def markt(bild, f):
    for k, x in enumerate(range(3, B, 8)):      # Lichterkette
        bild.setze(x, 1, (ROT, GELB, HELLGRUEN)[k % 3] if (f // 17 + k) % 3 else (30, 20, 0))
    for x, farbe in ((1, ROT), (47, GRUEN)):    # zwei Buden
        bild.rechteck(x, 4, 16, 1, KANTE)
        bild.rechteck(x, 5, 16, 2, farbe)
        bild.rechteck(x + 1, 7, 14, 3, (110, 70, 10))
        bild.rechteck(x + 1, 10, 14, 4, HELLBRAUN)
    _schneeboden(bild)


def eis(bild, f):
    _sterne(bild, f)
    for mitte, hoch in ((8, 5), (55, 6)):
        for k in range(hoch):
            bild.rechteck(mitte - 2 * k, 13 - hoch + k, 4 * k + 1, 1, (40, 70, 130))
    bild.rechteck(0, 13, B, 1, KANTE)
    bild.rechteck(0, 14, B, 2, (60, 130, 200))


def dach(bild, f):
    _sterne(bild, f)
    bild.rechteck(48, 5, 7, 7, (120, 22, 12))   # Schornstein
    bild.rechteck(47, 4, 9, 1, KANTE)
    bild.rechteck(0, 12, B, 1, KANTE)
    bild.rechteck(0, 13, B, 3, (110, 16, 10))


def himmel(bild, f):
    _sterne(bild, f, ((6, 2, 0), (17, 9, 1), (28, 4, 2), (39, 11, 0), (48, 1, 1), (60, 7, 2)))
    for x, b in ((0, 16), (26, 14), (50, 14)):
        bild.rechteck(x, 15, b, 1, (70, 80, 120))
        bild.rechteck(x + 3, 14, b - 6, 1, (70, 80, 120))


def strasse(bild, f):
    _sterne(bild, f, ((30, 1, 0), (45, 3, 1)))
    for x in (12, 52):                          # zwei Laternen
        bild.rechteck(x, 5, 1, 9, (90, 90, 110))
        bild.rechteck(x - 1, 3, 3, 2, FENSTER)
        bild.rechteck(x - 1, 2, 3, 1, KANTE)
    bild.rechteck(0, 14, B, 1, KANTE)
    bild.rechteck(0, 15, B, 1, (60, 60, 75))


def stall(bild, f):
    bild.rechteck(0, 0, B, 14, NACHTBLAU)
    hell = 1.0 if (f // 17) % 2 else 0.7        # Stern über dem Stall
    for dx, dy in ((0, 0), (-1, 0), (1, 0), (0, -1), (0, 1)):
        bild.setze(32 + dx, 1 + dy, dimmen(GELB, hell))
    bild.rechteck(19, 5, 27, 9, (60, 30, 0))
    for k in range(3):
        bild.rechteck(22 - 2 * k, 3 + k, 21 + 4 * k, 1, HELLBRAUN)
    bild.rechteck(19, 6, 1, 8, HELLBRAUN)
    bild.rechteck(45, 6, 1, 8, HELLBRAUN)
    bild.rechteck(29, 11, 7, 1, GELB)           # Krippe mit Stroh
    bild.rechteck(29, 12, 7, 1, HELLBRAUN)
    bild.setze(30, 13, HELLBRAUN)
    bild.setze(34, 13, HELLBRAUN)
    _schneeboden(bild)


# Name → (Funktion, Grundfarbe, Zeile der Füße, Beschreibung für das Sprachmodell)
HINTERGRUENDE = {
    "schneefeld": (schneefeld, NACHTBLAU, 13, "weites Schneefeld bei Nacht, Sterne, ferne Hügel"),
    "wald": (wald, NACHTBLAU, 13, "Winterwald, links (x 0–9) und rechts (x 54–63) je eine große Tanne"),
    "dorf": (dorf, NACHTBLAU, 13, "verschneites Dorf: Haus links (x 1–15), Kirchturm (x 29–34), Haus rechts (x 48–62)"),
    "berge": (berge, NACHTBLAU, 13, "zwei Berge mit Schneegipfeln hinter einer Schneefläche"),
    "stube": (stube, (26, 5, 8), 13, "Wohnstube: Fenster links (x 3–12), brennender Kamin rechts (x 49–62)"),
    "kammer": (kammer, (42, 14, 34), 13, "Zimmer bei Kerzenlicht: glatte warme Wand, Holzboden"),
    "markt": (markt, NACHTBLAU, 13, "Weihnachtsmarkt: Bude links (x 1–16) und rechts (x 47–62), Lichterkette oben"),
    "eis": (eis, NACHTBLAU, 12, "zugefrorener See oder Nordpol, Eisberge an den Rändern"),
    "dach": (dach, NACHTBLAU, 11, "verschneites Hausdach, Schornstein rechts (x 47–55, Oberkante Zeile 4)"),
    "himmel": (himmel, NACHTBLAU, 10, "Nachthimmel über Wolken, kein Boden – für alles, was fliegt"),
    "strasse": (strasse, NACHTBLAU, 13, "Straße im Schnee mit zwei Laternen (x 12 und x 52)"),
    "stall": (stall, NACHTBLAU, 13, "Stall von Bethlehem in der Mitte (x 19–45) mit Krippe (x 29–35) und Stern"),
}


# ── Wetter ─────────────────────────────────────────────────────────
def _flocken(bild, f, anzahl, wind=0):
    for k in range(anzahl):
        runden = 4 + k % 3                      # so oft fällt die Flocke je Runde durch → nahtlos
        weg = (k * 7.3 + runden * 20 * f / BILDER) % 20
        x = (k * 37 + 5 + wind * weg + (0 if wind else round(1.4 * math.sin(T * f * 5 + k)))) % B
        bild.setze(x, weg - 3, (140, 150, 190))


def _mond(bild, f):
    bild.kreis(45, 3, 2.2, (240, 230, 175))


def _schnuppen(bild, f):
    for start, x0, y0 in ((30, 50, 0), (120, 30, 1), (205, 58, 0)):
        u = f - start
        if 0 <= u < 10:
            for k in range(4):
                if u >= k:
                    bild.setze(x0 - (u - k) * 2, y0 + (u - k) // 2, dimmen(WEISS, 1 - k * 0.25))


def _nordlicht(bild, f):
    for x in range(0, B, 2):
        w = math.sin(x * 0.19 + T * f * 2) + 0.6 * math.sin(x * 0.07 - T * f)
        hoch = round(2 + 1.5 * w)
        if hoch > 0:
            bild.rechteck(x, 0, 2, hoch, (0, 150, 70) if w < 0.6 else (40, 120, 140))


def _feuerwerk(bild, f):
    for k, (start, x, y) in enumerate(((15, 14, 4), (75, 46, 3), (130, 28, 5), (190, 54, 4))):
        u = f - start
        farbe = BUNT[(k * 3) % len(BUNT)]
        if 0 <= u < 10:
            bild.setze(x, 13 - (13 - y) * u / 10, GELB)
        elif 10 <= u < 34:
            r = min(5.0, 1 + (u - 10) * 0.35)
            for w in range(10):
                bild.setze(x + r * 1.4 * math.cos(w * math.pi / 5), y + r * 0.8 * math.sin(w * math.pi / 5),
                           dimmen(farbe, 1 - (u - 10) / 30))


def _regen(bild, f):
    for k in range(7):
        weg = (k * 5.7 + 9 * 18 * f / BILDER) % 18
        bild.setze((k * 29 + 8) % B, weg - 2, (40, 70, 150))


WETTER = {
    "klar": (lambda bild, f: None, "nichts"),
    "schnee": (lambda bild, f: _flocken(bild, f, 4), "leichter Schneefall"),
    "schneesturm": (lambda bild, f: _flocken(bild, f, 9, wind=2), "dichter Schnee mit Wind"),
    "mond": (_mond, "Vollmond oben rechts (x 43–47)"),
    "sternschnuppen": (_schnuppen, "ab und zu eine Sternschnuppe"),
    "nordlicht": (_nordlicht, "grünes Nordlicht am Himmel"),
    "feuerwerk": (_feuerwerk, "Feuerwerk – nur zu Silvester"),
    "regen": (_regen, "Regen"),
}


# ── Effekte ────────────────────────────────────────────────────────
ZEICHEN = {
    "herz": (["x.x", "xxx", ".x."], (255, 0, 60)),
    "note": (["xxx", "x.x", "x.x", "xx.", "xx."], TUERKIS),
    "ausruf": (["x", "x", "x", ".", "x"], GELB),
    "frage": (["xx.", "..x", ".x.", "...", ".x."], GELB),
    "stern": ([".x.", "xxx", ".x."], GELB),
}


def effekt_zeichnen(bild, f, e):
    u = f - e["t"]
    if not 0 <= u < e["dauer"]:
        return
    art, x, y = e["art"], e["x"], e["y"]
    if art in ZEICHEN:
        zeilen, farbe = ZEICHEN[art]
        hoch = min(3, u // 6) if art in ("herz", "note") else 0
        for dy, z in enumerate(zeilen):
            for dx, c in enumerate(z):
                if c == "x":
                    bild.setze(x + dx - len(z) // 2, y + dy - hoch, farbe)
    elif art == "funken":
        for k in range(6):
            if (f // 3 + k) % 3 == 0:
                bild.setze(x + (k * 5) % 9 - 4, y + (k * 7) % 7 - 3, (GELB, WEISS)[k % 2])
    elif art == "rauch":
        for k in range(3):
            weg = (u + k * 8) % 24
            if u >= weg:
                bild.setze(x + round(math.sin(weg / 4)), y - weg // 4, dimmen((150, 150, 165), 1 - weg / 32))
    elif art == "konfetti":
        for k in range(9):
            bild.setze(x + (k * 7) % 19 - 9, y + (u // 2 + k * 5) % 10, BUNT[k % len(BUNT)])
    elif art == "licht":
        if (f // 4) % 4:
            bild.rechteck(x, y, 2, 2, GELB)
    elif art == "wurf":
        p = u / max(1, e["dauer"] - 1)
        px, py = x + (e["x2"] - x) * p, y + (e["y2"] - y) * p - 10 * p * (1 - p)
        bild.rechteck(round(px), round(py), 2, 2, WEISS)


EFFEKTE = {
    "herz": "kleines Herz, steigt auf", "note": "Musiknote, steigt auf", "ausruf": "Ausrufezeichen (erschrickt)",
    "frage": "Fragezeichen (wundert sich)", "stern": "kleiner Stern", "funken": "glitzernde Funken",
    "rauch": "Rauch, steigt von x/y auf", "konfetti": "bunte Schnipsel fallen um x herum",
    "licht": "gelbes Licht 2×2, flackert", "wurf": "Schneeball fliegt im Bogen von x/y nach x2/y2",
}


# ── Figuren ────────────────────────────────────────────────────────
BEWEGUNGEN = {"huepfen": "hüpft auf der Stelle oder beim Laufen", "wackeln": "zittert oder lacht",
              "schweben": "schwebt leicht auf und ab"}


def masse(name):
    """(Breite, Höhe) der Figur, größte Haltung."""
    alle = [z for bilder in FIGUREN[name]["haltungen"].values() for z in bilder]
    return max(len(z[0]) for z in alle), max(len(z) for z in alle)


def zustand(fig, f, fuss):
    """(x, y, Haltung oder None, Bewegung, nach links?, läuft?) im Bild f – None, wenn die Figur nicht da ist."""
    bahn = fig["bahn"]
    if not bahn[0]["t"] <= f <= bahn[-1]["t"]:
        return None
    i = max(k for k, p in enumerate(bahn) if p["t"] <= f)
    a, b = bahn[i], bahn[min(i + 1, len(bahn) - 1)]
    p = (f - a["t"]) / (b["t"] - a["t"]) if b["t"] > a["t"] else 0
    ya, yb = a.get("y", fuss), b.get("y", fuss)
    x, y = a["x"] + (b["x"] - a["x"]) * p, ya + (yb - ya) * p - a.get("bogen", 0) * 4 * p * (1 - p)
    if a.get("blick"):
        links = a["blick"] == "links"
    else:                                       # Blick folgt der Bewegung, im Stehen der letzten (oder nächsten)
        davor = [q["x"] - o["x"] for o, q in zip(bahn[:i + 1], bahn[1:i + 2]) if q["x"] != o["x"]]
        danach = [q["x"] - o["x"] for o, q in zip(bahn[i:], bahn[i + 1:]) if q["x"] != o["x"]]
        richtung = (davor[-1:] or danach[:1] or [0])[0]
        links = richtung < 0
    return x, y, a.get("haltung"), a.get("bewegung"), links, a["x"] != b["x"]


def figur_zeichnen(bild, f, fig, fuss):
    z = zustand(fig, f, fuss)
    if z is None:
        return
    x, y, haltung, bewegung, links, laeuft = z
    daten = FIGUREN[fig["figur"]]
    if haltung is None:
        haltung = "geht" if laeuft and "geht" in daten["haltungen"] else "steht"
    bilder = daten["haltungen"][haltung]
    zeilen = bilder[f // 4 % len(bilder)]
    if bewegung == "huepfen":
        y -= 3 * abs(math.sin(math.pi * f / 8.5))
    elif bewegung == "wackeln":
        x += f // 3 % 2
    elif bewegung == "schweben":
        y += math.sin(T * f * 8)
    bild.figur(round(x - len(zeilen[0]) / 2), round(y) - len(zeilen) + 1, zeilen, daten["farben"],
               spiegeln=links != (daten["blick"] == "l"))


def katalog():
    """Alles, was es gibt, als Text."""
    z = ["HINTERGRÜNDE (Name: was zu sehen ist; Zeile der Füße)"]
    z += [f"- {n}: {t}; Füße auf y={y}" for n, (_f, _g, y, t) in HINTERGRUENDE.items()]
    z += ["", "WETTER"] + [f"- {n}: {t}" for n, (_f, t) in WETTER.items()]
    z += ["", "FIGUREN (Name: was es ist; Breite×Höhe in Pixeln; Haltungen)"]
    for n, w in FIGUREN.items():
        b, h = masse(n)
        z.append(f"- {n}: {w['text']}; {b}×{h}; {', '.join(w['haltungen'])}")
    z += ["", "BEWEGUNGEN (zusätzlich zur Haltung)"] + [f"- {n}: {t}" for n, t in BEWEGUNGEN.items()]
    z += ["", "EFFEKTE"] + [f"- {n}: {t}" for n, t in EFFEKTE.items()]
    return "\n".join(z)


if __name__ == "__main__":
    if sys.argv[1:] != ["--katalog"]:
        sys.exit(__doc__)
    print(katalog())
