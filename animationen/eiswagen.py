"""Die Frühlingssonne scheint, der Schneemann schwitzt und wird kleiner und kleiner. Da kommt der Eiswagen vorbei, der Schneemann hüpft hinten hinein und fährt vergnügt zwischen den Eistüten durch die Blumenwiese."""
import math

from szene import eff, szene
from _buehne import scheibe, weich
from _figurinen import bogen
from _form import mal
from _stell import zu

NAME = "eiswagen"
TITEL = "Der Schneemann im Eiswagen"
MODELL = "Opus 5.6"

HIMMEL, WIESE, WIESE_D = (36, 92, 170), (60, 170, 70), (30, 110, 52)
WEISS, ROSA, ROSA_D, KUEHL = (252, 252, 255), (255, 130, 175), (225, 80, 135), (20, 50, 110)
KOPF = ["..rr..", ".rrrr.", ".wwww.", ".wkwk.", ".wwwoo"]
KF = {"r": (225, 45, 60), "w": WEISS, "k": (20, 20, 45), "o": (255, 130, 30)}
SX = 50                                                 # Platz des Schneemanns
SCHMILZT, WAGEN, HAELT, HUEPFT, DRIN, FAEHRT, ENDE = 10, 58, 94, 112, 130, 140, 222


def fahrt(f):
    """So weit ist die Wiese schon vorbeigezogen."""
    return max(0.0, f - FAEHRT) * 0.45


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, HIMMEL)
        b.rechteck(0, 14, 64, 1, WIESE)
        b.rechteck(0, 15, 64, 1, WIESE_D)
    for n in range(7):                                  # Blumen und letzte Schneereste
        x = (8 + 15 * n - fahrt(f)) % 105 - 6
        if n % 3 == 2 and f < FAEHRT + 60:
            bild.rechteck(round(x) - 3, 13, 7, 1, (225, 235, 252))
        else:
            bild.rechteck(round(x), 12, 1, 2, WIESE_D)
            bild.rechteck(round(x) - 1, 11, 3, 1, ((255, 100, 160), (255, 225, 80), (255, 255, 255))[n % 3])
            bild.setze(round(x), 10, ((255, 100, 160), (255, 225, 80), (255, 255, 255))[n % 3])
    y = 2.6 - 0.4 * math.sin(f * 0.08)                  # die Sonne lacht
    if f < FAEHRT or True:
        scheibe(bild, 5, y, 3, (255, 215, 60))
        bild.setze(4, round(y) - 1, (170, 90, 20))
        bild.setze(6, round(y) - 1, (170, 90, 20))
        bild.rechteck(4, round(y) + 1, 3, 1, (235, 110, 50))
        for k in range(3):
            w = 0.3 + k * 0.6
            bild.setze(5 + 5.4 * math.cos(w), y + 5.4 * math.sin(w), (255, 225, 110))


