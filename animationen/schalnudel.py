"""Die Ziege schlürft den langen roten Schal des Schneemanns auf wie eine Nudel. Der Schal wird kürzer und kürzer und zieht den Schneemann immer näher heran, bis sich beide an der Nase berühren, und ein Herz steigt auf."""
import math

from szene import eff, szene
from _buehne import draussen, weich
from _form import mal
from _stell import zu

NAME = "schalnudel"
TITEL = "Der Schal wie eine Nudel"
MODELL = "Opus 5.6"

HIMMEL = (22, 36, 116)
ROT, ROT_D = (245, 45, 65), (255, 200, 90)
ZIEGE = [".......h.h...", "......hh.hh..", "......wwwww..", ".....ewwwkww.", "......wwwwwwp", ".wwwwwwwwwwww", "swwwwwwww.b..", "swwwwwwww.b..", ".wwwwwwww....", ".gg.g.gg.....", ".gg.g.gg....."]
ZF = {"w": (240, 236, 226), "h": (190, 170, 150), "k": (20, 15, 35), "e": (255, 170, 180), "p": (255, 140, 160), "b": (190, 180, 175), "s": (255, 255, 255), "g": (170, 160, 175)}
# Schneemann, Blick nach links
MANN = ["...vvv..", "...vvv..", "..vvvvv.", "..wwwww.", "..kwkww.", "ooowwww.", "..wwwww.", "..rrrrr.", ".wwwwwww", "wwkwwwww", "wwwwwwww", "wwkwwwww", ".wwwwww."]
MF = {"v": (120, 90, 230), "w": (250, 251, 255), "k": (24, 22, 50), "o": (255, 130, 30), "r": ROT}
ZX = 13                                                 # Mitte der Ziege, Maul bei ZX + 6
FINDET, SCHLUERFT, KUSS, ENDE = 34, 44, 184, 250
RUCKE = 7                                               # so viele Schlürfer


def zug(f):
    """0 bis 1, in kleinen Rucken – wie weit der Schal schon aufgeschlürft ist."""
    if f <= SCHLUERFT:
        return 0
    if f >= KUSS:
        return 1
    je = (KUSS - SCHLUERFT) / RUCKE
    n = int((f - SCHLUERFT) / je)
    return (n + weich((f - SCHLUERFT) - n * je, 0, je * 0.6)) / RUCKE


def hinten(bild, f, leer):
    draussen(bild, leer, himmel=HIMMEL)


def extra(bild, f, leer):
    p = zug(f)
    x_mann = 56 - 31.6 * max(0, (p - 0.28) / 0.72)        # erst wird der Schal nur straff, dann rutscht er
    zieht = SCHLUERFT < f < KUSS and zug(f + 1) > p
    # der Schal: vom Hals zum Boden und bis vor die Ziege
    hals = (round(x_mann) - 2, 8)
    maul = (ZX + 7, 9)
    if f < KUSS:
        straff = min(1, p / 0.28)
        ende = maul if f >= FINDET else (25, 13)
        n = max(2, hals[0] - ende[0])
        for k in range(n + 1):
            u = k / n
            gerade = ende[1] + (hals[1] - ende[1]) * u
            haengt = min(13, gerade + 26 * u * (1 - u)) if f >= FINDET else (13 if u < 0.86 else 13 - (13 - hals[1]) * (u - 0.86) / 0.14)
            y = haengt + (gerade - haengt) * straff + (0.8 * math.sin(k * 0.7 + f * 0.8) if zieht else 0)
            farbe = ROT_D if (k + round(46 * p)) % 6 == 0 else ROT
            bild.rechteck(ende[0] + k, min(13, round(y)), 1, 2 if y < 12.5 else 1, farbe)
        if f < FINDET:
            for q in (0, 1):
                bild.setze(24, 13 - q, ROT_D)
    z = list(MANN)
    if f >= KUSS + 6:
        z[4] = "..eweww."
        z[5] = "ooowepw."
    elif zu(f, 50, 20):
        z[4] = "..wwwww."
    elif zieht:
        z[4] = "..KwKww."
    mal(bild, x_mann, 13, z, {**MF, "e": (60, 60, 110), "p": (255, 170, 190), "K": (90, 90, 140)})
    # die Ziege
    zi = list(ZIEGE)
    if zu(f, 46, 12) or f > KUSS + 6 or zieht:
        zi[3] = zi[3].replace("k", "h")
    kopf = 0
    if f < FINDET:                                      # sie kommt und schnuppert
        x = -8 + (ZX + 8) * weich(f, 0, FINDET - 8)
        if f < FINDET - 8 and (f // 4) % 2:
            zi[-1] = "gg.g.gg......"
    else:
        x = ZX
        if zieht:                                       # dicke Backen beim Schlürfen
            zi[4] = "......wwwPPwp"
            kopf = (f // 2) % 2
    mal(bild, x, 13, zi, {**ZF, "P": (255, 170, 180)})
    if zieht and kopf:
        bild.setze(round(x) + 8, 7, (255, 255, 255))
    if f > KUSS + 4:                                    # rote Backen
        bild.rechteck(ZX + 2, 7, 2, 1, (255, 130, 150))


bilder = szene("kammer", [], [eff("ausruf", FINDET - 6, 12, 22, 2), eff("note", SCHLUERFT + 8, 18, 3, 4), eff("frage", SCHLUERFT + 56, 16, 56, -1), eff("note", SCHLUERFT + 70, 18, 3, 4), eff("herz", KUSS + 4, 28, 18, 4), eff("herz", KUSS + 34, 24, 33, 5)], ende=ENDE, hinten=hinten, extra=extra)
