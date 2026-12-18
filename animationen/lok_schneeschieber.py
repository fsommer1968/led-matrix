"""Die kleine Lok schiebt sich durch die Schneewehe, und vor ihr türmt sich der Schnee immer höher, bis sie ganz darin steckt. Dann pfeift sie einmal kräftig, und der ganze Schneeberg zerstiebt in einer weißen Dampfwolke."""
import math

from szene import P, R, L, eff, fig, gestalt, szene
from _winterbild import winterhimmel
from _pfad import pfad

NAME = "lok_schneeschieber"
TITEL = "Freie Fahrt"
MODELL = "Opus 5.5"

WEHE, STECKT, PFIFF, PUFF, LOS = 50, 118, 130, 146, 186
SCHNEE, KANTE = (200, 215, 240), (240, 245, 255)
GLEIS, RAUCH = (80, 80, 100), (150, 150, 170)
DAMPF = ((255, 255, 255), (190, 200, 225), (110, 115, 150), (50, 55, 85))
FAHRT = [(0, -20), (WEHE, 18), (STECKT, 26), (LOS, 26), (LOS + 20, 34), (240, 70)]
WOLKE = [(0, 1, 6), (-7, 3, 5), (7, 2, 5), (-2, -4, 4), (6, -5, 3), (-13, 4, 3), (14, 5, 3), (-10, -2, 3), (11, -2, 2)]   # Dampfballen (dx, dy, r)


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=True, boden=13)
        b.rechteck(0, 14, 64, 1, GLEIS)


def berg(bild, cx, h, hw):
    """Schneehaufen als Parabel: Mitte cx, Höhe h, halbe Breite hw; reicht bis auf die Gleise."""
    for x in range(round(cx - hw), round(cx + hw) + 1):
        hoch = round(h * (1 - ((x - cx) / hw) ** 2))
        if hoch > 0:
            bild.rechteck(x, 14 - hoch, 1, hoch, SCHNEE)
            bild.setze(x, 14 - hoch, KANTE)


def extra(bild, f, leer):
    x = round(pfad(f, [(t, x, 0) for t, x in FAHRT])[0])
    faehrt = f < STECKT or f >= LOS
    bild.figur(x, 5, *gestalt("lok", "geht", (f // 4) % 2 if faehrt else 0))
    if f >= PUFF + 4:                                   # ein Schneehäubchen bleibt auf dem Dach
        bild.rechteck(x, 5, 6, 1, KANTE)
    if faehrt and (f < WEHE + 30 or f >= LOS):          # Rauchwölkchen aus dem Schornstein
        for k in range(3):
            u = (f + k * 8) % 24
            bild.setze(x + 12 - u // 3, 4 - u // 5, RAUCH if u < 14 else GLEIS)
    if f < PUFF:                                        # die Wehe türmt sich vor der Lok auf
        p = min(1, max(0, (f - WEHE) / (STECKT - WEHE)))
        p = 1 - (1 - p) ** 2
        berg(bild, 44 - 9 * p, 4 + 7.5 * p, 8 + 10 * p)
    elif f < PUFF + 8:                                  # zerstiebt
        p = (f - PUFF) / 8
        berg(bild, 35, 11.5 * (1 - p), 18 - 6 * p)
    if PFIFF <= f < PUFF + 4 and (f - PFIFF) % 8 < 5:   # Pfiff: Dampfstrahl oben aus dem Berg
        bild.rechteck(38, 1 - (f - PFIFF) % 8 // 2, 1, 2, DAMPF[0])
    u = f - PUFF
    if 0 <= u < 36:                                     # Dampfwolke breitet sich aus und verweht
        weit = 1 + u / 14
        groesse = min(1.2, 0.7 + u / 6) if u < 10 else max(0, 1.2 - (u - 10) / 20)
        farbe = DAMPF[0] if u < 14 else DAMPF[min(3, (u - 6) // 8)]
        for dx, dy, r in WOLKE:
            bild.kreis(35 + dx * weit, 8 + dy * weit - max(0, u - 10) / 4, r * groesse, farbe)


bilder = szene("kammer", [],
    [eff("note", PFIFF + 2, 16, 44, 2), eff("note", PFIFF + 10, 16, 48, 3)],
    ende=240, extra=extra, hinten=hinten)
