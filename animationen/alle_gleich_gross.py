"""Vier Köpfe schauen aus dem tiefen Schnee, Giraffe, Bär, Pinguin und Maus, und alle sind genau gleich groß. Da scheint die Sonne, und der Schnee sinkt tiefer und tiefer, und man sieht, dass der Pinguin auf einem Hocker steht und die Maus auf einem Turm aus Päckchen, der wackelt, sie plumpst herunter, und alle lachen."""
import math

from szene import szene
from _buehne import scheibe, weich
from _figurinen import bogen, paket
from _form import mal
from _gestalten import baer, huepft, maus
from _raffen import gerafft
from _setzkasten import herzchen, pingu
from _stell import zu

NAME = "alle_gleich_gross"
TITEL = "Alle gleich groß"
MODELL = "Opus 5.6"

HIMMEL, SCHNEE, SCHATTEN, WIESE, WIESE_D = (60, 128, 214), (250, 251, 255), (196, 208, 246), (90, 180, 90), (50, 120, 70)
GIRAFFE = ["...h.h....", "...yyyy...", "..yykyyy..", "..yyyyynn.", "...yy.....", "...yd.....", "...yy.....", "...dy.....", "...yyyyyy.", "...ydyyydy", "...yyydyyy", "...y.y.y.y", "...y.y.y.y", "...d.d.d.d"]
GF = {"y": (255, 206, 70), "d": (196, 110, 40), "h": (196, 110, 40), "k": (24, 14, 34), "n": (255, 176, 120)}
GX, BX, PX, MX = 6, 21, 36, 50
SONNE, TAUT, FREI, SCHAUT, LACHT, WACKELT, PLUMPS, ENDE = 28, 44, 126, 130, 200, 158, 184, 254


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, HIMMEL)
        b.rechteck(0, 14, 64, 2, SCHNEE)


def extra(bild, f, leer):
    # die Sonne kommt in der Ecke hervor
    if f >= SONNE:
        r = 4.3 * weich(f, SONNE, SONNE + 14)
        if r > 1:
            scheibe(bild, 63, 0, r, (255, 214, 60))
        if r > 4:
            for k in range(4):
                w = math.pi / 2 + (k + 0.4) * math.pi / 7
                q = 6 + (f // 7 + k) % 2
                bild.setze(63 + q * math.cos(w), q * math.sin(w), (255, 230, 120))
    bild.rechteck(0, 14, 64, 2, WIESE)
    bild.rechteck(0, 15, 64, 1, WIESE_D)
    froh = f >= LACHT
    # Giraffe und Bär stehen auf ihren eigenen Füßen
    z = list(GIRAFFE)
    if zu(f, 50, 8) or froh and (f // 9) % 2:
        z[2] = "..yynyyy.."
    mal(bild, GX, 13, z, GF)
    baer(bild, BX, 13, f, froh=False)
    # der Pinguin steht auf einem Hocker, die Maus auf ihrem Turm aus Päckchen
    bild.rechteck(PX - 4, 9, 9, 1, (255, 190, 90))
    for x in (PX - 4, PX + 4):
        bild.rechteck(x, 10, 1, 4, (226, 140, 60))
    bild.rechteck(PX - 3, 12, 7, 1, (226, 140, 60))
    pingu(bild, PX, 8, f, froh=froh, links=SCHAUT <= f < LACHT, schal=(255, 80, 100))
    wackelt = WACKELT <= f < PLUMPS
    ruck = (1 if (f // 4) % 2 else -1) if wackelt else 0
    paket(bild, MX, 13, 9, 3, (240, 60, 80), (255, 226, 90))
    paket(bild, MX + (ruck > 0), 10, 7, 2, (90, 200, 120), (255, 255, 255))
    paket(bild, MX + ruck, 8, 7, 2, (70, 150, 255), (255, 255, 255))
    # oben die Maus; vor lauter Wackeln plumpst sie herunter und ist auf einmal winzig
    if f < PLUMPS:
        maus(bild, MX + 2 * ruck, 6, f, links=f < SONNE or f >= SCHAUT)
    else:
        x, y = bogen((f - PLUMPS) / 12, MX, 6, 60, 13, 1.5)
        maus(bild, x, y - (huepft(f, 2, 10) if f >= PLUMPS + 26 else 0), f, links=True, zu_=f < PLUMPS + 22)
        if f >= PLUMPS + 26:
            herzchen(bild, MX, 1 + (f // 10) % 2)
    # der Schnee: erst bis unter die Köpfe, dann schmilzt er
    tief = 7 + 7.5 * weich(f, TAUT, FREI)
    for x in range(64):
        y = round(tief + 0.45 * math.sin(x * 0.35 + 1))
        if y < 14 or f < FREI:
            for k in range(y, 16):
                bild.setze(x, k, SCHNEE if (k - y) % 5 < 4 else SCHATTEN)
    if TAUT < f < FREI:                                 # Tropfen glitzern
        for k in range(6):
            if (f // 5 + 2 * k) % 6 == 0:
                bild.setze(4 + 11 * k, tief + 1, (120, 200, 255))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 165)
