"""Der Weihnachtsmann steht mit einem winzigen Päckchen vor dem Mauseloch und passt nicht hinein. Drinnen schläft die Maus in ihrem Bettchen neben dem kleinen Christbaum, da kommt eine riesige Hand im weißen Handschuh durch die Tür, stellt ganz vorsichtig das Päckchen ab und winkt noch einmal."""
from szene import szene
from basis import Bild
from _beiwerk import frage, herz
from _buehne import weich
from _figurinen import paket
from _form import mal
from _gestalten import huepft, maus
from _kabinett import wenig_farben
from _raffen import gerafft
from _requisiten import santa
from _sammelsurium import iris
from _spielkiste import baeumchen
from _zutaten import zett

NAME = "mauseloch"
TITEL = "Bescherung im Mauseloch"
MODELL = "Opus 5.6"

WAND, LEISTE, BODEN, BODEN_D = (40, 92, 112), (232, 214, 190), (206, 128, 76), (134, 80, 60)
INNEN, INNEN_B = (92, 40, 60), (166, 96, 62)
LOCH = 46
HIN, KNIET, BLENDE, HAND, DA, LOS, WEG, WINKT, FORT, WACH, BEI, ENDE = 0, 40, 66, 92, 118, 128, 146, 158, 184, 188, 208, 254
ARM = ["...rrrrrrrrrrrrrrrrrrrrrrrrrrwwggg...", "...rrrrrrrrrrrrrrrrrrrrrrrrrrwwgggggg", "...rrrrrrrrrrrrrrrrrrrrrrrrrrwwggggdd", "...rrrrrrrrrrrrrrrrrrrrrrrrrrwwgggggg", "...rrrrrrrrrrrrrrrrrrrrrrrrrrwwggg..."]
ARMF = {"r": (232, 40, 60), "w": (255, 226, 226), "g": (255, 255, 255), "d": (190, 200, 236)}


def draussen(b, f):
    """Die große Stube mit dem Mauseloch in der Wand."""
    b.rechteck(0, 0, 64, 14, WAND)
    b.rechteck(0, 12, 64, 2, LEISTE)
    b.rechteck(0, 14, 64, 1, BODEN)
    b.rechteck(0, 15, 64, 1, BODEN_D)
    b.rechteck(LOCH - 3, 8, 7, 6, LEISTE)               # das Mauseloch
    b.rechteck(LOCH - 2, 7, 5, 1, LEISTE)
    b.rechteck(LOCH - 2, 9, 5, 5, (255, 190, 90))
    b.rechteck(LOCH - 1, 8, 3, 1, (255, 190, 90))


def drinnen(b, f):
    """Die Mäusewohnung; links die Tür nach draußen."""
    b.rechteck(0, 0, 64, 14, INNEN)
    b.rechteck(0, 14, 64, 1, INNEN_B)
    b.rechteck(0, 15, 64, 1, (110, 60, 50))
    b.rechteck(0, 2, 10, 12, LEISTE)
    b.rechteck(0, 1, 8, 1, LEISTE)
    b.rechteck(0, 4, 8, 10, WAND)
    b.rechteck(0, 3, 6, 1, WAND)


