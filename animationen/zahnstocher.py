"""Der Biber nagt an einem mächtigen Baumstamm, die Späne fliegen, die Mäuse schauen gespannt zu und glauben, das wird ein großes Kunstwerk. Der Stamm wird dünner und dünner, bis nur noch ein winziges Hölzchen übrig ist, damit putzt sich der Biber zufrieden die Zähne, und die Mäuse rodeln den Späneberg hinunter."""
import math

from szene import szene
from _beiwerk import frage, herz
from _buehne import draussen, huepft, weich
from _form import glanz, mal
from _gestalten import maus
from _raffen import gerafft
from _stell import zu

NAME = "zahnstocher"
TITEL = "Ein ganzer Baum für einen Zahnstocher"
MODELL = "Opus 5.6"

HIMMEL = (40, 84, 172)
HOLZ, RINDE, RINDE_D, SPAN, SPAN_D = (245, 190, 110), (160, 92, 70), (116, 62, 60), (250, 206, 130), (206, 140, 70)
BIBER = ["........b.bb.....", ".......bbbbbbb...", ".......bbbbkbb...", ".......bbbbbbbn..", ".....bbbbbbbmm...", "....bbbbbbbbww...", "....bbboobbbw....", "....bbbboobb.....", "tstsbbbbbbbb.....", "stst.bb..bb......"]
VORN = [".b.....b.", ".bbbbbbb.", "bbkbbbkbb", "bbbbnbbbb", ".bmmmmmb.", ".bbwwwbb.", ".bbwwwbb.", "bbooooobb", "bbooooobb", ".bbooobb.", ".bb...bb."]
BF = {"b": (204, 116, 60), "k": (24, 16, 40), "n": (60, 30, 50), "m": (240, 190, 140), "w": (255, 255, 255), "o": (236, 164, 100), "s": (120, 84, 120), "t": (164, 124, 156)}
SX = 42                                                 # Mitte des Stamms
ENDE = 254
GAENGE = (10, 44, 78, 112)                              # ab hier nagt er – abwechselnd rechts und links
FERTIG, HOLT, PUTZT, RODELT = 142, 148, 160, 176
BREIT = (11, 9, 6, 3, 1)


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL)


def berg(f):
    """Höhe des Späneberges links, je Spalte."""
    h = 7 * weich(f, GAENGE[0] + 8, FERTIG)
    return [max(0, round(min(h * 0.9, h * (1 - abs(x - 19) / 12)))) for x in range(64)]


