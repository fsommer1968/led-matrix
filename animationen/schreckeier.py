"""Bei jedem Knall legt die Henne vor Schreck ein Ei in der Farbe der Rakete, und der Haufen unter ihr wächst, bis sie ganz oben sitzt. Beim letzten Knall springen alle Eier auf, und lauter bunte Küken jubeln."""
import math

from szene import eff, szene
from _buehne import draussen
from _stell import bluete, platzer, zu

NAME = "schreckeier"
TITEL = "Die Schreckeier"
MODELL = "Opus 5.6"

HIMMEL, NEST, NEST_H = (18, 28, 100), (190, 130, 50), (235, 190, 90)
C = {"w": (255, 255, 255), "g": (215, 222, 245), "r": (240, 30, 50), "o": (255, 160, 0), "k": (10, 10, 20)}
HENNE = ["......rr..", "......www.", "......wkwo", "w.....wwwr", "ww...wwww.", "wwwwwwwww.", ".wwgggwww.", "..wwwwww.."]
SCHRECK = ["......rrr.", ".....rwww.", "......wkwo", "w.w...wwwo", "wwwwwwwwr.", ".wwwwwwww.", "w.wwwwww.w", "..wwwwww.."]
FARBEN = [(255, 70, 90), (255, 210, 50), (80, 220, 110), (80, 170, 255), (255, 110, 220), (255, 140, 40), (170, 110, 255)]
EI = [".eee.", "eheee", "eeeee", "eeeee", ".eee."]
KUEKEN = [".ee..", "ekeo.", "eee..", "eeee.", ".e.e."]
MX = 32
# Plätze der Eier (linke Kante, oberste Zeile): vier unten, drei darauf
PLAETZE = [(27, 9), (32, 9), (22, 9), (37, 9), (30, 5), (25, 5), (35, 5)]
KNALLE = [14, 36, 56, 74, 90, 104, 116]
LETZTER, AUF, FREUT, ENDE = 146, 154, 166, 228
SEITEN = [8, 56, 10, 54, 7, 57, 9]


def hinten(bild, f, leer):
    draussen(bild, leer, himmel=HIMMEL)


def standhoehe(f):
    """Zeile der Hühnerfüße: Der Haufen hebt die Henne hoch."""
    n = sum(f >= t + 8 for t in KNALLE)
    return 14 if n == 0 else 9 if n < 5 else 8


def nest(bild):
    bild.rechteck(20, 13, 24, 1, NEST)
    for x in (19, 23, 28, 35, 41, 44):
        bild.setze(x, 12 if x in (19, 44) else 13, NEST_H)


def eier(bild, f):
    for n, (x, y) in enumerate(PLAETZE):
        if f >= KNALLE[n] + 6 and f < AUF:
            w = (f // 2 + n) % 2 if f >= LETZTER else 0  # jetzt rumort es darin
            bild.figur(x + w, y, EI, {"e": FARBEN[n], "h": (255, 255, 255)})
            if f >= LETZTER + 3:                        # Risse
                for dx, dy in ((1, 2), (2, 1), (3, 2)):
                    bild.setze(x + w + dx, y + dy, (255, 255, 255))


def henne(bild, f):
    if f < AUF:
        fuss = standhoehe(f)
        hoch, z = 0, HENNE
        for t in [*KNALLE, LETZTER]:
            u = f - t
            if 0 <= u < 10:                             # huch! sie fährt hoch und die Flügel auseinander
                hoch, z = round(4 * math.sin(math.pi * u / 10)), SCHRECK
        y = fuss - 8 - hoch
        x = MX - 5
        links = (f // 30) % 2 == 1
    else:                                               # der Haufen ist weg, sie plumpst hinunter
        p = min(1, (f - AUF) / 8)
        y = round(6 * p * p)
        x, z, links = MX - 5, SCHRECK if f < AUF + 16 else HENNE, False
        if f >= FREUT + 6:
            links = (f // 24) % 2 == 1
    y = max(0, y)
    bild.figur(x, y, z, C, spiegeln=links)
    if zu(f, 40) and z is HENNE:
        bild.setze(x + (7 if not links else 2), y + 2, C["w"])


def kueken(bild, f):
    if f < AUF:
        return
    ziele = [22, 38, 13, 46, 54, 5, 60]
    for n, (x, y) in enumerate(PLAETZE):
        p = min(1, (f - AUF) / 12)
        zx = ziele[n] - 2
        if zx > 59:
            zx = 59
        xx = x + (zx - x) * p
        yy = y + (9 - y) * p - 18 * p * (1 - p)
        if f >= FREUT:
            yy = 9 - round(2 * abs(math.sin((f + 5 * n) * 0.28)))
        bild.figur(round(xx), round(yy), KUEKEN, {"e": FARBEN[n], "k": C["k"], "o": C["o"]}, spiegeln=zx > MX)
    for n, (x, y) in enumerate(PLAETZE):
        platzer(bild, f, AUF, x + 2, y + 2, FARBEN[n], 6, 8)


def extra(bild, f, leer):
    for n, t in enumerate(KNALLE):
        bluete(bild, f, t, SEITEN[n], 5, FARBEN[n], HIMMEL, 5)
        if -9 <= f - t < 0:                             # die Rakete steigt
            y = 13 + (f - t + 9) * -0.9
            bild.setze(SEITEN[n], y, (255, 255, 255))
            bild.setze(SEITEN[n], y + 1, (255, 180, 60))
    for k, (x, c) in enumerate(((10, 1), (54, 3), (32, 0))):
        if k < 2:
            bluete(bild, f, LETZTER + 2 * k, x, 6, FARBEN[c], HIMMEL, 6)
    for k, (t, x, c) in enumerate(((FREUT + 4, 10, 2), (FREUT + 16, 54, 4), (FREUT + 28, 12, 0), (FREUT + 36, 52, 1))):
        bluete(bild, f, t, x, 3, FARBEN[c], HIMMEL, 3)
    if f < AUF:
        nest(bild)
    eier(bild, f)
    henne(bild, f)
    kueken(bild, f)


bilder = szene("kammer", [], [eff("ausruf", KNALLE[0] + 2, 10, 42, 3), eff("herz", FREUT + 10, 30, 32, 2)], ende=ENDE, hinten=hinten, extra=extra)
