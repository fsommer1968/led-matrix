"""Die winzige Maus müht sich mit einem riesigen Kontrabass ab und der dicke Bär mit einer winzigen Geige, es klingt so schief, dass sich die Eule die Ohren zuhält. Da tauschen beide ihre Instrumente, und nun steigen aus jedem Ton bunte Noten auf, die am Himmel als Feuerwerk platzen."""
import math

from szene import szene
from _beiwerk import baer, herz
from _buehne import draussen, huepft, weich
from _form import mal
from _gestalten import maus, wurf
from _raffen import gerafft
from _strahlen import strahlen

NAME = "bassgeige"
TITEL = "Großer Bass und kleine Geige"
MODELL = "Opus 5.6"

NACHT = (24, 26, 92)
BASS = ["...k...", "...k...", "...k...", "...k...", "..oko..", ".ookoo.", ".ookoo.", "..oko..", ".odkdo.", "oodkdoo", "ooosooo", ".ooooo.", "...s..."]
IF = {"o": (236, 120, 40), "k": (255, 226, 160), "d": (130, 50, 30), "s": (220, 224, 250)}
EULE = [".e...e.", ".eeeee.", "ewwewwe", "ewkekwe", "eeeneee", "eeeeeee", ".eeeee.", "..n.n.."]
EF = {"e": (170, 120, 200), "w": (255, 255, 230), "k": (20, 14, 40), "n": (255, 180, 50)}
FALSCH = (150, 160, 130)
BUNT = ((255, 90, 120), (255, 205, 60), (110, 180, 255), (120, 235, 140), (225, 120, 255))
MX, BX, EX = 6, 45, 59                                  # Maus, Bär, Eule
SCHIEF, HALT, TAUSCH, NEU, SPIELT, ENDE = 12, 84, 96, 118, 126, 254


def hinten(bild, f, leer):
    draussen(bild, leer, NACHT)
    for b in (bild, leer):
        for x, y in ((3, 2), (36, 1), (53, 3)):
            b.setze(x, y, (180, 190, 240))
    for n in range(5):
        t = SPIELT + 22 + 22 * n
        strahlen(bild, f, t, (24, 34, 19, 29, 24)[n], 4, ((255, 250, 210), BUNT[n]), 4, NACHT, 24)


def geige(b, x, y, links=False):
    """Winzige Geige, liegt schräg: 5 breit und 3 hoch."""
    mal(b, x, y, ["...kk", "oook.", "ooo.."], IF, links)


def note(b, x, y, farbe, schief=False):
    x, y = round(x), round(y)
    if schief:                                          # verbogene Note
        for dx, dy in ((0, 3), (1, 3), (1, 2), (2, 1), (2, 0), (3, 1)):
            b.setze(x + dx, y + dy, farbe)
    else:
        b.rechteck(x + 1, y, 1, 4, farbe)
        b.setze(x + 2, y, farbe)
        b.rechteck(x, y + 2, 1, 2, farbe)


def extra(bild, f, leer):
    schief = SCHIEF <= f < HALT
    gut = f >= SPIELT
    # die Eule hört zu
    z = list(EULE)
    if SCHIEF + 14 <= f < HALT + 8:                     # Flügel an die Ohren, Augen zu
        z = ["eeeeeee", "eeeeeee", "ewwewwe", "ekkekke", ".eeneee", ".eeeee.", ".eeeee.", "..n.n.."]
    elif f % 50 in (4, 5, 6) or gut and (f // 11) % 2:
        z[2], z[3] = "eeeeeee", "ekkekke"
    mal(bild, EX + 0.5, 13 - (1 if gut and (f // 11) % 2 else 0), z, EF)
    # wo die Instrumente gerade sind
    p = weich(f, TAUSCH, NEU)
    bass_x = 15 + (36 - 15) * p
    bass_y = 13 - (round(1.6 * math.sin(p * math.pi)) if 0 < p < 1 else 0)
    gx, gy = wurf(p, 37, 7, 12, 11, 2) if 0 < p < 1 else ((37, 7) if p == 0 else (11, 11))
    wackelt = schief and (f // 3) % 2
    # der Bär
    zeit = f * 0.5
    by = 13 - (huepft(f, 1, 11) if gut else 0)
    baer(bild, BX, by, f, froh=gut, farben={"b": (206, 130, 66)})
    # der Kontrabass
    mal(bild, bass_x + (1 if wackelt and f % 12 < 3 else 0) + 0.5, bass_y, BASS, IF)
    # die Maus: hüpft am Bass hinauf oder geigt
    if f < TAUSCH:
        my = 13 - (huepft(f, 5, 10) if schief else 0)
        maus(bild, MX, my, f)
        if schief:                                      # der Bogen ist viel zu lang für sie
            bild.rechteck(MX + 2, max(1, my - 3), 12, 1, (255, 255, 255))
    else:
        maus(bild, MX, 13 - (huepft(f + 3, 1, 8) if gut else 0), f)
    # die Geige und ihr Bogen
    my = 13 - (huepft(f + 3, 1, 8) if gut else 0)
    if f < TAUSCH:
        geige(bild, gx, gy + (1 if wackelt else 0), links=True)
        bild.rechteck(BX - 6, 6, 2, 2, (206, 130, 66))
        if schief:
            s = round(1.5 * math.sin(zeit))
            bild.rechteck(35 + s, 4, 5, 1, (255, 255, 255))
    elif p < 1:
        geige(bild, gx, max(3, gy))
    else:
        geige(bild, 11, my - 1)
        if gut:
            s = round(1.5 * math.sin(zeit * 1.3))
            bild.linie(10 + s, my - 5, 13 + s, my - 2, (255, 255, 255))
    if gut:                                             # der Bär streicht den Bass mit langem Bogen
        s = round(2 * math.sin(zeit))
        bild.rechteck(31 + s, 9, 10, 1, (255, 255, 255))
        bild.rechteck(BX - 6, 8, 3, 2, (206, 130, 66))
    # was man hört
    if schief:
        for k in range(2):
            u = (f + 17 * k) % 34
            if u < 28:
                note(bild, (20, 27)[k] + round(1.5 * math.sin(u * 0.9)), 9 - u * 0.3, FALSCH, schief=True)
    elif gut:
        for n in range(6):
            t = SPIELT + 22 * n
            for q, (x0, y0) in enumerate(((14, 5), (29, 8))):
                u = f - t - 4 * q
                if 0 <= u < 20:
                    zx = (24, 34, 19, 29, 24, 30)[n]
                    note(bild, x0 + (zx - x0) * u / 20 + math.sin(u * 0.6), y0 - (y0 - 3) * u / 20, BUNT[(n + q) % 5])
    if f > SPIELT + 40:
        herz(bild, 53, 1 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 204)
