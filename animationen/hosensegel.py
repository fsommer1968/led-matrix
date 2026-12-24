"""Bär und Maus segeln mit dem Eisschlitten über den See, da reißt der Wind das Segel ab, und sie bleiben stehen. Der Bär zieht seine rote Unterhose mit den weißen Punkten aus, sie ist riesig, und er hängt sie an den Mast, der Wind bläst sie auf, und sie sausen schneller davon als je zuvor."""
import math

from szene import szene
from _beiwerk import ausruf, frage
from _buehne import weich
from _gestalten import maus
from _raffen import gerafft
from _sammelsurium import baerchen

NAME = "hosensegel"
TITEL = "Volle Hose voraus"
MODELL = "Opus 5.6"

HIMMEL, BERG, EIS, EIS_D = (44, 100, 196), (72, 128, 216), (214, 238, 255), (140, 190, 246)
RUMPF, KUFE, MAST = (232, 60, 70), (255, 210, 90), (150, 90, 60)
HOSE = ["wwwwwwwwwwwww", "rwrrrrrwrrrrr", "rrrrwrrrrrwrr", "rrrrrrrrrrrrr", "rwrrr...rrrwr", "rrrrr...rrrrr"]
HF = {"w": (255, 255, 255), "r": (238, 44, 70)}
MX = 31                                                 # Mast
REISST, WEG, SUCHT, HOCH, HAENGT, BLAEST, ENDE = 58, 84, 100, 128, 146, 158, 254


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, HIMMEL)
        b.rechteck(0, 14, 64, 1, EIS)
        b.rechteck(0, 15, 64, 1, EIS_D)


def fahrt(f):
    """Gefahrene Spalten: gemütlich, ausrollen, stehen, dann sausen."""
    a = 0.8 * min(f, REISST) + 0.8 * 26 * (1 - math.exp(-max(0, f - REISST) / 26))
    b = max(0, f - BLAEST)
    return a + 2.2 * (b - 14 * (1 - math.exp(-b / 14)))


def segel(b, x, y, bauch, farben=((255, 255, 255), (220, 226, 246))):
    """Dreieckiges Segel rechts vom Mast, oben schmal; bauch = so viele Spalten wölbt es sich."""
    for k in range(6):
        w = round(3 + k * 1.7 + bauch * math.sin((k + 1) / 7 * math.pi))
        b.rechteck(round(x) + 1, round(y) + k, w, 1, farben[0])
        b.setze(round(x) + w, round(y) + k, farben[1])


def hose(b, x, y, voll, f):
    """Die Unterhose hängt am Bund, 13 breit und 6 hoch; voll = vom Wind aufgeblasen, dann flattern die Beine."""
    if voll:
        for r, z in enumerate(HOSE):                    # der Bund sitzt fest, nach unten bläht sie sich nach vorn
            b.figur(round(x) + (0, 1, 1, 2, 2, 3)[r] + ((f // 4) % 2 if r > 3 else 0), round(y) + r, [z], HF)
        return
    for r, z in enumerate(HOSE):
        b.figur(round(x) + ((f // 8) % 2 if r > 3 else 0), round(y) + r, [z], HF)


def extra(bild, f, leer):
    s = fahrt(f)
    schnell = f >= BLAEST + 14
    # Berge ziehen langsam, Flaggen im Eis schnell vorbei
    for k in range(5):
        x = 14 + 26 * k - (s * 0.25) % 26
        h = (7, 5, 8, 6, 7)[(k + int(s * 0.25 // 26)) % 5]
        for r in range(h):
            bild.rechteck(round(x) - r, 14 - h + r, 2 * r + 1, 1, BERG)
    for k in range(4):
        x = round(24 * k + 70 - s % 24) - 24
        bild.rechteck(x, 15, 6, 1, EIS)
    ruckt = 1 if schnell and (f // 4) % 3 == 0 else 0
    # Rumpf, Kufen und Mast
    y = 12
    bild.rechteck(MX - 13, y, 27, 1, RUMPF)
    bild.rechteck(MX - 12, y + 1, 25, 1, (180, 36, 60))
    bild.setze(MX + 14, y, RUMPF)
    for x in (MX - 10, MX + 8):
        bild.rechteck(x, 14, 5, 1, KUFE)
    bild.rechteck(MX, 0, 1, 12, MAST)
    # die beiden: der Bär am Heck, die Maus im Bug unter dem Segel
    froh = f >= BLAEST + 10
    baerchen(bild, MX - 8, 11, f, froh=froh, staunt=REISST <= f < WEG + 6)
    if f < SUCHT:                                       # noch hat er sie an, die gepunktete Unterhose
        bild.rechteck(MX - 10, 10, 5, 1, HF["r"])
        for x in (MX - 10, MX - 7):
            bild.rechteck(x, 11, 2, 1, HF["r"])
        bild.setze(MX - 9, 10, HF["w"])
        bild.setze(MX - 7, 10, HF["w"])
    maus(bild, MX + 9, 11, f, links=REISST + 4 <= f < BLAEST, zu_=froh and (f // 10) % 3 == 0)
    # das weiße Segel reißt ab und flattert davon
    if f < REISST:
        segel(bild, MX, 0, 1.2 + 0.6 * math.sin(f * 0.2))
    elif f < WEG:
        u = f - REISST
        segel(bild, MX + u * 1.5, -u * 0.1, 1.5 * math.sin(u * 0.6))
        ausruf(bild, 12, 1, (255, 226, 90))
    if WEG + 4 <= f < SUCHT:
        frage(bild, 12, 1, (255, 226, 90))
    # die Unterhose: erst hält er sie hoch, dann hängt sie am Mast
    if SUCHT <= f < HOCH:
        p = weich(f, SUCHT, HOCH - 14)                  # schwupps, zieht er sie über den Kopf: sie ist riesig
        hose(bild, MX - 14, 6 - 6 * p, False, f)
    elif HOCH <= f < HAENGT:
        p = weich(f, HOCH, HAENGT)
        hose(bild, MX - 14 + 15 * p, 0, False, f)
    elif f >= HAENGT:
        hose(bild, MX + 1, 0, f >= BLAEST, f)
    if schnell:                                         # Fahrtwind
        for k in range(4):
            u = (f * 3 + 11 * k) % 40
            bild.rechteck(16 - u // 2, 2 + 3 * k, 5, 1, (236, 246, 255))
        for k in range(4):
            u = (f + 3 * k) % 9
            bild.setze(MX - 13 - u, 13 - (k + u // 3) % 4, (255, 255, 255))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 170)
