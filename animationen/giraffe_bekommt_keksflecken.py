"""Der Wind bläst so fest, dass der Giraffe alle Flecken davonfliegen, und sie steht ganz gelb da und schämt sich. Da kommt die Maus mit lauter runden Keksen und wirft ihr einen nach dem anderen auf das Fell, und sie bleiben kleben. Nun hat die Giraffe die schönsten Flecken der Welt, und die Maus nascht den letzten Keks."""
import math

from szene import szene
from _beiwerk import herz
from _form import mal
from _gestalten import huepft, maus, wurf
from _krimskrams import wegpunkt
from _raffen import gerafft
from _stell import zu

NAME = "giraffe_bekommt_keksflecken"
TITEL = "Die Giraffe bekommt neue Flecken"
MODELL = "Opus 5.6"

HIMMEL, SCHNEE, SCHATTEN, WINDF = (36, 72, 160), (232, 239, 255), (156, 176, 236), (120, 156, 230)
#        Giraffe ohne Flecken, 21 breit und 15 hoch, schaut nach links
GIRAFFE = ["..h.h................", "..yyy................", "yykyyy...............", "mmyyyy...............", "m...yyy..............", "....yyy..............", "....yyyy.............", "....yyyyyyyyyyyyyyy..",
           ".....yyyyyyyyyyyyyyy.", ".....yyyyyyyyyyyyyy.y", ".....yyyyyyyyyyyyyy.y", ".....yyyyyyyyyyyyyy..", "......yy.......yy....", "......yy.......yy....", "......hh.......hh...."]
GF = {"y": (255, 214, 80), "h": (190, 100, 50), "k": (24, 14, 34), "m": (255, 236, 180), "r": (255, 130, 120)}
FLECK, KEKS, SCHOKO = (196, 98, 36), (206, 128, 60), (96, 40, 24)
GX = 45                                                 # Mitte der Giraffe
LINKS = GX - 10
FLECKEN = ((4, 4, 2, 2), (5, 7, 2, 2), (8, 8, 3, 2), (12, 7, 3, 2), (16, 8, 2, 3), (10, 10, 3, 2), (14, 10, 2, 2))
KEKSE = ((7, 9), (11, 8), (15, 9), (5, 5))
WIND, STILL, KOMMT, DA, WIRFT, TAKT, FROH, ENDE = 18, 96, 106, 134, 142, 20, 228, 300


def keks(b, x, y):
    x, y = round(x), round(y)
    b.rechteck(x - 1, y - 1, 3, 3, KEKS)
    b.setze(x, y, SCHOKO)
    b.setze(x + 1, y - 1, SCHOKO)


def extra(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, HIMMEL)
        b.rechteck(0, 14, 64, 1, SCHNEE)
        b.rechteck(0, 15, 64, 1, SCHATTEN)
    froh = f >= FROH
    if WIND <= f < STILL + 10:
        for k, y in enumerate((1, 5, 10)):
            x = (f * 2.4 + 29 * k) % 90 - 14
            bild.rechteck(round(x), y, 8, 1, WINDF)
    z = list(GIRAFFE)
    if zu(f, 52, 18) or froh and (f // 10) % 2 or STILL <= f < DA:
        z[2] = z[2].replace("k", "h")
    if STILL + 4 <= f < WIRFT + 30:                     # sie wird rot vor Scham
        z[3] = "mmyrry..............."
    mal(bild, GX + 0.5, 13, z, GF)
    # die alten Flecken fliegen davon
    for k, (dx, dy, w, h) in enumerate(FLECKEN):
        t = WIND + 14 + 8 * k
        if f < t:
            bild.rechteck(LINKS + dx, dy - 1, w, h, FLECK)
        elif f < t + 30:
            u = f - t
            bild.rechteck(round(LINKS + dx + 1.3 * u), round(dy - 1 - 0.18 * u + 1.2 * math.sin(u * 0.4)), 2, 2, FLECK)
    # die Maus wirft Kekse
    if f >= KOMMT:
        geht = f < DA
        mx = wegpunkt(f, ((KOMMT, -10), (DA, 21)))
        hop = (f // 4) % 2 if geht else huepft(f, 3, 11) if froh else 0
        uebrig = 0
        for k, (dx, dy) in enumerate(KEKSE):
            t = WIRFT + k * TAKT
            if t <= f < t + 6:
                hop = 2
            zx, zy = LINKS + dx, dy
            if f < t:
                uebrig += 1
            elif f < t + 16:
                x, y = wurf((f - t) / 16, mx + 2, 7, zx, zy, 2)
                keks(bild, x, max(1, y))
            else:
                keks(bild, zx, zy)
        for k in range(uebrig + 1):                     # der Stapel auf ihrem Rücken
            if k < 4 and not (froh and k == 0):
                keks(bild, mx - 7 - 3 * (k % 2), 12 - 3 * (k // 2))
        maus(bild, mx, 13 - hop, f, schal=(255, 80, 120))
    if froh:
        herz(bild, 28, 2 + (f // 10) % 2, (255, 90, 130))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 206)
