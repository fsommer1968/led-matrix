"""Auf vier Stäben dreht die Maus vier bunte Teller und rennt hin und her, sobald einer wackelt, und der Kater schaut mit offenem Maul zu. Sie dreht schneller und schneller, da heben die Teller ab, blinken wie kleine Untertassen und schweben in einer Reihe durch die Luft, und in jeder sitzt ein winziger grüner Gast und winkt."""
import math

from szene import szene
from _beiwerk import ausruf, tropfen
from _buehne import huepft, weich
from _gestalten import maus
from _manege import herzen
from _pfad import pfad
from _raffen import gerafft
from _schelme import buehne
from _truhe import katersitzt

NAME = "tellerdreher"
TITEL = "Die fliegenden Teller"
MODELL = "Opus 5.6"

WAND = (30, 40, 122)
FARBEN = ((255, 90, 110), (255, 215, 70), (100, 210, 255), (130, 230, 120))
STAB, GRUEN = (226, 190, 140), (120, 255, 130)
XS = (17, 27, 37, 47)                                   # die vier Stäbe
SCHNELL, HEBT, REIHE, ENDE = 118, 146, 168, 254
WEG = ((0, 17), (12, 17), (22, 27), (30, 27), (38, 37), (46, 37), (54, 47), (62, 47), (72, 17), (80, 17), (90, 37), (98, 37), (106, 27), (114, 27), (118, 47), (124, 17), (130, 47), (136, 17), (142, 32), (254, 32))


def hinten(bild, f, leer):
    buehne(bild, leer, WAND, breit=3)


def besuch(f, n):
    """Wie lange ist es her, dass die Maus den Teller n gedreht hat? None = noch nie."""
    zeiten = {0: (4, 74), 1: (22, 106), 2: (38, 90), 3: (54,)}[n]
    da = [t for t in zeiten if t <= f]
    return f - da[-1] if da else None


def teller(b, x, y, f, farbe, schief=0, gast=False, tempo=3):
    """Drehender Teller, neun breit; das Muster wandert, schief kippt ihn."""
    x, y = round(x), round(y)
    for dx in range(-4, 5):
        d = round(dx * schief)
        hell = (dx + f // tempo) % 4 < 2
        b.setze(x + dx, y + d, farbe if hell else (255, 255, 255))
    for dx in range(-2, 3):
        b.setze(x + dx, y + 1 + round(dx * schief), tuple(c * 2 // 3 for c in farbe))
    if gast:                                            # kleiner grüner Gast unter der Kuppel
        b.rechteck(x - 1, y - 2, 3, 2, GRUEN)
        b.setze(x - 1, y - 1, (16, 30, 40))
        b.setze(x + 1, y - 1, (16, 30, 40))
        b.setze(x - 1, y - 3, GRUEN)
        b.setze(x + 1, y - 3, GRUEN)
        if (f // 6) % 2:
            b.setze(x + 2, y - 2, GRUEN)
        else:
            b.setze(x + 3, y - 1, GRUEN)
        for dx in (-3, 0, 3):
            if (f // 4 + dx) % 2:
                b.setze(x + dx, y + 2, (255, 240, 120))


def extra(bild, f, leer):
    # die Stäbe
    for x in XS:
        bild.rechteck(x, 5, 1, 8, STAB)
    # der Kater im Publikum
    staunt = f >= SCHNELL
    katersitzt(bild, 57, 12, f, augen="weit" if staunt and f < REIHE + 10 else "links" if f < REIHE + 10 else "auf", maul="auf" if staunt and f < REIHE + 10 or f % 50 > 38 else "zu")
    # die Maus rennt
    mx = pfad(f, [(t, x, 0) for t, x in WEG])[0]
    vor = pfad(f + 1, [(t, x, 0) for t, x in WEG])[0]
    dreht = abs(vor - mx) < 0.02 and f < SCHNELL
    hop = 1 if dreht and (f // 3) % 2 else huepft(f, 1, 8) if f >= REIHE else 0
    maus(bild, mx, 12 - hop, f, links=vor < mx - 0.02 or f >= SCHNELL + 24 and (f // 20) % 2 == 0)
    if SCHNELL - 40 < f < HEBT:
        tropfen(bild, f, round(mx) + 3, 6, (190, 230, 255))
    # die Teller
    for n, x in enumerate(XS):
        u = besuch(f, n)
        farbe = FARBEN[n]
        if f < HEBT + 4 * n:
            if f >= SCHNELL:
                y, s, tempo = 3 - (1 if f > SCHNELL + 14 and (f // 2 + n) % 2 else 0), 0, 1
            elif u is None:
                y, s, tempo = 3, 0.0, 99                # liegt noch still
            else:
                w = min(1, max(0, (u - 34) / 26))       # wird langsamer und wackelt
                y, s, tempo = 3, 0.34 * w * (1 if (f // 4) % 2 else -1), 2 if u < 20 else 4
            teller(bild, x, y, f, farbe, s, tempo=tempo)
        else:                                           # er hebt ab und reiht sich ein
            t = f - HEBT - 4 * n
            p = weich(t, 0, 22)
            fx = 26 + 11.5 * (n - 1.5) + 3 * math.sin((f - REIHE) * 0.07)
            fy = 4 + 1.3 * math.sin((f - REIHE) * 0.13 + 1.2 * n)
            q = weich(f, REIHE - 4, REIHE + 16)
            tx, ty = x + (fx - x) * q, (3 + (4 - 3) * p) + (fy - 4) * q
            teller(bild, tx, ty, f, farbe, 0, gast=f >= REIHE - 14, tempo=2)
    if SCHNELL + 6 <= f < REIHE:
        ausruf(bild, 53, 0) if (f // 8) % 2 else None
    if f >= REIHE + 20:
        herzen(bild, f, REIHE + 20, ((25, 9), (39, 9)))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)
