"""Der Eisbär, der Pinguin und die Maus fahren auf ihrer Eisscholle, da kommt die Sonne heraus, und die Scholle wird kleiner und immer kleiner. Sie rücken zusammen, bis kein Platz mehr ist. Da rutscht der Eisbär ins Wasser und legt sich auf den Rücken, und Pinguin und Maus steigen auf seinen Bauch und fahren vergnügt weiter."""
import math

from szene import szene
from _beiwerk import ausruf
from _brotdose import eisbaer, eisbaer_treibt
from _form import anteil
from _gestalten import huepft, maus
from _krimskrams import wegpunkt
from _raffen import gerafft
from _rappelkiste import lachsonne
from _setzkasten import herzchen, pingu

NAME = "eisbaer_als_floss"
TITEL = "Das weichste Floß"
MODELL = "Opus 5.6"

HIMMEL, WASSER, WASSER_H = (54, 118, 214), (18, 62, 150), (96, 156, 232)
EIS, EIS_D = (236, 246, 255), (150, 196, 244)
SONNE, SCHMILZT, ENG, RUTSCHT, LIEGT, PINGUIN, MAUS, WEG, FROH, ENDE = 10, 40, 122, 136, 154, 164, 188, 204, 214, 284


def meer(b, f):
    b.rechteck(0, 13, 64, 3, WASSER)
    for k in range(5):
        x = (5 + 14 * k + f // 7) % 64
        b.rechteck(x, 14 + k % 2, 4, 1, WASSER_H)


def spritzer(b, x, u, weit=5):
    """Tropfen springen links und rechts hoch; u = Bilder seit dem Platsch."""
    if 0 <= u < 14:
        for s in (-1, 1):
            for k in range(3):
                h = (6 - k) * math.sin(math.pi * u / 14)
                b.setze(x + s * (weit + k + u * 0.3), 12 - h, (226, 240, 255))


def treibt(b, x, y, f):
    """Der Eisbär als Floß, die Beine hängen fest am Bauch."""
    eisbaer_treibt(b, x, y, f)
    b.rechteck(round(x) + 9, round(y) - 2, 9, 2, (246, 249, 255))
    b.rechteck(round(x) + 14, round(y) - 3, 1, 1, (246, 249, 255))


def extra(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 13, HIMMEL)
        b.rechteck(0, 13, 64, 3, WASSER)
    lachsonne(bild, 58, wegpunkt(f, ((SONNE, -8), (SCHMILZT, 5))), f)
    schaukel = 1 if (f // 16) % 2 else 0
    # die Scholle schmilzt
    halb = wegpunkt(f, ((SCHMILZT, 24), (ENG, 11), (RUTSCHT, 11), (LIEGT, 9), (MAUS, 6), (WEG, 0)))
    mitte = wegpunkt(f, ((SCHMILZT, 27), (ENG, 22), (RUTSCHT, 22), (LIEGT, 10), (WEG, 10)))
    oben = 11 + schaukel
    x0, x1 = round(mitte - halb), round(mitte + halb)
    meer(bild, f)
    if halb > 0.6:
        bild.rechteck(x0, oben, x1 - x0 + 1, 1, EIS)
        bild.rechteck(x0 + 1, oben + 1, max(1, x1 - x0 - 1), 2, EIS_D)
        for k in (0, 1):                                # Tauwasser tropft
            if SCHMILZT <= f < WEG:
                u = (f + 9 * k) % 18
                bild.setze(x0 - 1 if k else x1 + 1, oben + min(2, u // 6), WASSER_H)
    fuss = oben - 1
    # der Eisbär steht rechts, am Schluss schwimmt er
    bx = wegpunkt(f, ((SCHMILZT, 40), (ENG, 28)))
    pmx = wegpunkt(f, ((SCHMILZT, 26), (ENG, 19), (RUTSCHT, 19), (LIEGT, 14)))
    mmx = wegpunkt(f, ((SCHMILZT, 11), (ENG, 13), (RUTSCHT, 13), (LIEGT, 5)))
    froh = f >= FROH
    TX = 36                                             # hier treibt er
    if f < RUTSCHT:
        eisbaer(bild, bx, fuss, f, staunt=ENG - 16 <= f)
    elif f < LIEGT:                                     # er rutscht ins Wasser und taucht als Floß wieder auf
        p = anteil(f, RUTSCHT, RUTSCHT + 9)
        if p < 1:
            eisbaer(bild, bx + 9 * p, fuss + round(11 * p * p), f)
            bild.rechteck(26, 13, 38, 3, WASSER)
            if halb > 0.6:
                bild.rechteck(x0, oben, x1 - x0 + 1, 1, EIS)
                bild.rechteck(x0 + 1, oben + 1, max(1, x1 - x0 - 1), 2, EIS_D)
        else:
            q = anteil(f, RUTSCHT + 9, LIEGT)
            treibt(bild, TX, 13 + round(5 * (1 - q)), f)
            bild.rechteck(0, 14, 64, 2, WASSER)
        spritzer(bild, 38, f - RUTSCHT - 5, 4)
        spritzer(bild, 38, f - RUTSCHT - 8, 8)
    else:
        treibt(bild, TX + round(math.sin(f / 15)), 13 + (schaukel if f > WEG else 0), f)
        bild.rechteck(0, 14, 64, 2, WASSER)
        for k in range(5):
            x = (5 + 14 * k + f // 7) % 64
            bild.rechteck(x, 14 + k % 2, 4, 1, WASSER_H)
    bauch = 8 + (schaukel if f > WEG else 0)
    # Pinguin und Maus steigen nacheinander hinüber
    for t, xs, xz, art in ((PINGUIN, pmx, 40, "p"), (MAUS, mmx, 31, "m")):
        if f < t:
            x, y = xs, fuss
        elif f < t + 16:
            p = (f - t) / 16
            x, y = xs + (xz - xs) * p, fuss + (bauch - fuss) * p - 2.0 * math.sin(math.pi * p) * (1 if art == "m" else 0.3)
        else:
            x, y = xz, bauch - (huepft(f + (4 if art == "m" else 0), 1, 9) if froh and art == "m" else 0)
        if art == "p":
            pingu(bild, x, y, f, links=LIEGT > f > SCHMILZT, froh=froh)
        else:
            maus(bild, x, y, f, schal=(255, 70, 100))
    if ENG - 12 <= f < RUTSCHT:
        ausruf(bild, 12, 0)
    if f >= FROH + 8:
        herzchen(bild, 15, 2 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 208)
