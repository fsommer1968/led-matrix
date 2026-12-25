"""Der Wind bläst der Maus die rote Mütze vom Kopf, und sie fliegt hinauf und wird größer und größer und landet auf dem runden Mond. Da zieht eine weiße Wolke vorbei und bleibt an seinem Kinn hängen wie ein Bart. Nun ist der Mond der Weihnachtsmann, er zwinkert ihr zu, und die Maus hüpft vor Freude."""
import math

from szene import szene
from _beiwerk import ausruf
from _buehne import scheibe
from _form import anteil
from _gestalten import huepft, maus
from _krimskrams import wegpunkt
from _raffen import gerafft
from _stell import zu
from _wunderbeutel import zipfel

NAME = "mond_wird_weihnachtsmann"
TITEL = "Der Mond wird Weihnachtsmann"
MODELL = "Opus 5.6"

HIMMEL, SCHNEE, SCHNEE_D = (16, 24, 92), (240, 244, 255), (164, 182, 238)
MOND, FLECK, AUGE = (255, 234, 164), (232, 200, 120), (70, 44, 70)
WEISS, GRAU = (250, 252, 255), (190, 204, 244)
MX, MY = 46, 8                                          # Mitte vom Mond
HX = 12                                                 # die Maus auf dem Hügel
WIND, FLIEGT, SITZT, WOLKE, BART, FROH, ENDE = 34, 46, 108, 118, 176, 194, 276
STERNE = ((4, 2), (24, 1), (30, 8), (60, 3), (34, 13), (61, 12))


def huegel(b):
    for x in range(0, 31):
        y = 11 if x < 18 else 11 + round((x - 17) ** 1.3 * 0.18)
        if y < 16:
            b.rechteck(x, y, 1, 16 - y, SCHNEE)
            b.rechteck(x, min(15, y + 3), 1, 16 - min(15, y + 3), SCHNEE_D)


def bartwolke(b, x, p):
    """Weiße Wolke, die beim Näherkommen (p von 0 bis 1) nach unten spitz zuläuft wie ein Bart."""
    x = round(x)
    breit = ((9, 9), (8, 8), (7, 7), (6, 5), (4, 3))
    flach = ((4, 3), (8, 7), (9, 8), (9, 9), (7, 7))
    for k in range(5):
        l, r = breit[k] if p >= 1 else flach[k]
        b.rechteck(x - l, 11 + k, l + r + 1, 1, WEISS)
    for dx, y in ((-5, 13), (0, 14), (4, 13), (-2, 12), (3, 12)):
        b.rechteck(x + dx, y, 2, 1, GRAU)


def extra(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, HIMMEL)
        for x, y in STERNE:
            b.setze(x, y, (190, 200, 250))
        huegel(b)
    # der Mond schaut der Mütze entgegen
    scheibe(bild, MX, MY, 6.3, MOND)
    for dx, dy in ((-5, -1), (5, 2)):
        bild.setze(MX + dx, MY + dy, FLECK)
    fertig = f >= BART
    p = anteil(f, FLIEGT, SITZT)
    blick = -1 if f < SITZT - 10 or f >= BART + 6 else 0
    zwinkert = f >= FROH and (f - FROH) % 40 < 16
    for s in (-1, 1):
        x = MX + 3 * s + blick
        if zu(f, 58, 24) and not zwinkert or zwinkert and s < 0:
            bild.rechteck(x - 1, MY - 1, 3, 1, AUGE)
        else:
            bild.rechteck(x - (s > 0), MY - 2, 2, 2, AUGE)
        bild.rechteck(MX + 5 * s, MY + 1, 1, 1, (255, 150, 140))
    bild.rechteck(MX - 1, MY, 3, 2, (255, 150, 130) if not fertig else (255, 120, 110))
    if not fertig:
        bild.rechteck(MX - 1, MY + 4, 3, 1, (206, 90, 90))
        for s in (-1, 1):
            bild.setze(MX + 2 * s, MY + 3, (206, 90, 90))
    # Wolke und Bart
    if f >= WOLKE:
        x = wegpunkt(f, ((WOLKE, 78), (BART, MX)))
        bartwolke(bild, x, 1 if fertig else 0)
        if fertig:                                      # Schnurrbart und lachender Mund
            for s in (-1, 1):
                bild.rechteck(MX + 3 * s - 2 + (s > 0), MY + 2, 4, 1, WEISS)
            bild.rechteck(MX - 1, MY + 4, 3, 1, (226, 50, 80))
    # die Maus auf dem Hügel und ihre Mütze
    hop = 0
    if FLIEGT <= f < FLIEGT + 26:
        hop = huepft(f - FLIEGT, 2, 13)
    elif f >= FROH:
        hop = huepft(f, 2, 9)
    maus(bild, HX, 10 - hop, f, schal=(255, 214, 60))
    if f < FLIEGT:
        ruck = (f // 2) % 2 if f >= WIND else 0
        zipfel(bild, HX + ruck, 6, 5)
    elif f < SITZT:
        w = 5 + 8 * p
        x = HX + (MX - HX) * p
        y = 6 - 5 * math.sin(math.pi * min(1, p * 1.25) * 0.5) + (1.4 * p if p < 0.8 else 1.4 * p + (p - 0.8) * 2)
        zipfel(bild, x, max(2 + round(w * 0.36) - 2, y + 0.8 * math.sin(f * 0.35)), w)
    else:
        platt = 1 if f < SITZT + 4 else 0
        zipfel(bild, MX, 4 + platt, 13)
    # der Wind
    if WIND <= f < FLIEGT + 24:
        for k, y in enumerate((3, 6, 9)):
            x = (f * 2 + 23 * k) % 80 - 12
            if not (HX - 5 < x + 3 < HX + 6 and y > 2) and x < MX - 14:
                bild.rechteck(x, y, 6, 1, (120, 150, 230))
    if FLIEGT + 26 <= f < SITZT + 6:
        ausruf(bild, HX, 0)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 210)
