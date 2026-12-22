"""Der Pinguin findet mitten auf dem Eis eine Kette mit einem Ring und zieht daran, plopp, da gluckert unter dem Eis das ganze Wasser davon, und drei Fische sitzen verdutzt auf dem Trockenen und schauen ihn böse an. Schnell steckt er den Stöpsel wieder hinein und dreht den großen Wasserhahn auf."""
import math

from szene import szene
from _beiwerk import ausruf, herz, tropfen
from _buehne import weich
from _figurinen import PINGU, PINGUF
from _form import mal
from _raffen import gerafft
from _stell import zu

NAME = "stoepsel"
TITEL = "Der Stöpsel im See"
MODELL = "Opus 5.6"

HIMMEL, EIS, EIS_D = (120, 176, 236), (244, 250, 255), (176, 206, 246)
WASSER, LUFT, GRUND = (20, 84, 214), (96, 92, 156), (150, 112, 70)
FISCH = ["..ooo..o", ".owkoooo", "oooooooo", "..ooo..o"]
BOESE = [".koo...o", "owkkoooo", "owwooooo", "kkooo..o"]
FARBEN = ((255, 130, 40), (255, 90, 160), (255, 215, 60))
ORTE = ((37, 13), (48, 14), (58, 12))
LOCH, HAHN = 26, 9                                      # Kette mit Stöpsel, Wasserhahn
ZIEHT, PLOPP, LEER, STECKT, DICHT, DREHT, VOLL, ENDE = 34, 58, 110, 136, 148, 166, 212, 252


def pegel(f):
    """Oberste Wasserzeile: 9 = voll, 15 = leer."""
    return 9 + 6 * weich(f, PLOPP + 2, LEER) - 6 * weich(f, DREHT + 4, VOLL)


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 7, HIMMEL)
        b.rechteck(0, 7, 64, 1, EIS)
        b.rechteck(0, 8, 64, 1, EIS_D)
        b.rechteck(0, 15, 64, 1, GRUND)
        b.rechteck(LOCH - 1, 7, 3, 2, HIMMEL)
        b.rechteck(HAHN - 1, 7, 3, 2, HIMMEL)
    bild.rechteck(0, 9, 64, 6, LUFT)
    leer.rechteck(0, 9, 64, 6, WASSER)
    y = round(pegel(f))
    bild.rechteck(0, y, 64, 15 - y, WASSER)
    if 9 < y < 15:
        bild.rechteck(0, y, 64, 1, (110, 180, 255))


def extra(bild, f, leer):
    y0 = pegel(f)
    # Strudel über dem Abfluss
    if PLOPP + 2 <= f < LEER:
        for k in range(3):
            w = f * 0.5 + k * 2.1
            q = round((4 - k) * math.cos(w))
            zy = min(14, round(y0) + k * 2)
            bild.rechteck(LOCH + q - 1, zy, 2, 1, (150, 205, 255))
        bild.rechteck(LOCH - 1, 14, 3, 1, LUFT)
    # der Stöpsel an der Kette
    sy = 14
    if f >= ZIEHT:
        zug = weich(f, ZIEHT, PLOPP)
        sy = 14 - (1 if zug > 0.4 and (f // 2) % 2 and f < PLOPP else 0) - 7 * weich(f, PLOPP, PLOPP + 6) + 7 * weich(f, STECKT, DICHT)
    offen = PLOPP <= f < DICHT
    if offen:
        bild.rechteck(LOCH - 2, 15, 5, 1, (10, 8, 20))  # der Abfluss
    sy = round(sy)
    for y in range(max(0, sy - 8), sy - 1):
        if y > 5 or offen:
            if y % 2 == 0:
                bild.setze(LOCH, y, (255, 215, 90))
            else:
                bild.setze(LOCH, y, (196, 150, 50))
    bild.rechteck(LOCH - 1, sy - 1, 3, 1, (255, 110, 110))
    bild.rechteck(LOCH - 2, sy, 5, 1, (230, 40, 60))
    if not offen:
        for dx, dy in ((-1, 4), (1, 4), (-1, 5), (1, 5), (0, 3), (0, 6)):
            bild.setze(LOCH + dx, dy, (255, 215, 90))
    # der Wasserhahn
    m, md = (255, 200, 70), (200, 140, 40)
    bild.rechteck(2, 2, 2, 5, md)
    bild.rechteck(2, 2, 8, 2, m)
    bild.rechteck(8, 4, 3, 1, md)
    w = (f // 3) % 2 if DREHT - 12 <= f < DREHT + 6 else 0
    bild.rechteck(4 + w, 0, 5 - 2 * w, 1, (240, 50, 70))
    bild.rechteck(6, 1, 1, 1, md)
    if DREHT <= f < VOLL + 4:
        for y in range(5, round(y0) + 1):
            bild.rechteck(HAHN - 1, y, 3, 1, (90, 170, 255) if (y - f // 2) % 3 else (210, 235, 255))
    # die Fische
    for n, (fx, fy) in enumerate(ORTE):
        unten = 14
        y = fy + round(math.sin(f * 0.12 + 2 * n) * 0.6 * (n != 1)) if y0 < 9.6 else max(fy, min(unten, round(y0) + 3))
        trocken = y0 > 12.5
        x = fx + (round(1.2 * math.sin(f * 0.07 + n)) if y0 < 9.6 and f < PLOPP else 0)
        z = list(BOESE if trocken else FISCH)
        if trocken:
            y = unten - (1 if (f // 4 + n) % 5 == 0 else 0)
        elif zu(f, 44, 6 + 12 * n):
            z[1] = z[1].replace("wk", "oo")
        c = FARBEN[n]
        mal(bild, x, y, z, {"o": c, "w": (255, 255, 255), "k": (24, 14, 44)})
    if y0 < 9.6 and f > VOLL:
        for k in range(3):
            u = (f + 9 * k) % 27
            bild.setze(33 + 10 * k, 14 - u // 6, (190, 225, 255))
    # der Pinguin
    if f < 26:
        x, links, geht = 60 - 28 * weich(f, 2, 26), True, True
    elif f < DICHT + 2:
        x, links, geht = 32, True, False
        if ZIEHT <= f < PLOPP:
            x += (f // 3) % 2
        elif PLOPP <= f < PLOPP + 6:
            x += 2
    else:
        x, links, geht = 32 - 16 * weich(f, DICHT + 2, DREHT - 10), True, f < DREHT - 10
    froh = f >= VOLL
    z = PINGU[:5] + PINGU[6:]                           # eine Zeile kürzer, damit er ganz im Bild steht
    if zu(f, 52, 10) or froh and (f // 10) % 2:
        z[2] = ".kwwwoo"
    if geht and (f // 4) % 2:
        z[-1] = "..oo.oo"
    mal(bild, x, 6, z, PINGUF, links)
    if ZIEHT - 4 <= f < STECKT or STECKT <= f < DICHT + 2:
        bild.rechteck(LOCH + 1, 3, 3, 1, (52, 62, 122)) # der Flügel am Ring
    if LEER <= f < STECKT:
        ausruf(bild, 40, 1)
    if LEER + 4 <= f < DREHT:
        tropfen(bild, f, round(x) + 5, 1, (30, 90, 220))
    if froh and f > VOLL + 6:
        herz(bild, 38, 1 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
