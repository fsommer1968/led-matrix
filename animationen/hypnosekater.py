"""Die Maus lässt die goldene Taschenuhr vor dem Kater pendeln, dem drehen sich die Augen, und auf einmal scharrt er, flattert wie ein Huhn und legt ein Ei. Um Mitternacht wacht er auf und schaut es verdutzt an, da schlüpft ein Küken heraus und kuschelt sich an ihn."""
import math

from szene import szene
from _beiwerk import ausruf, frage, herz
from _buehne import huepft, scheibe, weich
from _form import mal
from _gestalten import maus
from _raffen import gerafft
from _stell import zimmer, zu
from _strahlen import strahlen

NAME = "hypnosekater"
TITEL = "Der Kater ist ein Huhn"
MODELL = "Opus 5.6"

WAND, GOLD, GOLD_D = (52, 30, 104), (255, 205, 60), (190, 130, 30)
KATER = [".oo.......oo.", ".ooo.....ooo.", ".ooooooooooo.", ".oWWWoooWWWo.", ".oWWWoooWWWo.", ".oWWWoooWWWo.", ".oowwwnwwwoo.", "..owwwwwwwo..", "...ooooooo...", "..oowwwwwoo..", "..oowwwwwoo..", "..ooo...ooo.."]
KF = {"o": (255, 140, 40), "W": (255, 255, 255), "w": (255, 244, 226), "n": (255, 90, 130), "k": (20, 12, 36)}
SPIRALE = (((0, 0), (1, 0), (1, 1)), ((0, 0), (0, 1), (-1, 1)), ((0, 0), (-1, 0), (-1, -1)), ((0, 0), (0, -1), (1, -1)))
KUEKEN = [".yyy.", "ykyko", "yyyyy", ".yyy."]
KX, MX, EX = 43, 9, 43                                  # Kater, Maus, Ei
PENDELT, KREIST, HUHN, LEGT, EI, KNALL, WACH, RISS, SCHLUPF, HIN, ENDE = 14, 46, 78, 112, 128, 146, 154, 180, 194, 206, 254


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND)
    for t, x, y, c in ((0, 23, 5, 0), (18, 32, 4, 1), (36, 22, 5, 2)):
        strahlen(bild, f, KNALL + t, x, y, (((255, 230, 90), (255, 80, 110)), ((160, 240, 255), (90, 160, 255)), ((210, 255, 140), (90, 230, 130)))[c], 5, WAND, 28)


def ei(b, x, y, riss=0):
    """Weißes Ei, 5 breit und 6 hoch."""
    x, y = round(x), round(y)
    for k, h in enumerate((1, 2, 2, 2, 2, 1)):
        b.rechteck(x - h, y - 5 + k, 2 * h + 1, 1, (255, 252, 240) if k < 4 else (222, 214, 236))
    if riss:
        for dx, dy in ((-2, -3), (-1, -2), (0, -3), (1, -2), (2, -3))[:riss]:
            b.setze(x + dx, y + dy, (110, 90, 140))


