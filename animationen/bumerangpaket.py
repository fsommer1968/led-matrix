"""Der Wichtel wirft dem Rentier ein Geschenk mit goldener Schleife zu, doch das Päckchen dreht mitten in der Luft um und fliegt immer wieder zu ihm zurück. Beim dritten Mal reißt das rote Papier ab, und es ist ein Bumerang, und nun werfen sich ihn die beiden vergnügt zu."""
import math

from szene import szene
from _form import mal, zeichen
from _gestalten import huepft
from _krimskrams import wegpunkt
from _neubau import WEISS, wichtel
from _raffen import gerafft
from _rappelkiste import stube
from _setzkasten import herzchen
from _stell import zu

NAME = "bumerangpaket"
TITEL = "Das Bumerangpaket"
MODELL = "Opus 5.6"

WAND = (60, 96, 190)
RENTIER = ["g..g..g..g.....", ".gg....gg......", "..gg..gg.......", "...bbbbbe......", "..bbkbbbe......", "nmmbbbbb.......", "mmmmbbbb.......", "....bbb.......w", "....rrrbbbbbbbw", "....bbbbbbbbbb.", "....bbbbbbbbbb.", ".....bb.dd.bb..", ".....bb.dd.bb..", ".....hh.hh.hh.."]
RF = {"g": (255, 226, 150), "b": (206, 128, 66), "d": (160, 92, 50), "e": (240, 180, 140), "k": (24, 14, 34), "m": (250, 214, 170), "n": (255, 40, 60), "r": (50, 180, 100), "w": (255, 250, 240), "h": (90, 50, 60)}
ROT, GOLD, HOLZ, HOLZ_H = (236, 40, 66), (255, 214, 60), (255, 196, 80), (255, 250, 220)
WX, RX = 6, 55
W1, W2, W3, FLUG, REISST, STAUNT, W4, FAENGT, W5, ENDE = 34, 80, 124, 34, 158, 164, 180, 202, 212, 250


def geschenk(b, x, y, kippt=0):
    """Rotes Geschenk mit goldenem Band und Schleife, 9 breit und 9 hoch, Mitte bei (x, y); kippt = schaukelt im Flug nach links oder rechts."""
    x, y = round(x), round(y)
    for r in range(7):
        dx = round(kippt * (3 - r) / 3)
        b.rechteck(x - 4 + dx, y - 2 + r, 9, 1, (180, 24, 54) if r == 0 else ROT)
        b.setze(x + dx, y - 2 + r, GOLD)
    b.rechteck(x - 4, y + 1, 9, 1, GOLD)
    k = round(kippt * 1.4)
    for s in (-1, 1):
        b.rechteck(x + k + (1 if s > 0 else -3), y - 4, 3, 1, GOLD)
        b.setze(x + k + s, y - 3, GOLD)
    b.setze(x + k, y - 3, (220, 150, 40))


def bumerang(b, x, y, w):
    """Bumerang aus zwei schmalen langen Armen mit roten Spitzen, um w (Bogenmaß) gedreht."""
    x, y = round(x), round(y)
    for s in (-1, 1):
        a = w + s * 0.9 + math.pi / 2
        for q in range(8):
            c = ROT if q > 5 else HOLZ_H if q == 4 else HOLZ
            b.rechteck(round(x + q * math.cos(a)), round(y - 2 + q * math.sin(a)), 2, 2, c)


def bahn(p):
    """Hinaus bis vor das Rentier, dort dreht es um und kommt zurück."""
    w = 2 * math.pi * p
    return 17 + 11.5 * (1 - math.cos(w)), 7 - 2.2 * math.sin(w)


def extra(bild, f, leer):
    stube(bild, leer, WAND)
    froh = f >= FAENGT
    # das Rentier wartet auf sein Geschenk
    z = list(RENTIER)
    if zu(f, 52, 20) or froh and (f // 9) % 2:
        z[4] = z[4].replace("k", "d")
    mal(bild, RX + 0.5, 13, z, RF)
    if 12 <= f < W1:
        herzchen(bild, 40, 0 + (f // 8) % 2)
    # der Wichtel
    wirft = any(t <= f < t + 8 for t in (W1, W2, W3, W4))
    bekommt = any(t + FLUG <= f < t + FLUG + 5 for t in (W1, W2, W3))
    wichtel(bild, WX - (1 if bekommt else 0), 13 - (huepft(f, 1, 8) if froh else 0), f, arme="hoch" if froh or f < W1 else "vor", froh=froh, staunt=REISST <= f < W4)
    # das Päckchen: erst hochgehalten, dann dreimal hinaus und zurück
    if f < W1:
        geschenk(bild, 17, 8 - (f // 8) % 2)
    elif f < REISST:
        for t in (W3, W2, W1):
            if f >= t:
                p = (f - t) / FLUG
                break
        if p < 1:
            x, y = bahn(p)
            geschenk(bild, x, y, 1.6 * math.sin(p * 6 * math.pi))
            if 0.2 < p < 0.8:                           # ein paar Striche zeigen den Schwung
                qx, qy = bahn(p - 0.13)
                bild.rechteck(round(qx) - 1, round(qy), 2, 1, (190, 214, 255))
        else:
            geschenk(bild, 17, 8)
        if p >= 1 and t != W3:
            zeichen(bild, f, "frage", 0, 999, 42, 1, (255, 236, 90))
    elif f < W4:
        u = f - REISST                                  # das Papier reißt ab
        geschenk(bild, 17, 8) if u < 3 else bumerang(bild, 17, 6, 0)
        if u < 22:
            for k in range(9):
                w = k * 0.7
                px, py = 17 + (2 + 0.7 * u) * math.cos(w), 6 + (1 + 0.25 * u) * math.sin(w) + 0.015 * u * u
                if py < 13:
                    bild.rechteck(round(px), round(py), 2 if k % 2 else 1, 1, GOLD if k % 3 == 0 else ROT)
        zeichen(bild, f, "ausruf", STAUNT, 14, 28, 1, (255, 236, 90))
        zeichen(bild, f, "ausruf", STAUNT, 14, 43, 1, (255, 236, 90))
    else:                                               # jetzt werfen sie sich den Bumerang zu
        p = ((f - W4) % 44) / 44
        x, y = bahn(p)
        bumerang(bild, x, y, p * 4 * math.pi)
        if f >= FAENGT:
            herzchen(bild, 32, 0)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 206)
