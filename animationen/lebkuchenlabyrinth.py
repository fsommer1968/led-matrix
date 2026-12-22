"""Am Ende des Labyrinths aus Lebkuchen liegt ein großer Käse, die Maus läuft in eine Sackgasse und dann in noch eine, da knurrt ihr der Magen, und sie frisst sich einfach geradewegs durch alle Wände. Als sie beim Käse ankommt, ist sie so satt, dass sie ihn nur noch als Kopfkissen nimmt."""
from szene import szene
from _beiwerk import zzz
from _form import mal
from _pfad import pfad
from _raffen import gerafft
from _stell import zu

NAME = "lebkuchenlabyrinth"
TITEL = "Das Labyrinth aus Lebkuchen"
MODELL = "Opus 5.6"

BODEN, WAND, GUSS = (44, 26, 92), (206, 122, 58), (255, 246, 230)
MAUS = [".aa...", ".bbkba", ".bbbb.", "abbb.."]
DICK = ["..aa...", ".bbbbb.", ".bbbkba", ".bbbbb.", "abbbb.."]
RUND = ["..aaa...", ".bbbbbb.", "bbbbbkba", "bbbbbbb.", "bbbbbbb.", "abbbbb.."]
SCHLAEFT = ["....aa..", "..bbbbb.", ".bbbkkba", "bbbbbbb.", "abbbbbb."]
MF = {"a": (255, 120, 160), "b": (206, 209, 234), "k": (16, 12, 30)}
KAESE = ["....yy", "..yyyy", "yyoyyy", "yyyyoy", "oyyyyy"]
KF = {"y": (255, 220, 60), "o": (220, 146, 30)}
# senkrechte Wände: (Spalte 0-9, Reihe 0-2); waagrechte Durchgänge: (Zelle, zwischen Reihe r und r+1)
SENKRECHT = [(0, 0), (0, 2), (1, 1), (3, 0), (3, 1), (4, 1), (4, 2), (5, 0), (5, 1), (6, 1), (6, 2), (7, 1), (8, 0), (8, 1), (9, 0), (9, 1), (9, 2)]
OFFEN = [(0, 0), (0, 1), (3, 1), (4, 0), (5, 1), (6, 0), (7, 1), (8, 0)]
WEG = [(0, -5, 7.5), (12, 3.5, 7.5), (19, 3.5, 2.5), (34, 17.5, 2.5), (48, 17.5, 2.5), (62, 3.5, 2.5), (72, 3.5, 12.5), (90, 24.5, 12.5), (97, 24.5, 7.5), (122, 24.5, 7.5)]
FRISST = tuple(122 + 16 * k for k in range(5))          # an diesen Bildern beginnt eine Wand
SATT, SCHLAF, ENDE = 202, 212, 254


def labyrinth(b, f):
    b.rechteck(0, 0, 64, 16, BODEN)
    for r in (0, 5, 10, 15):
        b.rechteck(0, r, 64, 1, WAND)
    for c, r in OFFEN:
        b.rechteck(7 * c + 1, 5 * r + 5, 6, 1, BODEN)
    for c, r in SENKRECHT:
        b.rechteck(7 * c, 5 * r, 1, 6, WAND)
    for c in range(10):                                 # Zuckerguss an den Ecken
        for r in range(4):
            b.setze(7 * c, 5 * r, GUSS)
    for n, t in enumerate(FRISST):                      # hier hat sie sich durchgefressen
        if f >= t + 4:
            x = 28 + 7 * n
            rest = min(3, (f - t - 4) // 3)
            b.rechteck(x, 7 - rest // 2, 1, 2 + (2 if rest > 1 else rest), BODEN)
            if rest > 2:
                b.rechteck(x, 6, 1, 4, BODEN)
            if n >= 2 and rest > 2:                     # und je dicker sie ist, desto größer das Loch
                b.rechteck(x - 5, 5, 10, 1, BODEN)
                if n >= 3:
                    b.rechteck(x - 5, 10, 10, 1, BODEN)


def hinten(bild, f, leer):
    labyrinth(leer, 0)
    labyrinth(bild, f)
    mal(leer, 59.5, 9, KAESE, KF)


def extra(bild, f, leer):
    mal(bild, 59.5, 9, KAESE, KF)
    if f < FRISST[0]:
        x, y = pfad(f, WEG)
        x2 = pfad(f + 1, WEG)[0]
        links = x2 < x or 48 <= f < 72
        if f in range(40, 48):
            links = (f // 4) % 2 == 0
        z = list(MAUS)
        if zu(f, 40, 24):
            z[1] = ".bbbba"
        if pfad(f + 1, WEG) != (x, y) and (f // 3) % 2:
            z[3] = "a.bbb."
        mal(bild, x, round(y - 2.5) + 4, z, MF, links)
        if 35 <= f < 48:                                # Sackgasse: hier geht es nicht weiter
            for dx, dy in ((0, 0), (1, 0), (2, 1), (1, 2), (1, 4)):
                bild.setze(23 + dx, 0 + dy, (255, 235, 90))
        if 98 <= f < 110:
            for dx, dy in ((0, 0), (1, 0), (2, 1), (1, 2), (1, 4)):
                bild.setze(30 + dx, 5 + dy, (255, 235, 90))
        if 110 <= f:                                    # der Magen knurrt
            for k in range(3):
                bild.setze(19 + 1 - k % 2 + (f // 3) % 2, 6 + k, (255, 120, 120))
        return
    # frisst sich durch: an jeder Wand kaut sie, dann geht sie weiter
    n = sum(f >= t for t in FRISST) - 1
    u = f - FRISST[n]
    x = 24.5 + 7 * n + 7 * min(1, max(0, (u - 9) / 7)) - (1.5 if n >= 3 else 0)
    if n == 4:
        x = 24.5 + 28 - 1.5 + 0.8 * min(1, max(0, (u - 9) / 7))
    x += min(1, u / 3) * (1 if u < 9 else 0)
    z = list(MAUS if n < 1 else DICK if n < 3 else RUND)
    kaut = u < 10 and f < SATT
    if kaut and (f // 3) % 2:
        z = [r[:-1] + "." if r.endswith("ba") else r for r in z]
    if f >= SCHLAF:                                     # der Käse als Kopfkissen
        mal(bild, 52.5, 9, SCHLAEFT, MF)
        zzz(bild, f, 57, 3)
        return
    mal(bild, x, 9 - ((f // 3) % 2 if 10 <= u and n < 3 and f < SATT else 0), z, MF)
    if kaut:
        for k in range(3):                              # Krümel
            bild.setze(28 + 7 * n - 1 + (f + 2 * k) % 4, 6 + (f // 2 + 2 * k) % 4, WAND)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 232)
