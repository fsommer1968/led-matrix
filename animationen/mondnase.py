"""Das Kind wirft einen Schneeball so hoch, dass er dem Mond auf der Nase kleben bleibt. Der Mond schielt, holt tief Luft und pustet, und der ganze Schnee landet dem Kind als hohe Mütze auf dem Kopf."""
import math

from szene import eff, gestalt, szene
from _buehne import draussen, scheibe, weich

NAME = "mondnase"
TITEL = "Der Mond mit der Schneenase"
MODELL = "Opus 5.6"

HIMMEL, STERN = (8, 14, 62), (150, 160, 210)
MOND, MOND_D, AUGE, MUND, WANGE, WEISS, BLAU = (255, 226, 120), (238, 190, 80), (30, 20, 40), (180, 40, 50), (255, 150, 110), (255, 255, 255), (190, 215, 255)
KIND, KF = {h: gestalt("knirps_rot", h)[0] for h in ("steht", "ausholen", "wurf", "duckt", "jubelt")}, gestalt("knirps_rot")[1]
KX, MX, MY = 5, 47, 6                                   # linke Kante des Kindes, Mitte des Mondes
W1, W2, W3, FLUG, KLEBT, SCHIELT, LUFT, PUSTET, LANDET, LACHT, ENDE = 14, 48, 86, 16, 102, 108, 138, 152, 172, 188, 244


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL)
    for b in (bild, leer):
        for x, y in ((24, 2), (32, 11), (60, 2)):
            b.setze(x, y, STERN)


def mond(bild, f):
    luft = LUFT <= f < PUSTET
    pustet = PUSTET <= f < PUSTET + 18
    lacht = f >= LACHT
    x = MX + (1 if luft else -1 if pustet else 0)
    y = MY + (round(math.sin((f - LACHT) * 0.5)) if lacht and f < LACHT + 40 else 0)
    scheibe(bild, x, y, 5.5, MOND)
    bild.rechteck(x + 3, y + 2, 2, 1, MOND_D)
    bild.rechteck(x + 1, y - 5, 2, 1, MOND_D)
    klebt = KLEBT <= f < PUSTET + 3
    for i, ax in enumerate((x - 4, x + 1)):
        if klebt and not luft:                          # er schielt auf seine Nase
            ex = x - 4 if i == 0 else x + 2
            bild.rechteck(ex, y - 3, 2, 3, WEISS)
            bild.rechteck(ex + (1 if i == 0 else 0), y - 2, 1, 2, AUGE)
        elif luft or pustet or lacht or f % 61 < 3:
            bild.rechteck(ax, y - 2, 3, 1, AUGE)
        else:
            bild.rechteck(ax + (0 if i == 0 else 1), y - 3, 2, 2, AUGE)
    # der Mund
    if luft:
        bild.rechteck(x - 1, y + 3, 2, 2, MUND)
        bild.rechteck(x - 5, y + 1, 2, 2, WANGE)
        bild.rechteck(x + 3, y + 1, 2, 2, WANGE)
    elif pustet:
        bild.rechteck(x - 4, y + 2, 2, 2, MUND)
    elif lacht:
        bild.rechteck(x - 3, y + 3, 5, 1, MUND)
        bild.setze(x - 4, y + 2, MUND)
        bild.setze(x + 2, y + 2, MUND)
    else:
        bild.rechteck(x - 1, y + 4, 3, 1, MUND)
    # die Nase, darauf der Schneeball
    if klebt:
        bild.rechteck(x - 1, y - 1, 2, 4, WEISS)
        bild.rechteck(x - 2, y, 4, 2, WEISS)
        bild.setze(x + 1, y + 1, BLAU)
    else:
        bild.rechteck(x - 1, y, 2, 1, MOND_D)


def ball(bild, x, y, r=1):
    bild.rechteck(round(x) - r, round(y) - r, 2 * r + 1, 2 * r + 1, WEISS)


def baelle(bild, f):
    # die ersten beiden fliegen vorbei, der dritte trifft
    for t, ziel in ((W1, (26, 5)), (W2, (31, 1))):
        u = f - t
        if 0 <= u < 30:
            p = u / 30
            x = KX + 9 + (ziel[0] - KX - 9) * p * 1.3
            y = 7 - 26 * p * (1 - p) * (1 if t == W1 else 1.25) + 8 * p * p
            if 0 <= y < 13:
                ball(bild, x, y)
        elif 30 <= u < 38:
            x = KX + 9 + (ziel[0] - KX - 9) * 1.3
            bild.rechteck(round(x) - 2, 13, 5, 1, WEISS)
    if W3 <= f < KLEBT:
        p = (f - W3) / (KLEBT - W3)
        ball(bild, KX + 9 + (MX - KX - 9) * p, 7 - 14 * p * (1 - p))
    if PUSTET + 3 <= f < LANDET:                        # und zurück, immer dicker
        p = (f - PUSTET - 3) / (LANDET - PUSTET - 3)
        ball(bild, MX - 6 + (KX + 5 - MX + 6) * p, 7 - 8 * p * (1 - p) - 4 * p, 1 + (p > 0.4))
    if PUSTET <= f < PUSTET + 18:                       # der Atem
        for k in range(6):
            v = (f - PUSTET + 3 * k) % 18
            if f - PUSTET > v * 0.4:
                bild.setze(MX - 7 - 1.6 * v, MY + 2 + (k % 3 - 1) - 0.1 * v, BLAU)


def kind(bild, f):
    art, hopp = "steht", 0
    for t in (W1, W2, W3):
        if t - 10 <= f < t:
            art = "ausholen"
        elif t <= f < t + 8:
            art = "wurf"
    if KLEBT <= f < SCHIELT + 16:
        art = "jubelt" if (f // 5) % 2 else "steht"
    if LANDET <= f < LANDET + 8:
        art = "duckt"
    if f >= LACHT:
        art = "jubelt" if (f // 6) % 2 else "steht"
        hopp = 1 if (f // 6) % 2 else 0
    z = KIND[art]
    y = 14 - len(z) - hopp
    bild.figur(KX, y, z, KF)
    if f >= LANDET:                                     # die neue Mütze
        sinkt = 1 if LANDET <= f < LANDET + 8 else 0
        for k, h in enumerate((1, 2, 3, 3)):
            bild.rechteck(KX + 5 - h, y - 3 + k + sinkt, 2 * h, 1, WEISS)
        bild.rechteck(KX + 2, y + 1 + sinkt, 6, 1, BLAU)


def extra(bild, f, leer):
    mond(bild, f)
    baelle(bild, f)
    kind(bild, f)


bilder = szene("kammer", [], [eff("ausruf", KLEBT + 1, 12, 38, 1), eff("herz", LACHT + 4, 26, 25, 6)], ende=ENDE, hinten=hinten, extra=extra)
