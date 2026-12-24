"""Die große Leuchtuhr springt von 23:59 auf vier Nullen. Da werden die Nullen auf einmal zu Augen und blinzeln, die beiden Punkte in der Mitte hüpfen herunter und sind zwei Nasen, und aus der Uhr sind zwei Gesichter geworden. Sie schauen sich verwundert an, und dann lachen beide, und das neue Jahr ist da."""
import math

from szene import szene
from _buehne import weich
from _raffen import gerafft
from _schwenk import flaeche
from _setzkasten import herzchen

NAME = "nullen_schauen"
TITEL = "Vier Nullen machen Augen"
MODELL = "Opus 5.6"

GRUND, DUNKEL, WEISS = (22, 20, 74), (24, 14, 50), (255, 255, 255)
ORANGE, GELB = (255, 150, 40), (255, 214, 60)
ZWEI = [".yyyyyyy.", "yyyyyyyyy", "yy.....yy", ".......yy", "......yyy", "...yyyyy.", ".yyyyy...", "yyy......", "yy.......", "yyyyyyyyy", "yyyyyyyyy"]
DREI = [".yyyyyyy.", "yyyyyyyyy", "yy.....yy", ".......yy", "...yyyyy.", "...yyyyy.", ".......yy", ".......yy", "yy.....yy", "yyyyyyyyy", ".yyyyyyy."]
FUENF = ["yyyyyyyyy", "yyyyyyyyy", "yy.......", "yy.......", "yyyyyyyy.", "yyyyyyyyy", ".......yy", ".......yy", "yy.....yy", "yyyyyyyyy", ".yyyyyyy."]
NEUN = [".yyyyyyy.", "yyyyyyyyy", "yy.....yy", "yy.....yy", "yyyyyyyyy", ".yyyyyyyy", ".......yy", ".......yy", "yy.....yy", "yyyyyyyyy", ".yyyyyyy."]
NULL = ["..yyyyy..", ".yyyyyyy.", "yyy...yyy", "yy.....yy", "yy.....yy", "yy.....yy", "yy.....yy", "yy.....yy", "yyy...yyy", ".yyyyyyy.", "..yyyyy.."]
PLATZ = (4, 15, 40, 51)                                 # linke Spalten der vier Ziffern
MITTE = (13, 49)                                        # hier sitzen die beiden Nasen (je zwei Spalten breit)
SPRINGT, AUGEN, HUEPFT, NASE, ANSEHEN, LACHT, ENDE = 58, 80, 108, 140, 154, 188, 264


def hinten(bild, f, leer):
    flaeche(leer, GRUND)
    flaeche(bild, GRUND)


def extra(bild, f, leer):
    neu = f >= SPRINGT
    lacht = f >= LACHT
    hop = [round(1.4 * abs(math.sin((f + 5 * n) * math.pi / 10))) if lacht else 0 for n in (0, 1)]
    farbe = WEISS if SPRINGT <= f < SPRINGT + 8 and (f // 2) % 2 == 0 else GELB if neu else ORANGE
    for n, x in enumerate(PLATZ):
        y = 1 - (hop[n // 2] if lacht else 0) + (1 if lacht else 0)
        z = NULL if neu else (ZWEI, DREI, FUENF, NEUN)[n]
        bild.figur(x, y, z, {"y": farbe})
        if f < AUGEN:
            continue
        auf = weich(f, AUGEN + 4 * n, AUGEN + 4 * n + 10)
        rechts = n // 2 == 0                            # das linke Gesicht schaut nach rechts, das rechte nach links
        blinzelt = any(t <= f < t + 5 for t in (AUGEN + 22, AUGEN + 34, ANSEHEN + 26)) or lacht and (f // 12 + n // 2) % 4 == 3
        hoehe = round(7 * auf)
        for yy in range(7):                             # das Weiße im Auge geht von der Mitte her auf
            if abs(yy - 3) <= hoehe / 2:
                b = 3 if yy in (0, 6) else 5
                bild.rechteck(x + 4 - b // 2, y + 2 + yy, b, 1, WEISS if not blinzelt else GELB)
        if blinzelt:
            bild.rechteck(x + 2, y + 5, 5, 1, DUNKEL)
        elif auf > 0.6:
            blick = 0 if f < ANSEHEN else (1 if rechts else -1)
            bild.rechteck(x + 3 + blick, y + 4, 3, 3, DUNKEL)
            bild.setze(x + 3 + blick, y + 4, WEISS)
    # der Doppelpunkt: blinkt, hüpft herunter und wird zu zwei Nasen
    for n, y0 in enumerate((3, 8)):
        if f < HUEPFT:
            if neu or (f // 10) % 2 == 0 or f > SPRINGT - 6:
                w = (f // 2) % 2 if f >= HUEPFT - 10 else 0
                bild.rechteck(31 + w, y0, 2, 2, farbe)
        else:
            # erst herunterfallen, dann unter den Augen entlangrollen und zwischen ihnen hinaufhüpfen
            u = f - HUEPFT - 4 * n
            fall, roll, hoch = min(1, max(0, u / 8)), weich(u, 7, 20), weich(u, 20, 26)
            x, y = 31 + (MITTE[n] - 31) * roll, y0 + (13 - y0) * fall * fall - 5 * hoch
            bild.rechteck(round(x), round(y) - (hop[n] - 1 if lacht else 0), 2, 2, (255, 90, 110) if hoch >= 1 else farbe)
    # die Münder
    if f >= NASE + 4:
        for n, m in enumerate(MITTE):
            y = 13 - (hop[n] - 1 if lacht else 0)
            if lacht:
                bild.rechteck(m - 3, y, 8, 1, (220, 40, 90))
                bild.rechteck(m - 2, y + 1, 6, 1, (255, 130, 160))
                bild.setze(m - 4, y - 1, (220, 40, 90))
                bild.setze(m + 5, y - 1, (220, 40, 90))
            else:
                bild.rechteck(m - 1, y, 4, 1, (255, 120, 150))
    if lacht and f >= LACHT + 8:                        # dazwischen steigen Herzen und bunte Punkte
        herzchen(bild, 32, 5 + (f // 10) % 2)
        for k, x in enumerate((1, 25, 27, 36, 38, 62, 2, 61)):         # nur neben den Gesichtern
            c = ((255, 90, 170), (90, 220, 255), (120, 240, 120))[k % 3]
            bild.rechteck(x, (f // 3 + 7 * k) % 17 - 1, 1, 1, c)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 205)
