"""Unter dem Eis schleicht sich der große Hai an die kleinen Fische heran, da knallt oben die erste Rakete. Der winzige Kugelfisch erschrickt und bläst sich zu einer riesigen Stachelkugel auf, und der Hai flieht entsetzt davon."""
import math

from szene import eff, szene
from _buehne import scheibe, weich
from _form import mal
from _stell import zu

NAME = "kugelfisch"
TITEL = "Der Kugelfisch"
MODELL = "Opus 5.6"

WASSER, GRUND, EIS, EIS_H = (0, 44, 116), (0, 26, 78), (150, 200, 245), (235, 245, 255)
HAI = ["...........dd............", "..........ddd............", "d.........dddd...........", "dd.....ddddddddddddd.....", ".dd..dddddddddddddddddd..", "..dddddddddddddddddwkddd.", "..dddddddddddddddddddddd.", ".dd..llllllllllllrrrrrrr.", "dd.....llllllllllwrwrwr..",
       "d.........dd.llllllll...."]
HAI_ZU = [*HAI[:7], ".dd..lllllllllllkkkkkkkd.", "dd.....llllllllllllllll..", HAI[9]]
HC = {"d": (110, 125, 165), "l": (205, 215, 235), "w": (255, 255, 255), "k": (10, 10, 25), "r": (170, 25, 50)}
FISCH = ["f.ff..", "fffffk"[:5] + "k", "f.ff.."]
FARBEN = [(255, 130, 40), (255, 90, 160), (110, 235, 130)]
GELB, BAUCH, STACHEL = (255, 205, 50), (255, 250, 225), (255, 150, 30)
FX, FY = 21, 8                                          # der Kugelfisch
NAHT, KNALL, FLIEHT, FORT, LUFT, FREUT, ENDE = 20, 92, 104, 138, 160, 186, 246
FUNKEN = [(KNALL, 24, (255, 90, 120)), (KNALL + 4, 40, (255, 225, 80)), (KNALL + 40, 12, (90, 230, 255)), (KNALL + 66, 48, (190, 130, 255)), (KNALL + 92, 30, (110, 240, 130)), (KNALL + 120, 16, (255, 150, 60))]


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, WASSER)
        b.rechteck(0, 14, 64, 2, GRUND)
        b.rechteck(0, 0, 64, 1, EIS_H)
        b.rechteck(0, 1, 64, 1, EIS)
    for t, x, c in FUNKEN:                              # das Feuerwerk scheint bunt durch das Eis
        u = f - t
        if 0 <= u < 26:
            r = min(9, 2 + u)
            hell = c if u < 18 else tuple((a + b) // 2 for a, b in zip(c, EIS))
            bild.rechteck(x - r, 0, 2 * r + 1, 2, hell)
            if u < 14:
                for k in (-6, 0, 6):
                    bild.rechteck(x + k, 2, 1, 1 + u // 5, hell)


def hai(bild, f):
    if f < NAHT or f >= FORT:
        return
    if f < KNALL:                                       # langsam heran, von rechts
        x = 78 - 29 * weich(f, NAHT, KNALL - 4)
        z = HAI if f > KNALL - 30 and (f // 8) % 2 else HAI_ZU
        mal(bild, x, 13 + round(0.6 * math.sin(f * 0.1)), z, HC, True)
    elif f < FLIEHT:                                    # Schreck: Augen auf, er zittert
        x = 49 + (f // 2) % 2 + 5 * weich(f, KNALL + 4, FLIEHT)
        mal(bild, x, 13, HAI, HC, True)
        bild.rechteck(round(x) - 9, 9, 3, 2, (255, 255, 255))
        bild.setze(round(x) - 9, 9, (10, 10, 25))
    else:                                               # kehrt, und nichts wie weg
        x = 54 + 34 * ((f - FLIEHT) / (FORT - FLIEHT)) ** 1.4
        mal(bild, x, 13 + (f // 2) % 2 - 1, HAI_ZU, HC, False)
        for k in range(3):
            bild.setze(x - 15 - 3 * k, 6 + (f + 3 * k) % 6, EIS_H)


def fische(bild, f):
    for n, (x0, y0) in enumerate(((8, 4), (8, 12), (3, 8))):
        froh = f >= FORT
        x = x0 + 1.5 * math.sin(f * 0.1 + 2 * n)
        y = y0 + round(0.7 * math.sin(f * 0.13 + n))
        if NAHT + 40 <= f < FLIEHT:                     # sie drängen sich zitternd zusammen
            x = x0 - 1 + (f // 2 + n) % 2
        elif KNALL <= f < FREUT:                        # dem Dicken Platz machen
            x -= 1.5
        if froh:
            y -= round(1.5 * abs(math.sin(f * 0.2 + n)))
        mal(bild, x, y + 1, FISCH, {"f": FARBEN[n], "k": (10, 10, 25)})


def dick(f):
    """Halbmesser des Kugelfischs."""
    if f < KNALL:
        return 1.9
    r = 1.9 + 3.7 * weich(f, KNALL, KNALL + 5)
    return r - 3.4 * weich(f, LUFT, FREUT)


def kugelfisch(bild, f):
    r = dick(f)
    x, y = FX, FY + 0.6 * math.sin(f * 0.12)
    if f >= KNALL + 5 and f < LUFT:
        y += 0.4
    if LUFT <= f < FREUT:                               # die Luft geht aus, er zittert ein wenig
        x += (f // 2) % 2
    x, y = round(x), round(y)
    if r > 3:                                           # Stacheln ringsum
        for k in range(12):
            w = k * math.pi / 6 + 0.26
            for q in (1, 2):
                bild.setze(x + (r + q * 0.9) * math.cos(w), y + (r + q * 0.9) * math.sin(w), STACHEL)
    bild.rechteck(round(x - r - (3 if r > 3 else 2)), y - 1, 2, 1, STACHEL)     # Schwanz
    bild.rechteck(round(x - r - (3 if r > 3 else 2)), y + 1, 2, 1, STACHEL)
    bild.rechteck(round(x - r - 1), y, 2, 1, STACHEL)
    scheibe(bild, x, y, r, GELB)
    if r > 3:
        for dy in range(2, int(r) + 1):                 # heller Bauch
            halb = int(math.sqrt(max(0, r * r - dy * dy)) - 0.6)
            bild.rechteck(x - halb, y + dy, 2 * halb + 1, 1, BAUCH)
        gross = f < FLIEHT + 10
        if zu(f, 40) and not gross:
            bild.rechteck(x + 1, y - 1, 2, 1, STACHEL)
            bild.rechteck(x + 4, y - 1, 1, 1, STACHEL)
        else:
            bild.rechteck(x, y - 2, 2, 2, (255, 255, 255))
            bild.rechteck(x + 3, y - 2, 2, 2, (255, 255, 255))
            bild.setze(x + 1, y - 2 + (1 if not gross else 0), (10, 10, 25))
            bild.setze(x + 4, y - 2 + (1 if not gross else 0), (10, 10, 25))
        bild.rechteck(x + 2, y + 1, 1 if gross else 2, 1, (200, 40, 60))
    else:
        bild.setze(x + 1, y - 1, (10, 10, 25))
        bild.setze(x, y + 1, BAUCH)
        bild.setze(x + 2, y + 1, (200, 40, 60)) if f >= FREUT else None
    if LUFT <= f < FREUT + 6:                           # Blasen steigen aus dem Mund
        for k in range(4):
            u = (f + 6 * k) % 24
            bild.setze(x + r + 1 + u * 0.4, y - u * 0.4, EIS_H)


def extra(bild, f, leer):
    fische(bild, f)
    kugelfisch(bild, f)
    hai(bild, f)


bilder = szene("kammer", [], [eff("ausruf", KNALL + 6, 14, 60, 3), eff("herz", FREUT + 2, 32, 34, 5)], ende=ENDE, hinten=hinten, extra=extra)
