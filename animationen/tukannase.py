"""Der Hase frisst dem Schneemann die Möhrennase weg, der schaut traurig, da kuschelt sich ein frierender Tukan in seinen Kopf. Sein riesiger bunter Schnabel ist die prächtigste Nase der Welt, und als der Hase wieder knabbern will, klappert sie."""
import math

from szene import eff, szene
from _buehne import draussen, scheibe, weich
from _form import mal
from _pfad import pfad
from _stell import platzer, stell, weg, zu

NAME = "tukannase"
TITEL = "Die Tukannase"
MODELL = "Opus 5.6"

HIMMEL = (40, 74, 172)
WEISS, WEISS_D, KOHLE, HUT, BAND = (250, 252, 255), (176, 194, 236), (20, 18, 36), (120, 60, 190), (255, 210, 70)
SX, KY = 20, 5                                          # Mitte des Schneemanns, Zeile der Nase
# Tukan, Blick nach rechts: schwarzer Körper, gelbe Kehle, großer Schnabel
TUKAN = ["..kkk.......", ".kkwkoooooo.", ".kkygooooooo", ".kyyyyooooKK", "kkyyyk......", "kkkkkk......", ".kkkk.......", "..b.b......."]
TC = {"k": (26, 24, 52), "w": (120, 210, 255), "y": (255, 235, 110), "o": (255, 130, 30), "g": (90, 220, 90), "K": (200, 30, 40), "b": (110, 170, 230)}
FRISST, WEG, TRAURIG, TUKANDA, HUEPFT, STECKT, STRAHLT, KOMMT, KLAPPERT, FLIEHT, ENDE = 30, 56, 66, 78, 112, 132, 142, 164, 188, 200, 246
HASE = [(0, 72), (4, 72), (24, 33), (WEG, 33), (WEG + 18, 74), (KOMMT, 74), (KOMMT + 20, 37), (FLIEHT, 37), (FLIEHT + 14, 74)]


def hinten(bild, f, leer):
    draussen(bild, leer, himmel=HIMMEL)


def moehre(bild, x, y, lang):
    for k in range(lang):
        bild.rechteck(x + k, y - (1 if k < lang - 2 else 0), 1, 2 if k < lang - 2 else 1, (255, 130, 20))


