"""Der Bär schläft, zwei Mäuse stibitzen seine riesigen roten Pantoffeln und sausen damit wie auf Schlitten durch den Schnee davon. Der Bär wacht auf, tappt barfuß umher und rodelt ihnen dann in seiner Badewanne nach."""
import math

from szene import eff, schnarchen, szene
from _buehne import weich
from _stell import stell, zimmer

NAME = "pantoffelrodeln"
TITEL = "Das Pantoffelrodeln"
MODELL = "Opus 5.6"

WAND, DECKE, DECKE_H, KISSEN, HOLZ = (30, 62, 122), (60, 150, 90), (130, 210, 140), (245, 245, 255), (190, 110, 50)
FELL, OHR, SCHNAUZE, NASE = (176, 104, 48), (235, 150, 120), (240, 200, 150), (16, 10, 16)
ROT, ROT_D, FUTTER = (240, 40, 60), (170, 15, 40), (255, 235, 225)
HIMMEL, SCHNEE, SCHATTEN, TANNE = (40, 60, 160), (238, 243, 255), (170, 186, 232), (20, 120, 70)
KOMMEN, DRIN, LOS, WACH, STEHT, SUCHT, DRAUSSEN, WANNE, VORBEI, ENDE = 16, 50, 62, 84, 100, 112, 138, 168, 200, 240
SX = (32, 45)                                           # linke Kanten der Pantoffeln


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, (200, 140, 80), (130, 80, 40))


def pantoffel(bild, x, y, maus=False, f=0):
    """Ein großer Pantoffel, die Spitze zeigt nach rechts; y = unterste Zeile."""
    x, y = round(x), round(y)
    if maus:                                            # die Maus schaut hinten heraus
        stell(bild, "maeuschen", x + 4, y - 2, "steht", 0)
    bild.rechteck(x, y, 12, 1, ROT_D)
    bild.rechteck(x, y - 2, 12, 2, ROT)
    bild.rechteck(x + 6, y - 4, 5, 2, ROT)
    bild.rechteck(x + 5, y - 4, 1, 2, FUTTER)
    bild.rechteck(x, y - 3, 6, 1, FUTTER) if not maus else bild.rechteck(x, y - 2, 6, 1, FUTTER)
    bild.rechteck(x + 8, y - 5, 2, 2, (255, 255, 255))  # Bommel


def baerenkopf(bild, x, y, auf, blick=0, lacht=False, unten=8):
    """Kopf von vorn, 11 breit; x = Mitte, y = oberste Zeile."""
    for dx in (-5, 3):
        bild.rechteck(x + dx, y, 3, 2, FELL)
        bild.setze(x + dx + 1, y + 1, OHR)
    bild.rechteck(x - 5, y + 2, 11, unten - 3, FELL)
    bild.rechteck(x - 4, y + 1, 9, unten - 1, FELL)
    bild.rechteck(x - 2, y + 5, 5, 3, SCHNAUZE)
    bild.rechteck(x - 1, y + 4, 3, 2, NASE)
    if auf:
        for dx in (-3, 2):
            bild.rechteck(x + dx, y + 2, 2, 2, (255, 255, 255))
            bild.setze(x + dx + (1 if blick > 0 else 0), y + 3, NASE)
    else:
        for dx in (-4, 2):
            bild.rechteck(x + dx, y + 3, 3, 1, NASE)
    if lacht:
        bild.rechteck(x - 1, y + 7, 3, 1, (170, 30, 50))


