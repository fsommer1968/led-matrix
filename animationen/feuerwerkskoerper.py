"""Die kleine dicke Rakete schafft es nicht vom Boden weg und plumpst wieder hin, da zieht sie sich ein Stirnband an und trainiert, sie stemmt Hanteln, macht Kniebeugen und hüpft mit dem Springseil, bis sie dicke Muskeln hat. Um Mitternacht zischt sie höher als alle anderen und platzt zum größten Feuerwerk von allen."""
import math

from szene import szene
from _beiwerk import tropfen
from _buehne import draussen, huepft
from _form import mal
from _gestalten import maus
from _manege import herzen
from _raffen import gerafft
from _stell import zu
from _strahlen import strahlen

NAME = "feuerwerkskoerper"
TITEL = "Der Feuerwerkskörper"
MODELL = "Opus 5.6"

NACHT = (18, 22, 88)
ROT, ROT_D, SPITZE, WEISS, K = (240, 50, 70), (180, 24, 60), (255, 210, 60), (255, 255, 255), (30, 20, 60)
ARM = (255, 170, 110)
DICK = ["....yy....", "...yyyy...", "..rrrrrr..", ".rwwrrwwr.", ".rwkrrwkr.", "rrrrrrrrrr", "rrrrmmrrrr", ".rrrrrrrr.", "..dddddd.."]
SCHLANK = ["....yy....", "...yyyy...", "..rrrrrr..", "..wwrrww..", "..wkrrwk..", "..rrrrrr..", "..rmmmmr..", "..rrrrrr..", "..dddddd.."]
RF = {"y": SPITZE, "r": ROT, "d": ROT_D, "w": WEISS, "k": K, "m": (120, 20, 60)}
V1, PLUMPS, BAND, STEMMT, BEUGT, SEIL, STARK, DUCKT, LOS, PLATZT, ENDE = 12, 40, 56, 66, 98, 124, 152, 168, 178, 192, 254
X = 36


def hinten(bild, f, leer):
    draussen(bild, leer, NACHT)
    for x, y in ((5, 2), (22, 1), (50, 3), (61, 6)):
        bild.setze(x, y, (140, 150, 220))
    if f < STARK:                                       # die anderen Raketen, ganz klein in der Ferne
        for k, (t, x, c) in enumerate(((4, 56, (120, 230, 255)), (60, 58, (140, 255, 140)), (110, 55, (255, 220, 120)))):
            u = f - t
            if 0 <= u < 14:
                bild.setze(x, 13 - u * 0.65, (255, 220, 150))
            strahlen(bild, f, t + 14, x, 4, (c, WEISS), 3, NACHT, 22)