def bett(b, f, leerer):
    x = 42
    b.rechteck(x - 9, 11, 19, 2, (120, 170, 255))
    b.rechteck(x - 9, 13, 1, 1, (255, 214, 120))
    b.rechteck(x + 9, 6, 1, 8, (255, 214, 120))
    b.rechteck(x - 10, 9, 1, 5, (255, 214, 120))
    b.rechteck(x + 3, 9, 6, 2, (255, 255, 255))         # Kissen
    if leerer:
        b.rechteck(x - 9, 10, 9, 1, (120, 170, 255))
        return
    atem = (f // 14) % 2
    b.rechteck(x - 8, 9 - atem, 10, 3 + atem, (120, 170, 255))
    b.rechteck(x - 8, 10, 10, 1, (190, 214, 255))
    # der Kopf auf dem Kissen
    for k, z in enumerate((".aa.", "bbbb", "bkbb")):
        for q, c in enumerate(z):
            if c != ".":
                b.setze(x + 3 + q, 7 + k, {"a": (255, 120, 160), "b": (196, 200, 226), "k": (60, 50, 90)}[c])


def armort(f):
    """Spalte der Fingerspitzen."""
    if f < WINKT:
        return -3 + 23 * weich(f, HAND, DA) - 23 * weich(f, LOS, WEG)
    return -3 + 14 * weich(f, WINKT, WINKT + 8) - 14 * weich(f, FORT - 8, FORT)


def szene_aussen(b, f):
    draussen(b, f)
    x = -6 + 38 * weich(f, HIN, KNIET - 6)
    geht = 2 < f < KNIET - 8
    santa(b, x, 13, f, geht=geht)
    if f < KNIET + 6:
        paket(b, x + 5, 10, 3, 3, (90, 200, 255), (255, 240, 120))
    else:
        paket(b, x + 5, 10 + 2 * weich(f, KNIET + 6, KNIET + 16), 3, 3, (90, 200, 255), (255, 240, 120))
    if KNIET + 2 <= f < BLENDE + 4:
        frage(b, x + 8, 1)


def szene_innen(b, f):
    drinnen(b, f)
    baeumchen(b, 58, 13, f, licht=True)
    schlaeft = f < WACH
    bett(b, f, not schlaeft)
    if schlaeft:
        zett(b, f, 36, 4, (220, 190, 250))
    # das Päckchen
    spitze = armort(f)
    if f >= HAND:
        if f < LOS:
            paket(b, spitze + 1, 12 + (1 if f >= DA else 0), 4, 4, (90, 200, 255), (255, 240, 120))
        else:
            paket(b, 21, 13, 4, 4, (90, 200, 255), (255, 240, 120))
    # Arm und Hand
    if HAND <= f < WEG:
        mal(b, spitze - 17.5, 13 if f >= DA else 12, ARM, ARMF)
    elif WINKT <= f < FORT:                             # die offene Hand winkt
        w = 1 if (f // 6) % 2 else -1
        x = round(spitze) + 1
        b.rechteck(0, 10, x + 6, 4, ARMF["r"])          # der Arm liegt auf dem Boden, die Hand zeigt nach oben
        b.rechteck(x, 9, 6, 1, ARMF["w"])
        b.rechteck(x + 1, 8, 4, 1, ARMF["g"])
        b.rechteck(x + (w > 0), 4, 5, 4, ARMF["g"])
        b.rechteck(x + 1 + w, 3, 4, 1, ARMF["g"])
        b.rechteck(x - 1, 6, 3, 2, ARMF["g"])           # Daumen
        b.rechteck(x + 2 + (w > 0), 3, 1, 3, ARMF["d"])   # zwischen den Fingern
        b.rechteck(x + 4 + (w > 0) - (w < 0), 3, 1, 3, ARMF["d"])


def extra(bild, f, leer):
    if f < BLENDE + 14:
        szene_aussen(bild, f)
    if f >= BLENDE:
        neu = Bild()
        szene_innen(neu, f)
        if f >= WACH:                                   # die Maus findet ihr Geschenk
            x = 35 - 8 * weich(f, WACH + 4, BEI)
            hoch = huepft(f, 2, 12) if f >= BEI + 6 else (f // 3) % 2 if f < BEI else 0
            maus(neu, x, (11 if f < WACH + 6 else 13) - hoch, f, links=True)
            if f >= BEI + 6:
                herz(neu, 21, 3 + (f // 10) % 2)
        if f < BLENDE + 3:
            pass
        elif f < BLENDE + 14:
            iris(bild, neu, LOCH, 11, 60 * weich(f, BLENDE, BLENDE + 14))
        else:
            bild.px = [list(z) for z in neu.px]
    for z in leer.px:
        for x in range(64):
            z[x] = (24, 24, 48)


bilder = wenig_farben(gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 200), 24)
