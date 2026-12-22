"""Die Maus pflanzt ein winziges Päckchen in den Schnee und gießt es, da wächst ein Baum, an dem bunte Päckchen reifen wie Äpfel. Sie schüttelt den Stamm, und jedes Päckchen fällt genau vor ein wartendes Tier."""
import math

from szene import eff, szene
from _buehne import draussen, huepft, weich
from _figurinen import bogen, hase, zittern
from _form import oval
from _gestalten import maus
from _stell import stell

NAME = "paketbaum"
TITEL = "Der Päckchenbaum"
MODELL = "Opus 5.6"

HIMMEL = (18, 28, 100)
LAUB, LAUB_H, STAMM = (20, 140, 70), (60, 190, 100), (170, 108, 60)
BX = 32
PFLANZT, GIESST, WAECHST, REIF, SCHUETTELT, FAELLT, ENDE = 20, 40, 72, 118, 146, 160, 246
# (Platz im Baum x, y, landet bei x, Farbe, Band)
PAKETE = ((22, 5, 12, (240, 50, 70), (255, 230, 120)), (33, 3, 42, (255, 195, 50), (220, 40, 70)), (42, 5, 52, (70, 150, 255), (255, 255, 255)))


def hinten(bild, f, leer):
    draussen(bild, leer, himmel=HIMMEL)
    for b in (bild, leer):
        for x, y in ((4, 2), (12, 5), (55, 1), (61, 4)):
            b.setze(x, y, (180, 190, 235))


def paeckchen(bild, x, y, farbe, band, gross=4):
    x, y = round(x), round(y)
    if gross < 2:
        bild.setze(x, y, farbe)
        return
    g = min(4, gross)
    bild.rechteck(x - g // 2, y - g // 2, g, g, farbe)
    if g > 2:
        bild.rechteck(x - g // 2 + 1, y - g // 2, 1 if g < 4 else 2, g, band)


def baum(bild, f):
    p = weich(f, WAECHST, REIF - 6)
    if p <= 0:
        return
    dx = zittern(f) if SCHUETTELT <= f < FAELLT + 10 else 0
    hoch = 13 - round(8 * p)
    bild.rechteck(BX - 1, hoch, 3 if p > 0.5 else 2, 14 - hoch, STAMM)
    oval(bild, BX + dx, hoch, 14 * p + 1, 4.6 * p + 0.6, LAUB)
    if p > 0.4:
        for x, y in ((-8, 1), (0, -2), (7, -1)):
            for q in range(3):
                bild.setze(BX + dx + x * p + q, hoch + y * p, LAUB_H)
    for n, (x, y, _, c, b) in enumerate(PAKETE):
        t = REIF + 5 * n
        if t <= f < FAELLT + 5 * n:
            paeckchen(bild, x + dx, y + 1, c, b, 1 + (f - t) // 5)


def extra(bild, f, leer):
    baum(bild, f)
    # Loch, Päckchen und kleiner Hügel
    if f < WAECHST:
        if f < PFLANZT + 10:
            y = 11 if f < PFLANZT else 11 + 4 * (f - PFLANZT) / 10
            x = BX if f >= PFLANZT else -4 + 36 * weich(f, 2, PFLANZT)
            paeckchen(bild, x, y - (2 if f < PFLANZT else 0), (240, 50, 70), (255, 230, 120), 3)
        if f >= PFLANZT:
            bild.rechteck(BX - 3, 14, 7, 1, (225, 232, 250))
            if f >= PFLANZT + 10:
                bild.rechteck(BX - 2, 13, 5, 1, (225, 232, 250))
                bild.setze(BX, 12, (225, 232, 250))
    # die Tiere warten
    da = lambda t: weich(f, t, t + 18)
    froh = f > FAELLT + 26
    hop = lambda v: huepft(f + v, 2) if froh else (f // 6 + v) % 2 if SCHUETTELT <= f < FAELLT else 0
    hase(bild, -5 + 10 * da(WAECHST + 10), 13 - hop(0), f, froh=froh)
    stell(bild, "husky", 72 - 12 * da(WAECHST + 18), 13 - hop(3), "sitzt", f // 8, True)
    # die Päckchen fallen im Bogen
    for n, (x, y, ziel, c, b) in enumerate(PAKETE):
        t = FAELLT + 5 * n
        if f >= t:
            p = (f - t) / 16
            px, py = bogen(p, x, y + 1, ziel, 12, 1)
            if 1 < p < 1.5:
                py -= 2 * math.sin((p - 1) * 2 * math.pi)
            paeckchen(bild, px, py, c, b)
    # die Maus pflanzt, gießt, wartet und schüttelt
    x, y, links = -7 + 36 * weich(f, 2, PFLANZT) - 1, 13, False
    if PFLANZT <= f < GIESST:
        x = 28 - 3 * weich(f, PFLANZT + 8, PFLANZT + 16)
        y -= huepft(f, 2, 6) if PFLANZT + 10 <= f < PFLANZT + 18 else 0
    elif f >= GIESST:
        x = 25
    if GIESST <= f < WAECHST:                           # Gießkanne
        kippt = GIESST + 6 <= f < WAECHST - 6
        gx, gy = x + 3, 7 if not kippt else 6 + (f // 6) % 2
        bild.rechteck(gx, gy, 3, 3, (90, 190, 255))
        bild.setze(gx + 3, gy + (1 if kippt else 0), (90, 190, 255))
        bild.setze(gx + 4, gy + (2 if kippt else -1), (90, 190, 255))
        if kippt:
            for k in range(3):
                d = (f + 3 * k) % 9
                bild.setze(gx + 4 + k % 2, gy + 3 + d * 0.5, (150, 220, 255))
    if WAECHST <= f < SCHUETTELT:                       # weicht staunend zurück
        x = 25 - 2 * weich(f, WAECHST, WAECHST + 12)
        y -= huepft(f, 1, 7)
    elif f >= SCHUETTELT:
        x = 23 + 5 * weich(f, SCHUETTELT, SCHUETTELT + 5)
        if f < FAELLT + 10:
            x += zittern(f)
        else:                                           # das mittlere Päckchen ist für sie selbst
            u = weich(f, FAELLT + 26, FAELLT + 36)
            x += 8 * u
            y -= huepft(f + 5, 2) if u in (0, 1) else 0
    maus(bild, x, y, f, links)


bilder = szene("kammer", [], [eff("ausruf", WAECHST + 6, 14, 20, 1), eff("herz", FAELLT + 34, 24, 6, 3), eff("herz", FAELLT + 42, 24, 59, 5)], ende=ENDE, hinten=hinten, extra=extra)
