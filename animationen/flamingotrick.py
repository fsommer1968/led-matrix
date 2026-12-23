"""Der Flamingo steht im Schnee auf einem Bein, die Maus und der kleine Bär staunen und machen es ihm nach, sie wackeln, aber sie stehen. Da lächelt der Flamingo und zieht auch noch das andere Bein hoch, und er steht immer noch in der Luft, die beiden versuchen es auch, und plumps, sitzen sie im Schnee."""
import math

from szene import szene
from _beiwerk import ausruf
from _buehne import draussen
from _fundgrube import flamingo
from _gestalten import MAUS, MF
from _kramladen import benommen
from _raffen import gerafft
from _sammelsurium import BAERCHEN, BCF
from _stell import zu

NAME = "flamingotrick"
TITEL = "Der Trick des Flamingos"
MODELL = "Opus 5.6"

HIMMEL = (40, 78, 176)
EINS, NACH, KEINS, STAUNT, HOPST, PLUMPS, UNTEN, ENDE = 24, 54, 112, 124, 160, 174, 180, 252


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL)


def schief(b, x, y, zeilen, farben, weit):
    """Figur, die oben um weit Spalten schwankt."""
    n = len(zeilen)
    breit = max(map(len, zeilen))
    for k, z in enumerate(zeilen):
        b.figur(round(x - breit / 2) + round(weit * (n - 1 - k) / (n - 1)), y - n + 1 + k, [z.ljust(breit, ".")], farben)


def extra(bild, f, leer):
    # der Flamingo
    beine = 2 if f < EINS else 1 if f < KEINS else 0
    fy = 13
    schwebt = f >= KEINS + 2
    if schwebt:
        fy = 13 + (1 if (f // 12) % 2 else 0)
    flamingo(bild, 32, fy, beine, zu_=f % 60 in (12, 13, 14) or KEINS - 14 <= f < KEINS + 8 or f > UNTEN + 10 and (f // 12) % 3 == 0)
    if schwebt:                                         # sein Schatten auf dem Schnee
        bild.rechteck(29, 14, 6, 1, (150, 168, 220))
    # Maus und Bär
    if f < NACH:
        lage = "steht"
    elif f < HOPST:
        lage = "eins"
    elif f < PLUMPS:
        lage = "luft"
    else:
        lage = "sitzt"
    wackelt = 1.5 * math.sin(f * 0.5) if lage == "eins" and (f - NACH) % 40 < 26 else 0
    u = f - HOPST
    hoch = 0 if lage != "luft" else 3 * min(1, u / 4) if u < 10 else 3 * (1 - ((u - 10) / 4) ** 2)
    for n, x in enumerate((9, 55)):
        z = list(BAERCHEN if n else MAUS)
        fb = BCF if n else MF
        if n:
            if zu(f, 50, 14) or f > UNTEN + 26 and (f // 9) % 2:
                z[2] = "bobbbob"
            if EINS + 6 <= f < EINS + 20 or STAUNT <= f < STAUNT + 22 or PLUMPS - 4 <= f < UNTEN + 10:
                z[4] = ".bkkkb."
        elif zu(f, 44, 8) or f > UNTEN + 26 and (f // 9) % 2 == 0:
            z[2] = ".bbbba"
        y = 13
        if lage == "eins":                              # ein Bein in der Luft
            if n:
                z[-1] = "....bb."
                z[-2] = "obooob."
            else:
                z = z[:-1] + ["abbb..", "...b.."]
        elif lage == "luft":
            y = 13 - round(hoch)
            if n:
                z = z[:-1]
                y -= 1
        elif lage == "sitzt":
            y = 14
            z = z[:-1] + (["bb...bb"] if n else ["abbbb."])
        schief(bild, x, y, z, fb, wackelt * (1 if n else -1))
    # der Schnee stiebt, wenn sie sitzen, dann kreisen Sterne
    v = f - PLUMPS
    if 0 <= v < 12:
        for x in (9, 55):
            for s in (-1, 1):
                for k in range(3):
                    bild.setze(x + s * (5 + v * (0.2 + 0.12 * k)), 13 - (2 + k) * math.sin(math.pi * v / 12), (255, 255, 255))
    if UNTEN <= f < UNTEN + 26:
        benommen(bild, f, 9, 6, weit=3)
        benommen(bild, f + 5, 55, 5, weit=4)
    for t in (EINS + 6, STAUNT):
        if t <= f < t + 16:
            ausruf(bild, 9, 3)
            ausruf(bild, 55, 1)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 253)
