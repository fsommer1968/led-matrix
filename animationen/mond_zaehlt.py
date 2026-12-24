"""Der Mond zählt selbst die letzten Sekunden, 3, 2, 1, 0, und jedes Mal wird er ein Stück schmaler, erst halb, dann eine Sichel, und dann ist er ganz weg, und es ist stockdunkel. Maus, Hase und Bär schauen sich ratlos an. Da springt er mit einem lauten Knall wieder hervor, rund und mit Partyhut, und ringsum platzt das Feuerwerk."""
import math

from szene import szene
from _beiwerk import frage
from _buehne import weich
from _gestalten import huepft, maus
from _raffen import gerafft
from _sammelsurium import hut, mond
from _setzkasten import SCHATTEN, SCHNEE, feuerblume
from _spielkiste import haeschen
from _stell import mischen
from _wunderkammer import mondphase, schaubaer

NAME = "mond_zaehlt"
TITEL = "Der Mond zählt herunter"
MODELL = "Opus 5.6"

HIMMEL, DUNKEL = (18, 28, 100), (4, 6, 24)
OX, OY, R = 32, 7, 6.0
SCHLAEGE = (34, 60, 86, 112)                            # bei jedem wird er schmaler
STUFEN = (1, 0.72, 0.46, 0.2, 0)
RATLOS, KNALL, ENDE = 124, 164, 246
FEUER = ((4, 19, 4, 4, (255, 90, 150)), (8, 43, 4, 3, (110, 220, 255)), (20, 7, 3, 3, (140, 240, 130)), (32, 19, 4, 4, (255, 150, 60)), (38, 43, 4, 3, (230, 120, 255)), (48, 7, 3, 3, (110, 220, 255)), (58, 19, 4, 4, (255, 214, 60)), (62, 43, 4, 3, (255, 90, 150)))


def stufe(f):
    n = sum(1 for t in SCHLAEGE if f >= t)
    if n == 0:
        return 1, 0
    q = weich(f, SCHLAEGE[n - 1], SCHLAEGE[n - 1] + 8)
    return STUFEN[n - 1] + (STUFEN[n] - STUFEN[n - 1]) * q, n


def dunkelheit(f):
    if f >= KNALL:
        return 0
    voll, n = stufe(f)
    return round((1 - voll) * 4) / 4


def hinten(bild, f, leer):
    p = dunkelheit(f)
    for b, q in ((leer, 0), (bild, p)):
        b.rechteck(0, 0, 64, 14, mischen(HIMMEL, DUNKEL, q))
        b.rechteck(0, 14, 64, 1, mischen(SCHNEE, (40, 48, 100), q))
        b.rechteck(0, 15, 64, 1, mischen(SCHATTEN, (24, 30, 70), q))


def extra(bild, f, leer):
    p = dunkelheit(f)
    froh = f >= KNALL + 12
    himmel = mischen(HIMMEL, DUNKEL, p)
    voll, n = stufe(f)
    if f < KNALL:
        if voll > 0.02:
            mondphase(bild, OX, OY, R, voll, schatten=mischen(himmel, (90, 100, 170), 0.35))
            if voll > 0.6:                              # solange Platz ist, sieht man sein Gesicht
                lid = f % 50 in (16, 17, 18)
                for x in (OX - 3, OX + 1):
                    bild.rechteck(x, OY - 2 + lid, 1, 2 - lid, (60, 40, 90))
                bild.rechteck(OX - 2, OY + 2, 3, 1, (60, 40, 90))
        for z, t in zip("321O", SCHLAEGE):              # dazu zählt er: drei, zwei, eins, null
            u = f - t
            if 0 <= u < (22 if z != "O" else 14):          # die Null geht, bevor die Fragezeichen kommen
                bild.text(17, 4 - (1 if u < 4 else 0), z, (255, 255, 255) if u < 4 else (255, 214, 60))
    else:
        u = f - KNALL
        gross = 6 if u < 6 else 5.5 if u < 9 else 5
        hop = 1 if froh and (f // 6) % 2 else 0
        mond(bild, OX, 9 - hop, gross, f, mund="auf" if u < 20 or (f // 12) % 2 else "froh")
        hut(bild, OX, 4 - hop, "party")
        if u < 12:                                      # der Knall
            for k in range(12):
                w = k * math.pi / 6
                for q in (7 + u * 1.6, 8 + u * 1.6):
                    if 4 + u * 0.3 < q:
                        bild.setze(OX + q * math.cos(w), OY + q * math.sin(w) * 0.75, (255, 240, 150))
        for t, x, y, r, c in FEUER:
            feuerblume(bild, u - t, x, y, c, r, 26)
    # Maus, Hase und Bär
    ratlos = RATLOS <= f < KNALL
    dreh = (f // 12) % 2
    fig = [list(z) for z in bild.px]
    maus(bild, 9, 13 - (huepft(f, 2, 9) if froh else 0), f, links=ratlos and dreh == 0, schal=(255, 90, 150))
    haeschen(bild, 50, 13 - (huepft(f + 3, 1, 9) if froh else 0), f, froh=froh)
    schaubaer(bild, 59, 13 - (huepft(f + 6, 1, 9) if froh else 0), f, blick=(-1 if dreh else 1) if ratlos else -1 if f < RATLOS else 0, froh=froh, staunt=KNALL <= f < KNALL + 12)
    if p > 0:                                           # im Dunkeln sind sie nur schwach zu sehen
        for y in range(16):
            for x in range(64):
                if bild.px[y][x] != fig[y][x]:
                    bild.px[y][x] = mischen(bild.px[y][x], himmel, 0.55 * p)
    if ratlos and f >= RATLOS + 4:
        frage(bild, 13, 4, (255, 226, 110))
        frage(bild, 54, 1, (255, 226, 110))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 205)