def extra(bild, f, leer):
    stufe = sum(f >= t + 26 for t in GAENGE)
    hoehen = berg(f)
    for x in range(6, 34):
        if hoehen[x]:
            bild.rechteck(x, 14 - hoehen[x], 1, hoehen[x], SPAN if (x * 7) % 5 else SPAN_D)
            bild.setze(x, 14 - hoehen[x], SPAN)
    # der Stamm: in der Mitte nagt der Biber ihn dünn, oben und unten bleibt noch lange die Rinde stehen
    if f < FERTIG:
        nagt = max(0, min(1, (f - GAENGE[min(3, stufe)]) / 26)) if stufe < 4 else 0
        br = BREIT[stufe] + (BREIT[min(4, stufe + 1)] - BREIT[stufe]) * nagt
        dick = BREIT[max(0, stufe - 1)] + (BREIT[stufe] - BREIT[max(0, stufe - 1)]) * nagt
        oben = 1 if stufe < 3 else 1 + round(7 * nagt) if stufe == 3 else 8
        for y in range(oben, 14):
            rand = y < oben + 3 or y > 11
            halb = (dick if rand and stufe < 3 else br) / 2
            for x in range(math.ceil(SX - halb), math.floor(SX + halb) + 1):
                rinde = stufe < 3 and (rand or stufe == 0 and nagt < 0.3)
                bild.setze(x, y, (RINDE_D if (x + (y > 6)) % 4 == 0 else RINDE) if rinde else HOLZ if (y * 3 + x) % 7 or y % 2 else SPAN_D)
        if stufe < 2:                                   # Schneehaube und Aststummel
            bild.rechteck(math.ceil(SX - dick / 2), 0, math.floor(dick), 1, (255, 255, 255))
    # der Biber nagt mal von rechts, mal von links
    if f < HOLT:
        k = max(0, sum(f >= t for t in GAENGE) - 1)
        rechts = k % 2 == 0
        br = BREIT[min(4, stufe)]
        dicht = br / 2 + 8
        x = SX + dicht if rechts else SX - dicht
        t = GAENGE[k]
        if f < GAENGE[0]:
            x = 72 - (72 - x) * weich(f, -4, GAENGE[0])
        elif k and f < t + 7:                           # er läuft vor dem Stamm auf die andere Seite
            alt = SX - dicht if rechts else SX + dicht
            x = alt + (x - alt) * weich(f, t, t + 7)
        beisst = f >= t + 7 and f < t + 27 and f < FERTIG
        z = list(BIBER)
        if zu(f, 40, 5):
            z[2] = z[2].replace("k", "b")
        if beisst and (f // 2) % 2:
            z[5], z[6] = "....bbbbbbbbw....", "....bbboobbb....."
        elif f < GAENGE[0] and (f // 4) % 2:
            z[-1] = "stst..bb..bb....."
        mal(bild, x - (1 if beisst and rechts and (f // 2) % 2 else 0) + (1 if beisst and not rechts and (f // 2) % 2 else 0), 13, z, BF, links=rechts)
        if beisst:                                      # Späne fliegen in hohem Bogen auf den Berg
            for n in range(4):
                u = ((f * 1.0 + 5 * n) % 20) / 20
                bx = SX + (19 + 4 * n - 6 - SX) * u
                bild.setze(bx, 8 - 5 * n * 0.3 - 22 * u * (1 - u) + 4 * u, SPAN)
    else:                                               # zufrieden von vorn, mit dem Zahnstocher
        z = list(VORN)
        putzt = f >= PUTZT
        if putzt and (f // 12) % 3 or zu(f, 40, 5):
            z[2] = "bbbbbbbbb"
        mal(bild, SX + 0.5, 13 - (huepft(f, 1, 9) if f > RODELT + 20 else 0), z, BF)
        s = (f // 4) % 2 if putzt else 0
        yb = 13 - (huepft(f, 1, 9) if f > RODELT + 20 else 0)
        for n in range(8):                              # das Hölzchen
            bild.setze(SX + 2 + n - s, yb - 5 - n // 2, (255, 226, 150))
        bild.rechteck(SX + 5, yb - 6, 2, 2, BF["b"])
        if putzt:
            glanz(bild, f, SX - 1, yb - 5)
    # die drei Mäuse schauen zu und rodeln dann
    for k in range(2):
        if f < RODELT:
            x = (4, 11)[k]
            y = 13 - max(hoehen[round(x)], 0)
            maus(bild, x, y - (huepft(f + 5 * k, 1, 8) if GAENGE[1] < f < GAENGE[3] and (f // 24) % 2 else 0), f, versatz=8 * k)
        else:
            # erst alle nach rechts über den Gipfel, dann wieder zurück – immer schön hintereinander
            u = (f - RODELT) % 92
            links = u >= 46
            vorn = k == (0 if links else 1)
            von, nach = ((4, 26), (11, 33))[k]
            if links:
                von, nach, u = nach, von, u - 46
            q = min(1, max(0, (u - (0 if vorn else 9)) / 34))
            p = 0.5 * (q / 0.55) if q < 0.55 else 0.5 + 0.5 * ((q - 0.55) / 0.45) ** 0.8      # hinauf langsam, hinunter schnell
            x = von + (19 - von) * 2 * p if p < 0.5 else 19 + (nach - 19) * (2 * p - 1)
            y = 13 - hoehen[min(63, round(x))]
            maus(bild, x, y, f, links=links, versatz=8 * k)
    if FERTIG - 6 <= f < PUTZT + 4:
        frage(bild, 9, 0)
    if f > RODELT + 14:
        herz(bild, 57, 2 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 212)