def extra(bild, f, leer):
    # der Kater
    trance = KREIST <= f < WACH
    huhn = HUHN <= f < KNALL
    z = list(KATER)
    if f >= WACH and zu(f, 44, 30) or f >= HIN + 8 and (f // 10) % 2:
        z[3] = z[5] = ".ooooooooooo."
        z[4] = ".okkkoookkko."
    x, y = KX, 13
    if huhn:
        x = KX + round(2 * math.sin((f - HUHN) * 0.18)) if f < LEGT else KX
        if (f // 8) % 2 and f < LEGT:                   # er scharrt
            z[-1] = "ooo.....ooo.." if (f // 4) % 2 else "..ooo.....ooo"
            z[-1] = z[-1][:13]
    if f >= LEGT:                                       # er steht auf, unter ihm liegt das Ei
        hoch = round(2 * weich(f, LEGT + 6, EI))
        weg = 12 * weich(f, KNALL + 2, WACH + 4)
        x = KX + weg if f >= KNALL else x
        y -= hoch if f < KNALL else round(2 * (1 - weich(f, KNALL, KNALL + 6)))
        if f >= LEGT + 8 and f < SCHLUPF:
            wackelt = (f // 2) % 2 if RISS - 8 <= f < SCHLUPF else 0
            ei(bild, EX - 2 + wackelt - 6 * weich(f, WACH, WACH + 8), 13, riss=(f - RISS) // 2 if f >= RISS else 0)
    mal(bild, x + 0.5, y, z, KF)
    # die Augen
    for ax in (x - 3, x + 3):
        ay = y - 7
        if z[4].count("k"):
            continue
        ax = round(ax)
        if trance:                                      # Spiralen
            for dx, dy in SPIRALE[(f // 4) % 4]:
                bild.setze(ax + dx, ay + dy, (120, 60, 220))
        else:
            if f < KREIST:                              # er folgt der Uhr
                b = round(1.2 * math.sin((f - PENDELT) * 0.2)) if f >= PENDELT else -1
                bild.rechteck(ax + max(-1, min(1, b)), ay, 1, 2, KF["k"])
            else:
                bild.rechteck(ax - 1, ay + (1 if f < HIN else 0), 1, 1, KF["k"])
                bild.rechteck(ax - 1, ay, 1, 2, KF["k"])
    # Flügel schlagen
    if huhn:
        auf = (f // 3) % 2
        for s in (-1, 1):
            for k in range(4):
                bild.rechteck(round(x) + s * (6 + k), y - 4 - (k if auf else -k // 2), 1, 2, KF["o"])
        for k in range(3):                              # Federn fliegen
            u = (f + 8 * k) % 24
            bild.rechteck(round(x) + (9 + k * 2) * (1 if k % 2 else -1), 3 + u // 3, 2, 1, (255, 236, 200))
        bild.rechteck(round(x) - 1, y - 12, 3, 1, (240, 40, 60))     # ein Hahnenkamm
        bild.setze(round(x) - 1, y - 13, (240, 40, 60))
        bild.setze(round(x) + 1, y - 13, (240, 40, 60))
        bild.rechteck(round(x) - 1, y - 5, 3, 2 if auf else 1, (255, 200, 40))   # und ein Schnabel
    # die Maus auf ihrem Hocker lässt die Uhr pendeln
    froh = f >= HUHN + 6 and f < KNALL
    bild.rechteck(MX - 4, 12, 9, 2, (214, 130, 70))
    my = 11 - (huepft(f, 1, 7) if froh or f >= HIN else 0)
    maus(bild, MX, my, f, zu_=froh and (f // 7) % 2 == 1)
    if f < HUHN + 4:
        a = 0.75 * math.sin((f - PENDELT) * 0.2) if f >= PENDELT else 0
        px, py = MX + 13, 0
        bild.linie(MX + 3, 7, px, py, (200, 203, 226))   # sie hält die Kette hoch
        ux, uy = px + 9 * math.sin(a), py + 9 * math.cos(a)
        bild.linie(px, py, round(ux), round(uy), GOLD_D)
        scheibe(bild, round(ux), round(uy) + 1, 2.7, GOLD)
        bild.rechteck(round(ux) - 1, round(uy), 3, 3, (255, 252, 230))
        bild.setze(round(ux), round(uy) + 1, (60, 40, 60))
        bild.setze(round(ux), round(uy), (60, 40, 60))
    if WACH + 2 <= f < WACH + 22:
        frage(bild, 44, 2)
    if KNALL <= f < KNALL + 8:
        ausruf(bild, 36, 1)
    # das Küken
    if f >= SCHLUPF:
        ox = EX - 8
        if f < SCHLUPF + 14:                            # die Schale fällt auseinander
            u = f - SCHLUPF
            for s in (-1, 1):
                bild.rechteck(round(ox + s * (2 + u * 0.3)) - 1, 12 + min(1, u // 4), 3, 2, (255, 252, 240))
        else:
            for s in (-1, 1):
                bild.rechteck(ox + s * 6 - 1, 13, 3, 1, (255, 252, 240))
        kx = ox + 11 * weich(f, HIN, HIN + 14)
        zz = list(KUEKEN)
        if zu(f, 30, 6) or f > HIN + 16 and (f // 9) % 2:
            zz[1] = "yyyyo"
        mal(bild, kx + 0.5, 13 - huepft(f, 2 if f < HIN + 14 else 1, 6), zz, {"y": (255, 225, 60), "k": (30, 16, 40), "o": (255, 140, 30)})
    if f >= HIN + 14:
        herz(bild, 41, 2 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 226)
