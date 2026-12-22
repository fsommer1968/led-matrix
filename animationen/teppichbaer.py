"""Das Kind liegt am Kamin auf einem weichen weißen Bärenfell, der Keksteller davor wird auf rätselhafte Weise leerer und leerer. Da gähnt das Fell, steht auf und ist ein echter Eisbär, und das Kind reitet auf ihm durch die Stube."""
from szene import szene
from _beiwerk import ausruf, frage, herz, kind_sitzt
from _buehne import weich
from _form import mal
from _raffen import gerafft
from _stell import zimmer

NAME = "teppichbaer"
TITEL = "Der Teppich gähnt"
MODELL = "Opus 5.6"

WAND, STEIN, STEIN_H, GLUT, GELB = (40, 50, 124), (150, 80, 74), (200, 120, 104), (255, 120, 30), (255, 215, 60)
W, D, K, ROSA = (250, 250, 255), (196, 208, 240), (24, 16, 40), (255, 120, 150)
# Fell: liegt flach da, der Kopf zeigt nach links zum Teller
FELL = ["..w..w....................", ".wwwwwwwwwwwwwwwwwwwwww...", "kwdwwwwwwwwwwwwwwwwwwwwww.", "wwwwwwwdwwwdwwwdwwwdwwwwww"]
BAER = ["..w..w............", ".wwwwww.wwwwwww...", "wwkwwwwwwwwwwwwww.", "kwwwwwwwwwwwwwwwww", "wwwwwwwwwwwwwwwwww", "...wwwwwwwwwwwwwww", "....wwwwwwwwwwwww.", "....wwww...wwww...", "....www....www...."]
BAER2 = BAER[:7] + ["...www.w..www.w...", "...www....www....."]
GAEHNT = ["..w..w............", ".wwwwww.wwwwwww...", "wwdwwwwwwwwwwwwww.", "kwwwwwwwwwwwwwwwww", "rrrwwwwwwwwwwwwwww", "rrrwwwwwwwwwwwwwww", ".wwwwwwwwwwwwwwww."]
BF = {"w": W, "d": D, "k": K, "r": (200, 60, 90)}
TX, FX = 18, 37                                         # Teller, Mitte des Fells
KEKSE = (30, 58, 84, 106)                               # dann verschwindet jeweils einer
GAEHN, STEHT, REITET, ENDE = 126, 150, 166, 254


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND)
    for b in (bild, leer):                              # Kamin
        b.rechteck(0, 3, 12, 11, STEIN)
        b.rechteck(0, 2, 13, 1, STEIN_H)
        for y in (6, 9, 12):
            b.rechteck(9 + (y % 2), y, 2, 1, STEIN_H)
        b.rechteck(0, 6, 8, 8, (30, 18, 44))
        b.rechteck(2, 1, 1, 1, (255, 215, 60))
        b.rechteck(6, 0, 2, 2, (235, 45, 60))
    h = (f // 5) % 3
    for x, y in ((1, 11 - h % 2), (2, 9 + (h == 2)), (3, 8 + (h == 1)), (4, 9 - (h == 0)), (5, 10 + (h == 1))):
        bild.rechteck(x, y, 1, 14 - y, GLUT)
    bild.rechteck(2, 12, 3, 2, GELB)


def extra(bild, f, leer):
    # Teller und Kekse
    da = 4 - sum(f >= t + 8 for t in KEKSE)
    bild.rechteck(TX - 3, 13, 7, 1, (170, 210, 255))
    for k in range(da):
        bild.rechteck(TX - 3 + 2 * k + (k > 1), 12 - 0, 2, 1, (255, 180, 80))
        if k < da - 2:
            bild.rechteck(TX - 2 + 2 * k, 11, 2, 1, (255, 200, 110))
    if f < GAEHN:                                       # das Fell liegt da
        z = list(FELL)
        for t in KEKSE:                                 # eine rosa Zunge schnellt heraus
            if t + 2 <= f < t + 10:
                n = 3 if t + 4 <= f < t + 8 else 1
                bild.rechteck(FX - 13 - n, 12, n, 1, ROSA)
            if t + 10 <= f < t + 22 and (f // 3) % 2:   # und kaut
                z[3] = "." + z[3][1:]
        mal(bild, FX, 13, z, BF)
        blick = 0
        for t in KEKSE:                                 # das Kind merkt immer erst zu spät etwas
            if t + 12 <= f < t + 24:
                frage(bild, FX + 7, 0)
        schaut_weg = any(t - 6 <= f < t + 11 for t in KEKSE)
        kind_sitzt(bild, FX + 2 + blick, 10, f, links=not schaut_weg)
    elif f < REITET:                                    # es gähnt und steht auf
        if f < STEHT:
            p = weich(f, GAEHN, GAEHN + 14)
            bild_h = 13
            z = GAEHNT if f > GAEHN + 4 else FELL
            mal(bild, FX - (4 if z is GAEHNT else 0) * p, bild_h, z, BF)
            kind_sitzt(bild, FX + 2, 13 - len(z) + (1 if z is GAEHNT else 1), f, links=True)
            ausruf(bild, FX + 9, 0)
        else:
            mal(bild, FX - 4, 13, BAER, BF)
            kind_sitzt(bild, FX + 1, 6, f, links=True, froh=True)
    else:                                               # und das Kind reitet auf ihm hin und her
        u = f - REITET
        x = FX - 4
        links = True
        if u < 40:
            x += 16 * weich(u, 0, 38)
            links = False
        elif u < 82:
            x += 16 - 18 * weich(u, 42, 80)
        else:
            x -= 2
        geht = (f // 5) % 2 and u < 80
        mal(bild, x, 13, BAER2 if geht else BAER, BF, links=not links)
        kind_sitzt(bild, x + (4 if links else -4), 6, f, links=links, froh=True)
        if u > 8 and links:
            herz(bild, 58, 2 - (f // 10) % 2)
        elif u > 8:
            herz(bild, 20, 2 - (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 236)
