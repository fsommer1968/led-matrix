"""Kleine Geschichten aus fertigen Figuren: Grundlage der Module szene_*.py.

Jedes Modul beschreibt eine Szene: Hintergrund und Wetter aus baukasten.py, Figuren aus figuren.py und
szene_figuren.py mit ihrem Weg über die Bühne, dazu Effekte und – wo nötig – ein paar eigene Pixel.

  bilder = szene("schneefeld", [fig("fuchs", P(0, -10), P(60, 30, haltung="sitzt"), P(254, 30))],
                 [eff("frage", 70, 30, 40, 2)])

P(t, x, …): ab Bild t steht die Figur mit ihrer Mitte bei x (bis zum nächsten P läuft sie dorthin); dazu wahlweise
y (Zeile der Füße), haltung, bewegung, blick, bogen (Sprunghöhe). Hintergründe, Haltungen und Effekte zeigt
baukasten.py --katalog. Am Anfang und Ende der Runde blendet alles außer dem Hintergrund ein und aus.
"""
import math

import baukasten as bk
from basis import GELB, ORANGE, WEISS, Bild, mischen

R, L = dict(blick="rechts"), dict(blick="links")


def P(t, x, **k):
    return {"t": t, "x": x, **k}


def fig(name, *bahn):
    return {"figur": name, "bahn": list(bahn)}


def eff(art, t, dauer, x, y):
    return {"art": art, "t": t, "dauer": dauer, "x": x, "y": y}


def szene(hintergrund, figuren, effekte=(), wetter="klar", extra=None, hinten=None, ende=254):
    """Liefert die Funktion bilder() der Szene. ende: letztes Bild.
    extra(bild, f, leer) zeichnet zuletzt, hinten(bild, f, leer) vor den Figuren; leer = nur der Hintergrund."""
    def bilder():
        zeichne, grund, fuss, _text = bk.HINTERGRUENDE[hintergrund]
        liste = []
        for f in range(ende + 1):
            bild = Bild(grund)
            zeichne(bild, f)
            bk.WETTER[wetter][0](bild, f)
            leer = Bild()
            leer.px = [list(z) for z in bild.px]
            if hinten:
                hinten(bild, f, leer)
            for x in figuren:
                bk.figur_zeichnen(bild, f, x, fuss)
            for e in effekte:
                bk.effekt_zeichnen(bild, f, e)
            if extra:
                extra(bild, f, leer)
            rand = min(f, ende - f)
            if rand < bk.BLENDE:
                bild.px = [[mischen(a, b, rand / bk.BLENDE) for a, b in zip(za, zb)]
                           for za, zb in zip(leer.px, bild.px)]
            liste.append(bild)
        return liste
    return bilder


def ball(bild, f, t, dauer, x, y, x2, y2, bogen=6):
    """Schneeball 3×3 fliegt im Bogen; danach kurz ein weißer Klecks."""
    u = f - t
    if 0 <= u < dauer:
        p = u / (dauer - 1)
        bx, by = round(x + (x2 - x) * p), round(y + (y2 - y) * p - bogen * 4 * p * (1 - p) * 0.5)
        bild.rechteck(bx - 1, by - 1, 3, 3, (110, 120, 170))
        bild.rechteck(bx - 1, by, 3, 1, WEISS)
        bild.rechteck(bx, by - 1, 1, 3, WEISS)
    elif dauer <= u < dauer + 14:
        r = 2 + (u - dauer) // 4
        for k in range(8):
            bild.setze(x2 + r * math.cos(k * math.pi / 4), y2 + r * math.sin(k * math.pi / 4), WEISS)
        bild.rechteck(x2 - 1, y2 - 1, 3, 3, WEISS)


def flamme(bild, f, x, y):
    """Kerzenflamme, unten Mitte bei (x, y)."""
    bild.rechteck(x, y - 1, 2, 2, ORANGE)
    bild.rechteck(x, y - 2 - (f // 4) % 2, 2, 1 + (f // 4) % 2, GELB)


def sternchen(bild, x, y, gross=True, farbe=GELB):
    for dx, dy in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)) if gross else ((0, 0),):
        bild.setze(x + dx, y + dy, farbe)


def zwischen(f, t0, t1, a, b):
    p = min(1, max(0, (f - t0) / (t1 - t0)))
    return a + (b - a) * p


def schnarchen(bild, f, x, y, farbe=(120, 140, 220)):
    """Ein kleines z steigt von (x, y) auf und beginnt immer wieder von vorn."""
    u = f % 42
    if u > 8:
        x, y = x + u // 14, y - u // 14
        for dx, dy in ((0, 0), (1, 0), (2, 0), (3, 0), (2, 1), (1, 2), (0, 3), (1, 3), (2, 3), (3, 3)):
            bild.setze(x + dx, y + dy, farbe)


def gestalt(name, haltung="steht", k=0, liegend=False):
    """(Zeilen, Farben) einer Figur für bild.figur – zum Verformen oder Umlegen (liegend: um 90° gekippt)."""
    daten = bk.FIGUREN[name]
    zeilen = daten["haltungen"][haltung][k]
    if liegend:
        breit = max(map(len, zeilen))
        zeilen = ["".join(z.ljust(breit, ".")[x] for z in reversed(zeilen)) for x in range(breit)]
        zeilen = [z for z in zeilen if z.strip(".")]
    return zeilen, daten["farben"]


def blume(bild, f, t, x, y, farbe, r=5):
    """Eine Feuerwerksblume platzt bei Bild t um (x, y) auf und verglüht."""
    u = f - t
    if 0 <= u < 28:
        rad, hell = min(r, 1 + u * 0.5), 1 if u < 14 else 0.55 if u < 21 else 0.25
        for k in range(8):
            w = k * math.pi / 4 + x
            bild.setze(x + rad * math.cos(w), y + rad * math.sin(w), mischen((0, 0, 0), farbe, hell))
            if u > 5:
                bild.setze(x + rad * 0.5 * math.cos(w + 0.4), y + rad * 0.5 * math.sin(w + 0.4), mischen((0, 0, 0), WEISS, hell * 0.7))
