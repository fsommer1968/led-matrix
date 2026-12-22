"""Das Kind malt einen roten Ball auf seinen großen Wunschzettel und geht schlafen, da schleicht der Kater herbei und tupft mit der Pfote einen Fisch daneben, dann malt die Maus noch einen Käse dazu. Am Weihnachtsmorgen liegen Ball, Fisch und Käse unter dem Christbaum, und alle drei strahlen."""
import math

from szene import szene
from _beiwerk import herz
from _buehne import huepft, scheibe, weich
from _figurinen import kind
from _form import mal
from _gestalten import maus
from _raffen import gerafft
from _requisiten import kaese
from _truhe import baumlicht, kater

NAME = "drei_wuensche"
TITEL = "Drei Wünsche auf einem Zettel"
MODELL = "Opus 5.6"

ABEND, NACHT, MORGEN = (120, 60, 120), (18, 22, 84), (56, 96, 170)
FISCH = ["..bbb..b", ".bbbbbbb", "bkbbbbb.", ".bbbbbbb", "..bbb..b"]
ZX, ZB = 17, 30                                         # Wunschzettel: linke Spalte und Breite
BALL_X, FISCH_X, KAESE_X = 22, 32, 42
MALT1, GEHT, DUNKEL, MALT2, WEG2, MALT3, WEG3, TAG, ENDE = 12, 44, 58, 76, 104, 118, 144, 164, 252


def phase(f):
    return MORGEN if f >= TAG else NACHT if f >= DUNKEL else ABEND


def hinten(bild, f, leer):
    for b, w in ((bild, phase(f)), (leer, ABEND)):
        b.rechteck(0, 0, 64, 14, w)
        b.rechteck(0, 14, 64, 1, (130, 72, 30))
        b.rechteck(0, 15, 64, 1, (76, 38, 12))
    if f < TAG:
        dunkel = DUNKEL <= f
        c = (176, 186, 226) if dunkel else (244, 246, 255)
        bild.rechteck(ZX, 1, ZB, 13, c)
        if dunkel:                                      # der Mond schaut zu
            scheibe(bild, 7, 4, 2, (255, 240, 180))


def ball(b, x, y, p=1.0, r=3):
    """Roter Ball mit Glanzlicht und gelber Kappe, wird mit p von 0 bis 1 von oben her gemalt."""
    for yy in range(y - r, y + r + 1):
        if yy > y - r + 2 * r * p:
            break
        for xx in range(x - r, x + r + 1):
            if math.hypot(xx - x, yy - y) <= r + 0.2:
                b.setze(xx, yy, (255, 190, 0) if xx - x + yy - y > 1 else (255, 255, 255) if (xx - x, yy - y) in ((-1, -2), (-2, -1)) else (240, 40, 60))


def fisch(b, x, y, p=1.0, links=False):
    n = max(0, round(8 * p))
    z = [r[:n].ljust(8, ".") for r in FISCH]
    mal(b, x, y, z, {"b": (30, 130, 255), "k": (255, 255, 255)}, links)


def extra(bild, f, leer):
    if f >= TAG:                                        # der Weihnachtsmorgen
        baumlicht(bild, 34, 2, 12, f, voll=True)
        bild.rechteck(33, 1, 3, 1, (255, 225, 80))
        bild.rechteck(34, 0, 1, 3, (255, 225, 80))
        froh = f > TAG + 14
        h = huepft(f, 2, 9) if froh else 0
        kind(bild, 4, 13 - h, f, froh=froh)
        hoch = round(3 * abs(math.sin(f * 0.16))) if froh else 0
        ball(bild, 12, 10 - hoch)
        kater(bild, 58, 13, f, links=True, maul="auf" if froh and (f // 9) % 2 else "zu")
        fisch(bild, 47, 13 - (1 if froh and (f // 6) % 2 else 0))
        maus(bild, 20, 13 - (huepft(f + 4, 1, 8) if froh else 0), f)
        kaese(bild, 27, 13)
        if froh:
            herz(bild, 20, 1 + (f // 10) % 2)
        return
    # was schon auf dem Zettel steht
    ball(bild, BALL_X, 8, weich(f, MALT1, MALT1 + 22) if f < MALT1 + 22 else 1)
    if f >= MALT2:
        fisch(bild, FISCH_X, 10, min(1, (f - MALT2) / 20))
    if f >= MALT3:
        p = min(1, (f - MALT3) / 16)
        voll = [z[:max(1, round(6 * p))] for z in ("....y.", "..yyyy", "yyyyoy", "yoyyyy", "yyyyoy")]
        mal(bild, KAESE_X - 3 + max(1, round(6 * p)) / 2, 10, [z.ljust(max(1, round(6 * p)), ".") for z in voll], {"y": (255, 190, 0), "o": (190, 110, 10)})
    # das Kind mit dem roten Stift
    if f < DUNKEL:
        x = 11 - 20 * weich(f, GEHT, DUNKEL)
        malt = MALT1 <= f < MALT1 + 22
        kind(bild, x, 13, f, links=f >= GEHT, geht=f >= GEHT, froh=MALT1 + 22 < f < GEHT)
        if malt:
            sx, sy = BALL_X - 2 + 3 * math.sin(f * 0.7), 5 + 6 * weich(f, MALT1, MALT1 + 22)
            for k in range(6):
                bild.setze(sx - 0.9 * k, sy + 0.45 * k, (255, 140, 40) if k else (240, 40, 60))
    # der Kater tupft mit der Pfote
    if DUNKEL <= f < WEG2 + 14:
        x = 72 - 17 * weich(f, DUNKEL + 2, MALT2 - 2) + 17 * weich(f, WEG2, WEG2 + 14)
        malt = MALT2 <= f < MALT2 + 20
        kater(bild, x, 13, f, links=f < WEG2, geht=f < MALT2 - 2 or f > WEG2)
        if malt:
            px = FISCH_X - 4 + 8 * (f - MALT2) / 20
            tupf = (f // 3) % 2
            y = 8 + tupf
            bild.rechteck(round(px) + 1, y + 1, round(x) - 6 - round(px), 2, (255, 140, 40))
            bild.rechteck(round(px), y, 2, 3, (30, 130, 255))
    # die Maus macht es ihm nach
    if WEG2 + 8 <= f < WEG3 + 16:
        x = 68 - 18 * weich(f, WEG2 + 8, MALT3 - 1) + 18 * weich(f, WEG3, WEG3 + 16)
        malt = MALT3 <= f < MALT3 + 16
        y = 13 - (1 if malt and (f // 4) % 2 else 0) - (huepft(f, 2, 7) if MALT3 + 18 < f < WEG3 else 0)
        maus(bild, x, y, f, links=f < WEG3)
        if malt:
            px = KAESE_X - 3 + 6 * (f - MALT3) / 16
            for k in range(5):
                bild.setze(px + 1 + k * (x - 4 - px) / 4, 8 + k * 0.6, (255, 190, 0) if k == 0 else (255, 140, 40))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 214)
