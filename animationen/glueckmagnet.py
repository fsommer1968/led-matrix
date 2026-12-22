"""Die Maus findet einen großen roten Magneten, da fliegt ihr alles Glück der Welt entgegen, erst ein Taler, dann ein Kleeblatt, dann ein Hufeisen. Und zuletzt kommt mit flatternden Ohren das Glücksschwein selbst geflogen."""
import math

from szene import eff, szene
from _buehne import draussen, huepft, rakete, scheibe, weich
from _form import mal
from _gestalten import maus
from _stell import platzer, zu

NAME = "glueckmagnet"
TITEL = "Der Glücksmagnet"
MODELL = "Opus 5.6"

HIMMEL = (18, 28, 104)
ROT, ROT_H, POL = (235, 40, 60), (255, 120, 120), (225, 232, 250)
SCHWEIN = ["..........e..e", "..pppppppppppp", ".ppppppppppkpk", "tpppppppppnnnn", ".pppppppppnonn", ".ppppppppppnnn", ".pppppppppppp.", "..pp.pp.pp.pp.", "..hh.hh.hh.hh."]
FLIEGT = [".........ee.ee", "..ppppppeeppee", ".ppppppppppkpk", "tpppppppppnnnn", ".pppppppppnonn", ".ppppppppppnnn", "pppppppppppppp", "hpp.pp..pp..ph", ".............."]
SC = {"p": (255, 135, 178), "e": (232, 66, 124), "k": (25, 5, 25), "n": (255, 190, 214), "o": (170, 30, 80), "t": (232, 66, 124), "h": (190, 60, 110)}
KLEE = [".gg.gg.", "gGggGgg", ".ggggg.", "gGggGgg", ".gg.gg.", "...s..."]
KF = {"g": (50, 205, 80), "G": (150, 250, 140), "s": (30, 130, 60)}
MX = 13                                                 # hier steht die Maus
FINDET, HEBT, KOMMT, SCHWEINT, DA, REITET, ENDE = 22, 34, (50, 80, 110), 146, 176, 192, 254


def hinten(bild, f, leer):
    draussen(bild, leer, himmel=HIMMEL)
    for b in (bild, leer):
        for x, y in ((8, 2), (30, 1), (52, 3)):
            b.setze(x, y, (170, 180, 230))
    for t, x, y, c in ((0, 52, 4, (255, 90, 130)), (18, 9, 4, (255, 220, 80)), (34, 57, 5, (110, 230, 255)), (46, 12, 5, (140, 250, 130))):
        rakete(bild, f, DA + 6 + t, x, y, c, 4)


