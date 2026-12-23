"""Der Bär packt ein riesiges Paket aus, darin steckt ein kleineres und darin noch ein kleineres, und die Deckel stapeln sich schon neben ihm. Das allerletzte ist winzig, enttäuscht schaut er es an, da springt die Maus mit einer roten Schleife heraus, denn sie schenkt ihm sich selbst."""

from szene import szene
from _beiwerk import BAER, BAERF, herz
from _buehne import weich
from _figurinen import bogen, zittern
from _form import mal
from _gestalten import huepft, maus
from _naehkaestchen import kiste, kistendeckel
from _raffen import gerafft
from _stell import zimmer, zu

NAME = "karton_im_karton"
TITEL = "Paket im Paket"
MODELL = "Opus 5.6"

WAND = (52, 74, 160)
BAERX, PAKET, STAPEL = 10, 31, 54
# Breite, Höhe, Farbe, Band – von außen nach innen
SCHACHTEL = ((18, 10, (235, 60, 80), (255, 224, 90)), (14, 9, (60, 180, 110), (255, 255, 255)), (10, 7, (255, 170, 50), (220, 60, 160)),
             (8, 5, (90, 160, 255), (255, 255, 255)), (6, 3, (230, 90, 220), (255, 235, 110)))
AB, TAKT, ENDE = 16, 28, 254
LETZTE = AB + 4 * TAKT                                  # 128: nur noch die winzige Schachtel
RUCK, RAUS, DA = 160, 172, 190


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, (206, 128, 76), (134, 80, 60))


def baer(b, x, y, f, laune):
    z = list(BAER)
    if laune == "froh":
        z[2] = "bbnbbbbnbb" if (f // 9) % 2 else z[2]
        z[5] = ".bbbkkbbb."
    elif laune == "traurig":
        z[1], z[2] = "bbbbbbbbbb", "bbnbbbbnbb"
        z[3] = "bbkbnnbkbb"
    elif laune == "staunt":
        z[1], z[2] = "bbwbbbbwbb", "bbkbbbbkbb"
        z[5] = ".bbbkkbbb."
    elif zu(f, 50, 16):
        z[2] = "bbnbbbbnbb"
    mal(b, x, y, z, {**BAERF, "w": (255, 255, 255)})


def extra(bild, f, leer):
    n = 0 if f < AB else min(4, (f - AB) // TAKT)
    u = f - AB - TAKT * n if f >= AB else f - AB             # Bilder seit dem Griff nach diesem Deckel
    # fertige Deckel als Stapel rechts
    hoehe = 13
    for k in range(4):
        t = AB + TAKT * k
        breit, _, c, band = SCHACHTEL[k]
        if f >= t + 12:
            kistendeckel(bild, STAPEL, hoehe, breit - 2, c, band, schleife=False)
        hoehe -= 2
    # das jetzige Paket; ist der Deckel weg, sinken seine Wände und geben das nächste frei
    if n < 4:
        breit, hoch, c, band = SCHACHTEL[n]
        if u >= 6:
            p = weich(u, 13, 20)
            rest = round(hoch * (1 - p))
            if rest > 0:
                bild.rechteck(PAKET - breit // 2, 14 - rest, breit, rest, c)
            nb, nh, nc, nband = SCHACHTEL[n + 1]
            if u >= 13:
                kiste(bild, PAKET, 13, nb, nh, nc, nband)
            if rest > 0 and u < 13:
                bild.rechteck(PAKET - breit // 2, 14 - rest, breit, rest, c)
                bild.rechteck(PAKET - 1, 14 - rest, 2, rest, band)
        else:
            kiste(bild, PAKET, 13, breit, hoch, c, band, deckel=u < 0)
        if 0 <= u < 12:                                 # der Deckel fliegt auf den Stapel
            dx, dy = bogen(u / 11, PAKET, 14 - hoch, STAPEL, 13 - 2 * n, 1.2 if n < 2 else 2)
            kistendeckel(bild, dx, max(2, dy), breit - 2 * (u > 5), c, band, schleife=u < 6)
    elif f < RAUS:
        breit, hoch, c, band = SCHACHTEL[4]
        ruck = zittern(f) if f >= RUCK else 0
        hebt = 0 if f < RUCK else 1 + (f // 5) % 2
        if hebt > 1:                                    # zwei Augen schauen durch den Spalt
            bild.rechteck(PAKET - 3, 10, 6, 1, (40, 20, 60))
            bild.setze(PAKET - 2, 10, (255, 255, 255))
            bild.setze(PAKET + 1, 10, (255, 255, 255))
        kiste(bild, PAKET + ruck, 13, breit, hoch, c, band, deckel=False)
        kistendeckel(bild, PAKET + ruck, 11 - hebt, breit, c, band)
    else:
        breit, hoch, c, band = SCHACHTEL[4]
        kiste(bild, PAKET, 13, breit, hoch, c, band, deckel=False)
        q = min(1, (f - RAUS) / 14)
        dx, dy = bogen(q, PAKET, 11, 41, 13, 3)
        kistendeckel(bild, dx, max(2, dy), breit, c, band)
    # die Maus springt heraus und dem Bären entgegen
    if f >= RAUS:
        q = min(1, (f - RAUS) / 16)
        mx, my = bogen(q, PAKET, 10, 20, 13, 1.2)
        hoch = huepft(f, 1, 12) if f >= DA else 0
        maus(bild, mx, my - hoch, f, links=True, zu_=f >= DA + 8 and (f // 9) % 2 == 0)
        mal(bild, mx + 0.5, my - hoch - 5, ["rr.rr", ".ryr.", "rr.rr"], {"r": (255, 50, 80), "y": (255, 220, 80)})      # die Schleife auf dem Kopf
    laune = "auf"
    if n < 4 and 0 <= u < 6:
        laune = "froh"
    elif LETZTE + 6 <= f < RUCK:
        laune = "traurig"
    elif RUCK <= f < DA:
        laune = "staunt"
    elif f >= DA:
        laune = "froh"
    # er rückt jedem kleineren Päckchen ein Stück näher und weicht am Schluss enttäuscht zurück
    bx = BAERX + 3
    for k, weiter in enumerate((2, 2, 1)):
        bx += weiter * weich(f, AB + TAKT * (k + 1) - 13, AB + TAKT * (k + 1) - 5)
    bx -= 8 * weich(f, LETZTE + 2, LETZTE + 18)
    baer(bild, bx, 13, f, laune)
    if n < 4 and -5 <= u < 5 and f >= AB - 5:           # er greift nach dem Deckel
        hoch = SCHACHTEL[n][1]
        for q in range(4):
            bild.rechteck(round(bx) + 4 + q, round(8 + (13 - hoch - 8) * q / 3), 1, 2, BAERF["b"])
    if f >= DA + 6:
        herz(bild, 28, 4 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 190)