def schneemann(bild, f):
    froh = f >= STRAHLT
    hoch = 1 if f >= FLIEHT and (f // 9) % 2 else 0
    scheibe(bild, SX - 1, 12, 5, WEISS)
    bild.rechteck(0, 14, 64, 1, (225, 232, 250))
    bild.rechteck(0, 15, 64, 1, (120, 136, 192))
    bild.rechteck(SX - 6, 14, 11, 1, WEISS_D)
    scheibe(bild, SX, 5 - hoch, 3.2, WEISS)
    bild.rechteck(SX - 3, 4 - hoch, 7, 3, WEISS)
    bild.rechteck(SX - 5, 1 - hoch, 11, 1, HUT)         # breiter Hut
    bild.rechteck(SX - 3, 0 - hoch, 7, 1, BAND)
    bild.rechteck(SX - 4, 8 - hoch, 7, 1, (235, 50, 60))
    bild.rechteck(SX - 5, 9 - hoch, 2, 2, (235, 50, 60))
    for y in (10, 12):
        bild.setze(SX + 1, y, KOHLE)
    ax = SX
    if zu(f, 52) or f >= FLIEHT and (f // 9) % 2:
        bild.rechteck(ax, 4 - hoch, 2, 1, WEISS_D)
    else:
        bild.rechteck(ax, 3 - hoch, 1, 2, KOHLE)
    if TRAURIG <= f < STECKT:                           # die Mundwinkel hängen, eine Träne rollt
        bild.rechteck(SX + 1, 7, 2, 1, KOHLE)
        u = (f - TRAURIG) % 22
        bild.rechteck(SX, 5 + u // 4, 1, 1, (70, 170, 255))
    elif froh:
        bild.rechteck(SX, 7 - hoch, 3, 1, (210, 40, 70))
    else:
        bild.rechteck(SX + 1, 7 - hoch, 2, 1, KOHLE)
    if f < FRISST:
        moehre(bild, SX + 4, KY, 6)
    elif f < WEG - 4:                                   # knabber, knabber
        n = 6 - round(6 * (f - FRISST) / (WEG - 4 - FRISST))
        if n > 0:
            moehre(bild, SX + 4, KY, n)
        for k in range(2):
            u = (f + 5 * k) % 10
            bild.setze(SX + 8 + k + u // 4, KY + 1 + u, (255, 130, 20))
    if WEG - 4 <= f < STECKT:                           # nur noch eine Kuhle
        bild.rechteck(SX + 3, KY - 1, 1, 2, WEISS_D)
    if f >= STECKT:                                     # der Schnabel als Nase
        p = weich(f, STECKT, STRAHLT)
        lang = 3 + round(8 * p)
        klappt = KLAPPERT <= f < FLIEHT and (f // 3) % 2 or f >= FLIEHT + 16 and (f // 6) % 6 == 0
        y = KY - hoch
        x0 = SX + 4
        o = 1 if klappt else 0
        for k in range(lang):
            spitze = k >= lang - 3
            farbe = TC["K"] if spitze else TC["g"] if k < 2 else TC["o"]
            bild.setze(x0 + k, y - 1 - o, None if k == lang - 1 else farbe)
            bild.setze(x0 + k, y - o, farbe if not klappt or k < lang else None)
            bild.setze(x0 + k, y + 1 + o, (255, 215, 70) if not spitze else TC["K"])
        if klappt:                                      # dazwischen ist es dunkel
            bild.rechteck(x0, y, lang - 3, 1, (120, 20, 50))
        bild.rechteck(SX + 3, y - 2, 1, 4, TC["k"])


def hase(bild, f):
    x, laeuft, links = weg(f, HASE)
    if x > 70:
        return
    if laeuft:
        stell(bild, "hase", x, 13 - round(2 * abs(math.sin(f * 0.45))), "satz" if (f // 4) % 2 else "geht", f // 4, links)
        return
    if f < WEG:
        stell(bild, "hase", x - (1 if f >= FRISST and (f // 4) % 2 else 0), 13, "maennchen", f // 6, True)
    elif f < KLAPPERT:                                  # er schnuppert an der neuen Nase
        stell(bild, "hase", x, 13, "maennchen", f // 6, True)
    else:                                               # und fällt vor Schreck fast um
        stell(bild, "hase", x + 1, 13 - round(4 * abs(math.sin((f - KLAPPERT) * math.pi / 12))), "maennchen", 0, True)


def tukan(bild, f):
    if not TUKANDA <= f < STECKT:
        return
    if f < HUEPFT:                                      # er kommt bibbernd angewatschelt
        p = weich(f, TUKANDA, TUKANDA + 22)
        x = 70 - 25 * p
        zittert = (f // 2) % 2 if p >= 1 else 0
        z = list(TUKAN)
        if zu(f, 30):
            z[1] = z[1].replace("w", "k", 1)
        mal(bild, x + zittert, 13 - (1 if p < 1 and (f // 4) % 2 else 0), z, TC, True)
    else:                                               # und flattert hinter den Kopf
        p = weich(f, HUEPFT, STECKT)
        x, y = pfad(p, [(0, 45, 13), (0.45, 30, 8), (1, SX - 2, 8)])
        mal(bild, x, y, TUKAN[:7], TC, p < 0.7)
        if (f // 2) % 2:
            bild.rechteck(round(x) - 1, round(y) - 6, 4, 2, (80, 80, 130))
        if p > 0.6:
            schneemann(bild, f)


def extra(bild, f, leer):
    schneemann(bild, f)
    hase(bild, f)
    tukan(bild, f)
    platzer(bild, f, STECKT, SX + 5, KY, (255, 225, 80), 7, 10)


bilder = szene("kammer", [], [eff("ausruf", WEG + 4, 10, 31, 1), eff("ausruf", STRAHLT + 2, 14, 38, 1), eff("herz", FLIEHT + 14, 28, 42, 4)], ende=ENDE, hinten=hinten, extra=extra)
