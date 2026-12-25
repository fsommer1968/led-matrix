"""Die große goldene Glocke schwingt hin und her, doch man hört keinen Ton, und die Maus überlegt, was fehlt, denn eine Glocke braucht einen Klöppel. Da holt sie vom Christbaum eine rote Kugel und hängt sie in die Glocke. Nun läutet sie, und lauter Noten fliegen heraus."""
import math

from szene import szene
from _form import anteil, tannenbaum
from _gestalten import huepft, maus
from _knopfdose import denkblase, rundkugel
from _kramkiste import winternacht
from _krimskrams import wegpunkt
from _raffen import gerafft
from _rumpelkammer import lampen, spitzenstern

NAME = "kugel_wird_kloeppel"
TITEL = "Eine Kugel für die Glocke"
MODELL = "Opus 5.6"

GOLD, GOLD_H, GOLD_D = (255, 190, 40), (255, 232, 130), (196, 116, 30)
ROT, HOLZ = (255, 50, 70), (196, 120, 76)
GX, BX = 43, 9                                          # Aufhängung der Glocke, Christbaum
FRAGT, ZUM_BAUM, HOLT, ZURUECK, DA, HAENGT, LAEUTET, ENDE = 34, 84, 102, 110, 136, 150, 162, 276
BREIT = (1.6, 2.6, 3.4, 3.9, 4.2, 4.6, 5.2, 6.4)        # halbe Breite der Glocke je Zeile


def glocke(b, w, kugel):
    """Glocke, um den Winkel w (Bogenmaß) um die Aufhängung bei (GX, 1) gedreht."""
    c, s = math.cos(w), math.sin(w)
    for py in range(1, 13):
        for px in range(GX - 13, GX + 14):
            dx, dy = px - GX, py - 0.6
            u, v = c * dx + s * dy, -s * dx + c * dy
            k = int(v - 0.5)
            if 0 <= k < 8 and v >= 0.5 and abs(u) <= BREIT[k]:
                b.setze(px, py, GOLD_D if k == 7 else GOLD_H if -BREIT[k] + 1.2 < u < -BREIT[k] + 2.6 else GOLD)
    if kugel is not None:                               # der Klöppel schwingt etwas weiter aus
        kx, ky = GX - math.sin(kugel) * 10.4, 0.6 + math.cos(kugel) * 10.0
        rundkugel(b, round(kx) - 1.5, round(ky) - 1, ROT)


def notenkopf(b, x, y, farbe):
    x, y = round(x), round(y)
    b.rechteck(x + 1, y - 3, 1, 4, farbe)
    b.rechteck(x + 2, y - 3, 1, 2, farbe)
    b.rechteck(x - 1, y, 2, 2, farbe)


def extra(bild, f, leer):
    winternacht(bild, leer, ((17, 1), (59, 9)))
    for b in (bild, leer):
        b.rechteck(GX - 9, 0, 19, 1, HOLZ)
    # der Christbaum mit der roten Kugel
    tannenbaum(bild, BX, 4, 12)
    spitzenstern(bild, BX, 0)
    lampen(bild, ((BX - 1, 7), (BX + 2, 9), (BX - 3, 10), (BX, 12), (BX - 5, 12)), f, takt=11)
    if f < HOLT:
        rundkugel(bild, BX + 5, 9, ROT)
    # die Glocke schwingt stumm; zum Einhängen hält sie still
    ruhe = 1 - anteil(f, ZUM_BAUM, DA - 10) if f < HAENGT else anteil(f, HAENGT + 4, LAEUTET + 12)
    w = 0.33 * ruhe * math.sin(f * math.pi / 13)
    glocke(bild, w, None if f < HAENGT else w * 1.25)
    # die Maus
    mx = wegpunkt(f, ((ZUM_BAUM, 24), (HOLT, 20), (ZURUECK, 20), (DA, 37), (HAENGT + 4, 37), (LAEUTET + 10, 20)))
    links = ZUM_BAUM <= f < ZURUECK or HAENGT + 4 <= f < LAEUTET + 10
    laeuft = ZUM_BAUM < f < HOLT or ZURUECK < f < DA or HAENGT + 4 < f < LAEUTET + 10
    hop = (f // 3) % 2 if laeuft else 0
    if f >= LAEUTET + 10:
        hop = huepft(f, 2, 10)
    maus(bild, mx, 13 - hop, f, links=links, schal=(90, 200, 255))
    if HOLT <= f < HAENGT:                              # sie trägt die Kugel vor sich her
        kx = mx - 4 if f < ZURUECK else mx + 4
        p = anteil(f, DA + 4, HAENGT)
        kx, ky = kx + (GX - kx) * p, 11 - hop * (1 - p)
        rundkugel(bild, round(kx) - 1.5, round(ky) - 1, ROT)
    if FRAGT <= f < ZUM_BAUM:
        denkblase(bild, 24, 3, ((24, 7), (25, 8)))        # sie denkt an eine Glocke mit Klöppel
        for y, h in ((1, 0), (2, 1), (3, 1), (4, 2)):
            bild.rechteck(24 - h, y, 2 * h + 1, 1, (236, 150, 20))
        if (f // 7) % 2:
            bild.setze(24, 5, ROT)
            bild.setze(24, 6, ROT)
    # nun klingt sie
    if f >= LAEUTET:
        for k in range(7):
            u = f - LAEUTET - 14 * k
            if 0 <= u < 30:
                s = 1 if k % 2 else -1
                notenkopf(bild, GX + s * (10 + u * (0.32 if s > 0 else 0.2)) - (1 if s > 0 else 0), 8 - u * 0.17 - (u // 5) % 2, ((255, 120, 200), (120, 230, 255), (255, 235, 120))[k % 3])


bilder = gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 210)
