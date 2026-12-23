"""Dem Weihnachtsmann platzt mitten im Schnee der Vorderreifen, das Auto sackt ab, und ratlos schaut er sich um. Da nimmt der Wichtel den großen Türkranz von seiner Haustür, rollt ihn herbei und steckt ihn auf die Achse, und das Auto fährt mit einem runden grünen Kranz als Reifen weiter, dass die rote Schleife nur so im Kreis saust."""
import math

from szene import szene
from _beiwerk import ausruf, frage
from _buehne import draussen, huepft, scheibe, weich
from _figurinen import bogen, wichtel
from _fundus import auflegen, ebene
from _raffen import gerafft
from _requisiten import SANTA, santa
from _stell import platzer
from _zutaten import puff

NAME = "kranzreifen"
TITEL = "Der Kranz als Reifen"
MODELL = "Opus 5.6"

HIMMEL = (72, 66, 160)
ROT, ROT_D, GUMMI, NABE = (235, 40, 60), (150, 20, 60), (24, 20, 52), (210, 220, 245)
HAUS, DACH, TUER = (150, 196, 250), (255, 255, 255), (40, 80, 190)
KOMMT, PENG, WICHT, NIMMT, ROLLT, SITZT, HINTEN, STEIGT, LOS, WIRFT, ENDE = 4, 44, 62, 78, 88, 124, 132, 146, 158, 176, 254
CX, HX = 19, 54                                         # hier bleibt das Auto stehen; Mitte der Haustür


def haus(b, licht=False):
    b.rechteck(45, 4, 18, 10, HAUS)
    for k in range(4):
        b.rechteck(43 + 2 * (3 - k) - 1, k, 14 + 4 * k - 3 * (k > 3), 1, DACH if k == 3 else (190, 60, 90))
    b.rechteck(HX - 4, 5, 9, 9, (255, 236, 150) if licht else TUER)


def kranz(b, x, y, r=3, winkel=0.0):
    """Grüner Kranz mit roten Beeren und roter Schleife."""
    for py in range(round(y) - r, round(y) + r + 1):
        for px in range(round(x) - r, round(x) + r + 1):
            d = math.hypot(px - x, py - y)
            if r - 1.9 < d <= r + 0.35:
                b.setze(px, py, (30, 190, 80) if (px + py) % 2 else (10, 140, 60))
    for k in (1, 2):
        w = winkel + math.pi / 2 + k * 2 * math.pi / 3
        b.setze(x + (r - 0.6) * math.cos(w), y + (r - 0.6) * math.sin(w), (255, 220, 80))
    w = winkel + math.pi / 2
    sx, sy = x + (r - 0.5) * math.cos(w), y + (r - 0.5) * math.sin(w)
    b.rechteck(round(sx - 0.5), round(sy - 0.5), 2, 2, (255, 40, 60))


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL)
    offen = WICHT <= f < STEIGT
    haus(bild, offen)
    haus(leer)
    kranz(leer, HX, 9)
    if f < NIMMT:
        kranz(bild, HX, 9)
    elif f >= WIRFT + 16:
        kranz(bild, HX, 9)


def extra(bild, f, leer):
    if f < PENG:
        x = -16 + (CX + 16) * weich(f, KOMMT - 10, PENG + 6) if f < PENG else CX
    elif f < LOS:
        x = CX
    else:
        x = CX + 66 * ((f - LOS) / (240 - LOS)) ** 1.5
    platt = PENG <= f < SITZT + 6
    sack = min(1, (f - PENG) / 6) if f < SITZT else 1 - (f - SITZT) / 6
    # der Wichtel holt den Kranz
    if WICHT <= f < NIMMT:
        wichtel(bild, HX, 13 - huepft(f, 2, 8), f, froh=True)
    elif NIMMT <= f < SITZT:
        p = weich(f, NIMMT, ROLLT)
        q = weich(f, ROLLT, SITZT)
        kx = HX - 8 * p - (HX - 8 - CX - 8) * q
        kranz(bild, kx, 9 + p, winkel=-(HX - 8 - kx) / 3 if f >= ROLLT else 0)
        wichtel(bild, HX if f < ROLLT else kx + 7, 13, f, links=True, geht=f >= ROLLT)
    elif SITZT <= f < HINTEN:
        wichtel(bild, CX + 15, 13 - huepft(f, 2, 8), f, links=True, froh=True)
    e = ebene()
    # Wichtel hinter dem Auto, dann im Auto
    if HINTEN <= f < STEIGT:
        wichtel(bild, CX + 15 - 26 * weich(f, HINTEN, STEIGT), 13, f, links=True, geht=True)
    elif f >= STEIGT:
        hoch = 3 * weich(f, STEIGT, STEIGT + 6)
        wichtel(e, 32 - 9, 13 - hoch, f, froh=f >= LOS)
        for y in range(11, 16):
            e.px[y] = [None] * 64
    # der Weihnachtsmann, der Wagen
    schaut = PENG + 14 <= f < WICHT + 14 and (f // 14) % 2
    santa(e, 32, 7, f, links=bool(schaut), froh=f >= LOS, zeilen=SANTA[:8])
    e.rechteck(32 - 12, 7, 24, 4, ROT)
    e.rechteck(32 - 12, 10, 24, 1, ROT_D)
    e.rechteck(32 + 5, 4, 1, 3, (190, 230, 255))
    e.rechteck(32 + 11, 8, 1, 1, (255, 240, 130))
    e.rechteck(32 + 12, 10, 1, 1, NABE)
    auflegen(bild, e, (lambda c: round(2 * sack) if c > 36 else round(sack) if c > 28 else 0) if platt else lambda c: 0, round(x) - 32)
    # die Räder
    dreh = x / 2.0
    for n, dx in enumerate((-8, 8)):
        rx = round(x) + dx
        if n and platt and f < SITZT:
            bild.rechteck(rx - 3, 12, 7, 2, GUMMI)
            bild.setze(rx, 12, NABE)
        elif n and f >= SITZT:
            kranz(bild, rx, 10, winkel=(x - CX) / 3)
            bild.setze(rx, 10, NABE)
        else:
            scheibe(bild, rx, 11, 2, GUMMI)
            bild.setze(rx, 11, NABE)
            bild.setze(rx + 1.2 * math.cos(dreh), 11 + 1.2 * math.sin(dreh), NABE)
    if PENG <= f < PENG + 14:
        puff(bild, x + 8, 11, f - PENG, 14, (240, 240, 255), 7)
        platzer(bild, f, PENG, x + 8, 10, (255, 230, 120), 7, 12)
    if PENG + 2 <= f < PENG + 20:
        ausruf(bild, CX + 10, 0)
    elif PENG + 22 <= f < WICHT + 10:
        frage(bild, CX + 10, 0)
    # zum Dank ein neuer Kranz für die Tür
    if WIRFT <= f < WIRFT + 16:
        kx, ky = bogen((f - WIRFT) / 16, round(x) + 6, 4, HX, 9, 2)
        kranz(bild, round(kx), max(3, round(ky)))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 204)
