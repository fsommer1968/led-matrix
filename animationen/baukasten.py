#!/usr/bin/env python3
"""Szenen-Baukasten: zeichnet eine Animation nach einem Drehbuch (JSON).

Das Drehbuch schreibt ein Sprachmodell (pi/matrix_szene.py). Es wählt nur aus, was es hier gibt –
Hintergrund, Wetter, Figuren (figuren.py), Wege und Effekte –, gezeichnet wird ausschließlich hier.
Ein Drehbuch ist reine Angabe und wird nie ausgeführt; pruefen() lehnt alles Unbekannte ab.

  {"titel": "Der Fuchs und das Geschenk", "inhalt": "Ein Fuchs findet ein Paket …",
   "hintergrund": "wald", "wetter": "schnee",
   "figuren": [{"figur": "paket", "bahn": [{"t": 0, "x": 32}, {"t": 254, "x": 32}]},
               {"figur": "fuchs", "bahn": [{"t": 10, "x": -10}, {"t": 70, "x": 22, "haltung": "sitzt"},
                                           {"t": 120, "x": 22}, {"t": 170, "x": -10}]}],
   "effekte": [{"art": "herz", "t": 80, "dauer": 30, "x": 24, "y": 5}]}

Bahn: t = Bild 0–254, x = Mitte der Figur, y = Zeile der Füße (fehlt: auf dem Boden). Von Punkt zu Punkt
läuft die Figur gleichmäßig; haltung/bewegung/bogen gelten vom Punkt bis zum nächsten. Vor dem ersten und
nach dem letzten Punkt ist die Figur nicht da. An der Nahtstelle der Runde blenden die Figuren aus und ein
(der Hintergrund läuft durch), eine Geschichte darf also überall im Bild anfangen und enden.

Aufruf:  python3 animationen/baukasten.py DREHBUCH.json NAME [--ziel ORDNER] [--bogen]
         python3 animationen/baukasten.py --katalog
"""
import json
import math
import os
import sys

from basis import (B, BUNT, GELB, GRUEN, H, HELLBRAUN, HELLGRUEN, NACHTBLAU, ORANGE, ROT, TUERKIS, WEISS, Bild,
                   dimmen, mischen)
from figuren import FIGUREN

BILDER = 255
BLENDE = 8                      # so viele Bilder blenden die Figuren an der Nahtstelle aus bzw. ein
ZIEL_BYTES = 76000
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
DINGE = {"stern", "kerze", "glocke", "geschenk", "herz", "mond", "paket", "stiefel", "kleeblatt", "schneeball",
         "tannenbaum", "tanne", "schlitten", "schneemann", "teddy"}


def boden(d):
    return HINTERGRUENDE[d["hintergrund"]][2]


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
    links = fig.get("_links", False)
    if a.get("blick"):
        links = a["blick"] == "links"
    else:                                       # Blick folgt der Bewegung, im Stehen der letzten (oder nächsten)
        davor = [q["x"] - o["x"] for o, q in zip(bahn[:i + 1], bahn[1:i + 2]) if q["x"] != o["x"]]
        danach = [q["x"] - o["x"] for o, q in zip(bahn[i:], bahn[i + 1:]) if q["x"] != o["x"]]
        richtung = (davor[-1:] or danach[:1] or [0])[0]
        links = richtung < 0
    return x, y, a.get("haltung"), a.get("bewegung"), links, a["x"] != b["x"]


def figur_zeichnen(bild, f, fig, fuss, figuren=FIGUREN):
    z = zustand(fig, f, fuss)
    if z is None:
        return
    x, y, haltung, bewegung, links, laeuft = z
    daten = figuren[fig["figur"]]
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


# ── Drehbuch prüfen ────────────────────────────────────────────────
def _zahl(w, von, bis):
    return isinstance(w, (int, float)) and not isinstance(w, bool) and math.isfinite(w) and von <= w <= bis


def _liste(namen):
    return ", ".join(sorted(namen))


