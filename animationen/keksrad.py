"""In der großen Spieluhr drehen sich drei Zahnräder, und dazu tanzt der kleine Schneemann, da springt das mittlere Rad heraus und kullert davon, und alles steht still. Die Maus setzt einen runden Zackenkeks an seine Stelle, doch der duftet so gut, dass sie ihn im Drehen Stück für Stück aufisst, und beim zweiten hält sie sich lieber den Mund zu."""
import math

from szene import szene
from _beiwerk import ausruf, tropfen
from _buehne import weich
from _form import mal
from _fundus import zahnrad
from _gestalten import maus
from _manege import note
from _raffen import gerafft
from _stell import zimmer

NAME = "keksrad"
TITEL = "Das Zahnrad aus Keks"
MODELL = "Opus 5.6"

WAND = (140, 52, 90)
KASTEN, RAND = (34, 44, 120), (255, 200, 80)
GOLD, SILBER, NABE = (255, 190, 50), (150, 200, 255), (70, 50, 110)
KEKS, SCHOKO = (240, 160, 76), (110, 50, 30)
TANZ = [[".hhh...", ".hhh...", "hhhhh..", ".wkwk..", ".wwow..", ".rrrr..", "wwwwww.", "wwkwww.", ".wwww.."],
        ["..hhh..", "..hhh..", ".hhhhh.", "..kwk..", "..wow..", "..rrr..", ".wwwww.", ".wwkww.", "..www.."],
        ["...hhh.", "...hhh.", "..hhhhh", "..kwkw.", "..woww.", "..rrrr.", ".wwwwww", ".wwwkww", "..wwww."],
        ["..hhh..", "..hhh..", ".hhhhh.", "..www..", "..www..", "..rrr..", ".wwwww.", ".wwwww.", "..www.."]]
TF = {"h": (90, 60, 170), "w": (255, 255, 255), "k": (24, 18, 50), "o": (255, 130, 30), "r": (240, 50, 70)}
AX, BX, CX, RY = 11, 21, 31, 6                          # die drei Achsen
SPRINGT, WEG, M1, SETZT, LAEUFT, BISS, HALT, GEHT, M2, SETZT2, LAEUFT2, ENDE = 32, 58, 56, 78, 86, 102, 150, 164, 178, 198, 206, 254
LOECHER = ((1.4, 4.6, 2.4), (3.2, 4.4, 2.6), (5.0, 4.6, 2.6), (0.2, 4.2, 2.8), (2.3, 3.2, 2.6))


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, (216, 140, 84), (146, 88, 64))
    for b in (bild, leer):
        b.rechteck(4, 0, 35, 13, RAND)
        b.rechteck(5, 1, 33, 11, KASTEN)
        b.rechteck(4, 13, 3, 1, RAND)
        b.rechteck(36, 13, 3, 1, RAND)
        b.rechteck(43, 11, 15, 1, (255, 235, 160))      # die Tanzplatte
        b.rechteck(44, 12, 13, 2, RAND)
        b.rechteck(39, 12, 5, 1, RAND)


def winkel(f):
    """Wie weit sich das Werk gedreht hat."""
    w = min(f, SPRINGT) * 0.09
    if f >= LAEUFT:
        u = min(f, HALT) - LAEUFT
        w += 0.09 * u - (0.09 * max(0, u - 40) ** 2 / (2 * (HALT - LAEUFT - 40)))
    if f >= LAEUFT2:
        w += (f - LAEUFT2) * 0.09
    return w


def keks(b, x, y, w, bisse=()):
    zahnrad(b, x, y, 4, w, KEKS, KEKS, 8, bisse)
    for k, (a, q) in enumerate(((0.5, 2.6), (2.1, 1.6), (3.6, 2.8), (5.0, 1.8), (0.9, 0.2))):
        px, py = x + q * math.cos(a + w), y + q * math.sin(a + w)
        if b.hole(px, py) == KEKS:
            b.setze(px, py, SCHOKO)


def extra(bild, f, leer):
    w = winkel(f)
    laeuft = f < SPRINGT or LAEUFT <= f < HALT - 8 or f >= LAEUFT2
    zahnrad(bild, AX, RY, 4, w, GOLD, NABE)
    zahnrad(bild, CX, RY, 4, w, GOLD, NABE)
    # das mittlere Rad
    zahn = math.pi / 8
    if f < SPRINGT:
        zahnrad(bild, BX, RY, 4, zahn - w, SILBER, NABE)
    elif f < WEG:                                       # es springt heraus und kullert davon
        u = f - SPRINGT
        x = BX - 0.05 * u * u
        y = min(9, RY - 0.9 * u + 0.1 * u * u)
        zahnrad(bild, x, y, 4, zahn - w - u * 0.3, SILBER, NABE)
        if u < 14:
            ausruf(bild, 41, 0)
    elif SETZT <= f < HALT + 4 or f >= SETZT2:
        zweiter = f >= SETZT2
        n = 0 if zweiter else sum(f >= BISS + 9 * k for k in range(5))
        keks(bild, BX, RY, zahn - w, LOECHER[:n])
    if f >= SPRINGT:                                    # die leere Achse
        bild.setze(BX, RY, (255, 240, 200) if bild.hole(BX, RY) == KASTEN else SCHOKO)
    # der tanzende Schneemann
    k = int(w * 1.6) % 4 if laeuft or f < HALT else 1
    hop = 1 if laeuft and (f // 6) % 2 else 0
    mal(bild, 50.5, 10 - hop, TANZ[k if laeuft else 1], TF)
    if HALT + 2 <= f < GEHT + 4:
        ausruf(bild, 56, 1)
    if laeuft:
        for n in range(2):
            u = (f + 15 * n) % 30
            if u < 22:
                note(bild, 43 + 15 * n, 5 - u // 7, ((255, 240, 120), (140, 240, 255))[n])
    # die Maus
    if M1 <= f < SETZT or M2 <= f < SETZT2:             # sie bringt einen Keks
        t0, t1 = (M1, SETZT) if f < SETZT else (M2, SETZT2)
        x = -8 + (BX + 8) * weich(f, t0, t1 - 4)
        keks(bild, x, RY if x > 14 else 4, zahn - w)
        maus(bild, x, 13, f)
    elif SETZT <= f < GEHT:
        isst = BISS - 6 <= f < HALT - 4
        x = BX if f < BISS - 6 else BX + 1
        maus(bild, x, 13 - (1 if isst and (f // 3) % 2 else 0), f, links=f >= HALT)
        if isst and f >= BISS:                          # Krümel
            for n in range(4):
                u = (f + 4 * n) % 12
                bild.setze(x + (n - 1.5) * (1 + u * 0.3), 8 + u * 0.4, KEKS)
        if f >= HALT:
            tropfen(bild, f, x + 4, 6, (200, 240, 255))
    elif GEHT <= f < M2:
        maus(bild, BX + 1 - 28 * weich(f, GEHT, M2 - 1), 13, f, links=True)
    elif f >= SETZT2:                                   # Pfote vor dem Mund
        maus(bild, BX, 13, f)
        bild.rechteck(BX + 1, 12, 3, 1, (255, 130, 170))
        if (f // 20) % 2:
            tropfen(bild, f, BX + 5, 8, (200, 240, 255))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)
