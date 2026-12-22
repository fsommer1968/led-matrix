"""Der Sandmann schwebt auf seiner Wolke durch die Stube und streut goldenen Schlafsand, das Kind schläft ein, der Kater rollt sich zusammen, und sogar der Christbaum macht seine Lichter aus. Da muss die Maus niesen, der ganze Sand fliegt zu ihm zurück, und nun schnarcht der Sandmann selbst."""
from szene import szene
from _buehne import weich
from _form import mal
from _gestalten import maus
from _raffen import gerafft
from _stell import stell, zimmer, zu
from _zutaten import ORANGE, lichterbaum, puff, schlafkater, zett

NAME = "sandmann"
TITEL = "Der müde Sandmann"
MODELL = "Opus 5.6"

WAND = (44, 34, 104)
GOLD, GOLD_H = (255, 205, 60), (255, 240, 160)
SANDMANN = ["...yb...", "..bbbb..", ".bbbbbb.", "..hkhk..", "..whnw..", "gcwwwwch", "gccwwcc."]
WIRFT = SANDMANN[:4] + ["..whnw.h", "gcwwwwc.", "gccwwcc."]
SF = {"y": (255, 235, 130), "b": (90, 90, 250), "h": (245, 200, 165), "k": (30, 20, 50), "w": (255, 255, 255), "n": (250, 140, 120), "c": (60, 170, 255), "g": (255, 205, 60)}
KINDX, KATERX, BAUM = 8, 28, 57
STREUT = ((30, 18), (62, 33), (96, 43))                 # Bild und Ort, an dem er streut
SCHLAEFT = (46, 78, 114)                                # Kind, Kater, Baum
KITZELT, NIEST, TRIFFT, SINKT, UNTEN, ENDE = 122, 146, 156, 172, 192, 254
MX = 44


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND)
    for b in (bild, leer):                              # das Bett
        b.rechteck(1, 8, 2, 6, (206, 134, 74))
        b.rechteck(17, 10, 2, 4, (206, 134, 74))
        b.rechteck(3, 12, 14, 2, (206, 134, 74))


def sand(bild, f, t, x0, y0, x1, y1, dauer=26):
    """Goldener Sand rieselt im Bogen von der Hand zum Schläfer."""
    for k in range(12):
        u = (f - t - 1.5 * k) / 12
        if 0 <= u <= 1:
            q = (k * 5) % 7 - 3
            bild.setze(x0 + (x1 + q - x0) * u, y0 + (y1 - y0) * u * u, GOLD if k % 3 else GOLD_H)


def extra(bild, f, leer):
    # das Kind im Bett
    schlaeft = f >= SCHLAEFT[0]
    bild.rechteck(3, 10, 6, 2, (255, 255, 255))         # Kissen
    y = 8 if schlaeft else 7
    bild.rechteck(5, y, 5, 4, SF["h"])
    bild.rechteck(5, y - 1, 5, 1, (190, 100, 40))
    bild.setze(4, y, (190, 100, 40))
    if schlaeft or zu(f, 40, 12):
        bild.rechteck(6, y + 2, 1, 1, (150, 90, 80))
        bild.rechteck(8, y + 2, 1, 1, (150, 90, 80))
    else:
        bild.setze(6, y + 1, SF["k"])
        bild.setze(8, y + 1, SF["k"])
    atmet = 1 if schlaeft and (f // 16) % 2 else 0
    bild.rechteck(9, 11 - atmet, 8, 2 + atmet, (240, 60, 90))
    bild.rechteck(9, 11 - atmet, 1, 2 + atmet, (255, 255, 255))
    # der Kater
    if f < SCHLAEFT[1]:
        stell(bild, "kater", KATERX, 13, "sitzt", 0, farben=ORANGE)
    else:
        schlafkater(bild, KATERX, 13, f)
    lichterbaum(bild, BAUM, 5, 12, f, an=f < SCHLAEFT[2])
    # der Sandmann auf seiner Wolke
    if f < STREUT[0][0]:
        x = -10 + 28 * weich(f, 2, STREUT[0][0] - 4)
    elif f < STREUT[1][0]:
        x = 18 + 15 * weich(f, 48, STREUT[1][0] - 2)
    else:
        x = 33 + 10 * weich(f, 80, STREUT[2][0] - 2)
    y = 7 + (f // 16) % 2
    muede = f >= TRIFFT
    if f >= SINKT:
        y = 7 + round(6 * weich(f, SINKT, UNTEN))
        x = 43 - 1 * weich(f, SINKT, UNTEN)
    wirft = any(0 <= f - t < 22 and (f // 5) % 2 for t, _x in STREUT)
    z = list(WIRFT if wirft else SANDMANN)
    if muede:
        z[3] = "..hhhh.."
        if TRIFFT + 6 <= f < SINKT + 4:                 # er gähnt
            z[4] = "..whkw.."
    elif zu(f, 44, 20):
        z[3] = "..hhhh.."
    nickt = 1 if f >= UNTEN and (f // 16) % 2 else 0
    # die Maus sitzt unter der Wolke und wird vom Sand gekitzelt
    if f >= 100:
        mx = 70 - (70 - MX) * weich(f, 100, 118) if f < SINKT else MX - 11 * weich(f, SINKT, SINKT + 12)
        holt = NIEST - 14 <= f < NIEST
        maus(bild, mx, 13 - (1 if holt and (f // 3) % 2 else 0) - (2 if NIEST <= f < NIEST + 4 else 0), f, links=True,
             zu_=holt or NIEST <= f < NIEST + 6 or f >= UNTEN + 14)
    bild.rechteck(round(x) - 6, y - 1, 13, 1, (206, 200, 250))
    bild.rechteck(round(x) - 5, y, 11, 1, (150, 140, 214))
    mal(bild, x, y - 1, z[:7 - nickt], SF)
    # der Sand
    sand(bild, f, STREUT[0][0], 14, 6, KINDX - 1, 9)
    sand(bild, f, STREUT[1][0], 33, 8, KATERX, 10)
    sand(bild, f, STREUT[2][0], 47, 5, BAUM - 1, 9)
    sand(bild, f, KITZELT, 44, 8, MX - 2, 11)
    if NIEST <= f < NIEST + 16:                         # hatschi – alles fliegt hinauf
        u = f - NIEST
        puff(bild, MX - 6, 10, u, 10, (225, 230, 255), 4)
        for k in range(14):
            p = (u - (k % 4)) / 11
            if 0 <= p <= 1:
                bild.setze(MX - 5 + (k % 7 - 3) * (0.6 + p), 10 - (6 + k % 5) * p, GOLD if k % 3 else GOLD_H)
    if f >= SCHLAEFT[0] + 6 and f < NIEST:
        zett(bild, f, 11, 2)
    if f >= SCHLAEFT[1] + 8 and f < STREUT[2][0] - 4:
        zett(bild, f + 14, 22, 4)
    if f >= UNTEN + 4:
        zett(bild, f, 47, 3)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 198)