def form_pruefen(d):
    """Fehler im Aufbau des Drehbuchs (unbekannte Namen, falsche Werte) als Liste von Sätzen."""
    if not isinstance(d, dict):
        return ["Das Drehbuch ist kein JSON-Objekt."]
    aus = []
    for k, hoechstens in (("titel", 60), ("inhalt", 400)):
        if not isinstance(d.get(k), str) or not d[k].strip() or len(d[k]) > hoechstens:
            aus.append(f'"{k}" fehlt oder ist länger als {hoechstens} Zeichen.')
    if not isinstance(d.get("hintergrund"), str) or d["hintergrund"] not in HINTERGRUENDE:
        aus.append(f'Unbekannter Hintergrund {d.get("hintergrund")!r:.40}; es gibt: {_liste(HINTERGRUENDE)}.')
    if not isinstance(d.get("wetter", "klar"), str) or d.get("wetter", "klar") not in WETTER:
        aus.append(f'Unbekanntes Wetter {d.get("wetter")!r:.40}; es gibt: {_liste(WETTER)}.')
    figuren, effekte = d.get("figuren"), d.get("effekte", [])
    if not isinstance(figuren, list) or not 1 <= len(figuren) <= 7:
        return aus + ['"figuren" muss eine Liste mit 1 bis 7 Figuren sein.']
    if not isinstance(effekte, list) or len(effekte) > 10:
        return aus + ['"effekte" muss eine Liste mit höchstens 10 Effekten sein.']
    for n, fig in enumerate(figuren, 1):
        wer = f"Figur {n}"
        if not isinstance(fig, dict) or not isinstance(fig.get("figur"), str) or fig["figur"] not in FIGUREN:
            aus.append(f"{wer}: unbekannte Figur {fig.get('figur') if isinstance(fig, dict) else fig!r:.40}.")
            continue
        wer += f" ({fig['figur']})"
        haltungen, bahn = FIGUREN[fig["figur"]]["haltungen"], fig.get("bahn")
        if not isinstance(bahn, list) or not 2 <= len(bahn) <= 16 or not all(isinstance(p, dict) for p in bahn):
            aus.append(f'{wer}: "bahn" braucht 2 bis 16 Punkte.')
            continue
        for p in bahn:
            if not (isinstance(p.get("t"), int) and _zahl(p["t"], 0, 254) and _zahl(p.get("x"), -70, 134)
                    and _zahl(p.get("y", 10), -10, 15) and _zahl(p.get("bogen", 0), 0, 8)):
                aus.append(f"{wer}: ungültiger Punkt {json.dumps(p, ensure_ascii=False):.80} (t ganze Zahl 0–254, "
                           f"x -70…134, y -10…15, bogen 0–8).")
            elif p.get("haltung") is not None and not (isinstance(p["haltung"], str) and p["haltung"] in haltungen):
                aus.append(f'{wer}: Haltung {p["haltung"]!r:.30} gibt es nicht; möglich: {_liste(haltungen)}.')
            elif p.get("bewegung") is not None and not (isinstance(p["bewegung"], str) and p["bewegung"] in BEWEGUNGEN):
                aus.append(f'{wer}: Bewegung {p["bewegung"]!r:.30} gibt es nicht; möglich: {_liste(BEWEGUNGEN)}.')
            elif p.get("blick") not in (None, "links", "rechts"):
                aus.append(f'{wer}: "blick" ist "links" oder "rechts".')
        if set(fig) - {"figur", "bahn"}:
            aus.append(f"{wer}: {_liste(set(fig) - {'figur', 'bahn'}):.60} gehört an die Punkte der Bahn.")
        zeiten = [p.get("t") for p in bahn]
        if all(isinstance(t, int) for t in zeiten) and any(a >= b for a, b in zip(zeiten, zeiten[1:])):
            aus.append(f"{wer}: die Zeiten t müssen aufsteigen.")
    for n, e in enumerate(effekte, 1):
        if not isinstance(e, dict) or not isinstance(e.get("art"), str) or e["art"] not in EFFEKTE:
            aus.append(f"Effekt {n}: unbekannte Art; es gibt: {_liste(EFFEKTE)}.")
        elif not (isinstance(e.get("t"), int) and _zahl(e["t"], 0, 254) and isinstance(e.get("dauer"), int)
                  and _zahl(e["dauer"], 1, 255) and _zahl(e.get("x"), -10, 74) and _zahl(e.get("y"), -5, 18)
                  and (e["art"] != "wurf" or (_zahl(e.get("x2"), -10, 74) and _zahl(e.get("y2"), -5, 18)))):
            aus.append(f"Effekt {n} ({e['art']}): t, dauer, x, y (bei wurf auch x2, y2) fehlen oder sind unpassend.")
    return aus


def _kasten(fig, f, fuss):
    """(links, oben, rechts, unten) der Figur im Bild f oder None."""
    z = zustand(fig, f, fuss)
    if z is None:
        return None
    b, h = masse(fig["figur"])
    return z[0] - b / 2, z[1] - h + 1, z[0] + b / 2, z[1] + 1


