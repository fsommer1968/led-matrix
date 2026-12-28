"""Der Wichtel wirft dem Rentier ein Geschenk mit goldener Schleife zu, doch das krumme Päckchen dreht mitten in der Luft um und fliegt immer wieder zu ihm zurück. Beim dritten Mal reißt das rote Papier ab, und es ist ein Bumerang, und nun werfen sich ihn die beiden vergnügt zu."""
import math

from szene import szene
from _form import mal, strich, zeichen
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
ROT, GOLD, HOLZ, HOLZ_H = (236, 40, 66), (255, 214, 60), (255, 150, 40), (255, 250, 220)
WX, RX = 6, 55
W1, W2, W3, FLUG, REISST, STAUNT, W4, FAENGT, W5, ENDE = 34, 80, 124, 34, 158, 164, 180, 202, 212, 250


def bogen(b, x, y, w, paket=True, schleife=True):
    """Winkel aus zwei dicken Armen, um w (Bogenmaß) gedreht; als Paket rot mit goldenem Band und Schleife."""
    x, y = round(x), round(y)
    farbe, band = (ROT, GOLD) if paket else (HOLZ, HOLZ_H)
    for s in (-1, 1):
        a = w + s * 0.95 + math.pi / 2
        ex, ey = 5 * math.cos(a), 5 * math.sin(a)
        strich(b, [(x - 1, y - 1), (x - 1 + ex, y - 1 + ey)], farbe, 3)
        for t in (-1, 0, 1):                            # ein Band quer über jeden Arm
            b.setze(x + ex * 0.72 - t * math.sin(a), y + ey * 0.72 + t * math.cos(a), band)
    if paket and schleife:                              # die Schleife sitzt außen auf dem Knick
        n = w + math.pi / 2
        kx, ky = x - 2 * math.cos(n), y - 2 * math.sin(n)
        for q, h in ((-3, 1), (-2, 1), (-1, 0), (0, 0), (1, 0), (2, 1), (3, 1)):
            for v in range(h + 1):
                b.setze(kx - q * math.sin(n) - v * math.cos(n), ky + q * math.cos(n) - v * math.sin(n), GOLD)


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
        bogen(bild, 17, 7 - (f // 8) % 2, 0)
    elif f < REISST:
        for t in (W3, W2, W1):
            if f >= t:
                p = (f - t) / FLUG
                break
        if p < 1:
            x, y = bahn(p)
            bogen(bild, x, y, 0 if p == 0 else p * 4 * math.pi)
            if 0.2 < p < 0.8:                           # ein paar Striche zeigen den Schwung
                qx, qy = bahn(p - 0.13)
                bild.rechteck(round(qx) - 1, round(qy), 2, 1, (190, 214, 255))
        else:
            bogen(bild, 17, 7, 0)
        if p >= 1 and t != W3:
            zeichen(bild, f, "frage", 0, 999, 42, 1, (255, 236, 90))
    elif f < W4:
        u = f - REISST                                  # das Papier reißt ab
        bogen(bild, 17, 7, 0, paket=u < 3)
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
        bogen(bild, x, y, p * 4 * math.pi, paket=False)
        if f >= FAENGT:
            herzchen(bild, 32, 0)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 206)
