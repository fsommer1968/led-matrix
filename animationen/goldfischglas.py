"""Der Kater leckt sich das Maul vor dem winzigen Goldfisch, da bekommt der Fisch ein größeres Glas geschenkt und wächst, bis er es ausfüllt, dann ein noch größeres. Zuletzt schaut er riesig heraus und leckt sich selbst das Maul, und der Kater schleicht davon."""
import math

from szene import szene
from _beiwerk import ausruf
from _buehne import weich
from _figurinen import bogen
from _form import oval
from _raffen import gerafft
from _stell import stell, zimmer, zu

NAME = "goldfischglas"
TITEL = "Der Goldfisch wächst"
MODELL = "Opus 5.6"

WAND = (78, 40, 116)
WASSER, WASSER_H, GLAS, GOLD, GOLD_H, FLOSSE = (30, 110, 220), (110, 190, 255), (200, 230, 255), (255, 140, 20), (255, 200, 80), (255, 90, 30)
KX = 9
G1, G2, G3 = (43, 4, 6), (22, 7, 10), (46, 15, 13)      # Mitte, halbe Breite, Höhe der drei Gläser
ZWEI, SPRUNG1, WEG1, DREI, SPRUNG2, WEG2, WAECHST, LECKT, FLIEHT, ENDE = 36, 58, 74, 112, 132, 148, 150, 184, 204, 254


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND)


def glas(bild, g, unten):
    """Wasserglas mit Rand; unten = unterste Zeile."""
    x, halb, hoch = g
    unten = round(unten)
    for k in range(hoch):
        y = unten - k
        b = halb - (1 if k == 0 or k == hoch - 1 else 0)
        if k == hoch - 1:
            bild.rechteck(x - b, y, 2 * b + 1, 1, GLAS)
        elif k == hoch - 2:
            bild.rechteck(x - b, y, 2 * b + 1, 1, WASSER_H)
        else:
            bild.rechteck(x - b, y, 2 * b + 1, 1, WASSER)
        bild.setze(x - b, y, GLAS)
        bild.setze(x + b, y, GLAS)
    bild.rechteck(x - halb + 1, unten, 2 * halb - 1, 1, GLAS)


def hand(bild, x, y):
    """Ein Arm kommt von oben: roter Ärmel, Hand zuunterst auf Zeile y."""
    y = round(y)
    if y >= 0:
        bild.rechteck(x - 1, 0, 3, max(0, y - 2), (235, 45, 60))
        bild.rechteck(x - 1, y - 2, 3, 1, (255, 255, 255))
        bild.rechteck(x - 2, y - 1, 5, 2, (245, 200, 165))


