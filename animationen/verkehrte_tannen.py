"""Der Weihnachtsmann ist im Stehen eingeschlafen, da schleichen zwei kleine Tannen auf Zehenspitzen herbei und schmücken ihn mit Kugeln, einer Girlande und einem Stern auf der Mütze. Als er aufwacht und an sich hinunterschaut, gehen alle Lichter an ihm an, und zu dritt tanzen sie vergnügt durch den Schnee."""
import math

from szene import szene
from _beiwerk import ausruf, herz
from _buehne import draussen, huepft
from _form import glanz, mal
from _raffen import gerafft
from _requisiten import SANTA, SANTAF
from _stell import zu
from _zutaten import zett

NAME = "verkehrte_tannen"
TITEL = "Die Tannen schmücken zurück"
MODELL = "Opus 5.6"

NACHT = (22, 34, 104)
SX, OBEN = 32, 13
TANNE = ["....g....", "...ggg...", "..ggggg..", "...ggg...", "..ggggg..", ".gwkgwkg.", "..ggggg..", ".ggggggg.", "ggggggggg", "..b...b.."]
TF = {"g": (30, 170, 84), "w": (255, 255, 255), "k": (16, 20, 50), "b": (196, 116, 60)}
KUGEL = ((255, 220, 60), (80, 170, 255), (110, 240, 120), (255, 120, 220))
# Bild, wer hängt auf (-1 links, 1 rechts), Ort am Weihnachtsmann
DINGE = ((56, -1, -4, 9), (72, 1, 4, 9), (112, -1, -2, 11), (112, 1, 2, 11))
KOMMEN, DA, GIRL0, GIRL1, STERN0, STERN1, WACH, LICHT, TANZ, ENDE = 8, 46, 84, 102, 124, 138, 154, 170, 182, 254


def hinten(bild, f, leer):
    draussen(bild, leer, NACHT)
    for b in (bild, leer):
        for x, y in ((5, 2), (17, 1), (46, 2), (59, 3)):
            b.setze(x, y, (170, 180, 235))


def tanne(b, x, y, f, links, froh, streckt=0):
    z = list(TANNE)
    if zu(f, 46, 12 if links else 30) or froh and (f // 9) % 2:
        z[5] = ".ggggggg."
    if (f // 5) % 2 and froh is None:
        z[-1] = "...b.b..."
    mal(b, x, y - streckt, z, TF, links)
    if streckt:                                         # auf Zehenspitzen
        for dx in (-3, 1):
            b.rechteck(round(x) + dx, y - streckt + 1, 1, streckt, TF["b"])


def extra(bild, f, leer):
    wach = f >= WACH
    tanz = f >= TANZ
    schwung = round(4 * math.sin((f - TANZ) * 0.12)) if tanz else 0
    sx, sy = SX + schwung, OBEN
    # der Weihnachtsmann
    z = list(SANTA)
    if not wach or zu(f, 50, 20) or tanz and (f // 9) % 3 == 2:
        z[4] = z[4].replace("k", "h")
    if WACH + 4 <= f < LICHT + 4:                       # er schaut an sich hinunter
        z[4], z[5] = ".hhhhhh.", ".hhkhkn."
    if tanz and (f // 5) % 2:
        z[-1] = "..kkkk.."
    dreht = tanz and (f // 15) % 2 == 1                 # beim Tanzen wendet er sich hin und her
    nick = 1 if not wach and (f // 16) % 2 else 0
    mal(bild, sx, sy, z[7:], SANTAF, dreht)
    mal(bild, sx, sy - 5 + nick, z[:7], SANTAF, dreht)
    an = f >= LICHT
    for k, (t, _s, dx, y) in enumerate(DINGE):
        if f >= t:
            c = KUGEL[k]
            if an and (f // 8 + k) % 3 == 0:
                c = (255, 255, 255)
            bild.rechteck(sx + dx - 1, y + sy - OBEN, 2, 2, c)
    if f >= GIRL0:                                      # die Girlande, schräg um den Bauch
        n = round(6 * min(1, (f - GIRL0) / (GIRL1 - GIRL0)))
        for i in range(n):
            c = (255, 215, 70) if not an or (f // 6 + i) % 3 else (255, 255, 255)
            bild.setze(sx - 3 + i, sy - 6 + (i * 2 + 1) // 3, c)
            bild.setze(sx - 3 + i, sy - 5 + (i * 2 + 1) // 3, (70, 200, 100))
    # die beiden Tannen
    for s in (-1, 1):
        x = SX + s * 32
        froh = None
        if f >= KOMMEN:
            p = (f - KOMMEN) / (DA - KOMMEN)
            x = SX + s * (36 - 23 * min(1, p))
        y = 13
        streckt = 0
        if f < DA:
            y -= (f // 5) % 2
        else:
            froh = False
            for t, wer, _x, _y in DINGE:
                if wer == s and t - 8 <= f < t + 4:
                    x -= s * 2
            if s == 1 and STERN0 - 4 <= f < STERN1 + 2:
                streckt = 2
                x -= 1
        if tanz:
            froh = True
            x = SX + s * 15 + schwung
            y = 13 - huepft(f + 5, 2, 9)
        tanne(bild, x, y, f, s > 0, froh, streckt)
        for t, wer, dx, oy in DINGE:                    # die Kugel wird herübergereicht
            if wer == s and t - 14 <= f < t:
                p = (f - t + 14) / 14
                bild.rechteck(round(SX + s * 8 + (dx - s * 8) * p) - 1, round(6 + (oy - 6) * p), 2, 2, KUGEL[DINGE.index((t, wer, dx, oy))])
    # der Stern kommt auf die Mütze
    if f >= STERN0:
        p = min(1, (f - STERN0) / (STERN1 - STERN0))
        x, y = SX + 10 - 9 * p, 3 - 2 * p + (nick if p >= 1 else 0)
        if p >= 1:
            x, y = sx + (-1 if dreht else 1), sy - 12 + nick
        c = (255, 245, 170) if an and (f // 6) % 2 else (255, 205, 40)
        for dx, dy in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)):
            bild.setze(round(x) + dx, round(y) + dy, c)
    if not wach:
        zett(bild, f, 37, 2) if f < GIRL0 else None
    if WACH <= f < LICHT:
        ausruf(bild, 41, 0)
    if an:
        glanz(bild, f, 11, 2, (255, 240, 150))
        glanz(bild, f + 11, 53, 2, (255, 240, 150))
    if tanz:
        herz(bild, 60 if (f // 30) % 2 else 4, 1 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 216)