def zimmerszene(bild, f):
    if f < STEHT:
        bild.rechteck(1, 4, 1, 10, HOLZ)                # Bett
        bild.rechteck(1, 11, 28, 2, HOLZ)
        bild.rechteck(28, 8, 1, 6, HOLZ)
        bild.rechteck(2, 8, 10, 3, KISSEN)
        wach = f >= WACH
        baerenkopf(bild, 8, 2 if not wach else 1, wach, 1)
        hebt = 1 if (f // 14) % 2 and not wach else 0
        bild.rechteck(12, 7 - hebt, 16, 4 + hebt, DECKE)
        bild.rechteck(12, 7 - hebt, 16, 1, DECKE_H)
        for x in (16, 22):
            bild.rechteck(x, 8, 2, 2, DECKE_H)
        if not wach:
            schnarchen(bild, f, 16, 2, (190, 210, 255))
    else:                                               # barfuß auf den kalten Dielen
        leerbett(bild)
        x = 38 if f < SUCHT + 8 else 38 + 34 * (f - SUCHT - 8) / (DRAUSSEN - SUCHT - 8)
        hopp = (f // 3) % 2
        if x < 72:
            baer_steht(bild, round(x), f, hopp)
    if f < LOS + 26:
        for n, x in enumerate(SX):
            rein = f >= DRIN - 6 + 6 * n
            los = LOS + 6 * (1 - n)
            dx = 2.4 * max(0, f - los)
            if x + dx < 66:
                y = 13 - (1 if rein and f >= los and (f // 3) % 2 else 0)
                pantoffel(bild, x + dx, y, rein, f)
    for n in range(2):                                  # zwei Mäuse schleichen heran
        an = DRIN - 6 + 6 * n
        if KOMMEN <= f < an:
            p = min(1, (f - KOMMEN) / (an - KOMMEN - 8))
            ziel = SX[n] + 4
            x = 68 + (ziel - 68) * p if n == 0 else 76 + (ziel - 76) * p
            y = 13
            if x < 66 and any(sx - 4 < x < sx + 14 for sx in SX):
                y = 8                                   # sie klettern über die Pantoffeln
            stell(bild, "maeuschen", x, y, "geht" if p < 1 else "steht", f // 4, True)


def leerbett(bild):
    bild.rechteck(1, 4, 1, 10, HOLZ)
    bild.rechteck(1, 11, 24, 2, HOLZ)
    bild.rechteck(24, 8, 1, 6, HOLZ)
    bild.rechteck(2, 8, 8, 3, KISSEN)
    bild.rechteck(10, 9, 14, 2, DECKE)
    bild.rechteck(10, 9, 14, 1, DECKE_H)


def baer_steht(bild, x, f, hopp):
    baerenkopf(bild, x, 0, True, 1, unten=8)
    bild.rechteck(x - 4, 8, 9, 4, FELL)
    bild.rechteck(x - 2, 8, 5, 3, SCHNAUZE)
    for n, dx in enumerate((-4, 2)):                    # er tritt von einem Fuß auf den anderen
        h = 1 if n == hopp else 0
        bild.rechteck(x + dx, 12 - h, 3, 2, FELL)
        bild.rechteck(x + dx, 13 - h, 4, 1, OHR)


def piste(bild, f):
    bild.rechteck(0, 0, 64, 13, HIMMEL)
    for k in range(3):                                  # Tannen fliegen vorbei
        x = (k * 29 + 20 - 2 * f) % 87 - 10
        for j, h in enumerate((1, 2, 3)):
            bild.rechteck(x - h, 6 + 2 * j, 2 * h + 1, 2, TANNE)
    bild.rechteck(0, 12, 64, 2, SCHNEE)
    bild.rechteck(0, 14, 64, 2, SCHATTEN)
    for k in range(4):
        x = (k * 17 - 3 * f) % 68 - 4
        bild.rechteck(x, 14, 5, 1, SCHNEE)


def wanne(bild, x, y, f):
    x, y = round(x), round(y)
    baerenkopf(bild, x + 8, y - 11, True, 1, True, 8)
    bild.rechteck(x + 1, y - 7 + (f // 4) % 2, 2, 4, FELL)      # Arme hoch
    bild.rechteck(x + 14, y - 8 - (f // 4) % 2, 2, 5, FELL)
    bild.rechteck(x - 1, y - 4, 19, 1, (255, 255, 255))
    bild.rechteck(x, y - 3, 17, 2, (120, 200, 250))
    bild.rechteck(x + 1, y - 1, 15, 1, (70, 140, 220))
    bild.rechteck(x + 3, y, 2, 1, (255, 200, 60))
    bild.rechteck(x + 12, y, 2, 1, (255, 200, 60))
    for k in range(3):                                  # Schaumblasen wehen davon
        u = (f * 2 + 9 * k) % 27
        bild.setze(x - 2 - u, y - 6 - (k * 3 + u // 6) % 6, (235, 250, 255))


def pistenszene(bild, f):
    piste(bild, f)
    huepf = lambda n: 1 if (f // 4 + n) % 3 == 0 else 0
    mx = -30 + 62 * weich(f, DRAUSSEN, DRAUSSEN + 22) + 3 * math.sin(f * 0.1)
    if f >= VORBEI + 14:
        mx += 1.6 * (f - VORBEI - 14)
    for n, dx in enumerate((0, 15)):
        x = mx + dx
        if x < 66:
            pantoffel(bild, x, 14 - huepf(n), True, f)
            for k in range(2):                          # Schnee stiebt hinterher
                bild.setze(x - 2 - k * 2 - (f % 3), 12 - k - (f // 2) % 2, SCHNEE)
    if f >= WANNE:                                      # und da kommt der Bär
        x = -22 + 28 * weich(f, WANNE, VORBEI)
        if f >= VORBEI + 14:
            x += 1.6 * (f - VORBEI - 14)
        if x < 66:
            wanne(bild, x, 14 - huepf(2), f)


def extra(bild, f, leer):
    if f < DRAUSSEN:
        zimmerszene(bild, f)
    else:
        pistenszene(bild, f)


bilder = szene("kammer", [], [eff("frage", SUCHT - 8, 16, 48, 1), eff("ausruf", WANNE + 12, 14, 30, 2), eff("herz", VORBEI, 20, 29, 3)], ende=ENDE, hinten=hinten, extra=extra)