def fisch(bild, x, y, g, f, links=False, augen="auf", zunge=0):
    """Goldfisch der Größe g = 1 (4 breit) bis 5 (22 breit)."""
    s = -1 if links else 1
    rx, ry = 0.6 + 1.55 * g, 0.4 + 0.82 * g
    w = math.sin(f * 0.3) * (0.4 + 0.2 * g)
    n = round(0.6 + g * 0.9)                            # Schwanzflosse
    for k in range(1, n + 1):
        h = max(1, round(k * 0.9))
        bild.rechteck(round(x - s * (rx + k - 0.4)), round(y - h / 2 + w * k / n), 1, h, FLOSSE)
    oval(bild, x, y, rx, ry, GOLD)
    if g >= 2:
        oval(bild, x + s * rx * 0.1, y + ry * 0.55, rx * 0.55, ry * 0.25, GOLD_H)
        bild.rechteck(round(x - rx * 0.3), round(y - ry - 0.5), max(2, round(rx * 0.6)), 1, FLOSSE)
    ax, ay = round(x + s * rx * 0.55), round(y - ry * 0.25)
    if g < 2:
        bild.setze(ax, ay, (20, 12, 36))
    elif augen == "zu":
        bild.rechteck(min(ax, ax + s), ay, 2, 1, (20, 12, 36))
    else:
        q = 2 if g < 4 else 3
        bild.rechteck(ax - q // 2, ay - q // 2, q, q, (255, 255, 255))
        bild.rechteck(ax - q // 2 + (0 if links else q - (1 if q < 3 else 2)), ay - q // 2 + 1, 1 if q < 3 else 2, 1 if q < 3 else 2, (20, 12, 36))
    if g >= 2.5:                                        # Maul
        mx, my = x + s * (rx - 0.6), y + ry * 0.35
        for k in range(round(g * 0.7)):
            bild.setze(mx - s * k, my, (150, 40, 20))
        if zunge:
            bild.rechteck(round(mx + s * 1) - (1 if links else 0), round(my) - (1 if zunge == 1 else 0), 2, 2, (255, 120, 170))


def extra(bild, f, leer):
    # welche Gläser stehen da?
    if f < WEG1 + 14:
        glas(bild, G1, 13 - 16 * weich(f, WEG1, WEG1 + 14))
        hand(bild, G1[0], -1 if f < WEG1 - 10 else 7 * weich(f, WEG1 - 10, WEG1) if f < WEG1 else 7 - 16 * weich(f, WEG1, WEG1 + 14))
    if ZWEI <= f < WEG2 + 16:
        p = weich(f, ZWEI, ZWEI + 16)
        y = 13 - 18 * (1 - p) - 20 * weich(f, WEG2, WEG2 + 16)
        glas(bild, G2, y)
        h = y - 10 if f < ZWEI + 18 else 3 - 12 * weich(f, ZWEI + 18, ZWEI + 28) if f < DREI else -9 + 12 * weich(f, WEG2 - 8, WEG2) if f < WEG2 else y - 10
        hand(bild, G2[0], h)
    if f >= DREI:
        glas(bild, G3, 13 - 18 * (1 - weich(f, DREI, DREI + 16)))
    # der Fisch
    if f < SPRUNG1:
        x = G1[0] + 1.6 * math.sin(f * 0.11)
        fisch(bild, x, 10, 1, f, links=math.cos(f * 0.11) < 0)
    elif f < SPRUNG1 + 14:
        x, y = bogen((f - SPRUNG1) / 14, G1[0], 9, G2[0], 9, 6)
        fisch(bild, x, y, 1, f, True)
    elif f < SPRUNG2:
        g = 1 + 1.5 * weich(f, SPRUNG1 + 20, SPRUNG1 + 40)
        for k in range(2):
            if SPRUNG1 + 20 <= f < SPRUNG1 + 40 and (f // 3) % 2:
                bild.setze(G2[0] - 4 + 8 * k, 6, (255, 255, 255))
        fisch(bild, G2[0] - 1.4 * weich(f, SPRUNG1 + 20, SPRUNG1 + 40), 9, g, f, True, "zu" if zu(f, 40, 20) else "auf")
    elif f < SPRUNG2 + 14:
        x, y = bogen((f - SPRUNG2) / 14, G2[0], 9, G3[0], 8, 4)
        fisch(bild, x, y, 2.5, f)
    else:
        g = 2.5 + 2.5 * weich(f, WAECHST, WAECHST + 24)
        leckt = LECKT <= f < LECKT + 60 and (f - LECKT) % 20 < 12
        fisch(bild, G3[0] - 1.6 * weich(f, WAECHST, WAECHST + 24), 8, g, f, True, "zu" if zu(f, 46, 8) else "auf", (1 if (f // 4) % 2 else 2) if leckt else 0)
        if f > WAECHST + 24:                            # Blasen
            u = f % 30
            bild.setze(G3[0] + 12, 11 - u // 4, WASSER_H)
    # der Kater
    leckt = f < ZWEI + 4 and (f // 8) % 2 or WEG1 + 8 <= f < WEG1 + 20 and (f // 6) % 2
    angst = f >= WAECHST + 14
    if f < FLIEHT:
        if angst:
            stell(bild, "kater", KX - 2 * weich(f, WAECHST + 14, LECKT) + (f // 2) % 2, 13, "buckel")
            if WAECHST + 16 <= f < WAECHST + 30:
                ausruf(bild, 2, 0)
        else:
            stell(bild, "kater", KX, 13, "sitzt", (f // 12) % 2)
            if leckt:
                bild.rechteck(KX + 3, 9, 2, 1, (255, 90, 140))
    else:
        x = KX - 2 - 22 * weich(f, FLIEHT, FLIEHT + 34)
        stell(bild, "kater", x, 13, "geht", (f // 5) % 2, links=True)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 236)
