"""Ein Fischerboot hat sich im Sturm verirrt. Da geht das Licht im Leuchtturm an, und es findet in den Hafen."""
import math

from basis import GELB, ROT, WEISS, mischen
from szene import R, P, eff, fig, szene, zwischen

NAME = "leuchtturm"
TITEL = "Der Leuchtturm"
MODELL = "Opus 5.5"

BOOT = ["....w......", "....ww.....", "....www....", "....k......", "r...k...rrr", ".rrrrrrrrr.", "..bbbbbbb.."]
FARBEN = {"w": (240, 240, 250), "k": (150, 80, 25), "r": (230, 40, 20), "b": (0, 70, 190)}
AN = 92


def boot_x(f):
    if f < AN + 20:
        return 46 + 10 * math.sin(f / 16)
    return zwischen(f, AN + 20, 226, boot_x(AN + 19), 23)


def wasser(f, x):
    sturm = 1.6 if f < 190 else 0.8
    return 12 + round(sturm * 0.6 * math.sin(x / 4 + f / 6) + sturm * 0.4 * math.sin(x / 7 - f / 9))


def hinten(bild, f, leer):
    if f >= AN:                                 # der Lichtkegel streicht übers Meer
        neig = 0.18 + 0.2 * math.sin((f - AN) / 14)
        for x in range(12, 64):
            mitte = 3 + (x - 9) * neig * 0.6
            halb = 0.6 + (x - 9) * 0.07
            for y in range(13):
                if abs(y - mitte) <= halb:
                    bild.px[y][x] = mischen(bild.px[y][x], (255, 220, 110), 0.5 if abs(y - mitte) < halb * 0.5 else 0.28)
    for b in (bild, leer):
        b.rechteck(0, 10, 12, 6, (70, 72, 95))  # Felsen
        b.rechteck(0, 9, 9, 1, (200, 210, 240))
        for k in range(4):
            b.rechteck(4, 4 + k * 2, 6, 2, ROT if k % 2 == 0 else WEISS)
        b.rechteck(3, 3, 8, 1, (60, 60, 75))
        b.rechteck(5, 1, 4, 2, GELB if f >= AN else (50, 48, 40))
        b.rechteck(5, 0, 4, 1, ROT)


def extra(bild, f, leer):
    x = round(boot_x(f))
    y = wasser(f, x)
    bild.figur(x - 5, y - 6, BOOT, FARBEN, spiegeln=True if f >= AN + 14 else math.cos(f / 16) < 0)
    for b in (bild, leer):
        for wx in range(64):
            if wx < 12:
                continue
            for wy in range(wasser(f, wx), 16):
                b.setze(wx, wy, (70, 130, 220) if wy == wasser(f, wx) else (0, 30, 95))
    for k in range(3 if f < 190 else 0):        # Sturm
        sx = 63 - (f * 3 + k * 29) % 70
        sy = (k * 5 + f) % 12
        bild.rechteck(sx, sy, 2, 1, (120, 140, 190))


bilder = szene("himmel", [], [eff("frage", 30, 24, 52, 0), eff("frage", 64, 20, 46, 0), eff("ausruf", AN + 2, 16, 48, 0), eff("herz", 226, 24, 22, 1)], ende=248, hinten=hinten, extra=extra)
