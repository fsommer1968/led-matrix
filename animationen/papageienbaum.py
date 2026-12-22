"""Die Maus findet nur einen kahlen Baum ohne ein einziges Blatt und schaut traurig hinauf, da landet ein Schwarm grüner Papageien auf allen Zweigen. Dicht und grün sieht er nun aus wie ein Christbaum, und zuletzt setzt sich ein goldgelber Vogel als Stern auf die Spitze."""
import math

from szene import eff, szene
from _buehne import draussen, huepft
from _form import mal, strich
from _gestalten import maus
from _raffen import gerafft
from _stell import zu

NAME = "papageienbaum"
TITEL = "Der Papageienbaum"
MODELL = "Opus 5.6"

HIMMEL = (40, 62, 150)
HOLZ, HOLZ_H = (196, 140, 96), (228, 180, 130)
BX = 40                                                 # Stamm
SITZT = ["..gg.", ".gkgr", "ggggr", "gjgg.", "ggg.."]
OBEN = ["b...b", "bg.gb", ".gggk", "..ggr"]
UNTEN = ["..gkr", "ggggr", "bg.g.", "b..b."]
PF = {"g": (40, 200, 80), "j": (150, 240, 90), "k": (20, 14, 30), "r": (255, 60, 60), "b": (90, 230, 200)}
PF2 = {**PF, "g": (0, 150, 80), "j": (90, 210, 90)}
GOLD = {"g": (255, 215, 50), "j": (255, 245, 150), "k": (40, 20, 30), "r": (255, 120, 30), "b": (255, 240, 130)}
# Plätze im Baum (Mitte, Zeile der Füße), von unten nach oben, und die Seite, von der der Vogel kommt
PLAETZE = ((30, 12), (50, 12), (36, 12), (44, 12), (33, 9), (47, 9), (40, 9), (36, 6), (44, 6), (40, 6))
DUNKLER = (0, 0, 1, 1, 1, 1, 0, 0, 0, 1)                # abwechselnd dunkleres Grün, so bleibt jeder Vogel erkennbar
ANFANG, TAKT, FLUG, GOLD_T, FERTIG, ENDE = 58, 9, 26, 166, 192, 254
SPITZE = (40, 4)


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL)
    for b in (bild, leer):                              # der kahle Baum
        b.rechteck(BX - 1, 4, 2, 10, HOLZ)
        for s in (-1, 1):
            strich(b, [(BX, 11), (BX + s * 6, 10), (BX + s * 12, 8)], HOLZ)
            strich(b, [(BX, 8), (BX + s * 5, 6), (BX + s * 9, 4)], HOLZ)
            strich(b, [(BX, 5), (BX + s * 4, 2)], HOLZ)
            b.setze(BX + s * 9, 7, HOLZ)
            b.setze(BX + s * 9, 6, HOLZ)
        b.rechteck(BX, 2, 1, 3, HOLZ_H)
        b.rechteck(BX, 5, 1, 9, HOLZ_H)


def vogel(bild, x, y, f, farben, links, fliegt, versatz=0):
    if fliegt:
        mal(bild, x, y, OBEN if (f // 3 + versatz) % 2 else UNTEN, farben, links)
        return
    z = list(SITZT)
    if zu(f, 44, 6 + 3 * versatz):
        z[1] = ".gggr"
    mal(bild, x, y, z, farben, links)


def extra(bild, f, leer):
    fertig = f >= FERTIG
    # erst fliegt der Schwarm heran, dann sitzt einer nach dem anderen
    for n in range(len(PLAETZE)):
        zx, zy = PLAETZE[n]
        t = ANFANG + n * TAKT
        links = zx > BX
        if t <= f < t + FLUG:
            p = (f - t) / FLUG
            von = 70 if zx >= BX else -6
            q = 1 - (1 - p) ** 1.5
            vogel(bild, von + (zx - von) * q, zy - 11 * (1 - q) + 1.5 * math.sin(p * 9) * (1 - p), f, PF2 if DUNKLER[n] else PF, von > zx, True, n)
    for n in sorted(range(len(PLAETZE)), key=lambda k: PLAETZE[k][1]):
        zx, zy = PLAETZE[n]
        t = ANFANG + n * TAKT + FLUG
        if f >= t:
            hopp = 1 if t <= f < t + 4 or fertig and (f // 8 + n) % 4 == 0 else 0
            vogel(bild, zx, zy - hopp, f, PF2 if DUNKLER[n] else PF, zx > BX or zx == BX and n % 2, False, n)
    # der goldene Vogel ist der Stern
    if GOLD_T <= f:
        p = min(1, (f - GOLD_T) / (FERTIG - GOLD_T))
        q = 1 - (1 - p) ** 1.6
        x = -6 + (SPITZE[0] + 6) * q
        y = 3 + (SPITZE[1] - 3) * q + 1.5 * math.sin(p * 10) * (1 - p)
        vogel(bild, x, y, f, GOLD, False, p < 1)
        if fertig and (f // 7) % 2:                     # er funkelt
            for dx, dy in ((-5, 0), (5, 0), (-4, 3), (4, 3)):
                bild.setze(SPITZE[0] + dx, 1 + dy, (255, 250, 200))
    # die Maus mit ihrer einzigen Kugel
    mx = -4 + 20 * min(1, f / 26)
    froh = fertig
    if f < 26:
        mx = -4 + 20 * f / 26
    hopp = huepft(f, 3, 8) if froh else (1 if f < 26 and (f // 4) % 2 else 0)
    maus(bild, mx, 13 - hopp, f, zu_=38 < f < 54)
    if 36 < f < 56:                                     # eine Träne
        bild.setze(mx + 2, 11 + (f % 9) // 4, (150, 220, 255))


bilder = gerafft(szene("kammer", [], [eff("frage", 28, 14, 16, 2), eff("ausruf", ANFANG + 14, 16, 16, 1), eff("herz", FERTIG + 12, 26, 22, 4)], ende=ENDE, hinten=hinten, extra=extra), 236)
