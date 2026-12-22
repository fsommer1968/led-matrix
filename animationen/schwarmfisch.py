"""Unter dem Eis jagt ein großer Fisch die vielen kleinen, da drängen sie sich zusammen, bis alle miteinander einen riesigen Fisch bilden. Der reißt das Maul auf, und nun flieht der große."""
import math

from szene import eff, szene
from _buehne import weich
from _form import mal, oval
from _raffen import gerafft

NAME = "schwarmfisch"
TITEL = "Der Schwarmfisch"
MODELL = "Opus 5.6"

EIS, EIS_D, MEER, GRUND = (235, 246, 255), (150, 200, 240), (10, 46, 130), (8, 30, 92)
GROSS = ["...gg........", "..gggggg.....", "g.ggggggwwg..", "gggggggggwkgg", "gggggggggwwgg", "gggggggggggrr", "g.ggggggggg..", "..gggggg.....", "....gg......."]
SCHRECK = ["...gg........", "..gggggg.....", "g.gggggwwwg..", "ggggggggwkwgg", "ggggggggwwwgg", "ggggggggggrrr", "g.gggggggggr.", "..gggggg.....", "....gg......."]
GF = {"g": (90, 220, 130), "w": (255, 255, 255), "k": (20, 16, 40), "r": (190, 40, 70)}
KLEIN = [".cc.c", "kcccc", ".cc.c"]                    # Blick nach links
FARBEN = ((255, 170, 40), (255, 110, 60))
# Plätze im Riesenfisch (Spalte, Zeile): vorn das Maul, hinten die Schwanzflosse
PLAETZE = ((0, 5), (5, 3), (5, 7), (11, 1), (11, 5), (11, 9), (17, 3), (17, 7), (17, -1), (17, 11), (23, 1), (23, 5), (23, 9), (29, 3), (29, 7), (36, 2), (36, 8))
LEIB = (120, 52, 112)                                   # der gemeinsame Leib des Riesenfisches
FLIEHT, SAMMELT, STEHT, AUF, JAGT, FREI, ENDE = 16, 78, 118, 134, 156, 194, 250


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 1, EIS)
        b.rechteck(0, 1, 64, 1, EIS_D)
        b.rechteck(0, 2, 64, 13, MEER)
        b.rechteck(0, 15, 64, 1, GRUND)


def schwimmt(n, f):
    """Freier Platz des n-ten kleinen Fisches im losen Schwarm."""
    x = (n * 13) % 34 + 1.5 * math.sin(f * 0.11 + n * 1.3)
    y = 3.4 + (n * 7) % 17 * 0.56 + 0.9 * math.sin(f * 0.16 + n * 2.2)
    return x, y


def extra(bild, f, leer):
    flucht = weich(f, FLIEHT, SAMMELT - 14)
    jagt = weich(f, JAGT, FREI)
    maul = f >= AUF and (f - AUF) % 16 < 9 and f < FREI
    # der große Fisch
    if f < STEHT + 2:
        z = list(GROSS)
        if (f // 8) % 2:                                # schnappt
            z[5] = "ggggggggggggg"
        mal(bild, -9 + 18 * weich(f, 4, 62) + math.sin(f * 0.2), 12, z, GF)
    elif f < FREI:
        weg = weich(f, JAGT - 8, JAGT + 18)
        zittert = (f // 2) % 2 if f < JAGT - 8 else 0
        mal(bild, 9 - 26 * weg + zittert, 12, SCHRECK, GF, links=f >= JAGT - 8)
    # der gemeinsame Leib, sobald alle an ihrem Platz sind
    wiegt = -12 * jagt + 0.7 * math.sin(f * 0.25)
    if STEHT - 6 <= f < FREI:
        lx = round(22 + wiegt)
        oval(bild, lx + 17, 8, 17, 5.6, LEIB)
        for k in range(8):                              # Schwanzflosse
            bild.rechteck(lx + 33 + k, 8 - max(1, k - 2), 1, 2 * max(1, k - 2) + 1, LEIB)
        if maul:
            for k in range(10):
                h = round(3 * (1 - k / 10))
                bild.rechteck(lx + k, 8 - h, 1, 2 * h + 1, MEER)
    # die kleinen
    for n, (px, py) in enumerate(PLAETZE):
        wx, wy = schwimmt(n, f)
        x1, y1 = 15 + 11 * flucht + wx, wy
        x2, y2 = 22 + px, 2 + py                        # Platz im Riesenfisch
        if maul:                                        # vorn klappt das Maul auf
            if px == 0:
                y2 = 99
            elif px == 5:
                x2 -= 2
                y2 += 1 if py > 5 else -1
        x2 += wiegt
        q = weich(f, SAMMELT + n * 0.6, STEHT - 8 + n * 0.4)
        x, y = x1 + (x2 - x1) * q, y1 + (y2 - y1) * q
        links = q > 0.15
        if f >= FREI:                                   # geschafft: alle tollen durcheinander
            r = weich(f, FREI, FREI + 24)
            x3 = 13 + wx * 1.15 + 3 * math.sin((f - FREI) * 0.12 + n)
            x, y = x + (x3 - x) * r, y + (wy - y) * r
            links = (f // 16 + n) % 3 != 0
        if y > 20:
            continue
        mal(bild, x + 2.5, min(14, max(4, y + 1)), KLEIN, {"c": FARBEN[n % 2], "k": (60, 10, 50)}, links=not links)
    if STEHT - 2 <= f < FREI:                           # das Auge des Riesen
        ex = 30 + round(wiegt)
        bild.rechteck(ex, 4, 4, 3, (255, 255, 255))
        bild.rechteck(ex, 5, 2, 2, (20, 16, 40))


bilder = gerafft(szene("kammer", [], [eff("ausruf", STEHT + 4, 16, 17, 4), eff("herz", FREI + 20, 22, 52, 6)], ende=ENDE, hinten=hinten, extra=extra), 210)
