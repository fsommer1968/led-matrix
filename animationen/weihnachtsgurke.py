"""Im Christbaum ist eine kleine grüne Gurke versteckt, das Kind sucht sie, doch sobald es hinschaut, duckt sie sich hinter die Zweige, und kaum dreht es sich um, schaut sie wieder heraus. Ratlos setzt es sich hin, und nur es selbst merkt nicht, dass sie längst auf seiner Mütze sitzt."""

from szene import szene
from _beiwerk import frage, kind_sitzt
from _buehne import huepft, weich
from _figurinen import bogen, kind
from _form import mal, tannenbaum
from _gestalten import maus
from _raffen import gerafft
from _stell import zimmer

NAME = "weihnachtsgurke"
TITEL = "Die Gurke im Christbaum"
MODELL = "Opus 5.6"

WAND = (112, 34, 62)
GURKE = [".ggg.", "ggghg", "gkgkg", "ggggg", "gmgmg", "ggmgg", ".ggg."]
GF = {"g": (150, 232, 60), "h": (220, 255, 150), "k": (20, 26, 30), "m": (30, 70, 40)}
BX = 38                                                 # Christbaum
SETZT, SPRINGT, SITZT, ENDE = 142, 156, 172, 254
# (kommt heraus, duckt sich, Spalte, Zeile des Zweiges, hinter dem sie steckt)
VERSTECKE = ((20, 44, 34, 11), (68, 88, 42, 12), (108, 128, 38, 8), (SETZT + 2, SPRINGT, 35, 9))


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND)
    leerbaum(leer)


def leerbaum(b):
    tannenbaum(b, BX, 1, 12, farbe=(0, 104, 46), hell=(24, 150, 72))
    for x, y, c in ((37, 4, 0), (40, 6, 1), (35, 8, 2), (41, 10, 0), (36, 11, 1), (31, 12, 2), (45, 12, 1)):
        b.rechteck(x, y, 2, 2, ((255, 60, 80), (255, 210, 60), (90, 180, 255))[c])
    b.rechteck(BX - 1, 0, 3, 2, (255, 225, 90))


def gurke(bild, x, y, f, lacht=False):
    z = list(GURKE)
    if lacht and (f // 5) % 2:
        z[2] = "ggggg"
    mal(bild, x, y, z, GF)


def extra(bild, f, leer):
    # die Gurke schaut hinter einem Zweig hervor
    leerbaum(bild)
    for a, z, x, r in VERSTECKE:
        if a <= f < z + (5 if z != SPRINGT else 0):
            p = weich(f, a, a + 7) - (weich(f, z, z + 4) if z != SPRINGT else 0)
            davor = [zeile[:] for zeile in bild.px[r:14]]
            gurke(bild, x, r + 5 - 5 * p, f, a + 10 < f < z - 4)
            bild.px[r:14] = davor
    # das Kind sucht: links vom Baum, rechts vom Baum, wieder links
    unruhig = False
    if f < 16:
        x, links, geht = -5 + 22 * f / 16, False, True
    elif f < 44:                                        # schaut weg, dann schnell hin
        x, links, geht = 17 + 3 * weich(f, 40, 46), f < 40, False
    elif f < 50:
        x, links, geht = 20, False, False
    elif f < 66:
        x, links, geht = 20 + 38 * weich(f, 50, 66), False, True
    elif f < 94:
        x, links, geht = 58 - 2 * weich(f, 84, 90), f >= 84, False
    elif f < 110:
        x, links, geht = 56 - 38 * weich(f, 94, 110), True, True
    else:
        x, links, geht = 18, f < 124, False
    if f < SETZT:
        if 50 <= f < 66 or 94 <= f < 110:               # läuft vor dem Baum vorbei
            unruhig = True
        kind(bild, x, 13 - (1 if unruhig and (f // 4) % 2 else 0), f, links=links, geht=geht)
        if 44 <= f < 50 or 88 <= f < 94 or 128 <= f < SETZT:
            frage(bild, round(x) - 6 if x > 40 else round(x) - 8, 1)
    else:                                               # ratlos setzt es sich hin
        dreht = SITZT + 14 <= f
        links = dreht and (f // 12) % 2 == 1
        kind_sitzt(bild, 16, 13, f, links=links)
        if SPRINGT <= f < SITZT:
            gx, gy = bogen((f - SPRINGT) / (SITZT - SPRINGT), 35, 9, 15.5, 6, 2)
            gurke(bild, gx, max(6, gy), f)
        elif f >= SITZT:
            gurke(bild, 15.5, 6 + (0 if (f // 8) % 2 else 0), f, lacht=True)
        if dreht and (f // 12) % 4 < 3:
            frage(bild, 6, 2)
    # die Maus lacht sich kaputt
    if f >= SITZT + 4:
        mx = 72 - 16 * weich(f, SITZT + 4, SITZT + 20)
        hopp = huepft(f, 2, 7) if f > SITZT + 22 else (f // 4) % 2
        maus(bild, mx, 13 - hopp, f, links=True, zu_=f > SITZT + 22 and (f // 7) % 2 == 1)
        if f > SITZT + 24:
            for k in range(2):                          # ha, ha
                bild.rechteck(50 - 3 * k, 8 - 2 * k - (f // 5) % 2, 2, 1, (255, 235, 140))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 232)
