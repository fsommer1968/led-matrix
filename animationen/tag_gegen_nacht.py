"""Links ist es Tag, und rechts ist es Nacht, und Sonne und Mond schieben die Grenze hin und her. Im Winter ist der Mond stärker, er schiebt und schiebt, bis die Sonne ganz in der Ecke klemmt und weint. Da tut sie ihm leid, er rückt zurück, und wo sich die beiden berühren, wird der Himmel rosa, und sie haben sich lieb."""
import math

from szene import szene
from _beiwerk import herz
from _krimskrams import wegpunkt
from _raffen import gerafft
from _sammelsurium import mond
from _schwenk import flaeche
from _stell import zu

NAME = "tag_gegen_nacht"
TITEL = "Die Sonne schiebt den Mond"
MODELL = "Opus 5.6"

TAG, NACHT = (80, 170, 255), (14, 22, 84)
ROSA = ((255, 150, 170), (236, 120, 190), (150, 84, 180))
SONNE, STRAHL, K = (255, 214, 50), (255, 150, 30), (96, 44, 30)
STERNE = ((44, 2), (52, 11), (59, 4), (35, 12), (61, 9), (27, 3), (40, 6))
SCHIEBT, KLEMMT, LEID, ZURUECK, MITTE, NAH, ENDE = 14, 106, 142, 154, 184, 196, 258


def hinten(bild, f, leer):
    for b in (bild, leer):
        flaeche(b, NACHT)
        b.rechteck(0, 0, 32, 16, TAG)


def extra(bild, f, leer):
    g = wegpunkt(f, ((SCHIEBT, 32), (28, 39), (36, 39), (50, 27), (58, 27), (68, 32), (74, 32), (90, 19), (KLEMMT, 11), (ZURUECK, 11), (MITTE, 32)))
    druckt = SCHIEBT <= f < KLEMMT
    zittert = (f // 2) % 2 if druckt else 0
    g = round(g)
    bild.rechteck(0, 0, g, 16, TAG)
    bild.rechteck(g, 0, 64 - g, 16, NACHT)
    for x, y in STERNE:
        if x > g + 1:
            bild.setze(x, y, (200, 208, 255))
    nah = f >= NAH
    weit = min(9, max(0, (f - MITTE) // 3))             # der rosa Streifen wächst
    for dx in range(weit):
        c = ROSA[min(2, dx // 3)]
        bild.rechteck(g + dx, 0, 1, 16, c)
        bild.rechteck(g - 1 - dx, 0, 1, 16, c if dx < 6 else (190, 160, 235))
    # die Sonne: drückt gegen die Grenze, wird in der Ecke zusammengedrückt und weint
    eng = min(1, max(0, (17 - g) / 6))
    r = 4.3
    sx = max(r * (1 - 0.25 * eng), g - 1 - r * (1 - 0.25 * eng)) if eng else g - 7 + (zittert if druckt else 0)
    if nah:
        sx = g - 5
    sx, sy = round(sx), 7
    traurig = eng > 0.5
    if not eng:
        for k in range(8):                              # Strahlen, nicht dort, wo der Mond steht
            w = k * math.pi / 4
            rr = 6 + (f // 8 + k) % 2
            px, py = sx + rr * math.cos(w), sy + rr * math.sin(w)
            if round(px) < g - (2 if nah else 0) and not (nah and k == 0):
                bild.setze(px, py, STRAHL)
    for y in range(-6, 7):
        for x in range(-6, 7):
            if (x / (1 - 0.25 * eng)) ** 2 + (y / (1 + 0.2 * eng)) ** 2 <= (r + 0.2) ** 2 and sx + x < g:
                bild.setze(sx + x, sy + y, SONNE)
    e = 2
    lid = zu(f, 50, 6) or nah and (f // 12) % 2 or druckt and not eng and (f // 12) % 3 == 0
    for s in (-1, 1):
        if lid or traurig and (f // 16) % 2:
            bild.rechteck(sx + (1 if s > 0 else -2) + (0 if eng else s), sy - 1, 2, 1, K)
        else:
            bild.rechteck(sx + s * e, sy - 2, 1, 2, K)
    if traurig:
        bild.rechteck(sx - 1, sy + 2, 3, 1, K)
        bild.setze(sx - 2, sy + 3, K)
        bild.setze(sx + 2, sy + 3, K)
        for s in (-1, 1):                               # Tränen laufen außen an den Wangen hinunter
            u = (f + (8 if s > 0 else 0)) % 16
            if u < 12:
                bild.rechteck(sx + s * 3, sy + u // 3, 1, 2, (40, 110, 255))
    else:
        bild.rechteck(sx - 1, sy + 2, 3, 1, (220, 70, 40))
    if not traurig and not druckt:
        bild.setze(sx - 2, sy + 1, (220, 70, 40))
        bild.setze(sx + 2, sy + 1, (220, 70, 40))
    # der Mond
    mx = g + (6 if not nah else 5) - (zittert if druckt else 0)
    leid = LEID <= f < MITTE
    mond(bild, mx, 7, 5, f, blick=-1, mund="o" if leid and f < ZURUECK + 6 else "zu" if druckt or leid else "froh", zu_=nah and (f // 12) % 2 == 0)
    if nah:
        herz(bild, 32, (f // 10) % 2, (230, 20, 80))
        bild.rechteck(sx - 3, 8, 2, 1, (255, 130, 110))
        bild.rechteck(mx + 2, 8, 2, 1, (255, 160, 150))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 205)
