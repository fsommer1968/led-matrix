"""Der Wind schubst oben am Hang eine Schneekugel an, von links rollt eine große herunter, von rechts eine kleinere, und im Tal hüpfen sie übereinander. Der Rabe lässt vor Schreck seine Möhre fallen, und auf einmal steht da ein Schneemann, den niemand gebaut hat, und er schaut sich verwundert um und winkt."""
import math

from szene import szene
from _beiwerk import ausruf, frage
from _buehne import NACHT, weich
from _figurinen import bogen
from _raffen import gerafft
from _sammelkiste import rabe
from _truhe import gross

NAME = "von_allein"
TITEL = "Der Schneemann von allein"
MODELL = "Opus 5.6"

SCHNEE, HANG = (236, 242, 255), (96, 116, 184)
WEISS, RAND, KOHLE, MOEHRE = (255, 255, 255), (178, 196, 240), (30, 22, 60), (255, 130, 40)
MX = 30
WEHT, ROLLT, UNTEN, ROLLT2, SPRINGT, SITZT, RABE, DA, WIRFT, NASE, AUGEN, WINKT, ENDE = 6, 22, 66, 58, 92, 106, 108, 136, 144, 158, 168, 186, 254


def boden(x):
    """Zeile der Schneekante: zwei Hänge und dazwischen das Tal."""
    x = min(63, max(0, x))
    if x < 22:
        return round(6 + 8 * weich(x, -6, 22))
    if x > 40:
        return round(14 - 7 * weich(x, 40, 70))
    return 14


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, NACHT)
        for x in range(64):
            y = boden(x)
            b.rechteck(x, y, 1, 16 - y, HANG)
            b.setze(x, y, SCHNEE)
    for x, y in ((14, 3), (40, 2)):
        bild.setze(x, y, (150, 160, 210) if (f // 17 + x) % 3 else (240, 240, 255))


BAUCH = ["..wwwww..", ".wwwwwww.", "wwwwwwwww", "wwwwwwwww", "wwwwwwwww", ".wwwwwww.", "..rrrrr.."]
KOPF = [".wwwww.", "wwwwwww", "wwwwwww", "wwwwwww", ".rrrrr."]


def kugel(b, x, y, zeilen, p, w=None):
    """Schneekugel auf den Anteil p verkleinert, unterste Zeile y; eine Delle läuft beim Rollen mit (Winkel w)."""
    gross(b, x + 0.5, y, zeilen, {"w": WEISS, "r": RAND}, p)
    if w is not None and p > 0.62:
        r = len(zeilen) / 2 * p - 0.8
        for k in range(2):
            a = w + k * math.pi
            b.setze(x + r * math.cos(a), y + 0.5 - len(zeilen) / 2 * p + r * math.sin(a), RAND)


def extra(bild, f, leer):
    # der Wind am linken Hang
    if WEHT <= f < ROLLT + 10:
        for k in range(3):
            x = (f - WEHT) * 1.1 - 10 - 5 * k
            for q in range(5):
                if 0 <= x + q < 16:
                    bild.setze(x + q, 1 + 2 * k - (1 if q > 2 else 0), (150, 180, 230))
    # die große Kugel von links
    p = weich(f, ROLLT, UNTEN) ** 1.2 if f >= ROLLT else 0
    x1 = 6 + (MX - 6) * p
    kugel(bild, x1, boden(round(x1)) - 1, BAUCH, 0.36 + 0.64 * p, x1 / 2.5 if ROLLT < f < UNTEN else None)
    # die kleinere von rechts springt obendrauf
    p2 = weich(f, ROLLT2, SPRINGT) if f >= ROLLT2 else 0
    x2, y2 = 59 - 20 * p2, 0
    y2 = boden(round(x2)) - 1
    if f >= SPRINGT:
        x2, y2 = bogen((f - SPRINGT) / (SITZT - SPRINGT), 39, 13, MX, 6, 1.4)
    kugel(bild, x2, y2, KOPF, 0.5 + 0.5 * p2, -x2 / 2 if ROLLT2 < f < SITZT else None)
    if SITZT <= f < SITZT + 8:
        for s in (-1, 1):
            bild.setze(MX + s * (4 + (f - SITZT) // 2), 6 - (f - SITZT) // 4, WEISS)
    # der Rabe kommt mit seiner Möhre geflogen
    if f >= RABE:
        p = weich(f, RABE, DA)
        rx = 72 - 20 * p
        ry = 5 + (boden(51) - 1 - 5) * p                # er landet genau auf dem Hang
        flattert = f < DA and (f // 3) % 2
        rabe(bild, rx, ry - (1 if DA + 2 <= f < WIRFT else 0), f, links=True)
        if f < DA:                                      # Flügelschlag
            for k in range(4):
                bild.rechteck(round(rx) + 1 + k, round(ry) - 5 - (k // 2 if flattert else 0) + (0 if flattert else 2), 1, 2, (130, 116, 214))
        if f < WIRFT:
            q = round(rx)
            bild.rechteck(q - 7, round(ry) - 5, 3, 1, MOEHRE)
            bild.setze(q - 8, round(ry) - 6, (90, 210, 100))
        if DA + 2 <= f < NASE:
            ausruf(bild, 61, 0)
    if WIRFT <= f < NASE:
        x, y = bogen((f - WIRFT) / (NASE - WIRFT), 45, 4, MX + 3, 4, 0.6)
        bild.rechteck(round(x) - 1, round(y), 3, 1, MOEHRE)
    if f >= NASE:
        bild.rechteck(MX + 1, 4, 4, 1, MOEHRE)
    # er macht die Augen auf und wundert sich
    if f >= AUGEN:
        blick = 0
        if AUGEN + 8 <= f < WINKT:
            blick = -1 if (f // 9) % 2 else 1
        if not f % 46 < 3:
            bild.setze(MX - 1 + min(0, blick), 3, KOHLE)
            bild.setze(MX + 2 + min(0, blick), 3, KOHLE)
        if f >= WINKT:
            bild.rechteck(MX - 1, 5, 2, 1, KOHLE)
        for y in (8, 10, 12):
            bild.setze(MX, y, KOHLE)
        hoch = (f // 6) % 2 if f >= WINKT else 0        # Zweige als Arme
        ast = (190, 120, 80)
        for k in range(1, 4):
            bild.setze(MX - 4 - k, 9 - (k if f >= WINKT else 0) - (hoch if k == 3 else 0), ast)
            bild.setze(MX + 4 + k, 9 - (0 if k < 3 else 1), ast)
        if AUGEN + 6 <= f < WINKT:
            frage(bild, 19, 0)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)