def rakete(b, x, y, f, fit, haltung="steht", band=False, platt=0):
    """Rakete mit Gesicht, 10 breit und 9 hoch, unterste Zeile y; haltung = wohin die Arme zeigen."""
    x, y = round(x), round(y)
    z = list(SCHLANK if fit else DICK)
    if zu(f, 46, 12):
        z[3], z[4] = z[3].replace("w", "r"), z[4].replace("w", "d").replace("k", "d")
    if platt:                                           # vom Plumps gestaucht
        z = z[:5] + z[6:7] + z[8:]
        z = [z[0]] + z[2:]
    mal(b, x + 0.5, y, z, RF)
    if band:
        by = y - 4 if platt else y - 6
        b.rechteck(x - 2 - (not fit), by, 6 + 2 * (not fit), 1, (90, 220, 255))
        b.setze(x + 4 + (not fit), by + 1 - (f // 5) % 2, (90, 220, 255))
    s0 = 3 if fit else 5
    for s in (-1, 1):
        ax = x + (s0 + 1 if s > 0 else -s0)
        if haltung == "hoch":                           # die Arme stemmen etwas über den Kopf
            b.linie(ax, y - 3, ax + s, y - 5, ARM)
            b.rechteck(ax + s, y - 9, 1, 5, ARM)
        elif haltung == "halb":
            b.linie(ax, y - 3, ax + s, y - 4, ARM)
            b.rechteck(ax + s, y - 6, 1, 3, ARM)
        elif haltung == "vorn":
            b.rechteck(ax if s > 0 else ax - 1, y - 3, 2, 1, ARM)
        elif haltung == "muskel":                       # Bizeps zeigen
            b.rechteck(ax if s > 0 else ax - 2, y - 4, 3, 2, ARM)
            b.rechteck(ax + s * 2, y - 7, 1, 3, ARM)
            b.rechteck(ax + s, y - 5, 1, 1, ARM)
            b.rechteck(ax + s * 2 - (s < 0), y - 8, 2, 2, ARM)
        else:
            b.rechteck(ax, y - 3, 1, 2, ARM)


def hantel(b, x, y):
    b.rechteck(x - 7, y, 15, 1, (200, 210, 240))
    for s in (-8, 7):
        b.rechteck(x + s, y - 1, 2, 3, (120, 130, 200))


def extra(bild, f, leer):
    fit = f >= SEIL + 12
    if f < V1:
        rakete(bild, X, 13, f, False)
    elif f < PLUMPS:                                    # sie faucht und kommt kaum hoch
        h = 3 * math.sin(min(1, (f - V1) / (PLUMPS - V1 - 6)) * math.pi)
        if f < PLUMPS - 8:
            for k in range(4):
                bild.setze(X - 1 + k, 14 - round(h) + (f + k) % 2, (255, 190, 50) if (f + k) % 3 else (255, 110, 40))
        rakete(bild, X, 13 - h, f, False, platt=1 if f >= PLUMPS - 5 else 0)
        if f >= PLUMPS - 6:
            for s in (-1, 1):
                for k in range(3):
                    bild.setze(X + s * (7 + k + (f - PLUMPS + 6) * 0.5), 12 - k, WEISS)
    elif f < STEMMT:
        rakete(bild, X, 13, f, False, band=f >= BAND)
        if f < BAND:
            tropfen(bild, f, X + 7, 4, (150, 220, 255))
    elif f < BEUGT:                                     # Hanteln
        hoch = (f - STEMMT) % 16 >= 8
        rakete(bild, X, 13, f, False, "hoch" if hoch else "halb", band=True)
        hantel(bild, X, 3 if hoch else 6)
        tropfen(bild, f, X + 11, 8, (150, 220, 255))
    elif f < SEIL:                                      # Kniebeugen
        tief = (f - BEUGT) % 12 >= 6
        rakete(bild, X, 13, f, False, "vorn", band=True, platt=1 if tief else 0)
        tropfen(bild, f, X + 9, 5, (150, 220, 255))
    elif f < STARK:                                     # Springseil
        w = (f - SEIL) * 2 * math.pi / 14
        h = max(0, round(2.4 * math.sin(w + 0.4)))
        rakete(bild, X, 13 - h, f, fit, "vorn", band=True)
        yy = 7 - 6.5 * math.sin(w - math.pi / 2)
        for k in range(-8, 9):
            y = 9 - h + (yy - 9 + h) * (1 - (k / 8) ** 2)
            if math.sin(w - math.pi / 2) < 0.2 and abs(k) < 6 and y < 13 - h and y > 4 - h:
                continue                                # hinter ihrem Körper
            bild.setze(X + 0.5 + k, min(13, y), (255, 235, 120))
    elif f < DUCKT:                                     # was für Muskeln!
        rakete(bild, X, 13, f, True, "muskel", band=True)
    elif f < LOS:
        rakete(bild, X, 13, f, True, "steht", band=True, platt=1)
        if (f // 2) % 2:
            bild.rechteck(X - 4, 13, 10, 1, (255, 200, 80))
    elif f < PLATZT:                                    # und los
        u = f - LOS
        y = 13 - 0.14 * u * u - u * 0.5
        rakete(bild, X, y, f, True, "hoch", band=True)
        for k in range(10):
            yy = y + 1 + k
            if yy < 14:
                bild.rechteck(X - 1 + (k + f) % 2, round(yy), 2 if k > 4 else 3, 1, ((255, 250, 200), (255, 210, 70), (255, 140, 40), (150, 60, 60))[min(3, k // 3)])
    else:                                               # das größte Feuerwerk von allen
        gross(bild, f)
    # die Maus zählt mit
    h = huepft(f, 3, 9) if PLATZT + 6 <= f < 246 else 0
    maus(bild, 12, 13 - h, f)
    if BAND <= f < STARK:                               # mit der Trillerpfeife
        bild.rechteck(15, 11, 2, 1, (255, 220, 80))
        if (f // 8) % 2:
            for k in (0, 2):
                bild.setze(19, 9 + k, (255, 240, 170))
    if STARK <= f < DUCKT:
        herzen(bild, f, STARK, ((20, 5),), farbe=(255, 110, 160))


def gross(b, f):
    """Drei Ringe aus Funken füllen den ganzen Himmel, dazu regnet es Gold."""
    u = f - PLATZT
    for ring, (t, r1, n, c) in enumerate(((0, 26, 28, (255, 90, 120)), (4, 18, 22, (255, 225, 90)), (8, 10, 14, (120, 230, 255)), (26, 26, 28, (140, 255, 140)), (30, 17, 20, (255, 150, 220)))):
        v = u - t
        if 0 <= v < 30:
            r = r1 * (1 - (1 - min(1, v / 14)) ** 2)
            for k in range(n):
                w = 2 * math.pi * k / n + 0.1 * ring
                x, y = X + r * math.cos(w), 6 + r * 0.42 * math.sin(w) + 0.004 * v * v
                hell = c if v < 20 or (f + k) % 2 else tuple(q // 2 for q in c)
                if y < 13.4:
                    b.setze(x, y, hell)
                    if v < 14:
                        b.setze(x - math.cos(w) * 1.6, y - 0.42 * math.sin(w) * 1.6, WEISS if ring % 2 else c)
    if u < 5:
        b.rechteck(X - 2, 4, 5, 5, (255, 250, 220))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
