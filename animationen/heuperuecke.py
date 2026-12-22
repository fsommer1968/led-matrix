"""Das Kind in der Krippe weint, der Ochse brummt ihm etwas vor, das Schaf hüpft, nichts hilft. Da muss der Esel niesen, das Heu fliegt hoch und landet dem Ochsen als wilde Frisur auf dem Kopf, und das Kind lacht."""
import math

from szene import eff, szene
from _buehne import draussen, weich
from _form import mal
from _gestalten import wurf
from _stell import zu

NAME = "heuperuecke"
TITEL = "Die Heufrisur"
MODELL = "Opus 5.6"

HIMMEL = (18, 26, 98)
HEU, HEU_D, HOLZ, HAUT = (255, 215, 80), (225, 160, 40), (190, 112, 50), (250, 208, 172)
OCHSE = ["..w......w..", "..ww....ww..", "...bbbbbb...", "ffbbbbbbbbff", "..bbkbbkbb..", "..bbbbbbbb..", "..nnnnnnnn..", "..nxnnnnxn..", "...nnnnnn...", "..bbbbbbbb..", ".bbbbbbbbbb.", ".bbb....bbb."]
OC = {"b": (186, 106, 56), "w": (255, 248, 215), "k": (15, 10, 20), "f": (150, 80, 40), "n": (250, 205, 175), "x": (120, 60, 50)}
ESEL = ["..f.f.....", "..f.f.....", "..f.f.....", ".ffff.....", ".kfff.....", "nnffffffff", "nnffffffff", "...fffffff", "...ff...ff", "...ff...ff"]
EC = {"f": (160, 166, 192), "k": (15, 15, 25), "n": (240, 240, 245)}
SCHAF = [".wwww..", "wwwwwkk", "wwwwwka", "wwwwwkk", ".k..k.."]
SC = {"w": (250, 250, 250), "k": (96, 88, 120), "a": (255, 255, 255)}
FRISUR = ["h..h..h..h", ".hh.hh.hh.", "hhhhhhhhhh", "hhhhhhhhhh", "hh......hh"]
KX, OX = 34, 9                                          # Mitte der Krippe und des Ochsen
BRUMMT, HUEPFT, KITZELT, NIEST, LANDET, STILL, LACHT, ENDE = 20, 44, 74, 94, 114, 118, 128, 190


