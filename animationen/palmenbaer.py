"""Der Bär will in der Silvesternacht nur schlafen, doch die Maus bläst ihm mit ihrer Tröte ins Ohr, einmal, zweimal, dreimal, und jedes Mal wird er röter im Gesicht. Da schießt unter ihm eine Palme aus dem Schnee und nimmt ihn mit in die Höhe, oben sieht er auf einmal das ganze Feuerwerk, und da ist aller Ärger vergessen."""
import math

from szene import szene
from _beiwerk import zzz
from _buehne import draussen, huepft, weich
from _form import mal
from _gestalten import maus
from _manege import herzen
from _raffen import gerafft
from _sammelsurium import BAERCHEN, BCF
from _stell import mischen, zu
from _strahlen import strahlen

NAME = "palmenbaer"
TITEL = "Auf die Palme gebracht"
MODELL = "Opus 5.6"

NACHT = (14, 20, 82)
STAMM, STAMM_D, BLATT, BLATT_H = (236, 170, 96), (180, 110, 60), (40, 190, 80), (140, 240, 110)
TOENE = (34, 62, 90)
KOCHT, PALME, OBEN, FROH, ENDE = 104, 122, 138, 160, 254
BX, MX = 33, 17


def hinten(bild, f, leer):
    draussen(bild, leer, NACHT)
    for x, y in ((5, 3), (22, 1), (58, 2), (52, 9), (10, 8)):
        bild.setze(x, y, (150, 160, 230))
    if f >= OBEN + 4:
        farben = (((120, 230, 255), (255, 255, 255)), ((255, 120, 190), (255, 225, 240)), ((255, 220, 90), (255, 250, 200)), ((200, 140, 255), (240, 220, 255)))
        for k in range(8):
            x, y = ((52, 5), (9, 5), (56, 8), (7, 7))[k % 4]
            strahlen(bild, f, OBEN + 4 + 12 * k, x, y, farben[(k * 3) % 4], 5)


def palme(b, h):
    """Palme mit h Zeilen Stamm; die Krone sitzt auf Zeile 13 - h."""
    oben = 13 - h
    for y in range(oben, 14):
        x = BX + round(1.2 * math.sin((13 - y) * 0.45))
        b.rechteck(x, y, 2, 1, STAMM if (13 - y) % 2 else STAMM_D)
    x = BX + round(1.2 * math.sin(h * 0.45))
    for s in (-1, 1):
        for k in range(1, 9):                           # zwei Reihen Blätter, die Spitzen hängen herab
            y = oben - 1 + round(0.06 * k * k)
            b.setze(x + (k if s > 0 else 1 - k), y, BLATT_H if k % 3 == 0 else BLATT)
            if k < 6:
                b.setze(x + (k if s > 0 else 1 - k), oben + round(0.16 * k * k), BLATT)
    b.rechteck(x - 1, oben + 1, 1, 1, (200, 110, 60))
    b.rechteck(x + 2, oben + 1, 1, 1, (200, 110, 60))
    return oben - 1


def baer(b, x, y, f, rot, art):
    """Der kleine Bär, je nach Ärger röter; art: schläft, wach, wütend, froh, staunt."""
    z = list(BAERCHEN)
    fb = {c: tuple(8 * round(v / 8) for v in mischen(BCF[c], (240, 40, 40), rot * (1 if c == "b" else 0.45))) if c in "bo" else BCF[c] for c in BCF}
    if art == "schläft" or art == "froh" and (f // 10) % 2 or art == "froh" and zu(f, 40, 9):
        z[2] = "bobbbob"
    elif art == "wütend":
        z[1] = "bkbbbkb"
        z[2] = "bbkbkbb"
        z[4] = ".bkkkb."
    elif art == "staunt":
        z[4] = ".bkkkb."
    elif art == "froh":
        z[4] = ".bbkbb."
    mal(b, x + 0.5, y, z, fb)


def extra(bild, f, leer):
    stufe = sum(f >= t + 4 for t in TOENE)
    rot = 0.3 * stufe if f < FROH else 0.9 * (1 - weich(f, FROH, FROH + 14))
    h = 5 * weich(f, PALME, OBEN) if f >= PALME else 0
    y = 13
    if f >= PALME:
        y = min(13, palme(bild, round(h)) - 1)
    blaest = [t for t in TOENE if t <= f < t + 14]
    if f < TOENE[0]:
        art = "schläft"
    elif f < FROH - 12:
        art = "wütend" if blaest or f >= KOCHT else "wach"
        if not blaest and f < KOCHT and any(t + 16 <= f < t + 28 for t in TOENE[:2]):
            art = "schläft"
    elif f < FROH + 6:
        art = "staunt"
    else:
        art = "froh"
    zittert = (f // 2) % 2 if KOCHT <= f < PALME else 0
    springt = 2 if blaest and f - blaest[0] < 4 else 0
    baer(bild, BX + zittert, y - springt, f, rot, art)
    if KOCHT <= f < PALME:                              # er dampft vor Wut
        for s in (-1, 1):
            for k in range(2):
                u = (f + 4 * k) % 8
                bild.rechteck(BX + s * (5 + u // 2) - (s < 0), 8 - u // 2, 2, 1, (235, 240, 255))
    if art == "schläft":
        zzz(bild, f, BX + 5, 4, (200, 210, 255))
    # die Maus mit der Tröte
    froh = f >= FROH
    maus(bild, MX, 13 - (huepft(f, 2, 7) if froh else 1 if blaest else 0), f)
    ty = 10 - (huepft(f, 2, 7) if froh else 1 if blaest else 0)
    if f >= 12:
        bild.rechteck(MX + 3, ty, 3, 1, (255, 215, 60))
        bild.rechteck(MX + 6, ty - 1, 1, 3, (255, 215, 60))
    if blaest:                                          # tröööt
        u = f - blaest[0]
        for k in range(3):
            r = 1 + (u + 2 * k) % 6
            if MX + 7 + r < BX - 3:
                bild.rechteck(MX + 7 + r, ty - r // 2, 1, 1 + 2 * (r // 2), (255, 245, 170) if k % 2 else (255, 140, 90))
    if f >= FROH + 14:
        herzen(bild, f, FROH + 14, ((43, 4),), farbe=(255, 60, 110))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
