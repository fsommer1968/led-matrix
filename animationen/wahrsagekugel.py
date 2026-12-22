"""In der großen Kristallkugel sieht die Maus für das neue Jahr einen Käse und der Kater einen Fisch. Als sie zusammen hineinschauen, erscheint darin ein Herz, und sie rücken ganz nah aneinander."""
import math

from basis import mischen
from szene import eff, szene
from _buehne import huepft, scheibe, weich
from _figurinen import stern
from _gestalten import maus
from _stell import stell, zimmer

NAME = "wahrsagekugel"
TITEL = "Die Wahrsagekugel"
MODELL = "Opus 5.6"

WAND, TUCH, TUCH_H = (46, 24, 92), (150, 40, 130), (235, 180, 70)
GLAS, GLAS_H, TIEF, NEBEL = (130, 170, 255), (255, 255, 255), (24, 20, 80), (110, 90, 200)
CX, CY, R = 18, 6, 6
MAUS, KAESE, TAUSCH, KATER, FISCH, WEG, BEIDE, HERZ, ENDE = 4, 42, 82, 92, 116, 156, 168, 190, 250
BILD_K = ["....yy", "..yyyy", "yyyyyy", "yoyyoy", "yyyoyy"]
BILD_F = ["..bbb..b", ".bbbbbbb", "bkbbbbb.", ".bbbbbbb", "..bbb..b"]
BILD_H = [".rr.rr.", "rwrrrrr", "rrrrrrr", ".rrrrr.", "..rrr..", "...r..."]
FC = {"y": (255, 215, 60), "o": (205, 140, 20), "b": (90, 215, 255), "k": (20, 20, 60), "r": (255, 50, 95), "w": (255, 210, 225)}


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND)
    for b in (bild, leer):
        for x, y in ((38, 2), (47, 4), (57, 1), (4, 2)):    # Sterne auf der Tapete
            b.setze(x, y, (255, 215, 90))


def kugel(bild, f):
    # Tisch mit Tuch
    bild.rechteck(CX - 9, 13, 19, 3, TUCH)
    bild.rechteck(CX - 9, 13, 19, 1, TUCH_H)
    for k in range(5):
        bild.setze(CX - 8 + 4 * k, 15, TUCH_H)
    bild.rechteck(CX - 3, 12, 7, 1, (200, 140, 60))
    scheibe(bild, CX, CY, R, GLAS)
    scheibe(bild, CX, CY, R - 1, TIEF)
    motiv = None
    for t, bis, z in ((KAESE, TAUSCH - 4, BILD_K), (FISCH, WEG, BILD_F), (HERZ, 999, BILD_H)):
        if t <= f < bis:
            motiv = (t, bis, z)
    vor = min((t - f for t in (KAESE, FISCH, HERZ) if t > f), default=99)
    if vor < 18 or f < 10:                              # Nebel wirbelt, bevor ein Bild erscheint
        for k in range(16):
            w = k * 0.42 + f * 0.28
            q = 0.6 + 0.27 * k
            bild.setze(CX + q * math.cos(w), CY + q * math.sin(w), NEBEL if k % 3 else (190, 170, 255))
    elif motiv is None:
        for k in range(3):
            bild.rechteck(CX - 3 + 2 * k + (f // 10 + k) % 3 - 1, CY - 1 + 2 * k - 1, 3, 1, NEBEL)
    if motiv:
        t, bis, z = motiv
        p = min(1, (f - t) / 8, (bis - f) / 6)
        b, h = len(z[0]), len(z)
        puls = 1 if z is BILD_H and (f // 8) % 2 and f > HERZ + 10 else 0
        for r, zeile in enumerate(z):
            for c, q in enumerate(zeile):
                if q != ".":
                    bild.setze(CX - b // 2 + c, CY - h // 2 + r + (0 if not puls else -1), mischen(TIEF, FC[q], max(0.2, p)))
        if z is BILD_H and p >= 1:                      # Fünkchen in der Kugel
            for k in range(4):
                if (f // 6 + k) % 3 == 0:
                    bild.setze(CX + (-4, 4, -3, 3)[k], CY + (-1, -2, 3, 3)[k], (255, 230, 120))
    bild.setze(CX - 3, CY - 4, GLAS_H)
    bild.setze(CX - 4, CY - 3, GLAS_H)


def extra(bild, f, leer):
    kugel(bild, f)
    # die Maus
    mx, my, links = 31, 13, True
    if f < MAUS + 16:
        mx = 68 - 37 * weich(f, MAUS, MAUS + 16)
        my -= (f // 3) % 2
    elif KAESE <= f < TAUSCH:
        my -= huepft(f, 2, 7)
    elif f >= TAUSCH and f < BEIDE:                     # macht Platz
        mx = 31 + 24 * weich(f, TAUSCH, TAUSCH + 12)
        links = f >= TAUSCH + 12
    elif f >= BEIDE:
        mx = 30
        if f >= HERZ + 8:
            mx = 30 + 1 * weich(f, HERZ + 8, HERZ + 16)
            my -= huepft(f, 1, 8)
    # der Kater
    if f >= KATER:
        if f < KATER + 14:                              # springt über die Maus hinweg heran
            p = (f - KATER) / 14
            kx = 72 - 39 * p
            stell(bild, "kater", kx, 13 - 24 * p * (1 - p), "springt", 0, True)
        elif f < WEG:
            hoch = huepft(f, 1, 7) if FISCH + 6 <= f else 0
            stell(bild, "kater", 33, 13 - hoch, "sitzt", f // 8, True)
        elif f < WEG + 12:                              # rückt zur Seite
            stell(bild, "kater", 33 + 9 * weich(f, WEG, WEG + 12), 13, "geht", f // 4, True)
        else:
            kx = 42 - 4 * weich(f, HERZ + 8, HERZ + 16)
            stell(bild, "kater", kx, 13 - (huepft(f + 4, 1, 8) if f > HERZ + 16 else 0), "sitzt", f // 8, True)
    if BEIDE <= f < BEIDE + 14:   # sie hüpft im Bogen über den Kater nach vorn
        p = (f - BEIDE) / 14
        mx, my = 55 - 25 * p, 13 - 34 * p * (1 - p)
    maus(bild, mx, max(4, my), f, links)
    if f > HERZ + 24:
        for k, (x, y) in enumerate(((50, 3), (58, 7))):
            if (f // 9 + k) % 3:
                stern(bild, x, y, (255, 225, 100), gross=False)


bilder = szene("kammer", [], [eff("frage", MAUS + 18, 18, 35, 1), eff("herz", KAESE + 12, 22, 34, 5), eff("frage", KATER + 14, 14, 40, 1), eff("herz", FISCH + 14, 22, 41, 4), eff("herz", HERZ + 18, 30, 29, 4)], ende=ENDE, hinten=hinten, extra=extra)
