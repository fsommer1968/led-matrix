"""Die Maus hat nur einen halben Schlitten, den vorderen, und kippt damit vornüber, der kleine Bär hat nur den hinteren und kippt damit nach hinten. Da schauen sie sich an und schieben die beiden Hälften zusammen, es macht klick, und jubelnd sausen sie zu zweit den Hang hinunter."""
import math

from szene import szene
from _beiwerk import ausruf, herz
from _buehne import SCHNEE, draussen, weich
from _flohmarkt import tanne
from _form import mal
from _gestalten import huepft, maus
from _raffen import gerafft
from _sammelkiste import um_fuss
from _sammelsurium import baerchen
from _stell import platzer
from basis import Bild

NAME = "halber_schlitten"
TITEL = "Zwei halbe Schlitten"
MODELL = "Opus 5.6"

NACHT = (24, 44, 116)
VORN = ["......y", "rrrr..y", "ggggyy.", ".y..y..", "yyyyy.."]
HINTEN = ["rrrrrrr", "ggggggg", "..y..y.", "yyyyyyy"]
SF = {"r": (240, 50, 66), "g": (255, 150, 90), "y": (255, 214, 90)}
MSITZT, MKIPPT, MAUF, BSITZT, BKIPPT, BAUF, SCHAUEN, SCHIEBEN, KLICK, SETZEN, WECHSEL, SAUSEN, ENDE = 14, 26, 50, 56, 68, 92, 98, 112, 132, 140, 158, 166, 254
MX, BX = 47, 15                                         # die beiden Hälften, erst weit auseinander
MITTE = 30


def hinten(bild, f, leer):
    draussen(bild, leer, NACHT)


def hang(x):
    """Zeile der Schneekante auf dem Hang."""
    return 9 + round((x + 4) * 6 / 68)


def abfahrt(f):
    """Das zweite Bild: der Hang, auf dem sie hinuntersausen."""
    b = Bild(NACHT)
    s = 1.6 * (f - WECHSEL)
    for k in range(5):
        x = (k * 23 + 10 - s) % 92 - 12
        if x < 66:
            tanne(b, x, hang(x) - 1, (30, 120, 120), (90, 70, 110))
    for x in range(64):
        y = hang(x)
        b.rechteck(x, y, 1, 16 - y, (140, 158, 212))
        b.setze(x, y, SCHNEE)
    for k in range(6):                                  # Streifen im Hang
        x = (k * 13 - s * 1.2) % 78 - 7
        for d in range(5):
            b.setze(x + d, hang(x + d) + 2, (196, 208, 240))
    hops = huepft(f, 1, 7)
    # der Schlitten schräg am Hang, darauf Bär und Maus
    e = Bild(None)
    baerchen(e, 27, 8 - hops, f, froh=True)
    maus(e, 34, 9 - hops, f, zu_=(f // 9) % 3 == 0)
    mal(e, 27.5, 12, HINTEN, SF)
    mal(e, 34.5, 12, VORN, SF)
    for y in range(16):
        for x in range(64):
            c = e.px[y][x]
            if c is not None:
                b.setze(x, y + hang(x) - 13 - (0), c)
    for k in range(3):                                  # Fahrtwind und Schneestaub
        u = (f * 2 + 7 * k) % 15
        b.rechteck(19 - u, 4 + 2 * k, 4, 1, (170, 196, 246))
        b.setze(22 - u, hang(22 - u) - 1 - (u + k) % 3, SCHNEE)
    if f > SAUSEN + 14:
        herz(b, 31 + 12, 1 + (f // 10) % 2)
    return b


def extra(bild, f, leer):
    if f < WECHSEL + 10:
        # Ort der beiden Hälften
        q = weich(f, SCHIEBEN, KLICK)
        hx, vx = BX + (MITTE - 3 - BX) * q, MX + (MITTE + 4 - MX) * q
        # der vordere Teil kippt mit der Maus nach vorn
        w = 0.0
        if MKIPPT <= f < MAUF:
            w = 0.75 * weich(f, MKIPPT, MKIPPT + 5) * (1 - weich(f, MAUF - 6, MAUF))
        if w > 0.05:
            um_fuss(bild, vx + 1, 13 - round(3 * math.sin(w)), VORN, SF, w)
        else:
            mal(bild, vx + 0.5, 13, VORN, SF)
        # der hintere Teil kippt mit dem Bären nach hinten
        w2 = 0.0
        if BKIPPT <= f < BAUF:
            w2 = 0.7 * weich(f, BKIPPT, BKIPPT + 5) * (1 - weich(f, BAUF - 6, BAUF))
        if w2 > 0.05:
            um_fuss(bild, hx - 1, 13 - round(3 * math.sin(w2)), HINTEN, SF, -w2)
        else:
            mal(bild, hx + 0.5, 13, HINTEN, SF)
        # die Maus
        geht = SCHIEBEN <= f < KLICK
        if f < MSITZT:
            mx, my, links = 56 - 9 * weich(f, 4, MSITZT), 13 - 4 * weich(f, 6, MSITZT), True
        elif f < MKIPPT:
            mx, my, links = MX - 1, 9, False
        elif f < MAUF:                                  # plumps, in den Schnee
            p = weich(f, MKIPPT, MKIPPT + 7)
            mx, my, links = MX - 1 + 10 * p, 9 + 4 * p - 2 * math.sin(math.pi * p), False
        elif f < SETZEN:
            mx, my, links = vx + 10, 13, f >= SCHAUEN
        else:
            p = weich(f, SETZEN, SETZEN + 10)
            mx, my, links = vx + 10 - 10 * p, 13 - 4 * p - 2 * math.sin(math.pi * p), False
        maus(bild, mx, my - ((f // 3) % 2 if geht else 0), f, links=links, zu_=MKIPPT + 6 <= f < MAUF - 6)
        # der kleine Bär
        if f < BSITZT:
            p = weich(f, BSITZT - 10, BSITZT)
            bx, by = 5 + (BX - 5) * p, 13 - 4 * p - 1.5 * math.sin(math.pi * p)
        elif f < BKIPPT:
            bx, by = BX, 9
        elif f < BAUF:
            p = weich(f, BKIPPT, BKIPPT + 7)
            bx, by = BX - 10 * p, 9 + 4 * p - 2 * math.sin(math.pi * p)
        elif f < SETZEN:
            bx, by = hx - 10, 13
        else:
            p = weich(f, SETZEN, SETZEN + 10)
            bx, by = hx - 10 + 10 * p, 13 - 4 * p - 1.5 * math.sin(math.pi * p)
        baerchen(bild, max(4, bx), by, f, geht=geht, zu_=BKIPPT + 6 <= f < BAUF - 6, staunt=MKIPPT <= f < MAUF)
        if SCHAUEN <= f < SCHIEBEN:
            ausruf(bild, 5, 0)
            ausruf(bild, 57, 0)
        platzer(bild, f, KLICK, MITTE + 1, 9, (255, 236, 120), r=5, dauer=9)
        for t, x in ((MKIPPT + 6, 57), (BKIPPT + 6, 4)):    # Schnee spritzt
            u = f - t
            if 0 <= u < 8:
                for s in (-1, 1):
                    bild.rechteck(x + s * (4 + u // 2), 12 - u // 3, 2, 1, SCHNEE)
    if f >= WECHSEL:
        k = round(64 * min(1, (f - WECHSEL) / 10))      # der Hang schiebt sich von links ins Bild
        for alt, z in zip(bild.px, abfahrt(f).px):
            alt[:k] = z[:k]


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)