def hinten(bild, f, leer):
    draussen(bild, leer, himmel=HIMMEL)
    lacht = f >= LACHT
    dx = (f // 5) % 2 if lacht else 0                   # der Stern kichert mit
    x = KX + 11 + dx
    bild.rechteck(x - 1, 1, 3, 1, (255, 230, 90))
    bild.rechteck(x, 0, 1, 3, (255, 230, 90))


def ochse(bild, f):
    y = 13
    if BRUMMT <= f < HUEPFT:                            # er wiegt den Kopf und brummt
        y -= (f // 7) % 2
    elif f >= LACHT + 4:
        y -= 1 if (f // 8) % 2 else 0
    z = list(OCHSE)
    if zu(f, 50, 20):
        z[4] = z[4].replace("k", "f")
    mal(bild, OX, y, z, OC)
    if f >= LANDET:
        wackelt = (0, 1, 0, -1)[(f // 5) % 4] if f >= LACHT else 0
        bild.figur(OX - 5 + wackelt, y - 12, FRISUR, {"h": HEU, "d": HEU_D})
    if BRUMMT <= f < HUEPFT and (f // 7) % 2:
        bild.rechteck(OX - 1, y - 3, 3, 1, (120, 30, 40))


def schaf(bild, f):
    hoch = round(4 * abs(math.sin((f - HUEPFT) * math.pi / 11))) if HUEPFT <= f < KITZELT - 3 else round(2 * abs(math.sin(f * 0.25))) if f >= LACHT + 4 else 0
    mal(bild, 21, 13 - hoch, SCHAF, SC)


def krippe(bild, f):
    bild.rechteck(KX - 6, 10, 13, 1, HEU)
    bild.rechteck(KX - 6, 11, 13, 1, HOLZ)
    bild.rechteck(KX - 4, 12, 9, 1, HOLZ)
    bild.rechteck(KX - 5, 13, 2, 1, HOLZ)
    bild.rechteck(KX + 4, 13, 2, 1, HOLZ)
    lacht, weint = f >= LACHT, f < STILL
    y = 9 - (1 if lacht and (f // 6) % 2 else 0)
    if weint:
        y -= (f // 5) % 2 if f < NIEST else 0
    bild.rechteck(KX - 3, y - 4, 7, 4, HAUT)            # das Köpfchen
    bild.rechteck(KX - 2, y - 5, 5, 6, HAUT)
    bild.setze(KX, y - 5, (215, 140, 60))               # ein Löckchen
    bild.setze(KX + 1, y - 6, (215, 140, 60))
    bild.rechteck(KX - 5, 10, 11, 1, (150, 200, 255))   # in eine blaue Decke gewickelt
    bild.rechteck(KX - 4, 9, 2, 1, (150, 200, 255))
    bild.rechteck(KX + 3, 9, 2, 1, (150, 200, 255))
    auge = (50, 40, 80)
    if weint:
        bild.rechteck(KX - 2, y - 3, 2, 1, auge)
        bild.rechteck(KX + 1, y - 3, 2, 1, auge)
        bild.rechteck(KX - 1, y - 1, 3, 2, (190, 30, 60))
        for s in (-1, 1):                               # dicke Tränen spritzen nach links und rechts
            for k in range(2):
                u = (f + 7 * k) % 14
                bild.setze(KX + s * (3 + u * 0.35), y - 3 - u * 0.5 + u * u * 0.06, (120, 210, 255))
    elif not lacht:                                     # es schaut mit großen Augen
        bild.rechteck(KX - 2, y - 3, 1, 2, auge)
        bild.rechteck(KX + 2, y - 3, 1, 2, auge)
        bild.setze(KX, y, (190, 30, 60))
    else:
        for s in (-2, 2):
            bild.setze(KX + s, y - 3, auge)
        bild.rechteck(KX - 2, y - 1, 5, 1, (190, 30, 60))
        bild.rechteck(KX - 1, y, 3, 1, (255, 110, 120))
        for s in (-1, 1):                               # die Ärmchen wedeln
            bild.rechteck(KX + s * 5 - (s < 0), y - 1 - ((f // 5 + (s > 0)) % 2), 2, 1, HAUT)


def esel(bild, f):
    x, y = 53, 13
    if KITZELT <= f < NIEST:                            # es kitzelt, er holt tief Luft
        x += round(2 * weich(f, KITZELT + 8, NIEST - 2))
        y -= round(1 * weich(f, KITZELT + 8, NIEST - 2))
    elif NIEST <= f < NIEST + 8:
        x -= 2
    z = list(ESEL)
    if NIEST - 8 <= f < NIEST + 8 or zu(f, 46, 30):
        z[4] = z[4].replace("k", "n")
    if f >= LACHT + 4 and (f // 7) % 2:                 # er wackelt mit den Ohren
        z[0], z[1] = ".f...f....", "..f.f....."
    mal(bild, x, y, z, EC)


def heu(bild, f):
    """Der Heuhaufen vor dem Esel und sein Flug hinüber auf den Ochsen."""
    if f < NIEST:
        bild.rechteck(43, 13, 6, 1, HEU)
        bild.rechteck(44, 12, 4, 1, HEU)
        bild.rechteck(45, 11, 2, 1, HEU)
        bild.setze(44, 13, HEU_D)
        bild.setze(47, 12, HEU_D)
        if KITZELT <= f:                                # ein Halm kitzelt ihn an der Nase
            bild.setze(47, 10 - (f // 4) % 2, HEU)
            bild.setze(47, 9, HEU)
    elif f < LANDET:
        p = (f - NIEST) / (LANDET - NIEST)
        x, y = wurf(p, 45, 11, OX, 3, 5)
        bild.figur(round(x) - 5, round(y) - 2, FRISUR[1:4], {"h": HEU, "d": HEU_D})
        for k in range(4):                              # ein paar Halme fliegen hinterher
            q = max(0, p - 0.08 * (k + 1))
            hx, hy = wurf(q, 45, 11, OX + 4 * k, 5, 6)
            bild.setze(hx, hy + k % 2, HEU)


def extra(bild, f, leer):
    ochse(bild, f)
    schaf(bild, f)
    esel(bild, f)
    krippe(bild, f)
    heu(bild, f)
    if NIEST <= f < NIEST + 8:                          # hatschi
        for k in range(3):
            bild.rechteck(41 - 3 * k - (f - NIEST), 7 + 2 * k - 2, 2, 1, (235, 245, 255))


bilder = szene("kammer", [], [eff("note", BRUMMT + 2, 20, 20, 3), eff("ausruf", LANDET + 2, 12, 21, 2), eff("herz", LACHT + 6, 30, 24, 4), eff("herz", LACHT + 36, 30, 43, 7)], ende=ENDE, hinten=hinten, extra=extra)
