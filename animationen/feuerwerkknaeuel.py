"""Von der bunten Feuerwerksblüte hängt ein leuchtender Faden herab, der Kater zieht daran, und die Blüte ribbelt sich Ring für Ring auf. Am Ende spielt er mit einem bunten Wollknäuel."""
import math

from szene import eff, szene
from _pfad import pfad
from basis import mischen

NAME = "feuerwerkknaeuel"
TITEL = "Das Feuerwerksknäuel"
MODELL = "Opus 5.6"

HIMMEL, SCHNEE, SCHATTEN = (5, 7, 38), (225, 233, 255), (118, 134, 192)
F = {"o": (255, 112, 0), "s": (170, 52, 0), "k": (8, 10, 20), "w": (255, 235, 210), "n": (255, 110, 140)}
KATER = ["..o.......o..", "..oo.....oo..", "..ooosssooo..", "..ooooooooo..", "..ooooooooo..", "..owwwnwwwo..", "...owwwwwo...", "....ooooo....", "..sooowwo....", "..ososowwo...", "s.oosoowwo...",
         "s.oooooooo...", "sooooooooooo."]
CX, CY = 47, 6
RINGE = ((6.3, (255, 30, 70)), (4.6, (255, 205, 0)), (2.9, (0, 190, 255)), (1.2, (80, 255, 90)))
STEIGT, PLATZT, FADEN, ZIEHT, JE, SPIELT, ENDE = 6, 24, 42, 58, 26, 170, 240
KX = 3                                                  # linke Kante des Katers


def stand(f):
    """(Nummer des Rings, der gerade abgewickelt wird, wie weit er schon weg ist)."""
    u = max(0, f - ZIEHT) / JE
    return min(4, int(u)), u - int(u)


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, HIMMEL)
        for x, y in ((24, 2), (61, 9), (33, 5)):
            b.setze(x, y, (150, 150, 190))
        b.rechteck(0, 14, 64, 1, SCHNEE)
        b.rechteck(0, 15, 64, 1, SCHATTEN)


def bluete(bild, f):
    if STEIGT <= f < PLATZT:
        y = 14 - (14 - CY) * (f - STEIGT) / (PLATZT - STEIGT)
        bild.rechteck(CX, round(y), 1, 1, (255, 255, 255))
        bild.rechteck(CX, round(y) + 1, 1, 2, (255, 150, 0))
        return
    if f < PLATZT or f >= SPIELT:
        return
    waechst = min(1, (f - PLATZT + 2) / 12)
    ring, weg = stand(f)
    for k, (r, farbe) in enumerate(RINGE):
        if k < ring:
            continue
        ende = 1 - (weg if k == ring else 0)            # so viel vom Ring ist noch da; unten hängt der Faden
        n = max(8, round(2 * math.pi * r * 1.4))
        for i in range(n):
            if i / n > ende:
                break
            w = math.pi / 2 - i / n * 2 * math.pi
            glitzert = (i + f // 4) % 5 == 0
            bild.setze(CX + r * waechst * math.cos(w), CY + r * waechst * math.sin(w), mischen(farbe, (255, 255, 255), 0.7) if glitzert else farbe)
    if f < PLATZT + 18:                                 # der Knall
        r = 3 + (f - PLATZT) * 0.42
        for k in range(10):
            w = k * math.pi / 5
            bild.setze(CX + r * 1.3 * math.cos(w), CY + r * math.sin(w), (255, 255, 255))


def faden(bild, x0, y0, x1, y1, haengt, farbe):
    """Ein Faden, der in der Mitte durchhängt."""
    n = round(max(abs(x1 - x0), abs(y1 - y0), 1) * 1.3)
    for i in range(n + 1):
        p = i / n
        bild.setze(x0 + (x1 - x0) * p, min(13, y0 + (y1 - y0) * p + haengt * 4 * p * (1 - p)), farbe)


def knaeuel(bild, x, r, dreht):
    """Das Knäuel, Mitte unten bei (x, 13), mit Streifen in den Farben der Ringe."""
    if r < 1:
        return
    y = 13 - r
    for yy in range(round(y - r), 14):
        for xx in range(round(x - r), round(x + r) + 1):
            if math.dist((xx, yy), (x, y)) <= r + 0.35:
                s = (xx - x) * math.cos(dreht) + (yy - y) * math.sin(dreht)
                bild.setze(xx, yy, RINGE[int((s + 8) // 1.7) % 4][1])


def kater(bild, f, pfote, blick):
    bild.figur(KX, 1, KATER, F)
    for x in (KX + 4, KX + 8):                          # Augen
        if f % 60 < 3 or f >= SPIELT + 40:
            bild.rechteck(x - 1, 5, 3, 1, F["k"])
        else:
            bild.rechteck(x + blick, 4, 1, 2, F["k"])
    px, py = pfote
    bild.linie(KX + 7, 9, px - 1, py, F["o"])
    bild.linie(KX + 7, 10, px - 1, py + 1, F["o"])
    bild.rechteck(px - 1, py, 2, 2, F["w"])


def extra(bild, f, leer):
    bluete(bild, f)
    ring, weg = stand(f)
    zieht = ZIEHT <= f < ZIEHT + 4 * JE
    pfote, blick = (KX + 10, 11), 0
    if zieht:                                           # greift hoch und zieht nach unten, immer wieder
        z = (f - ZIEHT) % 13
        pfote = (KX + 11, 7 + (z // 3 if z < 9 else 3 - (z - 9)))
    elif ZIEHT - 8 <= f < ZIEHT:
        pfote = (KX + 11, 7)
    # der Faden
    farbe = RINGE[min(ring, 3)][1]
    if FADEN <= f < ZIEHT + 4 * JE:
        r = RINGE[min(ring, 3)][0]
        p = min(1, (f - FADEN) / (ZIEHT - 8 - FADEN))
        x0, y0 = CX, CY + r
        faden(bild, x0, y0, x0 + (KX + 12 - x0) * p, y0 + (pfote[1] - y0) * p, 1.5, farbe)
    # das Knäuel
    if f >= ZIEHT + 6:
        r = min(3.6, 1 + (f - ZIEHT) / (4 * JE) * 2.6)
        x = 21
        if f >= SPIELT:                                 # Pfote, Stups, es rollt fort und kommt am Faden zurück
            u = (f - SPIELT) % 34
            x = 21 + pfad(u, [(0, 0, 0), (4, 0, 0), (16, 17, 0), (20, 17, 0), (32, 0, 0), (34, 0, 0)])[0]
            pfote = (KX + 13, 9) if 1 < u < 7 else (KX + 11, 9 + (u // 3) % 2 if u > 19 else 9)
            if x > 23:
                faden(bild, pfote[0], pfote[1] + 1, x, 13 - r, 1, RINGE[2][1])
        knaeuel(bild, x, r, (x - 21) / 3.6 + (f - ZIEHT) * 0.12 * (1 if zieht else 0))
    if f < SPIELT:
        blick = 1 if f >= STEIGT else 0
    kater(bild, f, pfote, blick)


bilder = szene("kammer", [], [eff("ausruf", PLATZT + 4, 14, 20, 2), eff("herz", SPIELT + 16, 40, 20, 5)], ende=ENDE, hinten=hinten, extra=extra)
