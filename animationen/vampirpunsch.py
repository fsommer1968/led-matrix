"""Eine Fledermaus flattert ins Silvesterfest, es macht puff, und ein kleiner Vampir steht da, alle Mäuse verstecken sich zitternd, er zeigt seine spitzen Zähne, schleicht zum Tisch und schlürft mit dem Strohhalm das große Glas Kirschsaft leer. Und da tanzen alle mit ihm."""
import math

from szene import szene
from _beiwerk import ausruf, herz, note
from _buehne import huepft, weich
from _form import mal
from _gestalten import maus
from _raffen import gerafft
from _stell import zimmer, zu
from _zutaten import puff

NAME = "vampirpunsch"
TITEL = "Der kleine Vampir"
MODELL = "Opus 5.6"

WAND = (34, 104, 116)
VAMPIR = ["..kkkkk..", ".kkkkkkk.", ".khkkkhk.", ".hehhheh.", ".hhhhhhh.", "r.hwrwh.r", "rk.www.kr", "rkkwpwkkr", ".kkwwwkk.", ".kkwwwkk.", ".kkkkkkk.", "..kk.kk.."]
GROSS = VAMPIR[:3] + ["rhehhhehr", "rkhrrrhkr", "rkhwrwhkr", ".kkwwwkk.", ".kkwpwkk."] + VAMPIR[8:]
VF = {"k": (30, 18, 66), "h": (186, 204, 244), "e": (20, 14, 40), "w": (255, 255, 255), "r": (230, 36, 60), "p": (255, 200, 60)}
FLEDER = (["k.......k", "kk.k.k.kk", "kkkkkkkkk", ".kkekekk.", "...kkk..."], ["...k.k...", "..kkkkk..", ".kkekekk.", "kkkkkkkkk", "kk.....kk"])
SAFT, SAFT_H, GLAS = (226, 26, 62), (255, 130, 150), (170, 220, 240)
HUETE = ((255, 220, 60), (255, 90, 170), (90, 220, 120))
TX = 35                                                 # Mitte des Tisches
FLIEGT, PUFF, ZAEHNE, SCHLEICHT, TRINKT, LEER, LACHT, TANZ, ENDE = 12, 48, 62, 82, 110, 156, 164, 182, 254
MAEUSE = (47, 53, 59)


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND)


def tisch(b, voll):
    b.rechteck(TX - 6, 10, 13, 1, (236, 170, 90))
    b.rechteck(TX - 5, 11, 1, 3, (190, 124, 60))
    b.rechteck(TX + 5, 11, 1, 3, (190, 124, 60))
    b.rechteck(TX - 2, 4, 1, 6, GLAS)
    b.rechteck(TX + 3, 4, 1, 6, GLAS)
    b.rechteck(TX - 2, 9, 6, 1, GLAS)
    h = round(4 * voll)
    if h:
        b.rechteck(TX - 1, 9 - h, 4, h, SAFT)
        b.rechteck(TX - 1, 9 - h, 4, 1, SAFT_H)


