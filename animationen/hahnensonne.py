"""Der Hahn kräht vor Aufregung mitten in der Silvesternacht, sofort springt die verschlafene Sonne hinter dem Berg hervor, alles ist taghell, und das Feuerwerk ist weg. Verlegen schiebt er sie wieder hinunter und hält sich den Schnabel zu."""
import math

from basis import mischen
from szene import eff, szene
from _buehne import scheibe, weich
from _form import mal
from _gestalten import maus
from _raffen import gerafft
from _strahlen import strahlen

NAME = "hahnensonne"
TITEL = "Der voreilige Hahn"
MODELL = "Opus 5.6"

NACHT, TAG = (14, 18, 84), (110, 200, 255)
SCHNEE, SCHATTEN, BERG_N, BERG_T, GIPFEL = (225, 232, 250), (120, 136, 192), (44, 58, 150), (90, 130, 200), (236, 242, 255)
SONNE, SONNE_D, AUGE, MUETZE = (255, 220, 60), (255, 160, 40), (70, 30, 30), (90, 90, 230)
HAHN = [".....r.r..", ".....rrr..", "g....wwww.", "gg...wwkoo", "ggg..wwwr.", ".gwwwwwwr.", ".wwwwwww..", "..wwwww...", "...o.o....", "...oo.oo.."]
KRAEHT = [".....r.r.o", ".....rrro.", "g....wkw..", "gg...wwwoo", "ggg..wwwr.", ".gwwwwwwr.", ".wwwwwww..", "..wwwww...", "...o.o....", "...oo.oo.."]
STILL = [".....r.r..", ".....rrr..", "g....wwww.", "gg...pwkoo", "ggg..wwwww", ".gwwwwwww.", ".wwwwwww..", "..wwwww...", "...o.o....", "...oo.oo.."]
FLIEGT = ["w......r.r", "ww.....rrr", ".ww....wwww", "g.www..wwkoo", "ggwwwwwwwwr", "ggwwwwwwww.", "..wwwwwww..", "....oo....."]
HF = {"w": (255, 250, 240), "r": (240, 45, 60), "k": (24, 16, 40), "o": (255, 175, 40), "g": (50, 190, 140), "p": (255, 140, 150)}
BX = 45                                                 # Mitte des Berges und der Sonne
KRAEHT_T, HELL, OBEN, MERKT, FLIEGT_T, DRUECKT, UNTEN, ZURUECK, ENDE = 62, 82, 94, 112, 128, 142, 172, 194, 254
FEUER = ((0, 28, 4, 0), (16, 42, 4, 1), (32, 58, 4, 2), (44, 31, 4, 3), (UNTEN + 10, 30, 4, 1), (UNTEN + 24, 57, 4, 0), (UNTEN + 36, 32, 4, 3), (UNTEN + 46, 48, 4, 2))
PAARE = (((255, 215, 70), (255, 80, 120)), ((120, 235, 255), (255, 215, 70)), ((140, 240, 140), (255, 240, 200)), ((255, 130, 220), (255, 240, 200)))


def tag(f):
    """0 = Nacht, 1 = heller Tag; in drei Stufen."""
    p = weich(f, HELL - 2, OBEN) * (1 - weich(f, DRUECKT + 8, UNTEN))
    return round(p * 4) / 4


def hinten(bild, f, leer):
    leer.rechteck(0, 0, 64, 14, NACHT)
    bild.rechteck(0, 0, 64, 14, mischen(NACHT, TAG, tag(f)))
    for b in (bild, leer):
        b.rechteck(0, 14, 64, 1, SCHNEE)
        b.rechteck(0, 15, 64, 1, SCHATTEN)


def sonnenhoehe(f):
    if f < HELL:
        return 17
    if f < FLIEGT_T:
        return 17 - 11 * weich(f, HELL, OBEN) - (1.5 * math.sin(math.pi * min(1, max(0, (f - OBEN) / 8))) if f > OBEN else 0)
    return 6 + 4 * weich(f, FLIEGT_T, DRUECKT) + 9 * weich(f, DRUECKT + 6, UNTEN)