def magnet(bild, x, y, an):
    """Hufeisenmagnet, die Pole zeigen nach rechts: 7 breit, 7 hoch, Mitte bei (x, y)."""
    x, y = round(x), round(y)
    bild.rechteck(x - 2, y - 3, 3, 2, ROT)
    bild.rechteck(x - 2, y + 2, 3, 2, ROT)
    bild.rechteck(x - 3, y - 2, 2, 5, ROT)
    bild.setze(x - 2, y - 3, ROT_H)
    bild.rechteck(x + 1, y - 3, 2, 2, POL)
    bild.rechteck(x + 1, y + 2, 2, 2, POL)
    if an is not None:                                  # er zieht: kleine Bögen
        for k in range(2):
            r = 5 + k * 3 + (2 - (an // 4) % 3)
            for w in (-0.5, -0.25, 0, 0.25, 0.5):
                bild.setze(x + r * math.cos(w), y + 0.5 + r * math.sin(w), (150, 180, 255))


def taler(bild, x, y, f):
    schmal = (f // 5) % 4 == 3
    scheibe(bild, x, y, 2.1 if not schmal else 1.3, (255, 200, 40))
    if not schmal:
        bild.rechteck(round(x) - 1, round(y) - 1, 1, 3, (255, 245, 170))
        bild.setze(round(x) + 1, round(y), (215, 140, 20))


def hufeisen(bild, x, y):
    x, y = round(x), round(y)
    c, d = (205, 215, 240), (110, 120, 160)
    bild.rechteck(x - 2, y + 2, 5, 1, c)
    bild.rechteck(x - 3, y - 2, 2, 4, c)
    bild.rechteck(x + 2, y - 2, 2, 4, c)
    bild.setze(x - 3, y, d)
    bild.setze(x + 3, y, d)
    bild.setze(x, y + 2, d)


ABLAGE = ((34, 11), (42, 11), (51, 11))                 # hier landet das Glück im Schnee


def ding(bild, n, x, y, f):
    if n == 0:
        taler(bild, x, y, f)
    elif n == 1:
        mal(bild, x, round(y) + 2, KLEE, KF)
    else:
        hufeisen(bild, x, y)


def extra(bild, f, leer):
    ruck = 0
    for n, t in enumerate(KOMMT):                       # jedes Glück ruckt am Magneten
        if t + 14 <= f < t + 20:
            ruck = -2 if f < t + 17 else -1
    # das Schwein
    if f >= SCHWEINT:
        if f < DA:
            p = (f - SCHWEINT) / (DA - SCHWEINT)
            x, y = 76 - 46 * p, 10.5 + 1.6 * math.sin(p * 9)
            z = list(FLIEGT)
            if (f // 3) % 2:                            # die Ohren flattern
                z[0], z[1] = "..............", "..ppppppppppee"
                z[2] = ".pppppppeepkpk"
            mal(bild, x, y, z, SC, True)
        else:
            hoch = huepft(f, 2, 12) if f > REITET + 8 else 0
            z = list(SCHWEIN)
            if zu(f, 50) or f > REITET and (f // 10) % 2:
                z[2] = z[2].replace("k", "e")
            mal(bild, 30, 13 - hoch, z, SC, True)
    # Taler, Kleeblatt und Hufeisen
    for n, t in enumerate(KOMMT):
        if f < t:
            continue
        if f < t + 14:                                  # sausen heran
            p = ((f - t) / 14) ** 1.4
            ding(bild, n, 68 + (MX + 13 - 68) * p, 6 + 2 * math.sin(p * 7), f)
        elif f < t + 24:                                # hängen fest
            ding(bild, n, MX + 13 + ruck, 7, 0)
        else:                                           # und kommen zu den anderen
            p = min(1, (f - t - 24) / 9)
            zx, zy = ABLAGE[n]
            if f >= DA - 6:                             # das Schwein schiebt sie zur Seite
                q = weich(f, DA - 6, DA + 4)
                zx += (45 + 7.5 * n - zx) * q
                zy = 11 - 3 * math.sin(math.pi * q)
            ding(bild, n, MX + 13 + (zx - MX - 13) * p, 7 + (zy - 7) * p - 2 * math.sin(math.pi * p), 0)
    # Maus und Magnet
    if f < HEBT:
        magnet(bild, MX + 6, 10, None)
        maus(bild, -4 + 14 * weich(f, 0, FINDET), 13 - ((f // 3) % 2 if f < FINDET else 0), f)
    elif f < DA:
        q = weich(f, HEBT, HEBT + 6)
        zieht = any(t - 8 <= f < t + 14 for t in KOMMT) or SCHWEINT - 14 <= f < DA
        magnet(bild, MX + 6 + ruck, 10 - 3 * q, f if zieht else None)
        maus(bild, MX - 3 + ruck, 13, f)
        bild.setze(MX + 1 + ruck, 9, (255, 120, 160))
        bild.setze(MX + 2 + ruck, 8, (255, 120, 160))
    else:                                               # plumps – und schon sitzt sie obenauf
        p = min(1, (f - DA) / (REITET - DA))
        hoch = huepft(f, 2, 12) if f > REITET + 8 else 0
        magnet(bild, 9, 10, None)
        maus(bild, MX - 3 + (31 - MX + 3) * p, 13 - 8 * p - 1.2 * math.sin(math.pi * p) - hoch, f, f >= REITET - 6)
    platzer(bild, f, DA, 21, 9, (255, 240, 150), 7, 12)


bilder = szene("kammer", [], [eff("frage", FINDET - 6, 16, 22, 2), eff("ausruf", SCHWEINT - 6, 18, 14, -1), eff("herz", REITET + 10, 26, 20, 2)], ende=ENDE, hinten=hinten, extra=extra)
