"""Die Maus reibt an der alten goldenen Lampe, und ein großer blauer Geist steigt heraus, sie wünscht sich einen Käse und dann ein Feuerwerk. Den dritten Wunsch aber schenkt sie ihm, da bekommt er statt seines Rauchschwanzes zwei Beine mit roten Stiefeln und tanzt mit ihr."""
import math

from szene import szene
from _beiwerk import herz
from _buehne import huepft, scheibe, weich
from _form import glanz, mal
from _gestalten import maus
from _raffen import gerafft
from _requisiten import kaese
from _stell import zimmer, zu
from _strahlen import strahlen

NAME = "wunderlampe"
TITEL = "Der dritte Wunsch"
MODELL = "Opus 5.6"

WAND, GOLD, GOLD_D, GOLD_H = (52, 26, 84), (255, 196, 50), (200, 128, 30), (255, 238, 150)
LAMPE = ["....d.....", "...gggd...", "g.ggggg..g", "gggghggggg", ".ggghggg..", "..ggggg...", "...ddd....", "..ggggg..."]
GEIST = ["....yyy....", "...yyryy...", "..yyyyyyy..", "..bbbbbbb..", "..bkbbbkb..", "..bbbbbbb..", "...bmmmb...", ".bbbbbbbbb.", "bbbbbbbbbbb", "bb.bbbbb.bb", "...yyyyy..."]
JUBEL = ["....yyy....", "...yyryy...", "..yyyyyyy..", "b.bbbbbbb.b", "b.bkbbbkb.b", "b.bbbbbbb.b", "bb.bmmmb.bb", ".bbbbbbbbb.", "..bbbbbbb..", "...bbbbb...", "...yyyyy..."]
GF = {"y": (255, 220, 90), "r": (255, 60, 90), "b": (70, 170, 255), "k": (16, 20, 60), "m": (255, 240, 250)}
LX, GX, MX = 25, 46, 11                                 # Lampe, Geist, Maus
REIBT, STEIGT, DA, WUNSCH1, KAESE, WUNSCH2, FEUER, WUNSCH3, BEINE, TANZ, ENDE = 14, 36, 58, 66, 82, 100, 116, 150, 170, 186, 254


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND)
    for b in (bild, leer):
        b.rechteck(LX - 6, 12, 13, 2, (150, 60, 110))   # ein Samtkissen
        b.rechteck(LX - 7, 13, 15, 1, (110, 36, 90))


def lampe(bild, x, y):
    mal(bild, x, y, LAMPE, {"g": GOLD, "d": GOLD_D, "h": GOLD_H})


def denkt(bild, f, t, was):
    """Gedankenblase über der Maus."""
    p = min(1, (f - t) / 6)
    scheibe(bild, 11, 3, 3.6 * p, (250, 250, 255))
    if p == 1:
        bild.rechteck(6, 1, 11, 5, (250, 250, 255))
        bild.setze(10, 7, (250, 250, 255))
        if was == "kaese":
            bild.rechteck(9, 2, 5, 3, (255, 200, 40))
            bild.rechteck(9, 2, 2, 1, (250, 250, 255))
            bild.setze(11, 3, (200, 120, 20))
            bild.setze(9, 4, (200, 120, 20))
        elif was == "feuer":
            for dx, dy, c in ((0, 0, 0), (-2, 0, 1), (2, 0, 1), (0, -2, 1), (0, 2, 1), (-1, -1, 2), (1, 1, 2), (1, -1, 2), (-1, 1, 2)):
                bild.setze(11 + dx, 3 + dy, ((255, 160, 0), (240, 50, 80), (60, 140, 255))[c])
        else:                                           # zwei Stiefel
            for dx in (-3, 1):
                bild.rechteck(11 + dx, 1, 2, 4, (230, 40, 60))
                bild.rechteck(11 + dx, 4, 3, 1, (230, 40, 60))


