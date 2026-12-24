"""Der weiße Eisbär schaut in die Nacht, da platzt eine rote Rakete, und er ist auf einmal ganz rot. Bei der grünen ist er grün, bei der blauen blau, und jedes Mal schaut er verwundert an sich herunter. Dann platzen alle zugleich, und als es wieder dunkel ist, sind die bunten Streifen an ihm geblieben, und er freut sich."""
from szene import szene
from _raffen import gerafft
from _setzkasten import SCHATTEN, SCHNEE, aufstieg, feuerblume, herzchen
from _stell import mischen, zu

NAME = "farblichtbaer"
TITEL = "Der Bär im bunten Licht"
MODELL = "Opus 5.6"

HIMMEL = (14, 20, 78)
# dicker Eisbär im Sitzen von vorn, 17 breit und 13 hoch
BAER = ["..ww.........ww..", ".wwwwwwwwwwwwwww.", ".wwwwwwwwwwwwwww.", "..wwwkwwwwwkwww..", "..wwwwwwwwwwwww..", "...wwwbkkkbwww...", "..wwwwbbkbbwwww..", ".wwwwwwwwwwwwwww.", "wwwwwwwwwwwwwwwww", "wwwwwwwwwwwwwwwww", "wwwwwwwwwwwwwwwww", ".wwwwwwwwwwwwwww.", "..bbbb.....bbbb.."]
W, B, K = (240, 244, 255), (200, 212, 248), (24, 16, 50)
FARBEN = ((255, 40, 60), (40, 235, 90), (50, 130, 255))
STREIFEN = ((255, 70, 90), (255, 150, 50), (255, 224, 70), (90, 225, 100), (80, 160, 255), (200, 110, 255))
BX = 32
START = (24, 68, 112)                                   # die drei Raketen, und zuletzt alle zugleich
STEIGT, HAELT, ALLE, BLEIBT, FROH, ENDE = 12, 22, 156, 180, 208, 272
SEITE = ((10, 5), (54, 5), (10, 5))


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, HIMMEL)
        b.rechteck(0, 14, 64, 1, SCHNEE)
        b.rechteck(0, 15, 64, 1, SCHATTEN)


def baer(b, f, hop):
    y0 = 1 - hop
    schaut = any(t + STEIGT + 8 <= f < t + STEIGT + 34 for t in START) or BLEIBT + 6 <= f < FROH - 4
    z = list(BAER)
    froh = f >= FROH
    if zu(f, 50, 8) or froh and (f // 10) % 3 == 2:
        z[3] = "..wwkkkwwwkkkww.."
    elif schaut:                                        # er schaut an sich herunter
        z[3], z[4] = "..wwwwwwwwwwwww..", "..wwwkwwwwwkwww.."
    if froh:
        z[6] = "..wwwwbrrrbwwww.."
    bunt = f >= BLEIBT
    for r, zeile in enumerate(z):
        c = W
        if bunt and r >= 7:                             # die Streifen bleiben an seinem Bauch
            c = STREIFEN[min(5, r - 7)]
        b.figur(BX - 8, y0 + r, [zeile], {"w": c, "b": B, "k": K, "r": (230, 50, 90)})


def extra(bild, f, leer):
    hop = 1 if f >= FROH and (f // 7) % 2 else 0
    baer(bild, f, hop)
    # Licht: beim Platzen wird alles in der Farbe der Rakete angestrahlt und verblasst wieder
    licht = None
    for n, t in enumerate(START):
        u = f - t - STEIGT
        if 0 <= u < HAELT + 14:
            licht = (FARBEN[n], 1 if u < HAELT else 1 - (u - HAELT) / 14)
    if ALLE + STEIGT <= f < BLEIBT:
        licht = (STREIFEN[((f - ALLE - STEIGT) // 3) % 6], 1)
    if licht:
        c, p = licht
        p = round(p * 5) / 5
        for y in range(16):
            for x in range(64):
                a = bild.px[y][x]
                if a != HIMMEL:
                    ziel = tuple(min(255, round(max(v, 40) * w / 255)) for v, w in zip(a, c))
                    bild.px[y][x] = mischen(a, ziel, p)
                elif p > 0.5:
                    bild.px[y][x] = mischen(a, tuple(v // 4 for v in c), 0.5)
    # die Raketen selbst
    for n, t in enumerate(START):
        x, y = SEITE[n]
        aufstieg(bild, f - t, x, y, 13, STEIGT, FARBEN[n])
        feuerblume(bild, f - t - STEIGT, x, y, FARBEN[n], 5, 30)
    for n, (x, y) in enumerate(((6, 5), (18, 4), (46, 4), (58, 5))):
        c = STREIFEN[(0, 3, 4, 2)[n]]
        aufstieg(bild, f - ALLE, x, y, 13, STEIGT, c)
        feuerblume(bild, f - ALLE - STEIGT, x, y, c, 4, 34)
    if f >= FROH + 6:
        herzchen(bild, 14, 3 + (f // 10) % 2)
        herzchen(bild, 50, 4 - (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 205)