def extra(bild, f, leer):
    voll = 1 - weich(f, TRINKT + 6, LEER)
    versteckt = PUFF + 6 <= f < LACHT
    if not versteckt:
        sofa(bild)
    # die drei Mäuse
    for n, x0 in enumerate(MAEUSE):
        x, y = x0, 13
        links = True
        if f < PUFF:
            y = 13 - huepft(f + 4 * n, 2, 9)
            links = (f // 18 + n) % 2 == 0 if f < FLIEGT + 14 else True
        elif f < PUFF + 10:
            y = 13 - huepft(f - PUFF, 3, 10)
        elif versteckt:
            x = 51 + 5 * n - (n > 1) + ((f // 2 + n) % 2 if n < 3 and f < LEER else 0)
            y = 12 if n != 1 else 11
        elif f >= TANZ:
            x = (24, 46, 57)[n] + (x0 - (24, 46, 57)[n]) * (1 - weich(f, LACHT + 4, TANZ + 6))
            y = 13 - huepft(f + 5 * n, 3, 8)
            links = (f // 16 + n) % 2 == 0
        elif f >= LACHT:
            x = x0 + ((24, 46, 57)[n] - x0) * weich(f, LACHT + 4, TANZ + 6)
            y = 13 - huepft(f + 5 * n, 2, 8)
        maus(bild, x, y, f, links=links, versatz=9 * n, zu_=f >= TANZ and (f // 9 + n) % 2 == 1)
        hx = round(x) + (0 if links else -1)
        bild.rechteck(hx - 1, round(y) - 5, 3, 1, HUETE[n])
        bild.setze(hx, round(y) - 6, HUETE[n])
    if versteckt:                                       # nur die Hütchen schauen noch hervor
        sofa(bild)
    tisch(bild, voll)
    # Strohhalm
    if TRINKT <= f < LEER + 6:
        bild.linie(TX + 1, 7, TX - 4, 3, (255, 255, 255))
        for k in range(3):
            if (f // 2 + k) % 3 == 0:
                bild.setze(TX - 1 - k, 5 - k // 2 if k else 6, SAFT)
    elif f < TRINKT:
        bild.linie(TX + 1, 7, TX - 2, 2, (255, 255, 255))
    # die Fledermaus
    if FLIEGT <= f < PUFF:
        p = (f - FLIEGT) / (PUFF - FLIEGT)
        x = -8 + 22 * weich(f, FLIEGT, PUFF - 6)
        y = 7 + 2.5 * math.sin(p * 9)
        mal(bild, x + 0.5, y, FLEDER[(f // 3) % 2], {"k": (40, 24, 84), "e": (255, 240, 120)})
    # der kleine Vampir
    if f >= PUFF + 4:
        z = list(VAMPIR)
        x = 14 + 12 * weich(f, SCHLEICHT, TRINKT - 4)
        y = 13
        if ZAEHNE <= f < SCHLEICHT - 4:
            z = list(GROSS)
            y = 13 - (1 if f < ZAEHNE + 4 else 0)
        elif SCHLEICHT <= f < TRINKT - 4:
            y = 13 - (f // 6) % 2
        elif TRINKT <= f < LEER:
            z[5] = "r.hhrrh.r"
        if f >= LEER:                                   # zufrieden, mit rotem Bart
            z[4] = ".hrrrrrh."
            z[5] = "r.hwwwh.r" if (f // 6) % 2 and f >= LACHT else "r.hhrhh.r"
        if f >= TANZ:
            x = 26 - 13 * weich(f, TANZ, TANZ + 14)
            y = 13 - huepft(f, 2, 8)
            if (f // 6) % 2:
                z[5], z[6] = "r.hwwwh.r", "rkkwwwkkr"
        if zu(f, 46, 12) or TRINKT + 10 <= f < LEER or f >= TANZ and (f // 9) % 2:
            z[3] = z[3].replace("e", "h")
        mal(bild, x + 0.5, y, z, VF)
        if TRINKT <= f < LEER + 10:                     # rosige Backen
            for s in (-2, 3):
                bild.setze(round(x) + s, y - 7, (255, 170, 190))
    puff(bild, 14, 8, f - PUFF, 12, (214, 200, 250), 7)
    if PUFF <= f < PUFF + 10:
        ausruf(bild, 45, 3)
    if LEER + 2 <= f < TANZ:
        herz(bild, 20, 0 + (f // 10) % 2)
    if f >= TANZ:
        note(bild, f, 34, 3, (255, 235, 120))
        note(bild, f + 10, 40, 4, (255, 150, 200))


def sofa(b):
    """Lila Sofa, hinter dem sich gut zittern lässt."""
    b.rechteck(46, 8, 18, 6, (130, 64, 190))
    b.rechteck(46, 8, 18, 1, (206, 140, 250))
    b.rechteck(45, 9, 2, 5, (92, 40, 150))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 216)