def extra(bild, f, leer):
    if FEUER <= f < WUNSCH3 + 6:                        # der Himmel blüht
        for t, x, y, r, c in ((FEUER, 35, 5, 4, 0), (FEUER + 8, 58, 4, 4, 1), (FEUER + 16, 14, 4, 4, 2)):
            strahlen(bild, f, t, x, y, (((255, 230, 90), (255, 80, 110)), ((160, 240, 255), (90, 160, 255)), ((210, 255, 140), (90, 230, 130)))[c], r, WAND, 28)
    reibt = REIBT <= f < STEIGT
    wackelt = (f // 2) % 2 if reibt or STEIGT <= f < STEIGT + 8 else 0
    lampe(bild, LX + wackelt, 11)
    # der Geist
    if f >= STEIGT:
        p = weich(f, STEIGT, DA)
        hatbeine = f >= BEINE + 4
        gx = GX
        if f >= TANZ:
            gx = GX + 3 * math.sin((f - TANZ) * 0.2)
        gy = 10 + round(0.6 * math.sin(f * 0.18)) if not hatbeine else 10 - huepft(f, 1, 8)
        froh = DA <= f < WUNSCH1 or f >= BEINE + 8
        zaubert = any(t - 6 <= f < t + 8 for t in (KAESE, FEUER, BEINE))
        z = list(JUBEL if froh and (f // 8) % 2 or zaubert else GEIST)
        if zu(f, 44, 30) or f >= BEINE + 8 and (f // 9) % 2:
            z[4] = z[4].replace("k", "b")
        if WUNSCH3 + 8 <= f < BEINE - 4:                # gerührt: eine Träne
            bild.setze(gx + 3, gy - 5 + (f // 4) % 4, (220, 245, 255))
        if not hatbeine:                                # der Rauchschwanz führt zurück in die Lampe
            for k in range(round(18 * min(1, p * 1.6)) + 1):
                q = k / 18
                x = LX + 5 + (gx - LX - 5) * q ** 0.8
                y = 7 + 6 * math.sin(q * math.pi * 0.75) + 0.5 * math.sin(f * 0.2 + k * 0.7)
                d = 1 + round(2 * q)
                bild.rechteck(round(x), min(13, round(y)) - d // 2, 2, d, (70, 170, 255) if k % 4 else (140, 210, 255))
        else:                                           # Pluderhose und rote Stiefel
            hebt = (f // 8) % 2
            for s, x in ((0, -4), (1, 2)):
                hoch = 1 if f >= TANZ and hebt == s else 0
                bild.rechteck(round(gx) + x - 1, gy + 1, 3, 2 - hoch, (255, 240, 250))
                bild.rechteck(round(gx) + x - 1, gy + 3 - hoch, 3 + s, 1, (240, 40, 60))
                bild.rechteck(round(gx) + x - 1, gy + 2 - hoch, 3, 1, (240, 40, 60))
        n = round(len(z) * min(1, max(0, p * 1.8 - 0.8)))
        if n > 1:
            mal(bild, gx, gy, z[-n:] if n < 11 else z, GF)
        if BEINE - 4 <= f < BEINE + 6:                  # puff
            for k in range(5):
                scheibe(bild, gx - 6 + 3 * k, 11 - k % 2, 2.2, (230, 220, 255))
    if reibt and f > REIBT + 10:
        glanz(bild, 0, LX + 5, 3)
    # Wünsche
    if WUNSCH1 <= f < KAESE:
        denkt(bild, f, WUNSCH1, "kaese")
    if WUNSCH2 <= f < FEUER:
        denkt(bild, f, WUNSCH2, "feuer")
    if WUNSCH3 <= f < BEINE:
        denkt(bild, f, WUNSCH3, "stiefel")
    if f >= KAESE:                                      # der Käse plumpst neben sie
        kaese(bild, 3, 13 - round(12 * (1 - min(1, (f - KAESE) / 8)) ** 2))
    # die Maus
    x, links = MX, False
    if f < REIBT:
        x = -5 + 21 * f / REIBT
    elif f < STEIGT:
        x = 16 + (f // 2) % 2
    elif f < DA:
        x = 16 - 5 * weich(f, STEIGT, STEIGT + 10)
    y = 13
    if f >= TANZ:                                       # sie tanzt mit ihm
        p = weich(f, TANZ, TANZ + 14)
        x = MX + 24 * p + 3 * math.sin((f - TANZ) * 0.2) * p
        y = 13 - huepft(f + 4, 2, 8)
    elif KAESE + 6 <= f < WUNSCH2 - 4 or FEUER <= f < WUNSCH3 - 4:
        y = 13 - huepft(f, 2, 8)
    maus(bild, x, y, f, links=links, schal=(255, 90, 120), zu_=f >= TANZ and (f // 9) % 2 == 1)
    if f >= TANZ + 12:
        herz(bild, 34, 3 - (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 226)