def ablauf_pruefen(d):
    """Fehler im Ablauf: zu schnell, auf der Stelle verschwunden, nichts los …"""
    aus, fuss = [], boden(d)
    sichtbar_je_bild, bewegt = [0] * BILDER, [False] * BILDER
    for n, fig in enumerate(d["figuren"], 1):
        wer, bahn = f"Figur {n} ({fig['figur']})", fig["bahn"]
        ding = fig["figur"] in DINGE
        drin = lambda k: k and k[2] > 1 and k[0] < B - 1 and k[3] > 1 and k[1] < H - 1  # noqa: E731
        anfang, ende = _kasten(fig, bahn[0]["t"], fuss), _kasten(fig, bahn[-1]["t"], fuss)
        if not ding:
            if drin(anfang) and bahn[0]["t"] > 0:
                aus.append(f"{wer}: taucht bei t={bahn[0]['t']} mitten im Bild auf. Von außerhalb hereinkommen lassen "
                           f"(x kleiner als -10 oder größer als 74) oder schon ab t=0 da sein.")
            if drin(ende) and bahn[-1]["t"] < BILDER - 1:
                aus.append(f"{wer}: verschwindet bei t={bahn[-1]['t']} mitten im Bild. Hinauslaufen lassen oder bis "
                           f"t=254 bleiben.")
        for a, b in zip(bahn, bahn[1:]):
            tempo = math.hypot(b["x"] - a["x"], b.get("y", fuss) - a.get("y", fuss)) / (b["t"] - a["t"])
            if tempo > 3:
                aus.append(f"{wer}: ist zwischen t={a['t']} und t={b['t']} zu schnell ({tempo:.1f} Pixel je Bild, "
                           f"höchstens 3). Mehr Zeit geben.")
        oben = min((k[1] for k in (_kasten(fig, f, fuss) for f in range(0, BILDER, 5)) if drin(k)), default=0)
        if oben < -3:
            aus.append(f"{wer}: ragt oben {-oben:.0f} Zeilen aus dem Bild (Höhe {masse(fig['figur'])[1]}); y größer wählen.")
        halb = 0
        for f in range(BILDER):
            k, vor = _kasten(fig, f, fuss), _kasten(fig, f - 1, fuss) if f else None
            if drin(k):
                sichtbar_je_bild[f] += not ding
                z = zustand(fig, f, fuss)
                bewegt[f] |= (vor is not None and vor != k) or bool(z[3]) or (
                    z[2] is not None and len(FIGUREN[fig["figur"]]["haltungen"][z[2]]) > 1)
                halb += vor == k and (k[0] < -2 or k[2] > B + 2)
        if halb > 25:
            aus.append(f"{wer}: steht lange nur halb im Bild. Weiter hinein oder ganz hinaus stellen.")
    for e in d.get("effekte", []):
        for f in range(e["t"], min(BILDER, e["t"] + e["dauer"])):
            bewegt[f] = True
    if sum(map(bool, sichtbar_je_bild)) < 0.6 * BILDER:
        aus.append(f"Nur in {sum(map(bool, sichtbar_je_bild))} von 255 Bildern ist ein Tier, ein Mensch oder ein Fahrzeug "
                   f"zu sehen; es sollen mindestens 153 sein.")
    leer = laengste = 0
    for da in sichtbar_je_bild * 2:             # zweimal: die Pause über die Naht zählt als eine
        leer = 0 if da else leer + 1
        laengste = max(laengste, leer)
    if 40 < laengste < BILDER:
        aus.append(f"Die Bühne ist {laengste} Bilder lang leer (höchstens 40, Ende und neuer Anfang zusammen). Die erste "
                   f"Figur soll schon bei t=0 da sein und die letzte bis t=254 bleiben.")
    ruhe = laengste = 0
    for b in bewegt:
        ruhe = 0 if b else ruhe + 1
        laengste = max(laengste, ruhe)
    if laengste > 45:
        aus.append(f"{laengste} Bilder lang bewegt sich nichts (höchstens 45).")
    figs = d["figuren"]
    for i, a in enumerate(figs):
        for b in figs[i + 1:]:
            if {"schlitten", "weihnachtsschlitten"} & {a["figur"], b["figur"]}:
                continue                        # wird gezogen oder jemand sitzt darin
            innen = 0
            lebend = not {a["figur"], b["figur"]} & DINGE
            for f in range(BILDER):
                ka, kb = _kasten(a, f, fuss), _kasten(b, f, fuss)
                if ka and kb:
                    breit = min(ka[2], kb[2]) - max(ka[0], kb[0])
                    hoch = min(ka[3], kb[3]) - max(ka[1], kb[1])
                    klein = min((k[2] - k[0]) * (k[3] - k[1]) for k in (ka, kb))
                    innen += breit > 0 and hoch > 0 and breit * hoch > (0.35 if lebend else 0.6) * klein
            if innen > (25 if lebend else 60):
                aus.append(f"{a['figur']} und {b['figur']} stehen {innen} Bilder lang ineinander; mindestens "
                           f"{(masse(a['figur'])[0] + masse(b['figur'])[0]) // 2} Spalten Abstand halten.")
    for n, e in enumerate(d.get("effekte", []), 1):
        if e["art"] not in ZEICHEN:
            continue
        zeilen = ZEICHEN[e["art"]][0]
        links, oben = e["x"] - len(zeilen[0]) // 2, e["y"] - (2 if e["art"] in ("herz", "note") else 0)
        for fig in figs:
            k = _kasten(fig, min(BILDER - 1, e["t"] + e["dauer"] // 2), fuss)
            if k and fig["figur"] not in DINGE:
                breit = min(k[2], links + len(zeilen[0])) - max(k[0], links)
                hoch = min(k[3], oben + len(zeilen)) - max(k[1], oben)
                if breit > 0 and hoch > 0 and breit * hoch > 0.6 * len(zeilen) * len(zeilen[0]):
                    aus.append(f"Effekt {n} ({e['art']}) verdeckt {fig['figur']}. Höher setzen (y 0 bis 2) oder neben "
                               f"die Figur, also x außerhalb von {k[0]:.0f} bis {k[2]:.0f}.")
                    break
    return aus


def pruefen(d):
    """Alle Fehler des Drehbuchs (leer = in Ordnung)."""
    return form_pruefen(d) or ablauf_pruefen(d)


# ── Zeichnen ───────────────────────────────────────────────────────
def bilder(d):
    """255 Bilder zum geprüften Drehbuch."""
    zeichne, grund, fuss, _text = HINTERGRUENDE[d["hintergrund"]]
    wetter = WETTER[d.get("wetter", "klar")][0] if d["hintergrund"] != "stube" else WETTER["klar"][0]
    liste = []
    for f in range(BILDER):
        bild = Bild(grund)
        zeichne(bild, f)
        wetter(bild, f)
        rand = min(f, BILDER - 1 - f)           # Nahtstelle: Figuren und Effekte blenden aus und wieder ein
        leer = [list(z) for z in bild.px] if rand < BLENDE else None
        for fig in d["figuren"]:
            figur_zeichnen(bild, f, fig, fuss)
        for e in d.get("effekte", []):
            effekt_zeichnen(bild, f, e)
        if leer:
            bild.px = [[mischen(a, b, rand / BLENDE) for a, b in zip(za, zb)] for za, zb in zip(leer, bild.px)]
        liste.append(bild)
    return liste


def katalog():
    """Was das Sprachmodell zur Wahl hat, als Text."""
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


def groesse(liste):
    """Komprimierte Größe der Animation in Bytes, wie die Matrix sie speichert."""
    hier = os.path.dirname(os.path.abspath(__file__))
    for ordner in (os.path.join(hier, "..", "pi"), os.path.join(hier, "..")):
        if os.path.exists(os.path.join(ordner, "a2pl.py")) and ordner not in sys.path:
            sys.path.insert(0, ordner)
    import a2pl
    from matrix_upload import bild_spaltenweise
    return sum(len(a2pl.compress(bild_spaltenweise([p for zeile in b.px for p in zeile]))) for b in liste)


if __name__ == "__main__":
    if "--katalog" in sys.argv:
        print(katalog())
        sys.exit(0)
    argv = sys.argv[1:]
    ordner = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "gifs")
    if "--ziel" in argv:
        i = argv.index("--ziel")
        ordner = argv[i + 1]
        del argv[i:i + 2]
    datei, name = [a for a in argv if not a.startswith("--")]
    with open(datei, encoding="utf-8") as fh:
        buch = json.load(fh)
    fehler = pruefen(buch)
    if fehler:
        sys.exit("\n".join(fehler))
    from basis import speichern
    import erzeugen
    fertig = bilder(buch)
    bytes_ = groesse(fertig)
    if bytes_ > ZIEL_BYTES:
        sys.exit(f"{bytes_} Bytes, höchstens {ZIEL_BYTES}")
    speichern([b.image() for b in fertig], os.path.join(ordner, f"{name}_64x16.gif"))
    if "--bogen" in argv:
        erzeugen.bogen([b.image() for b in fertig], os.path.join(ordner, f"{name}_bogen.png"))
    print(f"{name}_64x16.gif: {len(fertig)} Bilder, {bytes_} Bytes – {buch['titel']}")
