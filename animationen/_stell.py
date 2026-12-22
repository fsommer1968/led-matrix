"""Kleine Hilfen der sechsundzwanzigsten Welle: Figuren von Hand hinstellen, Zimmer, Platzer und Zwinkern."""
import math

import baukasten as bk
from basis import mischen


def stell(bild, name, x, y=13, haltung="steht", k=0, links=False, farben=None, oben=None):
    """Figur mit der Mitte bei x und den Füßen auf Zeile y; oben = nur so viele Zeilen von oben (z. B. halb versteckt)."""
    d = bk.FIGUREN[name]
    b = d["haltungen"][haltung]
    z = b[k % len(b)]
    kopf = round(y) - len(z) + 1
    bild.figur(round(x - len(z[0]) / 2), kopf, z[:oben] if oben else z, {**d["farben"], **(farben or {})}, spiegeln=links != (d["blick"] == "l"))


def weg(f, punkte):
    """Ort auf einem Weg aus (Bild, x) – dazwischen gleichmäßig; liefert (x, läuft gerade?, nach links?)."""
    if f <= punkte[0][0]:
        return punkte[0][1], False, False
    for (t0, a), (t1, b) in zip(punkte, punkte[1:]):
        if t0 <= f < t1:
            return a + (b - a) * (f - t0) / (t1 - t0), a != b, b < a
    return punkte[-1][1], False, False


def zimmer(bild, leer, wand, boden=(120, 60, 14), dunkel=(70, 32, 6), zeile=14):
    """Glatte Wand und Boden auf beide Ebenen."""
    for b in (bild, leer):
        b.rechteck(0, 0, 64, zeile, wand)
        b.rechteck(0, zeile, 64, 1, boden)
        b.rechteck(0, zeile + 1, 64, 15 - zeile, dunkel)


def platzer(bild, f, t, x, y, farbe, r=4, dauer=10):
    """Etwas zerplatzt bei Bild t: acht Splitter fliegen auseinander."""
    u = f - t
    if 0 <= u < dauer:
        for k in range(8):
            w = k * math.pi / 4 + 0.3
            q = 1 + (r - 1) * u / (dauer - 1)
            bild.setze(x + q * math.cos(w), y + q * math.sin(w), farbe if u < dauer * 0.7 else tuple(c // 2 for c in farbe))


def zu(f, takt=64, versatz=10):
    """Blinzelt die Figur gerade?"""
    return f % takt in (versatz, versatz + 1, versatz + 2)


def bluete(bild, f, t, x, y, farbe, grund, r=5):
    """Feuerwerksblume wie szene.blume, verglüht aber in die Farbe des Hintergrunds statt in Schwarz."""
    u = f - t
    if 0 <= u < 26:
        rad, hell = min(r, 1 + u * 0.5), 1 if u < 14 else 0.6 if u < 20 else 0.3
        for k in range(8):
            w = k * math.pi / 4 + x
            bild.setze(x + rad * math.cos(w), y + rad * math.sin(w), mischen(grund, farbe, hell))
            if u > 5:
                bild.setze(x + rad * 0.5 * math.cos(w + 0.4), y + rad * 0.5 * math.sin(w + 0.4), mischen(grund, (255, 255, 255), hell * 0.7))
