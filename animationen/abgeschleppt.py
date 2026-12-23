"""Der Schlitten des Weihnachtsmanns steht im Halteverbot, da kommt der Abschleppwagen, hängt ihn an den Haken und zieht. Doch das Rentier vorn am Schlitten wacht auf und zieht in die andere Richtung, hebt ab und fliegt davon, und der Abschleppwagen baumelt hinten am Haken mit."""
import math

from szene import szene
from _beiwerk import ausruf
from _buehne import weich
from _figurinen import zittern
from _form import mal
from _fundus import faden
from _klimperkasten import SCHLITTEN, SCHLITTENF
from _raffen import gerafft
from _tiere import rentier
from _zutaten import zett

NAME = "abgeschleppt"
TITEL = "Schlitten im Halteverbot"
MODELL = "Opus 5.6"

HIMMEL, SCHNEE, SCHATTEN = (26, 38, 112), (225, 232, 250), (120, 136, 192)
WAGEN = ["............yyy...", ".........yyyy.y...", ".cccc..yyy....y...", ".cwwc.yyy.........", "ccwwccccccccccccc.", "cccccccccccccccccc", "lccccccccccccccccc", ".kkk.......kkk....", ".kkk.......kkk...."]
WAGENF = {"c": (40, 150, 255), "w": (214, 240, 255), "y": (255, 190, 40), "k": (255, 236, 190), "l": (255, 250, 160)}
SCHILD = 60
KOMMT, HAKT, ZIEHT, WACH, KRAFT, HOCH, ENDE = 22, 62, 76, 100, 124, 148, 254


def boden(b, tief, s):
    """Schneeboden, der beim Abheben nach unten wegsinkt."""
    y = 14 + round(tief)
    b.rechteck(0, 0, 64, 16, HIMMEL)
    b.rechteck(0, y, 64, 1, SCHNEE)
    b.rechteck(0, y + 1, 64, 16, SCHATTEN)


def hinten(bild, f, leer):
    boden(bild, 12 * weich(f, HOCH, HOCH + 40), 0)
    boden(leer, 0, 0)


def schild(b, x, y):
    """Halteverbot: blaue Scheibe, roter Rand, rotes Kreuz."""
    b.rechteck(x, y - 7, 1, 8, (190, 200, 230))
    mal(b, x + 0.5, y - 7, [".rrrrr.", "rrbbbrr", "rbrbrbr", "rbbrbbr", "rbrbrbr", "rrbbbrr", ".rrrrr."], {"r": (240, 40, 60), "b": (40, 90, 235)})


def extra(bild, f, leer):
    tief = 12 * weich(f, HOCH, HOCH + 40)
    # Verschiebung aller drei durch das Tauziehen
    if f < ZIEHT:
        zug = 0
    elif f < WACH:
        zug = -2 * weich(f, ZIEHT, WACH)
    elif f < KRAFT:
        zug = -2 + (1.2 if (f // 4) % 2 else -0.4)
    else:
        zug = -2 + 1.6 * weich(f, KRAFT, HOCH)
    fliegt = f >= HOCH
    schweb = math.sin((f - HOCH) / 9) if fliegt else 0
    schild(bild, SCHILD, 13 + round(tief * 1.8))
    if fliegt:                                          # Wolken und Sterne ziehen vorbei
        for k in range(3):
            x = 70 + 30 * k - (f - HOCH) * 0.75
            y = 15
            if -8 < x < 70:
                bild.rechteck(round(x) - 4, y - 1, 9, 2, (150, 168, 224))
                bild.rechteck(round(x) - 2, y - 2, 5, 1, (176, 192, 236))
    # Rentier
    rx, ry = 50 + zug, 13 - 1.4 * weich(f, HOCH, HOCH + 20) + schweb * 0.5
    schlaeft = f < WACH
    sx, sy = 31 + zug, 13 - 1.4 * weich(f, HOCH, HOCH + 24) + schweb * 0.8
    for q in ((sx + 6, sy - 3, rx - 5, ry - 4),):       # Zugleine
        faden(bild, *q, (255, 230, 150))
    zieht = WACH + 6 <= f
    rentier(bild, rx + (zittern(f) if WACH + 6 <= f < HOCH else 0), ry, f, links=False, geht=zieht, zu_=schlaeft)
    if schlaeft and f < ZIEHT:
        zett(bild, f, 37, 4)
    if WACH <= f < WACH + 22:
        ausruf(bild, 39, 0)
    # Schlitten mit Sack
    bild.rechteck(round(sx) - 5, round(sy) - 8, 6, 5, (80, 200, 130))
    bild.rechteck(round(sx) - 4, round(sy) - 9, 4, 1, (255, 220, 90))
    mal(bild, sx, sy, SCHLITTEN, SCHLITTENF)
    # Abschleppwagen: rückt rückwärts an, hakt ein, zieht, baumelt
    if f < KOMMT:
        return
    wx = -10 + 21 * weich(f, KOMMT, HAKT - 6) if f < ZIEHT else 11 + zug * 0.6
    haengt = weich(f, HOCH + 6, HOCH + 34)
    wy = 13 + 1.2 * haengt + schweb * 0.8
    ruck = zittern(f) if ZIEHT <= f < HOCH else 0
    kipp = 0.09 * haengt + (0.04 * math.sin((f - HOCH) / 6) if fliegt else 0)      # Nase hängt nach unten
    x0 = round(wx) - 9 - ruck
    for dy, z in enumerate(WAGEN):
        for dx, c in enumerate(z):
            if c != ".":
                bild.setze(x0 + dx, wy - 8 + dy + (17 - dx) * kipp, WAGENF[c])
    r = (f // 4) % 4 if (KOMMT <= f < HAKT - 6 or ZIEHT <= f < HOCH) else 0
    for q in (2, 12):
        dx, dy = ((0, -1), (1, 0), (0, 1), (-1, 0))[r]
        bild.setze(x0 + q + dx, wy - 0.5 + dy * 0.5 + (17 - q) * kipp, (110, 90, 170))
    if (f // 6) % 2:                                    # gelbes Blinklicht
        bild.rechteck(x0 + 2, round(wy - 7 + 15 * kipp), 2, 1, (255, 200, 40))
    if f >= HAKT - 6:                                   # Haken am Schlitten
        p = weich(f, HAKT - 6, HAKT + 4)
        ex, ey = x0 + 14, wy - 6 + 3 * kipp
        zx, zy = sx - 7, sy - 4
        faden(bild, ex, ey, ex + (zx - ex) * p, ey + (zy - ey) * p, (255, 240, 200))
    if ZIEHT <= f < HOCH and (f // 3) % 2:              # Schnee spritzt unter den Rädern
        for dx, dy in ((-1, 0), (0, -1), (8, 0)):
            bild.setze(x0 + dx, 13 + dy, (240, 246, 255))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 190)
