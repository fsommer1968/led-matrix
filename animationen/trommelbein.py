"""Die Maus ist viel zu klein für die große Trommel, es macht nur leise tick, enttäuscht krault sie den Hund hinter dem Ohr, da fängt sein Hinterbein an zu zappeln und schlägt genau gegen die Trommel. Je schneller sie krault, desto schneller geht der Takt, und zu jedem Schlag platzt am Himmel eine Rakete."""
import math

from szene import szene
from _beiwerk import ausruf
from _buehne import draussen, scheibe
from _figurinen import bogen
from _form import mal
from _gestalten import maus
from _raffen import gerafft
from _stell import zu
from _strahlen import strahlen

NAME = "trommelbein"
TITEL = "Das trommelnde Hinterbein"
MODELL = "Opus 5.6"

NACHT = (26, 36, 128)
HUND = ["..bbb.......", ".hhhbb......", "hhkhbbb.....", "nhhhhbb.....", ".hhhhhh.....", "..hhhhhh....", "..hhhhhhh...", "..hhhhhhhh..", "..hh.hhhhh..", "..hh.hhhhh.."]
HF = {"h": (250, 226, 180), "b": (190, 104, 50), "k": (24, 16, 40), "n": (50, 34, 60), "z": (255, 100, 130)}
FELL, ROT, ROT_D, GOLD = (255, 246, 224), (236, 50, 70), (170, 26, 56), (255, 210, 70)
FARBEN = ((255, 215, 70), (255, 100, 160), (110, 200, 255), (130, 240, 140), (255, 150, 60))
DX, TX = 12, 31                                         # Hund, linkes Fell der Trommel
TICK, SCHAUT, SPRUNG, KRAULT, ENDE = 18, 62, 78, 92, 254
SCHLAEGE = (104, 120, 135, 149, 162, 174, 185, 195, 204, 213, 222, 231, 240)
ORTE = ((57, 4), (26, 3), (58, 7), (56, 4), (25, 2), (58, 5), (57, 8), (26, 3), (58, 4), (56, 7), (26, 2), (58, 5), (57, 4))


def hinten(bild, f, leer):
    draussen(bild, leer, NACHT)
    for n, t in enumerate(SCHLAEGE):
        x, y = ORTE[n]
        strahlen(bild, f, t, x, y, ((255, 250, 210), FARBEN[n % 5]), 5 if x > 50 else 3, NACHT, 24)


def trommel(b, wumm):
    """Große Trommel, das Fell mit Stern zeigt nach vorn; wumm = sie bebt und das Fell leuchtet auf."""
    x = TX + 8 + (1 if wumm else 0)
    scheibe(b, x + 4, 7, 6.2, ROT_D)                    # der Kessel dahinter
    for y in (3, 7, 11):
        b.rechteck(x + 6, y, 4 if y != 7 else 5, 1, GOLD)
    scheibe(b, x, 7, 6.4, ROT)
    scheibe(b, x, 7, 5.0, (255, 255, 255) if wumm else FELL)
    for q in range(8):
        b.setze(x + 6 * math.cos(q * math.pi / 4 + 0.4), 7 + 6 * math.sin(q * math.pi / 4 + 0.4), GOLD)
    for dx, dy, w in ((0, -2, 1), (-2, -1, 5), (-1, 0, 3), (-2, 1, 2), (1, 1, 2)):
        b.rechteck(x + dx, 7 + dy, w, 1, (90, 160, 255))


def hund(b, f, bein=0.0, selig=False):
    """Sitzender Hund, schaut nach links; bein = wie weit das Hinterbein nach rechts ausgestreckt ist."""
    z = list(HUND)
    if selig or zu(f, 50, 14):
        z[2] = "hhhhbbb....."
    if selig:
        z[4] = ".zzhhhh....."
    mal(b, DX, 13, z, HF)
    x0 = DX + 3
    if bein > 0:
        n = round(14 * bein)
        for k in range(n):                              # das lange Hinterbein mit Pfote
            b.rechteck(x0 + k, 11 - round(2.6 * k / 12), 1, 2, HF["h"])
        b.rechteck(x0 + n - 1, 10 - round(2.6 * n / 12), 2, 3, HF["h"])
    elif (f // 9) % 2 and not selig:                    # sonst wedelt er
        b.rechteck(x0 + 3, 12, 3, 1, HF["h"])
    else:
        b.rechteck(x0 + 3, 11, 2, 1, HF["h"])


def extra(bild, f, leer):
    letzter = max((t for t in SCHLAEGE if t <= f), default=None)
    naechster = min((t for t in SCHLAEGE if t > f), default=None)
    wumm = letzter is not None and f - letzter < 3
    # das Bein holt aus und schlägt
    bein = 0.0
    if f >= KRAULT + 4:
        if wumm:
            bein = 1.15
        elif naechster is not None and naechster - f < 4:
            bein = 0.35 + 0.2 * (4 - naechster + f)
        elif letzter is not None and f - letzter < 6:
            bein = 0.6
        else:
            bein = 0.35 + (0.12 if (f // 2) % 2 else 0)
    trommel(bild, wumm)
    hund(bild, f, bein, selig=f >= KRAULT + 4)
    if wumm:                                            # bumm!
        for y, n in ((1, 3), (3, 2)):
            bild.rechteck(TX + 16 + y, y, n, 1, GOLD)
    # die Maus
    if f < SCHAUT:
        x = 27
        maus(bild, x, 13, f)
        schlag = TICK <= f and (f - TICK) % 14 < 4
        bild.linie(x + 3, 11, x + 5, 8 if not schlag else 10, (190, 110, 60))    # winziges Stöckchen, winziger Ton
        if schlag:
            bild.setze(28, 6, GOLD)
            bild.setze(26, 4, GOLD)
    elif f < SPRUNG:                                    # sie lässt den Kopf hängen und dreht sich um
        maus(bild, 27, 13, f, links=f > SCHAUT + 4, zu_=f < SCHAUT + 10)
    elif f < KRAULT:
        x, y = bogen((f - SPRUNG) / (KRAULT - SPRUNG), 27, 13, 17, 7, 3)
        maus(bild, x, y, f, links=True)
    else:
        schnell = 5 if f < 150 else 3 if f < 190 else 2
        s = (f // schnell) % 2
        maus(bild, 17, 7 - (1 if wumm else 0), f, links=True, zu_=f > 190 and (f // 10) % 2)
        bild.rechteck(13 + s, 5 + s, 2, 1, (185, 188, 210))     # das Pfötchen krault das Ohr
        bild.setze(12 + s, 4 + s, (255, 255, 255))
    if SCHLAEGE[0] <= f < SCHLAEGE[0] + 14:
        ausruf(bild, 22, 1)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 190)
