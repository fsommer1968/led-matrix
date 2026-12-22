"""Der Storch hat den Flug in den Süden verpasst und hüpft im Schnee von einem kalten Bein auf das andere. Da bringt ihm das Kind einen einzigen roten Gummistiefel, und mehr braucht er nicht, denn er steht ja immer nur auf einem Bein."""
import math

from szene import eff, gestalt, szene
from _buehne import draussen, weich

NAME = "storchenstiefel"
TITEL = "Der Storchenstiefel"
MODELL = "Opus 5.6"

HIMMEL, WEISS, SCHWARZ, SCHNABEL, BEIN, KALT = (52, 104, 200), (255, 255, 255), (20, 22, 44), (255, 80, 40), (255, 80, 50), (120, 200, 255)
ROT, SOHLE = (235, 35, 55), (150, 15, 30)
STORCH = ["..........www.......", "..........wkwsss....", "..........wwwssssss.", "..........ww........", ".wwwwwwwwwww........", "bbwwwwwwwwww........", "bbbbwwwwwww.........", "bbbb.wwwww.........."]
SX = 14
TAKT = 16
KIND, DA, STELLT, SCHLUEPFT, STEHT, WINKT, ENDE = 74, 108, 118, 134, 146, 160, 246


def hinten(bild, f, leer):
    draussen(bild, leer, himmel=HIMMEL)
    for n in range(7):
        v = (f * 0.28 + n * 5.3) % 17
        x = (n * 11 + 4 + round(math.sin(v * 0.6 + n))) % 64
        if v < 13:
            bild.setze(x, v, (215, 228, 255))


def stiefel(bild, x, y):
    """Gummistiefel, unten links bei (x, y)."""
    bild.rechteck(x, y - 4, 3, 4, ROT)
    bild.rechteck(x, y - 1, 5, 1, ROT)
    bild.rechteck(x, y, 5, 1, SOHLE)
    bild.rechteck(x, y - 4, 3, 1, (255, 255, 255))


def storch(bild, f):
    huepft = f < SCHLUEPFT
    phase = f % TAKT
    links = (f // TAKT) % 2 == 0                        # welches Bein gerade steht
    hoch = 0
    if huepft and phase < 6 and f > 8:
        hoch = round(2 * math.sin(math.pi * phase / 6))
    if SCHLUEPFT <= f < STEHT:
        hoch = round(2 * math.sin(math.pi * (f - SCHLUEPFT) / (STEHT - SCHLUEPFT)))
    wackel = 1 if huepft and phase >= 10 and (f // 2) % 2 else 0
    x = SX + wackel
    y = 1 - min(1, hoch)
    knie = y + 8
    c = {"w": WEISS, "b": SCHWARZ, "k": SCHWARZ, "s": SCHNABEL}
    # Beine zuerst
    if f < SCHLUEPFT:
        steh, hebt = (x + 5, x + 8) if links else (x + 8, x + 5)
    else:
        steh, hebt = x + 8, x + 5
    fuss = 13 - hoch
    farbe = KALT if huepft and phase >= 7 else BEIN
    for yy in range(knie, fuss + 1):
        kalt = farbe == KALT and yy >= fuss - (phase - 6) // 2
        bild.setze(steh, yy, KALT if kalt else BEIN)
    if f < SCHLUEPFT:
        bild.rechteck(steh, fuss, 2, 1, KALT if farbe == KALT else BEIN)
    bild.rechteck(hebt, knie, 1, 2, BEIN)               # das andere ist angezogen
    bild.rechteck(hebt - 3, knie + 2, 4, 1, BEIN)
    bild.figur(x, y, STORCH, c)
    if f >= STEHT + 6 or f % 50 in (30, 31, 32):        # zufrieden
        bild.setze(x + 11, y + 1, (150, 150, 185))
    if huepft and phase >= 9 and f < DA:                # der Schnabel klappert
        if (f // 2) % 2:
            bild.rechteck(x + 13, y + 3, 4, 1, SCHNABEL)


def extra(bild, f, leer):
    if f >= STELLT:
        if f < SCHLUEPFT:
            p = min(1, (f - STELLT) / 8)
            stiefel(bild, round(39 - 15 * p), 13)
        else:
            stiefel(bild, SX + 7, 13)
    storch(bild, f)
    if f >= SCHLUEPFT + 6:
        stiefel(bild, SX + 7, 13)
    if f >= KIND:                                       # das Kind bringt den Stiefel
        x = 66 - 20 * min(1, (f - KIND) / (DA - KIND))
        geht = f < DA
        z, c = gestalt("kind_gelb", "geht" if geht else "jubelt" if f >= STEHT else "steht", (f // 4) % 2 if geht else 0)
        hop = 1 if f >= STEHT and (f // 6) % 2 else 0
        bild.figur(round(x) - 3, 13 - len(z) + 1 - hop, z, c, spiegeln=True)
        if f < STELLT:
            stiefel(bild, round(x) - 8, 11 - (f // 4) % 2 * (1 if geht else 0))


bilder = szene("kammer", [], [eff("ausruf", DA - 8, 16, 41, 0), eff("herz", STEHT + 10, 26, 38, 4), eff("herz", STEHT + 44, 24, 38, 4)], ende=ENDE, hinten=hinten, extra=extra)
