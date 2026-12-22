"""Der Stern über dem Stall scheint so hell, dass das Kind in der Krippe nicht einschlafen kann. Da legt der Esel sein langes Ohr wie einen Vorhang davor, und im Schatten fallen dem Kind die Augen zu."""
import math

from szene import eff, schnarchen, szene
from _buehne import weich

NAME = "eselsohren"
TITEL = "Der Ohrenvorhang"
MODELL = "Opus 5.6"

WAND, LICHT, BODEN, BODEN_D = (34, 28, 92), (120, 110, 170), (200, 150, 80), (140, 95, 60)
STERN, STERN_H = (255, 215, 50), (255, 250, 190)
HOLZ, HOLZ_D, HEU, DECKE, DECKE_H = (150, 85, 45), (100, 52, 30), (255, 215, 90), (70, 150, 240), (150, 205, 255)
HAUT, WANGE, AUGE, MUND = (250, 210, 175), (255, 150, 140), (40, 26, 60), (170, 40, 60)
E = {"g": (150, 152, 185), "d": (112, 112, 150), "m": (225, 222, 240), "n": (90, 80, 110), "h": (80, 76, 120)}
KOPF = ["...ghhg...", "..gghhgg..", ".gggggggg.", "gggggggggg", "gggggggggg", "gggggggggg", ".gggggggg.", ".mmmmmmmm.", "mmmmmmmmmm", "mnnmmmmnnm", "mmmmmmmmmm", ".mmmmmmmm."]
SX, KX, EX, EY = 13, 4, 34, 4                           # Sternmitte, Krippe links, Eselskopf links oben
QUENGELT, MERKT, HEBT, DRUEBER, MUEDE, SCHLAEFT, ENDE = 10, 44, 58, 82, 92, 108, 196


def ohr_offen(f):
    """0 = das Ohr hängt, 1 = es liegt als Vorhang über der Krippe."""
    return weich(f, HEBT, DRUEBER)


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, WAND)
        b.rechteck(0, 14, 64, 1, BODEN)
        b.rechteck(0, 15, 64, 1, BODEN_D)
    unten = 14 if ohr_offen(f) < 0.8 else 5             # so weit reicht das Licht
    for y in range(3, unten):
        halb = 2 + (y - 3) // 2 * 1.6
        bild.rechteck(round(SX - halb), y, round(2 * halb) + 1, 1, LICHT)


