"""Die Maus zieht dem kleinen Weihnachtsmann das bunte Glanzpapier ab, und darunter ist er ganz aus brauner Schokolade. Doch er steht zu nah am heißen Ofen, wird weich und tropft und neigt sich, also schiebt sie ihn schnell ans offene Fenster in den Schnee, und dort erstarrt er mitten in einem schwungvollen Tanzschritt."""
import math

from szene import szene
from _form import mal, strich, zeichen
from _gestalten import huepft
from _krimskrams import wegpunkt
from _neubau import WEISS, maus
from _raffen import gerafft
from _rappelkiste import stube
from _setzkasten import herzchen, wird

NAME = "schokosanta"
TITEL = "Der weiche Weihnachtsmann"
MODELL = "Opus 5.6"

WAND = (132, 190, 244)
FIGUR = [".....ww....", "....rrr....", "...rrrrr...", "..wwwwwww..", "..hkhhhkh..", "..hhhnhhh..", "..wwwwwww..", "..wwwmwww..", ".rrwwwwwrr.", ".rrrwwwrrr.", ".yyyyyyyyy.", "..rrr.rrr..", "..bbb.bbb.."]
SCHOKO = [z.translate(str.maketrans("rwhknmyb", "RWHKNMYB")) for z in FIGUR]
TANZ = ["......WW...H", ".....RRR...R", "....RRRRR.RR", "...WWWWWWWR.", "...HKHHHKH..", "...HHHNHHH..", "...WWWWWWW..", "..RWWWMWWW..", "HRRRWWWWRR..", "..RRRWWRR...", "...YYYYYY...", "...RRR.RRR..", "..BBB...RBBB"]
FF = {"w": WEISS, "r": (240, 40, 66), "h": (255, 214, 176), "k": (30, 16, 40), "n": (255, 140, 120), "m": (200, 40, 70), "y": (255, 206, 50), "b": (90, 60, 140),
      "R": (140, 72, 36), "W": (255, 226, 180), "H": (190, 114, 66), "K": (52, 24, 16), "N": (120, 58, 30), "M": (92, 42, 22), "Y": (96, 46, 26), "B": (110, 54, 28)}
ZIEHT, NACKT, WARM, WEICH, KOMMT, SCHIEBT, AM_, HART, TANZT, ENDE = 24, 48, 58, 104, 104, 116, 146, 162, 172, 226
SX, ZX = 20, 41


