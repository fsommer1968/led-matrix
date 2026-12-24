"""In der Stube liegen lauter Pakete durcheinander, da hüpfen sie auf einmal übereinander, zwei kleine unten, ein großes in der Mitte und eines obendrauf, und das hat Augen. Der Paketroboter stapft los, und die Maus zittert, doch er setzt nur den Stern auf den Christbaum und verbeugt sich. Dann purzelt er wieder auseinander, und alle Geschenke liegen ordentlich unter dem Baum."""
from szene import szene
from _beiwerk import ausruf
from _figurinen import bogen, zittern
from _form import tannenbaum
from _gestalten import huepft, maus
from _krimskrams import wegpunkt
from _raffen import gerafft
from _schatulle import stern5
from _setzkasten import herzchen
from _stell import zimmer
from _zettelkasten import paeckchen

NAME = "paketroboter"
TITEL = "Der Paketroboter"
MODELL = "Opus 5.6"

WAND, BODEN, BODEN_D = (74, 44, 116), (206, 128, 76), (134, 80, 60)
BX = 46                                                 # Mitte des Christbaums
BAUT, AUGEN, GEHT, STEHT, STERN, DA, VERBEUGT, ZERFAELLT, LIEGT, ENDE = 26, 66, 84, 122, 130, 148, 158, 180, 200, 266
# Paket: (Breite, Höhe, Farbe, Band, Ort am Anfang, Ort im Roboter bezogen auf seine Mitte, Ort am Ende, Bild des Sprungs)
ROT, BLAU, GRUEN, GELB, LILA = (240, 56, 76), (60, 130, 250), (40, 180, 110), (255, 200, 60), (190, 90, 240)
W = (255, 246, 220)
TEILE = (
    (4, 3, GRUEN, W, (3, 13), (-5, 13), (19, 13), BAUT),
    (4, 3, GRUEN, W, (3, 9), (2, 13), (25, 13), BAUT + 4),
    (12, 5, ROT, GELB, (10, 13), (-6, 10), (31, 13), BAUT + 10),
    (3, 3, LILA, W, (22, 13), (-9, 8), (44, 13), BAUT + 17),
    (3, 3, LILA, W, (31, 13), (6, 8), (14, 13), BAUT + 20),
    (8, 4, BLAU, GELB, (15, 8), (-4, 5), (33, 8), BAUT + 26),
)


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, BODEN, BODEN_D)


def extra(bild, f, leer):
    licht = f >= DA
    tannenbaum(bild, BX, 3, 12, farbe=(0, 150, 66), hell=(70, 210, 110))
    for k, (dx, y, c) in enumerate(((-3, 6, (255, 80, 90)), (2, 8, (90, 190, 255)), (-5, 10, (255, 214, 60)), (5, 11, (255, 130, 220)), (0, 11, (255, 130, 50)))):
        bild.setze(BX + dx, y, c if licht and (f // 8 + k) % 3 else tuple(v * 2 // 3 for v in c))
    rx = wegpunkt(f, ((GEHT, 15), (STEHT, 26)))
    schritt = (f // 6) % 2 if GEHT <= f < STEHT else 0
    neigt = 2 if VERBEUGT + 4 <= f < VERBEUGT + 16 else 1 if VERBEUGT <= f < ZERFAELLT - 2 else 0
    hebt = STERN - 4 <= f < DA + 4
    # die Maus schaut von rechts zu
    mx = 60
    # die Pakete
    for k, (w, h, c, band, start, robo, ziel, t) in enumerate(TEILE):
        rox, roy = rx + robo[0], robo[1]
        if k < 2:
            roy -= 1 if schritt == k and GEHT <= f < STEHT else 0
        elif k == 5:
            rox += neigt * 1.5
            roy += neigt // 2
        elif k == 4 and hebt:
            roy -= 3
        if f < t:
            x, y = start
            if t - 8 <= f:
                x += zittern(f)
        elif f < t + 10:
            x, y = bogen((f - t) / 10, *start, rox, roy, 3 if k < 5 else 1)
        elif f < ZERFAELLT + 2 * k:
            x, y = rox, roy
        else:
            x, y = bogen((f - ZERFAELLT - 2 * k) / 11, rox, roy, *ziel, 1.4)
        paeckchen(bild, x, y, w, h, c, band, schleife=k == 5 or f < t or f >= ZERFAELLT + 2 * k + 11)
        if k == 5 and AUGEN <= f < ZERFAELLT:           # der Kopf bekommt leuchtende Augen
            zu_ = AUGEN + 4 <= f < AUGEN + 8 or f % 50 < 3
            for dx in (1, 5):
                bild.rechteck(round(x) + dx, round(y) - 2, 2, 1 if zu_ else 2, (255, 255, 255) if not zu_ else (30, 60, 150))
                if not zu_:
                    bild.setze(round(x) + dx + 1, round(y) - 1, (20, 14, 50))
    # der Stern: liegt da, wird aufgehoben und fliegt auf die Spitze
    if f < STERN:
        sx, sy = bogen((f - STEHT + 4) / 10, 36, 11, 35, 5, 0)
    else:
        sx, sy = bogen((f - STERN) / (DA - STERN), 35, 5, BX, 2, 1.6)
    stern5(bild, sx, sy)
    hop = huepft(f, 3, 9) if f >= LIEGT + 16 else 0
    maus(bild, mx + (zittern(f) if AUGEN <= f < STERN else 0), 13 - hop, f, links=True, schal=(90, 220, 255))
    if AUGEN <= f < AUGEN + 14:
        ausruf(bild, 60, 2)
    if f >= LIEGT + 18:
        herzchen(bild, 60, 1 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
