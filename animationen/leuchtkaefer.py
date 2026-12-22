"""Die Rakete macht nur pft und fällt um, und das Kind ist ganz enttäuscht. Da steigen aus seiner Laterne lauter Leuchtkäfer auf und fliegen ihm am Himmel eine Blume, ein Herz und einen Stern."""
import math

from szene import szene
from _buehne import draussen, weich

NAME = "leuchtkaefer"
TITEL = "Das Leuchtkäferfeuerwerk"
MODELL = "Opus 5.6"

HIMMEL = (10, 16, 62)
BLUME = ["....ooo....", "....ooo....", ".oo..o..oo.", ".ooo.o.ooo.", "...oo.oo...", "....o.o....", "...oo.oo...", ".ooo.o.ooo.", ".oo..o..oo.", "....ooo....", "....ooo...."]
HERZ = ["..ooo...ooo..", ".o...o.o...o.", "o.....o.....o", "o...........o", "o...........o", ".o.........o.", "..o.......o..", "...o.....o...", "....o...o....", ".....o.o.....", "......o......"]
STERN = ["......o......", ".....o.o.....", ".....o.o.....", "oooooo.oooooo", ".o.........o.", "..o.......o..", "...o.....o...", "...o..o..o...", "..o..o.o..o..", "..o.o...o.o..", ".oo.......oo."]
CX, N = 45, 40
FARBEN = ((235, 255, 90), (190, 240, 60))
PFT, KIPPT, STEIGT, BILD1, WEG1, BILD2, WEG2, BILD3, WEG3, ENDE = 22, 34, 62, 98, 122, 144, 168, 190, 232, 252
KX = 6


def punkte(z):
    """N gleichmäßig verteilte Ziele auf der Figur, nach Winkel sortiert (kurze Wege beim Umbau)."""
    alle = [(x - len(z[0]) // 2, y - 5) for y, r in enumerate(z) for x, c in enumerate(r) if c == "o"]
    alle.sort(key=lambda p: (math.atan2(p[1], p[0]), p[0] ** 2 + p[1] ** 2))
    return [alle[k * len(alle) // N] for k in range(N)] if len(alle) >= N else [alle[k % len(alle)] for k in range(N)]


ZIELE = [punkte(BLUME), punkte(HERZ), punkte(STERN)]


def hinten(bild, f, leer):
    draussen(bild, leer, himmel=HIMMEL)


def kaefer(bild, f):
    if f < STEIGT:
        return
    for k in range(N):
        verz = (k * 7 % N) * 0.35
        lx, ly = KX + 11, 10                            # aus der Laterne
        orte = [(lx, ly)] + [(CX + z[k][0], 6 + z[k][1]) for z in ZIELE] + [(66 + k % 9, (k * 5) % 14 - 2)]
        zeiten = ((STEIGT + verz, BILD1), (WEG1, BILD2), (WEG2, BILD3), (WEG3 + verz * 0.5, WEG3 + 22))
        x, y = orte[0]
        unterwegs = False
        for n, (t0, t1) in enumerate(zeiten):
            if f >= t0:
                p = weich(f, t0, t1)
                bauch = math.sin(math.pi * p)
                x = orte[n][0] + (orte[n + 1][0] - orte[n][0]) * p + 2 * bauch * math.sin(k * 2.4 + f * 0.1)
                y = orte[n][1] + (orte[n + 1][1] - orte[n][1]) * p + 1.5 * bauch * math.cos(k * 1.7 + f * 0.12) - (2 * bauch if n == 0 else 0)
                unterwegs = p < 1
        if f < STEIGT + verz:
            continue
        if 0 <= round(y) < 14:
            bild.setze(x, y, FARBEN[(k + f // (5 if unterwegs else 9)) % 2])


def extra(bild, f, leer):
    # die Rakete auf ihrem Stab
    if f < KIPPT:
        wackelt = (f // 2) % 2 if f >= PFT else 0
        bild.rechteck(24 + wackelt, 7, 2, 4, (235, 40, 60))
        bild.setze(24 + wackelt, 6, (255, 220, 60))
        bild.setze(25 + wackelt, 6, (255, 220, 60))
        bild.rechteck(24, 11, 1, 3, (200, 150, 90))
    else:                                               # umgefallen
        bild.rechteck(24, 13, 3, 1, (200, 150, 90))
        bild.rechteck(27, 12, 4, 2, (235, 40, 60))
        bild.rechteck(31, 12, 1, 2, (255, 220, 60))
    if PFT <= f < PFT + 22:                             # ein kümmerliches Wölkchen
        u = f - PFT
        bild.rechteck(26 + u // 4, 10 - u // 5, 3, 2, (150, 155, 185) if u < 14 else (90, 96, 135))
    # das Kind, erst enttäuscht, dann begeistert
    froh = f >= STEIGT + 20
    jubelt = f >= BILD3 or BILD2 <= f < BILD2 + 20
    y = 3 - (1 if jubelt and (f // 6) % 2 else 0)
    x = KX
    bild.rechteck(x + 2, y - 1, 2, 1, (255, 255, 255))
    bild.rechteck(x + 1, y, 4, 1, (235, 30, 50))
    bild.rechteck(x, y + 1, 6, 1, (255, 255, 255))
    bild.rechteck(x, y + 2, 6, 4, (255, 205, 165))
    for ax in (x + 1, x + 4):
        bild.rechteck(ax, y + (2 if froh else 3), 1, 2, (20, 20, 40))
    if froh:
        bild.rechteck(x + 2, y + 5, 3, 1, (220, 30, 60))
    elif f >= KIPPT:
        bild.rechteck(x + 2, y + 5, 2, 1, (150, 80, 70))
    bild.rechteck(x, y + 6, 6, 3, (40, 120, 235))
    bild.rechteck(x + 1, y + 9, 1, 14 - y - 9, (60, 60, 130))
    bild.rechteck(x + 4, y + 9, 1, 14 - y - 9, (60, 60, 130))
    if jubelt:
        bild.rechteck(x - 1, y + 4, 1, 3, (40, 120, 235))
        bild.rechteck(x + 6, y + 4, 1, 3, (40, 120, 235))
    # die Laterne neben ihm
    lx = KX + 9
    offen = f >= STEIGT - 6
    bild.rechteck(lx, 9, 5, 5, (170, 110, 50))
    voll = f < STEIGT + 14
    bild.rechteck(lx + 1, 10, 3, 3, (235, 255, 90) if voll and (f // 5) % 2 else (200, 235, 70) if voll else (60, 70, 60))
    if offen:
        bild.rechteck(lx + 5, 7, 1, 2, (170, 110, 50))
    else:
        bild.rechteck(lx, 8, 5, 1, (210, 150, 80))
        bild.setze(lx + 2, 7, (210, 150, 80))
    kaefer(bild, f)


bilder = szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra)