def ofen(b, f, heiss):
    b.rechteck(0, 4, 11, 9, (110, 116, 170))
    b.rechteck(0, 3, 12, 1, (150, 156, 206))
    b.rechteck(3, 0, 3, 3, (110, 116, 170))
    b.rechteck(1, 6, 8, 5, (60, 30, 50))
    for k in range(4):                                  # Flammen
        h = 2 + (f // 7 + k * 2) % 3
        b.rechteck(1 + 2 * k, 11 - h, 2, h, (255, 130, 40))
        b.rechteck(1 + 2 * k, 11 - h // 2, 1, h // 2, (255, 226, 90))
    b.rechteck(1, 13, 2, 1, (70, 76, 120))
    b.rechteck(8, 13, 2, 1, (70, 76, 120))
    if heiss:                                           # die Hitze wabert herüber
        for y in (5, 8, 11):
            u = (f // 3) % 3
            b.rechteck(12 + u, y + (f // 5) % 2, 2, 1, (255, 150, 60))


def fenster(b, f, offen):
    b.rechteck(47, 0, 16, 10, WEISS)
    b.rechteck(48, 1, 14, 8, (40, 70, 170))
    if not offen:
        b.rechteck(54, 1, 2, 8, WEISS)
        b.rechteck(48, 4, 14, 1, WEISS)
    for k in range(3):
        y = (f * 0.3 + 3.1 * k) % 8
        b.setze(49 + (k * 5) % 12, 1 + round(y) % 8, WEISS)


def weich(b, p, x):
    """Die Figur sackt zusammen und neigt sich oben immer weiter nach rechts; darunter wächst eine Pfütze."""
    hoch = round(13 - 3 * p)
    for k in range(hoch):
        zeile = SCHOKO[min(12, round(k * 12 / (hoch - 1)))]
        oben = 1 - k / (hoch - 1)
        dx = round(5.5 * p * oben ** 1.6)
        for q, c in enumerate(zeile):
            if c != ".":
                b.setze(x - 5 + q + dx, 14 - hoch + k, FF[c])
    n = round(3 * p)
    if n:
        b.rechteck(x - 5 - n, 13, 11 + 2 * n, 1, FF["R"])
        b.rechteck(x - 3 - n, 13, 3, 1, FF["H"])


def extra(bild, f, leer):
    stube(bild, leer, WAND)
    offen = f >= SCHIEBT
    ofen(bild, f, WARM <= f < SCHIEBT + 10)
    ofen(leer, 0, False)
    fenster(bild, f, offen)
    fenster(leer, 0, False)
    p = wegpunkt(f, ((WARM, 0), (WEICH, 1)))
    if f < NACKT:                                       # das Glanzpapier wird von oben nach unten abgezogen
        wird(bild, SX + 0.5, 13, FIGUR, SCHOKO, FF, (f - ZIEHT) / (NACKT - ZIEHT))
        if ZIEHT <= f:
            u = (f - ZIEHT) / (NACKT - ZIEHT)
            y = round(1 + 11 * u)
            strich(bild, [(SX + 4, y), (27, 9)], (226, 232, 255))    # sie zieht am glänzenden Papier
            for r in range(1 + round(3 * u)):               # und knüllt es vor sich zusammen
                for q in range(2 + round(3 * u)):
                    bild.setze(24 + q, 13 - r, (FF["r"], FF["y"], WEISS, FF["r"])[(q * 2 + r + f // 5) % 4])
        elif (f // 4) % 3 == 0:                             # vorher glänzt es
            for dx, dy in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)):
                bild.setze(SX + 5 + dx, 4 + (f // 12) % 2 * 6 + dy, WEISS)
    elif f < SCHIEBT:
        weich(bild, p, SX)
        if f > WARM + 8:                                # dicke Tropfen
            for k in range(2):
                u = (f + 11 * k) % 22
                if u < 14:
                    bild.rechteck(SX - 4 + 8 * k, 8 + u // 3, 1, 2, FF["R"])
    elif f < HART:
        x = wegpunkt(f, ((SCHIEBT, SX), (AM_, ZX)))
        weich(bild, 1, round(x))
        if f >= AM_ - 6:                                # Schnee weht herein
            for k in range(6):
                u = (f + 4 * k) % 20
                bild.rechteck(54 - u, 3 + (k * 3) % 8 + u // 5, 1, 1, WEISS)
    else:                                               # erstarrt, mitten im Tanz
        mal(bild, ZX + 2, 13, TANZ, FF)
        for k, (x, y) in enumerate(((ZX - 4, 4), (ZX + 8, 7), (ZX + 1, 1))):
            if (f // 4 + k) % 4 == 0:
                for dx, dy in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)):
                    bild.setze(x + dx, y + dy, WEISS)
    if NACKT <= f < SCHIEBT:                                # die Kugel aus Glanzpapier kullert weg
        kx = round(wegpunkt(f, ((NACKT, 26), (NACKT + 24, 45))))
        for r, z in enumerate((".rw.", "ryrr", "rrwy", ".yr.")):
            for q, c in enumerate(z):
                if c != ".":
                    bild.setze(kx + q, 10 + r, FF[c])
    # die Maus packt aus, erschrickt, schiebt und tanzt mit
    if f < NACKT + 6:
        maus(bild, 33, 13, f, links=True, arm="vor" if f >= ZIEHT - 4 else "", froh=f > NACKT - 4)
    elif f < KOMMT:
        maus(bild, wegpunkt(f, ((NACKT + 6, 33), (WARM + 14, 38))), 13, f, links=f > WARM + 20 or f < NACKT + 6, zu_=False)
        zeichen(bild, f, "ausruf", WARM + 24, 22, 37, 0, (240, 40, 80))
    elif f < SCHIEBT:                                   # sie flitzt um ihn herum
        x = wegpunkt(f, ((KOMMT, 38), (SCHIEBT, 11)))
        maus(bild, x, 13, f, links=True, geht=True)
    elif f < AM_ + 4:
        x = wegpunkt(f, ((SCHIEBT, SX - 9), (AM_, ZX - 9)))
        maus(bild, x, 13, f, geht=f < AM_, arm="vor")
    else:
        tanzt = f >= TANZT
        x = wegpunkt(f, ((AM_ + 4, ZX - 9), (HART, 26)))
        maus(bild, x, 13 - (huepft(f, 2, 8) if tanzt else 0), f, links=tanzt and (f // 10) % 2 == 0, froh=tanzt, arm="hoch" if tanzt else "", geht=f < HART)
        if tanzt:
            for q, y in ((0, 5), (0, 4), (0, 3), (0, 2), (1, 2), (2, 2), (2, 3), (2, 4)):     # eine Note
                bild.setze(17 + q + (f // 10) % 2, y - 1, (40, 40, 120))
            bild.rechteck(15 + (f // 10) % 2, 4, 2, 2, (40, 40, 120))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 180)
