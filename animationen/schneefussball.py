"""Zwei Kinder spielen Fußball im Schnee, und bei jedem Schuss wird der Ball ein Stück dicker. Am Ende passt er nicht mehr ins Tor, da setzen sie ihm eine zweite Kugel auf, und vor dem Tor steht ein Schneemann."""
import math

from szene import P, R, L, eff, fig, gestalt, szene
from _winterbild import winterhimmel
from _pfad import pfad

NAME = "schneefussball"
TITEL = "Schneefußball"
MODELL = "Opus 5.5"

TX = 53                                             # Torpfosten vorn, Latte auf Zeile 8
WEISS, SCHATTEN = (240, 245, 255), (150, 165, 215)
PFOSTEN, NETZ = (255, 255, 255), (165, 185, 225)
KOHLE, RUEBE = (30, 30, 45), (255, 110, 0)
TRITTE = {"kind_rot": (24, 88), "kind_gelb": (56, 140)}
HOPS, KNALL, ROLLT, HEBT, STEHT, JUBEL = 116, 160, 176, 202, 212, 216
# Ball: (Bild, linke Spalte, Größe)
BALL = [(0, 7, 2), (24, 7, 2), (44, 27, 3), (56, 27, 3), (76, 7, 4), (88, 7, 4), (108, 25, 5), (140, 25, 5),
        (KNALL, TX - 7, 7), (KNALL + 6, TX - 9, 7), (240, TX - 9, 7)]
KOPF = [(ROLLT, 26, 2), (HEBT - 4, 38, 5)]
GELB = [(0, 28, 6), (HOPS, 28, 6), (HOPS + 16, 17, 6), (HOPS + 22, 20, 6), (ROLLT, 21, 6), (HEBT - 4, 33, 6), (240, 33, 6)]
ROT = [(0, 2, 6), (ROLLT, 2, 6), (HEBT, 14, 6), (240, 14, 6)]


def kugel(bild, x, unten, n):
    """Schneekugel der Größe n, linke Spalte x, unterste Zeile unten; Schatten rechts unten."""
    for dy in range(n):
        for dx in range(n):
            ecke = min(dx, n - 1 - dx) + min(dy, n - 1 - dy)
            if n >= 3 and ecke < (2 if n >= 6 else 1):
                continue
            bild.setze(x + dx, unten - n + 1 + dy, SCHATTEN if dx + dy >= n + n // 2 else WEISS)


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=False, boden=13)
        for x in range(TX + 2, TX + 8, 2):              # Netz
            b.rechteck(x, 9, 1, 4, NETZ)
        b.rechteck(TX + 1, 11, 7, 1, NETZ)


def tor(bild, f):
    zittert = 1 if KNALL <= f < KNALL + 8 and f % 2 else 0
    bild.rechteck(TX, 8 - zittert, 9, 1, PFOSTEN)
    bild.rechteck(TX, 8, 1, 6, PFOSTEN)
    bild.rechteck(TX + 8, 8, 1, 6, PFOSTEN)


def kind(bild, f, name, x, y, links):
    t = TRITTE[name]
    if f >= JUBEL and f < 232:
        haltung = "jubelt" if (f // 6 + (name == "kind_rot")) % 2 else "steht"
        zeilen, farben = gestalt(name, haltung)
    else:
        zeilen, farben = gestalt(name)
    if any(0 <= f - k < 6 for k in t):                  # Schuss: ein Fuß schnellt vor
        zeilen = zeilen[:6] + ["..b..b.", "..k...k"]
    bild.figur(x, y, zeilen, farben, spiegeln=links)


def extra(bild, f, leer):
    tor(bild, f)
    x, g = pfad(f, [(t, x, n) for t, x, n in BALL])
    kugel(bild, round(x), 13, round(g))
    if ROLLT <= f < HEBT - 4:                           # Gelb rollt eine kleine Kugel heran
        kx, kg = pfad(f, KOPF)
        kugel(bild, round(kx), 13, round(kg))
    elif f >= HEBT - 4:                                 # und setzt sie oben drauf
        p = min(1, (f - HEBT + 4) / 10)
        kx, ky = round(38 + (TX - 8 - 38) * p), round(13 - 7 * p - 4 * math.sin(math.pi * p))
        kugel(bild, kx, ky, 5)
        if f >= STEHT:                                  # Gesicht, Nase und Knöpfe: ein Schneemann
            bild.setze(TX - 7, 3, KOHLE)
            bild.rechteck(TX - 10, 4, 2, 1, RUEBE)
            bild.setze(TX - 8, 9, KOHLE)
            bild.setze(TX - 8, 11, KOHLE)
    rx = round(pfad(f, [(t, x, y) for t, x, y in ROT])[0])
    kind(bild, f, "kind_rot", rx, 6, False)
    gx = round(pfad(f, [(t, x, y) for t, x, y in GELB])[0])
    gy = 6
    if HOPS <= f < HOPS + 16:                           # springt über den Ball
        gy -= round(5 * math.sin(math.pi * (f - HOPS) / 16))
    kind(bild, f, "kind_gelb", gx, gy, f < HOPS + 16)


bilder = szene("kammer", [],
    [eff("ausruf", KNALL, 12, TX - 3, 1), eff("frage", KNALL + 10, 20, 24, 1), eff("frage", KNALL + 14, 18, 6, 2),
     eff("herz", JUBEL + 2, 24, 30, 4)],
    ende=240, extra=extra, hinten=hinten)
