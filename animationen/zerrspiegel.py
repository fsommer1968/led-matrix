"""Auf dem Silvestermarkt stehen drei Zerrspiegel, im ersten ist der Kater dünn und lang, im zweiten dick und breit. Vor dem dritten steht die Maus, und ihr Spiegelbild ist so riesig, dass der Kater die Flucht ergreift."""
import math

from szene import eff, gestalt, szene
from _buehne import huepft, weich
from _form import mal
from _gestalten import maus
from _raffen import gerafft
from _stell import zimmer, zu
from _strahlen import strahlen

NAME = "zerrspiegel"
TITEL = "Der Zerrspiegel"
MODELL = "Opus 5.6"

NACHT = (18, 22, 88)
RAHMEN = ((255, 90, 100), (90, 220, 130), (255, 205, 70))
GLAS, GLAS_H = (150, 205, 240), (225, 245, 255)
KF = {"a": (255, 125, 20), "b": (20, 14, 34), "c": (255, 225, 190), "p": (255, 150, 170)}
SITZT = gestalt("kater", "sitzt")[0]
GEHT = [gestalt("kater", "geht", k)[0] for k in (0, 1)]
RENNT = [gestalt("kater", "rennt", k)[0] for k in (0, 1)]
BUCKEL = gestalt("kater", "buckel")[0]
# die drei Spiegelbilder
DUENN = ["a...a.", "aaaaa.", "abaab.", "aapaa.", ".aaa..", ".aca..", ".aca..", ".aca.a", ".aca.a", ".aca.a", ".aaaaa", ".a.a.."]
DICK = [".aa......aa.", ".aaaaaaaaaa.", "aabbaaaabbaa", "aaaaappaaaaa", "aaaacccaaaaa", "aaaccccccaaa", "aaaccccccaaa", ".aaa....aaa."]
RIESE = [".pp........pp.", "pppp......pppp", "ppppbbbbbbpppp", ".ppbbbbbbbbpp.", "..bbkkbbkkbb..", "..bbkkbbkkbb..", ".bbbbbbbbbbbb.", ".bbbbbppbbbbb.", ".bbkbbbbbbkbb.", "..bbkkwwkkbb..", "..bbbbwwbbbb..", "...bbbbbbbb..."]
RF = {"p": (255, 120, 160), "b": (196, 198, 220), "k": (20, 14, 34), "w": (255, 255, 255)}
SX, SB = (2, 25, 48), 14                                # linke Kanten und Breite der Spiegel
S1, V1, S2, V2, S3, SIEHT, FLUCHT, WEG, ENDE = 24, 62, 78, 116, 134, 146, 164, 190, 254


def hinten(bild, f, leer):
    zimmer(bild, leer, NACHT, boden=(226, 232, 250), dunkel=(122, 138, 194))


def spiegel(bild, n, f):
    x = SX[n]
    bild.rechteck(x, 0, SB, 14, RAHMEN[n])
    bild.rechteck(x + 1, 1, SB - 2, 12, GLAS)
    bild.setze(x + 2, 2, GLAS_H)
    bild.setze(x + 3, 2, GLAS_H)
    bild.setze(x + 2, 3, GLAS_H)


def im_glas(bild, n, zeilen, farben, dx=0):
    """Spiegelbild, auf das Glas des n-ten Spiegels beschnitten."""
    b, x0 = max(map(len, zeilen)), SX[n]
    for y, z in enumerate(zeilen):
        for k, c in enumerate(z):
            px = x0 + SB // 2 - b // 2 + k + dx
            if c != "." and x0 < px < x0 + SB - 1:
                bild.setze(px, 13 - len(zeilen) + y, farben[c])


def extra(bild, f, leer):
    for n in range(3):
        spiegel(bild, n, f)
    # Spiegelbild 1: lang und dünn; 2: breit und dick
    nickt = 1 if (f // 10) % 2 else 0
    if S1 - 6 <= f < V1 + 6:
        im_glas(bild, 0, DUENN, KF, dx=nickt)
    if S2 - 6 <= f < V2 + 6:
        z = list(DICK)
        if zu(f, 30, 12):
            z[2] = "aaaaaaaaaaaa"
        im_glas(bild, 1, z, KF, dx=nickt)
    # die Maus steht vor dem dritten, das Spiegelbild wird riesig
    mx = 70 - 7.5 * weich(f, V2 - 4, S3)
    if f >= S3 - 8:
        z = list(RIESE)
        if f >= WEG + 8 and (f // 12) % 2 or zu(f, 46, 40):
            z[4] = "..bbbbbbbbbb.."
        if SIEHT <= f < WEG:                           # bleckt die Zähne
            z[8] = ".bbkkkkkkkkbb."
            z[9] = "..bbkwwwwkbb.."
        im_glas(bild, 2, z, RF, dx=0)
    # der Kater
    if f < S1:
        x, z, links, y = -8 + 30 * weich(f, 0, S1), GEHT[(f // 4) % 2], False, 13
    elif f < V1:
        x, z, links, y = 21.5, SITZT, True, 13
    elif f < S2:                                        # geht am zweiten Spiegel vorbei
        x, z, links, y = 21.5 + 22.5 * weich(f, V1, S2), GEHT[(f // 4) % 2], False, 13
    elif f < V2:
        x, z, links, y = 44, SITZT, True, 13
    elif f < SIEHT:                                     # dreht sich zum dritten um
        x, z, links, y = 44, SITZT, False, 13
    elif f < FLUCHT:                                    # Buckel, er zittert
        x, z, links, y = 42 + (f // 2) % 2, BUCKEL, False, 13 - round(2 * math.sin(math.pi * min(1, (f - SIEHT) / 8)))
    else:
        x, z, links, y = 42 - 56 * min(1, (f - FLUCHT) / (WEG - FLUCHT)), RENNT[(f // 3) % 2], True, 13 - (f // 3) % 2
    if f < WEG:
        z = list(z)
        if zu(f, 44, 34):
            z[2] = z[2].replace("b", "a")
        mal(bild, x, y, z, KF, links=links)
    # die Maus freut sich über ihr Spiegelbild
    if f >= V2 - 4:
        hopp = huepft(f, 2, 8) if f > WEG + 10 else 0
        maus(bild, max(mx, 61), 13 - hopp, f, links=True)
    # Feuerwerk zum Schluss über dem freien Platz
    for t, x, y, c in ((0, 21, 4, 0), (16, 43, 4, 1), (30, 21, 5, 2)):
        strahlen(bild, f, WEG + 6 + t, x, y, (((255, 215, 70), (255, 80, 120)), ((120, 235, 255), (255, 215, 70)), ((140, 240, 140), (255, 240, 200)))[c], 4, None, 24)


bilder = gerafft(szene("kammer", [], [eff("frage", S1 + 10, 18, 21, 1), eff("ausruf", SIEHT, 14, 43, 0), eff("herz", WEG + 30, 24, 43, 12)], ende=ENDE, hinten=hinten, extra=extra), 226)
