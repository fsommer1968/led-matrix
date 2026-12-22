"""Der kleine Fisch hört es über dem Eis knallen und möchte so gern das Feuerwerk sehen, doch an der Luft bekommt er keine Luft. Da bringt ihm die Maus ein rundes Glas voll Wasser, er setzt es auf wie einen Taucherhelm, spaziert auf der Schwanzflosse aus dem Eisloch, und beide schauen zusammen hinauf."""
import math

from szene import szene
from _beiwerk import ausruf
from _buehne import huepft, scheibe, weich
from _figurinen import bogen
from _form import mal
from _gestalten import maus
from _manege import herzen
from _raffen import gerafft
from _strahlen import strahlen

NAME = "fischhelm"
TITEL = "Der Fisch im Taucherhelm"
MODELL = "Opus 5.6"

NACHT, EIS, EIS_D, WASSER, TIEF = (18, 22, 84), (236, 246, 255), (150, 196, 240), (26, 104, 206), (16, 70, 160)
GLAS, GLAS_H, NASS = (170, 235, 255), (255, 255, 255), (50, 140, 235)
OBEN = 9                                                # erste Zeile Eis
LOCH = (13, 24)
FISCH = ["..ooo..o", ".ooooooo", "owkoooo.", ".ooooooo", "..ooo..o"]
STEIL = [".ooo.", "ooooo", "owkoo", "ooooo", ".ooo."]     # im Glas, von vorn
FF = {"o": (255, 130, 40), "w": (255, 255, 255), "k": (20, 14, 40), "r": (200, 40, 60)}
SPRUNG1, REIN1, SPRUNG2, REIN2, SIEHT, HOLT, STELLT, HUEPFT, DRIN, STEIGT, GEHT, SITZT, ENDE = 34, 58, 72, 96, 100, 112, 134, 142, 156, 162, 172, 196, 254


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, OBEN, NACHT)
        b.rechteck(0, OBEN, 64, 1, EIS)
        b.rechteck(0, OBEN + 1, 64, 1, EIS_D)
        b.rechteck(0, OBEN + 2, 64, 3, WASSER)
        b.rechteck(0, 14, 64, 2, TIEF)
        b.rechteck(LOCH[0], OBEN, LOCH[1] - LOCH[0] + 1, 2, WASSER)
    for n in range(9):
        t = 10 + 28 * n if n < 6 else SITZT + 6 + 14 * (n - 6)
        strahlen(bild, f, t, (54, 42, 57, 48, 40, 55, 32, 52, 12)[n], (4, 3, 4, 4, 3, 3, 4, 4, 3)[n],
                 ((255, 250, 210), ((255, 215, 70), (255, 100, 150), (110, 200, 255), (130, 240, 140), (230, 130, 255))[n % 5]), 4, NACHT, 26)


def helm(b, x, y, f, fisch=True, voll=True, blinzelt=False):
    """Rundes Glas, 9 breit und 8 hoch, unterste Zeile y; darin der Fisch."""
    x, y = round(x), round(y)
    scheibe(b, x, y - 4, 4, GLAS)
    scheibe(b, x, y - 4, 3, NASS if voll else NACHT)
    if voll:
        b.rechteck(x - 1, y - 6, 3, 1, GLAS)
    if fisch:
        z = list(STEIL)
        if blinzelt:
            z[2] = "ooooo"
        mal(b, x + 0.5, y - 2, z, FF)
    b.rechteck(x - 2, y - 7, 2, 1, GLAS_H)


def extra(bild, f, leer):
    # der Fisch
    if f < HUEPFT:
        x, y, z, steil = 19 + 9 * math.sin(f * 0.07), 14, list(FISCH), False
        for t0, t1 in ((SPRUNG1, REIN1), (SPRUNG2, REIN2)):
            if t0 - 10 <= f < t1 + 4:                   # er springt heraus und schnappt nach Luft
                x = 18.5
                u = f - t0
                if 0 <= u < t1 - t0:
                    p = u / (t1 - t0)
                    y = 14 - 9 * min(1, 2.6 * p, 2.6 * (1 - p))
                    steil = True
        if f >= REIN2:
            x = 18.5 + 2 * math.sin(f * 0.1)
        links = math.cos(f * 0.07) > 0 if f < SPRUNG1 - 10 else False
        if steil and y < 10:
            z[2] = "owkooo." if (f // 3) % 2 else "rwkooo."
            z = [r[:6] for r in z]
            for k in range(2):                          # keine Luft!
                if (f // 3 + k) % 2:
                    bild.setze(x + 6, y - 5 + 3 * k, (190, 220, 255))
                    bild.setze(x - 6, y - 5 + 3 * k, (190, 220, 255))
        mal(bild, x, y, z, FF, links=links)
        if f < SPRUNG1 - 6 or REIN2 + 4 < f < HUEPFT:
            u = f % 24
            bild.setze(x, max(11, 12 - u // 12), (170, 220, 255))
    # die Maus holt das Glas
    if f < SIEHT:
        mx, links = 36, f > SPRUNG1 - 4
        maus(bild, mx, OBEN - 1, f, links=links)
        if SPRUNG1 + 6 < f < SPRUNG1 + 26 or SPRUNG2 + 6 < f < SPRUNG2 + 22:
            ausruf(bild, 31, 1)
    elif f < STELLT:
        hin = weich(f, SIEHT, HOLT)
        zur = weich(f, HOLT, STELLT)
        mx = 36 + 32 * hin - 34 * zur
        zurueck = f >= HOLT
        maus(bild, mx, OBEN - 1 - (f // 4) % 2, f, links=zurueck)
        if zurueck:
            helm(bild, mx - 8, OBEN - 1, f, fisch=False)
    else:
        mx = 34 + 13 * weich(f, GEHT, SITZT)
        h = (f // 4) % 2 if GEHT <= f < SITZT else huepft(f, 2, 8) if f > SITZT + 10 else 0
        maus(bild, mx, OBEN - 1 - h, f, links=f < GEHT)
        if f < DRIN:
            helm(bild, 26, OBEN - 1, f, fisch=False)
    if HUEPFT <= f < DRIN:                              # hinein mit einem Sprung
        p = (f - HUEPFT) / (DRIN - HUEPFT)
        x, y = bogen(p, 18, 13, 26, 6, 4)
        mal(bild, x, max(4, y), STEIL, FF)
    if f >= DRIN:                                       # auf der Schwanzflosse spazieren
        x = 26 + 11 * weich(f, GEHT, SITZT)
        geht = GEHT <= f < SITZT
        froh = f > SITZT + 6
        y = OBEN - 1 - round(1 * weich(f, STEIGT, STEIGT + 6))
        s = (f // 4) % 2 if geht or froh else 0
        helm(bild, x, y - (s if geht else 0), f, blinzelt=froh and (f // 9) % 2)
        xx = round(x)
        if f > STEIGT + 3:
            for dx in ((-2, -1, 1, 2) if not s else (-1, 0, 1, 2)):    # die Schwanzflosse schaut unten heraus
                bild.setze(xx + dx, OBEN - 1, FF["o"])
        if DRIN <= f < STEIGT + 8:
            ausruf(bild, 15, 1)
    if f > SITZT + 8:
        herzen(bild, f, SITZT + 8, ((23, 4), (53, 5)))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