def schneemann(bild, x, y, gross, f, winkt=False):
    """Schneemann, gross von 0 (klein geschmolzen) bis 1; Füße auf y."""
    bauch = 1.6 + 1.6 * gross
    x = round(x)
    scheibe(bild, x, y + 1 - bauch - 0.4, bauch, WEISS)
    bild.rechteck(x - round(bauch), round(y), 2 * round(bauch) + 1, 1, WEISS)
    oben = round(y - 2 * bauch) - 4
    z = list(KOPF)
    if zu(f, 44, 6) or gross < 0.4 and (f // 8) % 3 == 0:
        z[3] = ".wwww."
    mal(bild, x + 0.5, oben + 4, z, KF, True)
    bild.setze(x, round(y - bauch), (20, 20, 45))
    if winkt:
        hoch = (f // 6) % 2
        bild.linie(x - 3, oben + 6, x - 5, oben + 4 - hoch, (170, 110, 60))


def wagen(bild, x, f, gast):
    """Eiswagen nach rechts, 27 breit; im großen Fenster stehen Eistüten."""
    x = round(x)
    wippt = (f // 7) % 2 if WAGEN < f < HAELT or f > FAEHRT else 0
    y = 12 - wippt
    bild.rechteck(x - 14, y - 9, 20, 9, WEISS)          # Kasten
    bild.rechteck(x - 14, y - 1, 27, 2, ROSA)
    bild.rechteck(x - 14, y - 9, 20, 1, ROSA)
    bild.rechteck(x + 6, y - 6, 5, 6, ROSA)             # Fahrerhaus
    bild.rechteck(x + 11, y - 3, 2, 3, ROSA)
    bild.rechteck(x + 7, y - 5, 3, 3, (150, 220, 255))
    bild.setze(x + 12, y - 2, (255, 230, 120))
    bild.rechteck(x - 12, y - 7, 16, 6, KUEHL)          # das Fenster
    for k in range(0, 18, 4):                           # gestreifte Markise
        bild.rechteck(x - 13 + k, y - 8, 2, 1, ROSA_D)
    for dx in (-10, 5):
        scheibe(bild, x + dx + 1, 12.4, 1.6, (40, 40, 70))
        bild.setze(x + dx + 1, 12, (190, 200, 225))
    # die große Eistüte auf dem Dach
    bild.rechteck(x - 11, y - 11, 5, 1, (255, 235, 200))
    bild.rechteck(x - 10, y - 12, 3, 1, (255, 150, 190))
    bild.rechteck(x - 10, y - 10, 3, 1, (225, 150, 70))
    # Eistüten im Fenster
    for dx, c in ((-10, (255, 150, 190)),):
        bild.rechteck(x + dx, y - 5, 3, 2, c)
        bild.rechteck(x + dx, y - 3, 3, 1, (240, 180, 100))
        bild.setze(x + dx + 1, y - 2, (240, 180, 100))
    if gast:                                            # er schaut dazwischen heraus und winkt
        z = list(KOPF)
        if zu(f, 44, 6) or f > FAEHRT + 10 and (f // 12) % 2:
            z[3] = ".wwww."
        mal(bild, x - 4 + 1, y - 2, z, KF)
        hoch = (f // 6) % 2
        bild.setze(x, y - 3, (190, 120, 60))
        bild.setze(x, y - 4 - hoch, (190, 120, 60))
        for k in range(3):                              # kalte Flocken
            bild.setze(x - 11 + (5 * k + f // 5) % 15, y - 7 + (f // 6 + 2 * k) % 6, (200, 230, 255))


def extra(bild, f, leer):
    if f >= WAGEN:
        if f < FAEHRT:
            x = -18 + 40 * weich(f, WAGEN, HAELT)
        else:
            x = 22 + 14 * weich(f, FAEHRT, FAEHRT + 40)
        wagen(bild, x, f, f >= DRIN)
    if f < HUEPFT:                                      # er schmilzt
        gross = 1 - weich(f, SCHMILZT, WAGEN + 20)
        breite = round(4 + 3 * (1 - gross))
        if gross < 0.9:
            bild.rechteck(SX - breite, 13, 2 * breite, 1, (150, 205, 250))
        schneemann(bild, SX, 13 - (1 if f > HAELT and (f // 4) % 2 else 0), gross, f, WAGEN + 14 < f)
        if SCHMILZT < f < HAELT:                        # Schweißtropfen
            for s in (-1, 1):
                v = (f + (0 if s < 0 else 7)) % 14
                bild.setze(SX + s * (3 + v // 5), 13 - 2 * (1.6 + 1.6 * gross) - 3 + v * 0.5, (110, 190, 255))
    elif f < DRIN:
        bild.rechteck(SX - 7, 13, 14, 1, (150, 205, 250))
        x, y = bogen((f - HUEPFT) / (DRIN - HUEPFT), SX, 13, 19, 11, 3)
        schneemann(bild, x, y, 0, f)


bilder = szene("kammer", [], [eff("note", WAGEN + 8, 16, 35, 0), eff("ausruf", HAELT - 2, 12, 42, 1), eff("herz", FAEHRT + 16, 26, 52, 3), eff("note", FAEHRT + 50, 22, 56, 2)], ende=ENDE, hinten=hinten, extra=extra)
