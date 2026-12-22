"""Zwischen zwei Tannen hängt eine Hängematte, der Hase legt sich hinein, dann der Bär und sogar der Elefant, sie hängt durch bis auf den Boden, die Bäume biegen sich, doch sie hält. Da schwebt eine einzige winzige Schneeflocke herab und setzt sich dazu, ratsch, die Bäume schnellen hoch, und der ganze Schnee fällt auf alle drei."""
import math

from szene import szene
from _beiwerk import baer, herz
from _buehne import draussen, huepft, weich
from _figurinen import bogen, hase
from _form import mal
from _raffen import gerafft
from _tiere import ELEFANT, ELEFANTF

NAME = "haengematte"
TITEL = "Nur eine einzige Schneeflocke"
MODELL = "Opus 5.6"

HIMMEL = (40, 72, 160)
TANNE, TANNE_D, STAMM, WEISS_ = (30, 150, 80), (16, 110, 64), (170, 104, 66), (244, 248, 255)
TUCH, TUCH_H = (240, 70, 80), (255, 210, 90)
LX, RX = 5, 58                                          # die beiden Tannen
HASE, BAER, ELEF = 15, 27, 43                           # Plätze in der Hängematte
H1, B1, E1, KNARRT, FLOCKE, SITZT, RATSCH, SCHNEE_AB, RAUS, ENDE = 22, 50, 84, 112, 122, 166, 176, 182, 212, 254


def last(f):
    """Wie tief hängt die Matte durch (Zeilen in der Mitte)?"""
    t = 3.0
    for start, plus in ((H1, 2.0), (B1, 2.2), (E1, 1.6)):
        u = f - start
        if u >= 0:
            t += plus * min(1, u / 5) + (math.exp(-u / 9) * 0.9 * math.sin(u * 0.6))
    return t


def biegt(f):
    if f < RATSCH:
        return min(4, max(0, (last(f) - 3.0) * 0.68))
    u = f - RATSCH
    return 4 * math.exp(-u / 7) * math.cos(u * 0.8)


def matte(f, x):
    p = (x - 10) / 43
    return 5 + last(f) * 4 * p * (1 - p)


def baum(b, x, neig, schnee, s):
    """Tanne, die sich zur Mitte neigt (s = 1 nach rechts); schnee = Anteil Schnee auf den Zweigen."""
    for y in range(0, 14):
        dx = round(neig * ((13 - y) / 13) ** 1.6) * s
        if y > 11:
            b.rechteck(x - 1 + dx, y, 3, 1, STAMM)
            continue
        halb = (0, 1, 2, 3, 1, 2, 3, 4, 2, 3, 4, 5)[y]
        b.rechteck(x - halb + dx, y, 2 * halb + 1, 1, TANNE if y % 4 else TANNE_D)
        if schnee and y % 4 == 3:
            b.rechteck(x - halb + dx, y, 2 * halb + 1, 1, WEISS_)
        if schnee and y == 0:
            b.setze(x + dx, y, WEISS_)


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL)
    for b in (bild, leer):
        for x, y in ((24, 1), (37, 0), (48, 2)):
            b.setze(x, y, (190, 205, 250))
    neig = biegt(f)
    da = f < RATSCH + 3
    baum(bild, LX, neig, da, 1)
    baum(bild, RX, neig, da, -1)
    baum(leer, LX, 0, True, 1)
    baum(leer, RX, 0, True, -1)