def stern(bild, f):
    y, c = 1, STERN
    for dy, (a, b) in enumerate(((0, 0), (-3, 3), (-2, 2), (-2, 2), )):
        bild.rechteck(SX + a, y - 1 + dy, b - a + 1, 1, c)
    bild.setze(SX - 3, y + 3, c)
    bild.setze(SX + 3, y + 3, c)
    bild.rechteck(SX - 1, y, 3, 2, STERN_H)
    if f < DRUEBER and (f // 6) % 2:                    # er strahlt mit aller Kraft
        for dx, dy in ((-5, 0), (5, 0), (-5, 3), (5, 3)):
            bild.setze(SX + dx, y + dy, STERN_H)


def krippe(bild, f):
    schatten = ohr_offen(f) >= 0.8
    wach = f < SCHLAEFT
    unruhig = QUENGELT < f < DRUEBER and (f // 5) % 2
    bild.rechteck(KX, 9, 20, 2, HEU)                    # Heu
    bild.rechteck(KX + 9, 7 + (0 if f < SCHLAEFT or (f // 16) % 2 else 1), 9, 4, DECKE)
    bild.rechteck(KX + 9, 7 + (0 if f < SCHLAEFT or (f // 16) % 2 else 1), 9, 1, DECKE_H)
    x, y = KX + 2, 5 + (1 if schatten else 0) - (1 if unruhig else 0)
    y = max(5, y)
    bild.rechteck(x + 1, y, 6, 1, HAUT)
    bild.rechteck(x, y + 1, 8, 4, HAUT)
    bild.rechteck(x + 3, y - 1, 2, 1, (230, 170, 70))
    lider = SCHLAEFT > f >= MUEDE and (f // 6) % 2
    for ax in (x + 1, x + 5):
        if not wach or lider:
            bild.rechteck(ax, y + 2, 2, 1, AUGE)
        elif f < DRUEBER and f > QUENGELT and (f // 9) % 3 == 2:   # geblendet kneift es die Augen zu
            bild.rechteck(ax, y + 1, 2, 1, AUGE)
        else:
            bild.rechteck(ax, y + 1, 2, 2, AUGE)
            bild.setze(ax, y + 1, (255, 255, 255))
    bild.setze(x, y + 3, WANGE)
    bild.setze(x + 7, y + 3, WANGE)
    if QUENGELT < f < DRUEBER:
        bild.rechteck(x + 3, y + 3, 2, 2 if unruhig else 1, MUND)
    else:
        bild.rechteck(x + 3, y + 3, 2, 1, MUND)
    bild.rechteck(KX - 1, 11, 22, 1, HOLZ)              # der Trog
    bild.rechteck(KX, 12, 20, 1, HOLZ_D)
    bild.rechteck(KX + 1, 13, 2, 1, HOLZ)
    bild.rechteck(KX + 17, 13, 2, 1, HOLZ)


def ohr(bild, x0, y0, winkel, lang, spiegel=1):
    """Ein langes Ohr vom Ansatz aus; winkel in Grad, 0 = waagerecht nach außen, 90 = nach unten."""
    w = math.radians(winkel)
    for k in range(lang * 2):
        d = k / 2
        x = x0 - spiegel * d * math.cos(w)
        y = y0 + d * math.sin(w)
        dick = 3 if winkel >= 45 and 3 < d < lang - 3 else 2
        bild.rechteck(round(x), round(y), 1 if winkel < 45 else dick, dick if winkel < 45 else 1, E["g"])
    for k in range(6, (lang - 4) * 2):
        d = k / 2
        bild.setze(round(x0 - spiegel * d * math.cos(w)) + (1 if winkel >= 45 else 0), round(y0 + d * math.sin(w)) + (1 if winkel < 45 else 0), (255, 165, 190))


def esel(bild, f):
    nickt = 1 if f >= SCHLAEFT + 20 and (f // 24) % 2 else 0
    y = EY + nickt
    bild.rechteck(EX + 8, 8, 17, 5, E["d"])             # der Leib
    for x in (EX + 11, EX + 21):
        bild.rechteck(x, 12, 3, 2, E["d"])
    bild.rechteck(EX + 25, 9, 1, 3, E["h"])
    ohr(bild, EX + 8, y + 1, -28, 9, -1)                # das rechte Ohr steht wie immer zur Seite
    p = ohr_offen(f)
    bild.figur(EX, y, KOPF[:16 - y], E)
    ohr(bild, EX, y + (2 if p < 0.5 else 0), 82 - 82 * p, 10 + round(20 * p), 1)
    schlaeft = f >= SCHLAEFT + 24
    zwinkert = f % 60 in (28, 29, 30)
    for k, ax in enumerate((EX + 1, EX + 7)):
        if schlaeft or zwinkert:
            bild.rechteck(ax, y + 5, 2, 1, AUGE)
        else:
            bild.rechteck(ax, y + 4, 2, 2, (255, 255, 255))
            hoch = MERKT <= f < HEBT
            bild.setze(ax + (0 if f > 24 else 1), y + (4 if hoch else 5), AUGE)


def extra(bild, f, leer):
    stern(bild, f)
    krippe(bild, f)
    esel(bild, f)
    if f >= SCHLAEFT + 6:
        schnarchen(bild, f, 26, 9, (190, 200, 255))


bilder = szene("kammer", [], [eff("ausruf", MERKT, 16, 32, 0), eff("herz", SCHLAEFT + 28, 26, 54, 4)], ende=ENDE, hinten=hinten, extra=extra)
