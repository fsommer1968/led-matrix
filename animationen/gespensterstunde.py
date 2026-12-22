"""Um Mitternacht springt das kleine Gespenst aus der Truhe und ruft buh, doch keiner erschrickt, alle schauen zum Feuerwerk. Traurig schwebt es davon, da scheinen die Raketen durch sein weißes Tuch, es leuchtet rot, blau und zuletzt in allen Farben, und alle drehen sich um und klatschen."""
import math

from basis import mischen
from szene import szene
from _buehne import draussen, huepft, weich
from _figurinen import hase, kind
from _gestalten import maus
from _raffen import gerafft
from _stell import zu
from _strahlen import strahlen

NAME = "gespensterstunde"
TITEL = "Die Gespensterstunde"
MODELL = "Opus 5.6"

NACHT = (16, 20, 84)
TUCH = ["...wwwww...", "..wwwwwww..", ".wwwwwwwww.", ".wwkkwkkww.", ".wwkkwkkww.", ".wwwwwwwww.", "wwwwwkwwwww", "wwwwwwwwwww", ".wwwwwwwww.", ".wwwwwwwww."]
BUH = ["ww.wwwww.ww", "wwwwwwwwwww", ".wwwwwwwww.", ".wwkkwkkww.", ".wwkkwkkww.", ".wwwwwwwww.", ".wwwkkkwww.", ".wwwkkkwww.", ".wwwwwwwww.", ".wwwwwwwww."]
SAUM = ("ww.www.www.", ".ww.www.ww.", ".www.www.ww")
KISTE, KISTE_D, GOLD = (200, 120, 60), (130, 72, 40), (255, 210, 70)
AUF, DA, BUH1, BUH2, WEG, LICHT, DREHEN, ENDE = 18, 38, 52, 74, 96, 120, 158, 254
# rechts platzt das Feuerwerk, dem alle zuschauen: (Bild, x, y, Farben)
F1 = ((8, 58, 4, 0), (34, 50, 4, 1), (58, 59, 5, 2), (82, 51, 4, 3), (104, 59, 4, 0))
# später platzt es links hinter dem Gespenst
F2 = ((LICHT, 14, 7, 0), (LICHT + 26, 14, 7, 1), (LICHT + 52, 14, 7, 2), (LICHT + 78, 14, 7, 3), (LICHT + 102, 14, 7, 0))
FARBEN = (((255, 215, 70), (255, 60, 80)), ((160, 240, 255), (60, 130, 255)), ((230, 255, 160), (70, 220, 110)), ((255, 220, 250), (255, 90, 210)))
REGEN = ((255, 70, 80), (255, 160, 50), (255, 230, 70), (90, 225, 110), (80, 180, 255), (200, 110, 255))


def hinten(bild, f, leer):
    draussen(bild, leer, NACHT)


def truhe(bild, f):
    offen = f >= AUF
    bild.rechteck(2, 9, 12, 5, KISTE)
    bild.rechteck(2, 11, 12, 1, KISTE_D)
    bild.rechteck(7, 10, 2, 2, GOLD)
    if offen:
        bild.rechteck(1, 4, 2, 5, KISTE)
        bild.rechteck(3, 8, 10, 1, (30, 16, 40))
    else:
        bild.rechteck(2, 7, 12, 2, KISTE)
        bild.rechteck(3, 6, 10, 1, KISTE)
        bild.rechteck(2, 8, 12, 1, KISTE_D)
        if f > 8 and (f // 2) % 2:                      # es rumpelt darin
            bild.rechteck(2, 5, 1, 1, GOLD)
            bild.rechteck(13, 5, 1, 1, GOLD)


def ort(f):
    """Mitte und unterste Zeile des Gespensts."""
    schwebt = 0.8 * math.sin(f * 0.18)
    if f < DA:
        p = weich(f, AUF, DA)
        return 8 + 9 * p, 13 - 3 * math.sin(math.pi * p) - p, p
    if f < WEG:
        return 17 + 3 * weich(f, BUH2 - 10, BUH2), 12 + schwebt, 1
    return 20 - 6 * weich(f, WEG, LICHT), 12 + schwebt, 1


def extra(bild, f, leer):
    for t, x, y, c in F1:
        strahlen(bild, f, t, x, y, FARBEN[c], 4, NACHT, 26)
    truhe(bild, f)
    x, y, p = ort(f)
    buh = BUH1 <= f < BUH1 + 14 or BUH2 <= f < BUH2 + 14
    traurig = BUH2 + 18 <= f < LICHT + 4
    froh = f >= DREHEN + 6
    # Raketen platzen hinter ihm, ihre Strahlen stehen ringsum hinaus
    for t, fx, fy, c in F2:
        strahlen(bild, f, t, fx, fy, FARBEN[c], 9, NACHT, 28)
    for y in (14, 15):                                  # nicht über den Schnee
        bild.px[y] = list(leer.px[y])
    if f >= AUF + 4:
        z = list(BUH if buh or froh and (f // 12) % 2 else TUCH)
        if traurig:
            z[6] = "wwwwkkkwwww"
            z[3], z[4] = ".wwwwwwwww.", ".wwkkwkkww."
        elif zu(f, 44, 20) and not buh:
            z[3] = ".wwwwwwwww."
        elif f > LICHT and not buh:
            z[6] = "wwwkwwwkwww"
            z[7] = "wwwwkkkwwww"
        z.append(SAUM[(f // 5) % 3])
        x0, y0 = round(x) - 5, round(y) - 10
        for dy, zeile in enumerate(z):
            for dx, c in enumerate(zeile):
                if c == ".":
                    continue
                farbe = (246, 248, 255)
                if f >= F2[3][0]:                       # zuletzt alle Farben, sie laufen durch das Tuch
                    farbe = mischen((255, 255, 255), REGEN[(dy // 2 + f // 6) % 6], 0.75)
                elif f >= LICHT:
                    n = sum(f >= t for t, _, _, _ in F2) - 1
                    u = f - F2[n][0]
                    farbe = mischen((246, 248, 255), FARBEN[n][1], 0.8 if u < 20 else 0.35)
                bild.setze(x0 + dx, y0 + dy, (30, 24, 70) if c == "k" else farbe)
    if traurig:
        bild.setze(x - 3, y - 4 + (f % 9) // 4, (110, 190, 255))
    # die Zuschauer: erst mit dem Rücken zum Gespenst, dann drehen sie sich um
    um = f >= DREHEN
    klatscht = um and f > DREHEN + 8
    for n, (px, art) in enumerate(((33, maus), (43, hase), (54, kind))):
        h = huepft(f + 4 * n, 3, 9) if klatscht else (1 if any(0 <= f - t < 6 for t, _, _, _ in F1) else 0)
        if art is maus:
            maus(bild, px, 13 - h, f, links=um, schal=(255, 210, 70))
        elif art is hase:
            hase(bild, px, 13 - h, f, links=um, froh=klatscht, versatz=9)
        else:
            kind(bild, px, 13 - h, f, links=um, froh=klatscht, versatz=17)
        if not um and art is not maus:                  # von hinten: keine Augen zu sehen
            if art is hase:
                bild.rechteck(px - 2, 13 - h - 4, 4, 2, (246, 246, 255))
            else:
                bild.rechteck(px - 2, 13 - h - 4, 4, 1, (120, 70, 40))
                bild.rechteck(px - 2, 13 - h - 3, 4, 1, (120, 70, 40))
        if DREHEN <= f < DREHEN + 14:
            bild.rechteck(px, 1, 1, 2, (255, 215, 0))
            bild.setze(px, 4, (255, 215, 0))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 224)
