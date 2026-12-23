"""Für das Fest hat die Maus nur eine Lampe, und der weiße Lichtfleck an der Wand ist langweilig. Da wickelt sie ein Bonbon aus und hält das rote Papier davor, dann das grüne und das blaue, und die Wand leuchtet in allen Farben, und Bär und Hase tanzen dazu wie in der Disco."""
import math

from szene import szene
from basis import mischen
from _buehne import scheibe
from _figurinen import bogen
from _gestalten import huepft, maus
from _manege import note
from _raffen import gerafft
from _sammelsurium import baerchen
from _spielkiste import haeschen
from _stell import zimmer
from _zutaten import zett

NAME = "bonbonlicht"
TITEL = "Disco aus Bonbonpapier"
MODELL = "Opus 5.6"

WAND, BODEN, BODEN_D = (30, 26, 76), (150, 84, 70), (92, 50, 60)
WEISS, ROT, GRUEN, BLAU = (255, 250, 220), (255, 60, 80), (60, 230, 110), (80, 130, 255)
MX, LX, LY = 5, 16, 8                                   # Maus, Lampe
FX, FY, R = 48, 6, 5.3                                  # Lichtfleck an der Wand
BX, HX = 35, 60
# Bonbon auswickeln, Papier vor die Lampe
PAPIERE = ((44, 66, ROT), (92, 112, GRUEN), (136, 156, BLAU))
DISCO, ENDE = 180, 254


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, BODEN, BODEN_D)


def farbe(f):
    """Farbe des Lichts, und ob schon ein Papier davor ist."""
    c = WEISS
    for _, t, p in PAPIERE:
        if f >= t:
            c = p
    if f >= DISCO:
        c = (ROT, GRUEN, BLAU)[(f // 10) % 3]
    return c


def bonbon(b, x, y, c):
    """Bonbon im Papier: runde Mitte mit weißem Streifen, links und rechts ein Zipfel."""
    x, y = round(x), round(y)
    hell = tuple(min(255, v + 90) for v in c)
    for s in (-1, 1):
        b.rechteck(x + 2 * s, y, 1, 1, hell)
        b.rechteck(x + 3 * s, y - 1, 1, 3, hell)
    b.rechteck(x - 1, y - 1, 3, 3, c)
    for k in (-1, 0, 1):
        b.setze(x + k, y - k, (255, 255, 255))


def lampe(b, c):
    """Kleine Stehlampe mit runder Linse nach rechts."""
    b.rechteck(LX - 3, LY - 2, 5, 5, (150, 160, 210))
    b.rechteck(LX - 3, LY + 2, 5, 1, (100, 110, 170))
    b.rechteck(LX + 2, LY - 3, 1, 7, (210, 216, 245))
    b.rechteck(LX - 1, LY + 3, 1, 3, (100, 110, 170))
    b.rechteck(LX - 3, 13, 5, 1, (100, 110, 170))
    b.rechteck(LX + 3, LY - 2, 1, 5, c)


def extra(bild, f, leer):
    c = farbe(f)
    # Strahl und Lichtfleck
    schein = tuple(round(v / 6) * 6 for v in mischen(WAND, c if f < DISCO else WEISS, 0.24))
    for x in range(LX + 4, FX + 1):
        p = (x - LX - 4) / (FX - LX - 4)
        oben, unten = LY - 2 + (FY - R - LY + 2) * p, LY + 2 + (FY + R - LY - 2) * p
        for y in range(max(0, round(oben)), min(13, round(unten)) + 1):
            bild.setze(x, y, schein)
    if f < DISCO:
        scheibe(bild, FX, FY, R, c)
        scheibe(bild, FX, FY, R - 2, tuple(min(255, v + 50) for v in c))
    else:                                               # drei bunte Flecken wandern im Kreis
        scheibe(bild, FX, FY, R, schein)
        for k, q in enumerate((ROT, GRUEN, BLAU)):
            w = f * 0.16 + k * 2 * math.pi / 3
            scheibe(bild, round(FX + 3.4 * math.cos(w)), round(FY + 3.0 * math.sin(w)), 2.3, q)
    lampe(bild, c)
    # Bär und Hase: erst müde, dann tanzen sie
    froh = f >= PAPIERE[0][1] + 8
    stark = 1 if f < PAPIERE[1][1] else 2
    hb = huepft(f, stark, 11) if froh else 0
    hh = huepft(f + 6, stark, 11) if froh else 0
    baerchen(bild, BX, 13 - hb, f, zu_=16 < f < PAPIERE[0][1], froh=froh and f >= DISCO)
    haeschen(bild, HX, 13 - hh, f, froh=froh and f >= DISCO)
    if 18 < f < PAPIERE[0][1] - 6:
        zett(bild, f - 18, 34, 2, (200, 210, 255))
    # die Maus wickelt Bonbons aus
    maus(bild, MX, 13 - (huepft(f + 3, 2, 11) if f >= DISCO else 0), f)
    for t0, t1, p in PAPIERE:
        if t0 <= f < t0 + 12:
            bonbon(bild, MX + 1, 5 + (f // 4) % 2, p)
        elif t0 + 12 <= f < t1:                         # sie nascht es, und das Papier fliegt vor die Lampe
            q = (f - t0 - 12) / (t1 - t0 - 12)
            x, y = bogen(q, MX + 1, 5, LX + 4, LY, 3)
            bild.rechteck(round(x) - 1, round(max(1, y)) - 1, 3, 3, p)
            if q < 0.5:
                bild.rechteck(MX + 3, 10, 2, 2, mischen(p, (255, 255, 255), 0.4))
    dran = [p for _, t1, p in PAPIERE if f >= t1]
    if dran:
        bild.rechteck(LX + 3, LY - 3, 2, 7, c)
    if f >= DISCO:                                      # Musik
        note(bild, 25, 1 + (f // 6) % 2, (255, 236, 110))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 190)