def extra(bild, f, leer):
    # das Feuerwerk, solange es Nacht ist
    for t, x, y, c in FEUER:
        if tag(f) < 0.3:
            strahlen(bild, f, t + 8, x, y, PAARE[c], 4, NACHT, 26)
    # die Sonne mit Schlafmütze
    y = sonnenhoehe(f)
    if y < 16:
        scheibe(bild, BX, y, 5.2, SONNE)
        yy = round(y)
        if f < FLIEGT_T:
            for k in range(8):                          # Strahlen
                w = k * math.pi / 4 + (f // 8 % 2) * 0.39
                for q in (7, 8):
                    bild.setze(BX + q * math.cos(w), y + q * math.sin(w), SONNE_D)
        muede = f < MERKT - 6 or f > DRUECKT + 6 or (f // 10) % 3 == 0
        for s in (-3, 1):
            if muede:
                bild.rechteck(BX + s, yy, 2, 1, AUGE)
            else:
                bild.rechteck(BX + s, yy - 1, 2, 2, AUGE)
        gaehnt = OBEN - 4 < f < MERKT - 8
        bild.rechteck(BX - 1, yy + 2, 2, 3 if gaehnt else 1, (190, 60, 50))
        if f < DRUECKT - 4 or f > UNTEN:
            for k in range(3):                          # Zipfelmütze, der Zipfel hängt nach rechts
                bild.rechteck(BX - 4 + k, yy - 4 - k, 8 - 2 * k + k, 1, MUETZE)
            bild.rechteck(BX + 4, yy - 5, 2, 3, MUETZE)
            bild.rechteck(BX + 4, yy - 2, 2, 2, (255, 255, 255))
    # der Berg steht davor
    berg = mischen(BERG_N, BERG_T, tag(f))
    for k, h in enumerate((5, 9, 12, 14, 16, 18)):
        bild.rechteck(BX - h, 8 + k, 2 * h + 1, 1, GIPFEL if k < 2 else berg)
    for x in (-6, 0, 5):                                # der Schnee läuft in Zungen aus
        bild.rechteck(BX + x, 10, 3, 1, GIPFEL)
    bild.rechteck(BX - 13, 14, 27, 1, SCHNEE)
    bild.rechteck(BX - 13, 15, 27, 1, SCHATTEN)
    # der Hahn auf seinem Schneehaufen
    bild.rechteck(5, 13, 13, 1, SCHNEE)
    kraeht = KRAEHT_T <= f < HELL + 4 and (f // 5) % 3 < 2
    if f < FLIEGT_T:
        z = KRAEHT if kraeht else HAHN
        zittert = (f // 2) % 2 if 44 < f < KRAEHT_T else 0
        if f >= MERKT:
            z = STILL
        mal(bild, 11 + zittert, 12, z, HF)
        if kraeht:                                      # kikeriki
            for k in range(3):
                w = (k - 1) * 0.6 - 0.35
                r = 5 + (f % 5)
                bild.setze(15 + r * math.cos(w), 4 + r * math.sin(w), (255, 240, 120))
                bild.setze(16 + r * math.cos(w), 4 + r * math.sin(w), (255, 240, 120))
    elif f < ZURUECK:
        if f < DRUECKT:                                 # fliegt auf die Sonne
            p = weich(f, FLIEGT_T, DRUECKT)
            x, y = 11 + (BX - 11) * p, 12 - 5 * p - 1.5 * math.sin(math.pi * p)
            links = False
        elif f < UNTEN:                                 # und schiebt sie hinunter
            x, y = BX, min(8, sonnenhoehe(f) - 3) - (f // 3) % 2
            links = False
        else:
            p = weich(f, UNTEN, ZURUECK)
            x, y = BX + (11 - BX) * p, 8 + 4 * p - 2 * math.sin(math.pi * p)
            links = True
        z = [r.ljust(12, ".") for r in FLIEGT]
        if (f // 3) % 2:
            z[0], z[1], z[2] = "." + z[0][1:], ".." + z[1][2:], "..." + z[2][3:]
            z[6] = "wwwwwwwww..."
        mal(bild, x, y, z, HF, links=links)
    else:                                               # hält sich den Schnabel zu
        mal(bild, 11, 12, STILL, HF)
    # die Maus schaut zu
    maus(bild, 24, 13, f, links=KRAEHT_T < f < HELL)


bilder = gerafft(szene("kammer", [], [eff("ausruf", OBEN - 4, 16, 24, 2), eff("frage", MERKT, 14, 24, 2), eff("herz", ZURUECK + 14, 24, 21, 4)], ende=ENDE, hinten=hinten, extra=extra), 236)
