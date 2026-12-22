"""Im weißen Schnee liegen lauter schwarze Punkte, das Kind wundert sich und tippt einen an, da wandern alle Punkte ein Stück weiter. Der Schnee bekommt Augen und eine rosa Zunge, und vor ihm steht ein großer Dalmatiner."""
import math

from szene import szene
from _buehne import weich
from _stell import stell

NAME = "schneepunkte"
TITEL = "Die Punkte im Schnee"
MODELL = "Opus 5.6"

HIMMEL, SCHNEE, SCHNEE_D = (70, 130, 230), (188, 208, 250), (150, 176, 232)
C = {"w": (255, 255, 255), "k": (14, 14, 26), "r": (235, 40, 60), "g": (205, 215, 238)}
# der große Dalmatiner, Blick nach links zum Kind
HUND = [
    "....wwwww..................",
    "...wwwwwwkk...............w",
    "..wwwwwwwkkk.............ww",
    "kkwwwwwwwkkk............ww.",
    "wwwwwwwwwkk............ww..",
    "wwwwwwwwwwwwwwwwwwwwwwwww..",
    ".......rrrrwkkwwwwwwwwwwww.",
    ".......wwwwwkkwwwwkkwwwwww.",
    ".......wkwwwwwwkwwkkwwwkkw.",
    ".......wwwwwwwwwwwwwwwwkkw.",
    ".......wwwwwkkwwwwwkwwwwww.",
    ".......wwkw...ggg...wwkww..",
    ".......www..........wwwww..",
    ".......www..........www....",
]
# die Flecken, solange er noch unter dem Schnee liegt (Mitte des Hundes bei 0)
PUNKTE = [(-12, 8, 2, 2), (-7, 6, 2, 2), (-3, 10, 2, 2), (0, 7, 2, 1), (4, 9, 2, 2), (8, 6, 2, 2), (11, 10, 2, 2), (14, 8, 1, 2)]
MX, HX = 42, 29                                         # Mitte des Haufens, linke Kante des stehenden Hundes
TIPPT, WANDERN, ZURUECK, AUGEN, STEHT, SCHUETTELT, LECKT, ENDE = 48, 54, 74, 100, 126, 134, 160, 220


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 3, HIMMEL)
        b.rechteck(0, 3, 64, 1, (255, 255, 255))
        b.rechteck(0, 4, 64, 12, SCHNEE)
        b.rechteck(0, 14, 64, 1, SCHNEE_D)


def punkte(bild, f):
    dx = 3 * (weich(f, WANDERN, WANDERN + 8) - weich(f, ZURUECK, ZURUECK + 8))
    atmet = round(0.6 * math.sin(f * 0.2)) if f > ZURUECK + 8 else 0
    if f >= AUGEN + 14:
        atmet -= 1
    for x, y, b, h in PUNKTE:
        bild.rechteck(MX + round(x + dx), y + atmet, b, h, C["k"])
    if f >= AUGEN:                                      # der Schnee macht die Augen auf
        ex, ey = MX - 12, 6
        if f >= AUGEN + 4 and f % 30 not in (24, 25):
            for d in (0, 5):
                bild.rechteck(ex + d - 1, ey - 1, 3, 3, C["w"])
                bild.setze(ex + d - 1, ey, (40, 90, 220))
                bild.setze(ex + d - 1, ey + 1, C["k"])
        else:
            bild.rechteck(ex - 1, ey + 1, 3, 1, C["k"])
            bild.rechteck(ex + 4, ey + 1, 3, 1, C["k"])
        bild.rechteck(ex + 1, ey + 3, 3, 2, C["k"])     # Nase
        if f >= AUGEN + 12:
            bild.rechteck(ex + 1, ey + 5 + (f // 5) % 2, 3, 2, (255, 110, 150))


def hund(bild, f):
    hoch = round(5 * (1 - weich(f, STEHT, STEHT + 6)))
    x = HX + ((f // 2) % 2 * 2 - 1 if SCHUETTELT <= f < SCHUETTELT + 18 else 0)
    if f >= LECKT - 8:
        x -= round(5 * weich(f, LECKT - 8, LECKT))
    bild.figur(x, 1 + hoch, HUND[:14 - hoch], C)
    y = 1 + hoch
    if f % 44 in (30, 31, 32) or f >= LECKT and (f // 10) % 2:
        bild.rechteck(x + 4, y + 3, 2, 1, C["k"])
    else:
        bild.rechteck(x + 4, y + 2, 2, 2, (40, 90, 220))
        bild.setze(x + 4, y + 3, C["k"])
    if (f // 4) % 2 and f >= STEHT + 6:                 # er wedelt
        bild.rechteck(x + 23, y + 1, 4, 4, SCHNEE)
        bild.rechteck(x + 22, y + 4, 3, 1, C["w"])
        bild.rechteck(x + 24, y + 3, 4, 1, C["w"])
        bild.rechteck(x + 26, y + 2, 2, 1, C["w"])
    if f >= SCHUETTELT + 18:                            # die Zunge
        if f < LECKT or (f // 6) % 2:
            bild.rechteck(x + 2, y + 5, 2, 2, (255, 110, 150))
        else:
            bild.rechteck(x - 4, y + 4, 5, 2, (255, 110, 150))
    if SCHUETTELT <= f < SCHUETTELT + 20:               # der Schnee fliegt aus dem Fell
        for k in range(10):
            w = k * 0.63 + 0.3
            r = 6 + (f - SCHUETTELT) * 1.1
            bild.rechteck(round(HX + 13 + r * 1.5 * math.cos(w)), round(8 - r * 0.6 * math.sin(w)), 2, 1, C["w"])


def kind(bild, f):
    if f < 26:
        stell(bild, "kind_rot", -5 + 26 * f / 26, 13, "geht", f // 4)
        return
    x, h, y = 21, "steht", 13
    if f < TIPPT:
        x = 21
    elif f < WANDERN + 6:
        x, h = 26, "steht"
    elif f < ZURUECK:
        x, h = 21, "jubelt"
        y -= (f // 3) % 2 if f < WANDERN + 14 else 0
    elif AUGEN <= f < STEHT:
        x, h = 20 - 4 * weich(f, AUGEN + 6, AUGEN + 14), "jubelt" if f < AUGEN + 14 else "steht"
    elif f >= STEHT:
        x = 16
        h = "jubelt" if f >= LECKT or f < STEHT + 10 else "steht"
        if f >= LECKT:
            y -= (f // 6) % 2
    stell(bild, "kind_rot", x, y, h, f // 5)


def extra(bild, f, leer):
    if f < STEHT:
        punkte(bild, f)
    else:
        hund(bild, f)
    kind(bild, f)


bilder = szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra)
