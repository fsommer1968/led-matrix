"""Die Maus sucht in der Winternacht einen Christbaum und folgt den grünen Pfeilen, einem kleinen, einem größeren und einem ganz großen. Am Ende ist gar nichts da, sie schaut ratlos, da drehen sich die Pfeile nach oben, setzen sich übereinander, und fertig ist der Christbaum."""
import math

from szene import szene
from _beiwerk import frage
from _buehne import weich
from _figurinen import stern
from _gestalten import huepft, maus
from _raffen import gerafft
from _setzkasten import herzchen, nacht
from _spielkiste import vieleck

NAME = "pfeilbaum"
TITEL = "Immer den Pfeilen nach"
MODELL = "Opus 5.6"

GRUEN, HELL, STAMM = (0, 190, 84), (130, 255, 150), (226, 140, 84)
# je Pfeil: Mitte (x, y), Länge der Spitze, halbe Breite der Spitze, Länge und halbe Dicke des Schafts
PFEILE = ((11, 4, 3, 2.4, 4, 0.6), (25, 4, 4, 3.4, 5, 1.0), (41, 4, 5, 4.4, 5, 1.0))
# so sitzen die drei im Baum: oberste Zeile und halbe Breiten der Zeilen
STUFEN = ((2, (0, 1, 2)), (5, (1, 2, 3)), (8, (2, 3, 4, 5)))
BX = 32
STERNE = ((4, 9), (18, 10), (34, 11), (49, 1), (57, 6), (62, 2))
LICHTER = ((-1, 4, 0), (2, 6, 1), (-3, 7, 2), (0, 8, 3), (3, 10, 0), (-2, 10, 4), (1, 11, 1), (-5, 11, 3), (5, 11, 2))
FARBEN = ((255, 80, 90), (255, 220, 70), (90, 200, 255), (255, 130, 220), (255, 150, 60))
DA, RATLOS, FLUG, TAKT, STERN, SITZT, ENDE = 92, 100, 126, 20, 184, 198, 254


def hinten(bild, f, leer):
    nacht(bild, leer, STERNE)


def pfeil(b, x, y, spitze, halb, schaft, dick, w, farbe):
    """Pfeil um (x, y), zeigt für w = 0 nach rechts und für w = -90 Grad nach oben."""
    a = -(spitze + schaft) / 2
    c, s = math.cos(w), math.sin(w)
    p = [(a, -dick), (a + schaft, -dick), (a + schaft, -halb), (a + schaft + spitze, 0), (a + schaft, halb), (a + schaft, dick), (a, dick)]
    vieleck(b, [(x + c * u - s * v, y + s * u + c * v) for u, v in p], farbe)


def extra(bild, f, leer):
    x = -4 + 60 * min(1, max(0, f / DA))
    # die Pfeile: erst Wegweiser, dann der große zuerst in den Baum
    for n in (2, 1, 0):
        px, py, *mass = PFEILE[n]
        t = FLUG + TAKT * (2 - n)
        oben, breiten = STUFEN[n]
        if f < t + 16:
            p = weich(f, t, t + 16)
            zx, zy = BX, oben + len(breiten) / 2
            nah = f < DA and abs(x - px) < 7 or f < RATLOS and (f // 6 + 2 * n) % 6 == 0
            pfeil(bild, px + (zx - px) * p, py + (zy - py) * p - 0.01, *mass, -math.pi / 2 * p, HELL if nah else GRUEN)
        else:
            if n == 2:
                bild.rechteck(BX - 1, 12, 3, 2, STAMM)
    for n in (2, 1, 0):                                 # was schon sitzt, die oberen Stufen zuletzt
        oben, breiten = STUFEN[n]
        t = FLUG + TAKT * (2 - n) + 16
        if f >= t:
            for k, h in enumerate(breiten):
                bild.rechteck(BX - h, oben + k, 2 * h + 1, 1, HELL if f < t + 4 else GRUEN if k < len(breiten) - 1 else (0, 150, 70))
    if f >= SITZT:
        for k, (dx, y, c) in enumerate(LICHTER):
            bild.setze(BX + dx, y, FARBEN[c] if (f // 7 + k) % 3 else (255, 255, 255))
    if f >= STERN:
        p = min(1, (f - STERN) / (SITZT - STERN))
        sx, sy = BX + 20 * (1 - p), -3 + 4 * p
        if p < 1:
            for k in range(1, 5):
                bild.setze(sx + 2 * k, sy - k * 0.4, (255, 240, 170))
        stern(bild, sx, max(1, sy), gross=False)
        if p >= 1 and (f // 8) % 2:
            bild.setze(BX - 3, 0, (255, 240, 170))
            bild.setze(BX + 3, 0, (255, 240, 170))
    froh = f >= SITZT + 4
    links = f >= RATLOS + 4
    maus(bild, x, 13 - (huepft(f, 2, 10) if froh else 0), f, links=links and (froh or f >= FLUG or (f // 9) % 2 == 0), zu_=froh and (f // 10) % 2 == 0)
    if RATLOS <= f < FLUG:
        frage(bild, 55, 1)
    if f >= SITZT + 12:
        herzchen(bild, 47, 3 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 195)
