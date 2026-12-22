"""Zwei frierende Igel wollen sich aneinanderkuscheln, doch jedes Mal pikst es, und beide hüpfen zurück. Da bringt die Maus zwei dicke Bommelmützen, jeder bekommt eine über die Stacheln, und nun passen sie wunderbar zusammen."""
import math

from szene import eff, szene
from _buehne import draussen, huepft, weich
from _figurinen import bogen
from _form import oval
from _gestalten import maus
from _stell import zu

NAME = "igelkuschel"
TITEL = "Die Kuscheligel"
MODELL = "Opus 5.6"

HIMMEL = (26, 40, 124)
STACHEL, STACHEL_H, GESICHT, NASE, AUGE = (150, 88, 60), (226, 176, 130), (250, 214, 176), (40, 24, 40), (24, 14, 34)
WOLLE = (((235, 45, 70), (255, 255, 255)), ((60, 170, 240), (255, 230, 90)))
WEIT, NAH = (11, 42), (20, 33)                          # Plätze, an denen sie frieren; bei NAH piksen die Stacheln
VERSUCHE = ((26, 46), (70, 88))                         # (los, es pikst)
MAUSZEIT, WIRFT, SITZT, KUSCHELT, ENDE = 112, 136, 156, 172, 250


def hinten(bild, f, leer):
    draussen(bild, leer, himmel=HIMMEL)
    for n in range(5):                                  # ein paar Flocken
        y = (f * 0.16 + n * 5.1) % 17
        x = (n * 13 + 6 + round(1.5 * math.sin(f * 0.05 + n))) % 64
        if y < 14:
            bild.setze(x, y, (205, 215, 250))


def igel(bild, x, y, f, n, muetze, froh, piks):
    """Igel von vorn: runder Stachelkranz, helles Gesicht; y = Zeile der Füße."""
    x, y = round(x), round(y)
    cy = y - 4
    if not muetze:
        for k in range(15):                             # lange Stacheln rundherum
            w = math.pi * 1.5 + math.pi * (k - 7) / 8.4
            r = 6.4 if k % 2 else 5.4
            bild.setze(x + r * math.cos(w), cy + r * 0.92 * math.sin(w), STACHEL_H)
        oval(bild, x, cy, 4.7, 4.4, STACHEL)
        for dx, dy in ((-3, -2), (0, -3), (3, -2), (-4, 1), (4, 1)):
            bild.setze(x + dx, cy + dy, STACHEL_H)
    else:
        farbe, streif = WOLLE[n]
        oval(bild, x, cy, 5, 4.6, farbe)
        bild.rechteck(x - 4, cy - 2, 9, 1, streif)
        bild.rechteck(x - 1, cy - 7, 3, 3, streif)      # Bommel
        bild.setze(x, cy - 6, (255, 255, 255))
    oval(bild, x, cy + 1.4, 3, 2.4, GESICHT)
    if froh or zu(f, 57, 8 + 25 * n):
        for s in (-1, 1):
            bild.rechteck(x + 2 * s - (1 if s < 0 else 0), cy + 1, 2, 1, AUGE)
    elif piks:
        for s in (-1, 1):
            bild.rechteck(x + 2 * s, cy, 1, 2, AUGE)
        bild.rechteck(x - 1, cy + 3, 3, 1, (200, 50, 70))
    else:
        for s in (-1, 1):
            bild.setze(x + 2 * s, cy + 1, AUGE)
    bild.rechteck(x, cy + 1 + (1 if not piks else 0), 1, 1, NASE)
    if froh:                                            # rote Backen
        bild.setze(x - 3, cy + 2, (255, 130, 130))
        bild.setze(x + 3, cy + 2, (255, 130, 130))
        bild.rechteck(x - 1, cy + 3, 3, 1, (220, 80, 90))
    bild.rechteck(x - 3, y, 2, 1, NASE)
    bild.rechteck(x + 2, y, 2, 1, NASE)


def extra(bild, f, leer):
    muetzen = f >= SITZT
    for n in range(2):
        x, y, piks = WEIT[n], 13, False
        for los, pikst in VERSUCHE:
            if los <= f < pikst:
                x += (NAH[n] - WEIT[n]) * weich(f, los, pikst)
                y -= (f // 4) % 2
            elif pikst <= f < pikst + 16:               # autsch: zurück im Bogen
                p = (f - pikst) / 16
                x, y = bogen(p, NAH[n], 13, WEIT[n], 13, 3)
                piks = True
        if f >= KUSCHELT:
            x += (21.4 - WEIT[0] if n == 0 else 32 - WEIT[1]) * weich(f, KUSCHELT, KUSCHELT + 20)
            if f < KUSCHELT + 20:
                y -= (f // 4) % 2
            else:                                       # schmiegen sich hin und her
                x += round(0.9 * math.sin(f * 0.16))
        elif f < WIRFT and not piks and not any(a <= f < b for a, b in VERSUCHE):
            x += (f // 2) % 2                           # zittern
        igel(bild, x, y, f, n, muetzen, f >= KUSCHELT + 16, piks)
    for _, t in VERSUCHE:                               # es pikst
        u = f - t
        if 0 <= u < 9:
            for k in range(6):
                w = math.pi * k / 3 + 0.5
                bild.setze(26.5 + (1 + u * 0.7) * math.cos(w), 8 + (1 + u * 0.6) * math.sin(w), (255, 235, 90))
    # die Maus bringt die Mützen auf dem Kopf und wirft sie den beiden zu
    if f >= MAUSZEIT:
        p = weich(f, MAUSZEIT, WIRFT - 6)
        my = 13 - ((f // 3) % 2 if p < 1 else huepft(f - WIRFT, 2, 8) if WIRFT <= f < SITZT or f > KUSCHELT + 24 else 0)
        mx = 70 - 13 * p
        maus(bild, mx, my, f, True)
        for n in range(2):
            farbe, streif = WOLLE[n]
            if f < WIRFT:
                hx, hy = mx, my - 6 - 3 * n
            elif f < SITZT:
                q = (f - WIRFT) / (SITZT - WIRFT)
                hx, hy = bogen(q, 57, 6 - 2 * n, WEIT[n], 3, 2)
            else:
                continue
            hx, hy = round(hx), round(max(1, hy))
            for dy, z in enumerate((".ss.", "ffff", "ssss")):
                for dx, c in enumerate(z):
                    if c != ".":
                        bild.setze(hx + dx - 2, hy + dy - 1, farbe if c == "f" else streif)


bilder = szene("kammer", [], [eff("ausruf", VERSUCHE[0][1], 14, 26, 1), eff("ausruf", VERSUCHE[1][1], 14, 26, 1), eff("herz", KUSCHELT + 22, 26, 25, 3), eff("herz", KUSCHELT + 46, 24, 25, 3)], ende=ENDE, hinten=hinten, extra=extra)
