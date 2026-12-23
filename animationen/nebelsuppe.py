"""Der Nebel ist so dick wie Suppe, und man sieht nur noch den Bären. Da holt er seinen großen Löffel und löffelt ihn einfach auf, Löffel für Löffel, und auf einmal sind da eine Tanne, ein Haus und die Maus, die er gesucht hat, und weil er so satt ist, kommt ihm zum Schluss ein kleines Wölkchen aus dem Mund."""
import math

from szene import szene
from _beiwerk import baer, frage, herz
from _buehne import SCHATTEN, SCHNEE, draussen, scheibe, weich
from _flohmarkt import tanne
from _fundus import faden
from _gestalten import huepft, maus
from _raffen import gerafft

NAME = "nebelsuppe"
TITEL = "Die Nebelsuppe"
MODELL = "Opus 5.6"

HIMMEL = (40, 74, 150)
NEBEL, NEBEL_H = (168, 176, 206), (206, 212, 234)
BX = 8
LOEFFEL, RUNDE, SATT, RUELPS, ENDE = 30, 26, 186, 206, 254
# so weit reicht der Nebel (Spalte seines Randes) nach jedem Löffel
RAND = (20, 24, 32, 41, 50, 58, 70)


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL, SCHNEE, SCHATTEN)
    tanne(bild, 25, 13, (30, 150, 80), (150, 96, 60))
    tanne(bild, 31, 13, (20, 120, 70), (150, 96, 60))
    # das Haus
    bild.rechteck(37, 8, 11, 6, (206, 80, 84))
    for k in range(4):
        bild.rechteck(38 + k - 2, 7 - k, 13 - 2 * k, 1, (255, 255, 255) if k > 0 else (230, 236, 250))
    bild.rechteck(39, 9, 3, 3, (255, 220, 110))
    bild.rechteck(44, 10, 2, 4, (120, 60, 90))


def extra(bild, f, leer):
    u = f - LOEFFEL
    n = min(6, u // RUNDE) if u >= 0 else 0
    v = u - n * RUNDE if u >= 0 else 0
    rand = RAND[n]
    # die Maus taucht als Letzte aus dem Nebel auf
    froh = f >= SATT - 6
    maus(bild, 57, 13 - (huepft(f, 2, 8) if froh else 0), f, links=True, zu_=froh and (f // 8) % 2)
    if n < 6:                                           # der Löffel zieht den Rand ein Stück heran, dann ist er fort
        zug = weich(v, 9, 18)
        rand += (RAND[n + 1] - rand) * zug
        for y in range(14):
            x0 = round(rand + 1.4 * math.sin(y * 0.8 + f * 0.09) + 0.8 * math.sin(y * 1.9 - f * 0.05))
            if x0 < 64:
                bild.rechteck(x0, y, 64 - x0, 1, NEBEL if (y + round(1.2 * math.sin(f * 0.04))) % 5 else NEBEL_H)
                bild.setze(x0, y, NEBEL_H)
    # der Bär mit seinem Löffel
    kaut = u >= 0 and n < 6 and v >= 18
    voll = weich(f, LOEFFEL + 40, SATT)
    ruelpst = RUELPS <= f < RUELPS + 10
    baer(bild, BX, 13, f, froh=ruelpst or kaut and v < 21, zu_=kaut and (f // 3) % 2 or RUELPS - 8 <= f < RUELPS)
    if voll > 0.3:                                      # sein Bauch wird rund
        w = 5 if voll < 0.8 else 6
        bild.rechteck(BX - w, 10, 2 * w, 3, (190, 114, 54))
        bild.rechteck(BX - 3 - (voll > 0.8), 10, 6 + 2 * (voll > 0.8), 3, (235, 180, 115))
    if 6 <= f < LOEFFEL - 2:
        frage(bild, BX + 7, 0)
    stiel, metall = (150, 170, 220), (226, 236, 255)
    if u >= 0 and n < 6:
        # die Spitze wandert zum Nebel und zurück zum Maul
        if v < 9:
            p = weich(v, 0, 9)
        elif v < 18:
            p = 1 - weich(v, 9, 18)
        else:
            p = 0
        lx, ly = BX + 7 + 6 * p, 8 + 1 * p
        faden(bild, BX + 5, 11, lx - 1, ly + 1, stiel)
        bild.rechteck(round(lx) - 1, round(ly) + 1, 4, 1, metall)
        bild.setze(round(lx) - 1, round(ly), metall)
        bild.setze(round(lx) + 3, round(ly), metall)
        if 9 <= v < 18:                                 # ein dicker Löffel voll Nebel
            scheibe(bild, round(lx) + 1, round(ly) - 1, 1.6, NEBEL_H)
        if 9 <= v < 17 and rand > lx + 5:               # der Nebel strömt zum Löffel
            for k in range(3):
                for x in range(round(lx) + 5, round(rand) + 1):
                    if (x + f * 2 + 3 * k) % 7 < 4:
                        bild.setze(x, 5 + 2 * k + round(0.8 * math.sin(x * 0.5 + f * 0.4)), NEBEL)
    elif f >= SATT - 14:                                # der Löffel liegt im Schnee
        bild.rechteck(15, 13, 5, 1, stiel)
        bild.rechteck(19, 12, 3, 2, metall)
    # das Wölkchen zum Schluss
    if f >= RUELPS + 2:
        q = weich(f, RUELPS + 2, RUELPS + 30)
        x, y = BX + 7 + q, 8 - 6 * q
        for dx, dy, r in ((0, 0, 1.4), (2, 0, 1), (-2, 0, 0.9)):
            scheibe(bild, round(x) + dx, round(y) + dy, r * (0.6 + 0.4 * q), (240, 244, 255))
    if f >= SATT + 6:
        herz(bild, 56, 2 - (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)