def tuch(b, f, x0=10, x1=53):
    for x in range(x0, x1 + 1):
        y = matte(f, x)
        b.setze(x, y + 0.4, TUCH if (x // 3) % 2 else TUCH_H)
        if 13 < x < 50:
            b.setze(x, y + 1.4, TUCH if (x // 3) % 2 else TUCH_H)


def extra(bild, f, leer):
    # erst liegen sie hinter dem Tuchrand, dann purzeln sie auf den Boden
    if f < RATSCH:
        for t, x in ((H1, HASE), (B1, BAER), (E1, ELEF)):
            u = f - t
            y = matte(f, x)
            wer = {HASE: "hase", BAER: "baer", ELEF: "elefant"}[x]
            if u < (-16 if x == HASE else -26):
                continue
            if u < -6 and x != HASE:                    # heranwatscheln, hinter der Matte
                x2, y2 = x + 48 * (-6 - u) / 20, 13 - huepft(f, 1, 5)
            elif u < 0:                                 # mit einem Satz hinein
                if x == HASE:
                    x2, y2 = bogen((u + 16) / 16, x - 24, 13, x, y, 3)
                else:
                    x2, y2 = x, y + (13 - y) * -u / 6
            else:
                x2, y2 = x, y
            if wer == "hase":
                hase(bild, x2, y2, f, froh=u > 0 and f < SITZT, versatz=4)
            elif wer == "baer":
                baer(bild, x2, y2, f, froh=u > 0 and f < SITZT, schreck=f > SITZT + 3)
            else:
                mal(bild, x2, y2, ELEFANT, ELEFANTF, links=True)
        tuch(bild, f)
        if B1 + 4 < f < B1 + 14 or E1 + 4 < f < KNARRT + 8:     # es knarrt
            for x, s in ((16, 1), (47, -1)):
                if (f // 3) % 2:
                    bild.setze(x, 3, (255, 235, 130))
                    bild.setze(x + s, 1, (255, 235, 130))
    else:
        u = f - RATSCH
        fall = min(3, u // 2)
        for x, wer in ((HASE, "h"), (BAER, "b"), (ELEF, "e")):
            y0 = matte(RATSCH - 1, x)
            y = min(13, y0 + fall * 2)
            froh = f > RAUS + 8
            hop = huepft(f + x, 1, 9) if froh else 0
            if wer == "h":
                hase(bild, x, y - hop, f, froh=froh)
            elif wer == "b":
                baer(bild, x, y, f, schreck=f < RAUS, froh=froh)
            else:
                mal(bild, x, y, ELEFANT, ELEFANTF, links=True)
        if u < 10:                                      # die zerrissenen Enden schnellen zurück
            tuch(bild, f, 10, 22 - u)
            tuch(bild, f, 41 + u, 53)
        # der Schnee kommt von beiden Bäumen herunter
        hoch = 5 * weich(f, SCHNEE_AB + 4, SCHNEE_AB + 16) - 2 * weich(f, RAUS, RAUS + 10)
        if SCHNEE_AB <= f < SCHNEE_AB + 18:
            for k in range(16):
                v = f - SCHNEE_AB - (k % 5)
                if 0 <= v < 12:
                    bild.rechteck(9 + (k * 11) % 45, round(-1 + v * 1.1), 2, 2, WEISS_)
        for x in range(8, 56):
            h = round(hoch * (0.85 + 0.25 * math.sin(x * 0.55)))
            if h > 0:
                bild.rechteck(x, 14 - h, 1, h, WEISS_)
        if hoch > 3 or f >= RAUS:                       # Häubchen auf den Köpfen
            weg = f > RAUS + 8
            if not weg:
                bild.rechteck(BAER - 3, 2, 6, 1, WEISS_)
                bild.rechteck(BAER - 2, 1, 4, 1, WEISS_)
                bild.rechteck(ELEF - 6, 2, 9, 1, WEISS_)
                bild.rechteck(ELEF - 4, 1, 5, 1, WEISS_)
                bild.rechteck(HASE - 2, 5, 4, 1, WEISS_)
        if f > RAUS + 10:
            herz(bild, 20, 1 + (f // 10) % 2)
    # die eine Flocke
    if FLOCKE <= f < RATSCH + 2:
        p = min(1, (f - FLOCKE) / (SITZT - FLOCKE))
        x = 33.5 + 2.4 * math.sin(p * 11) * (1 - p)
        y = -1 + (matte(f, 34) - 1) * p
        for dx, dy in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)):
            bild.setze(x + dx, y + dy, (255, 255, 255) if dx or dy else (150, 220, 255))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 176)
