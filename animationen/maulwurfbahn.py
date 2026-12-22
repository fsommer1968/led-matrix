"""Oben stürmt es, da schaut der Maulwurf mit Schaffnermütze aus seinem Hügel, und Hase und Maus steigen ein. Unter der Erde gräbt er sich voran und zieht den Wagen mit der Laterne hinter sich her, und am anderen Ende scheint die Sonne."""
import math

from basis import Bild
from szene import eff, szene
from _buehne import huepft, scheibe, weich
from _figurinen import bogen, hase
from _form import mal, strich
from _gestalten import maus
from _raffen import gerafft

NAME = "maulwurfbahn"
TITEL = "Die Maulwurfbahn"
MODELL = "Opus 5.6"

STURM, SCHNEE, SCHATTEN = (54, 70, 138), (228, 236, 252), (140, 160, 215)
ERDE, ERDE_H, ERDE_D, GANG = (112, 62, 32), (160, 96, 54), (78, 40, 22), (22, 14, 34)
BLAU, WIESE, WIESE_D = (96, 180, 250), (70, 190, 80), (36, 130, 56)
MF = {"m": (128, 112, 172), "p": (255, 140, 165), "y": (60, 110, 240), "g": (255, 215, 70), "k": (14, 10, 24), "n": (255, 100, 140)}
# Maulwurf, schaut nach rechts
MAULWURF = ["..yyyy...", ".yyyyyy..", ".gggggyy.", ".mmmmmm..", "mmmmmkm..", "mmmmmmmnn", "mmmmmmmnn", "mmmmmmm..", "mmmmmmmpp", ".mmmmm.pp"]
HX = 40                                                 # Mitte des Hügels
SCHAUT, STEIGT, AB, FAHRT, AUF, DA, ENDE = 18, 48, 84, 98, 172, 186, 254
SPRUNG = ((STEIGT, 24), (STEIGT + 14, 14))              # Hase und Maus: (springt ab, Platz)


def huegel(b, farbe, hell):
    for k in range(6):
        h = (3, 5, 6, 7, 8, 8)[k]
        b.rechteck(HX - h, 9 + k, 2 * h + 1, 1, farbe)
    for dx, dy in ((-3, 11), (2, 10), (5, 12), (-6, 13), (0, 12)):
        b.setze(HX + dx, dy, hell)


def maulwurf(b, x, y, f, zeilen=10, links=False):
    z = list(MAULWURF)
    if f % 54 < 3:
        z[4] = "mmmmmmm.."
    mal(b, x, y, z[:zeilen], MF, links)


def raum_sturm(b, f, leer=False):
    """Oben im Schneesturm: Haltestelle Maulwurfshügel."""
    b.rechteck(0, 0, 64, 14, STURM)
    if not leer:
        if f >= SCHAUT:                                 # er taucht aus dem Hügel auf
            hoch = round(6 * weich(f, SCHAUT, SCHAUT + 10)) - round(6 * weich(f, AB - 10, AB - 2))
            if hoch > 0:
                maulwurf(b, HX, 8, f, hoch, True)
                if SCHAUT + 12 < f < AB - 10:           # winkt mit der grünen Kelle
                    scheibe(b, HX + 8, 4 - (f // 6) % 2, 1.6, (70, 230, 110))
                    b.rechteck(HX + 8, 6, 1, 3, (240, 240, 250))
        for n, (t, platz) in enumerate(SPRUNG):
            p = (f - t) / 12
            if p < 1:
                x, y = bogen(p, platz, 13, HX, 11, 4) if p > 0 else (platz + (f // 2) % 2, 13)
                (hase if n == 0 else maus)(b, x, y, f)
                if p <= 0:                              # Schnee auf dem Kopf
                    b.rechteck(round(platz) - 2, 13 - (6 if n == 0 else 4), 3, 1, (255, 255, 255))
    huegel(b, ERDE, ERDE_H)
    b.rechteck(0, 14, 64, 1, SCHNEE)
    b.rechteck(0, 15, 64, 1, SCHATTEN)
    if not leer:
        for n in range(9):                             # der Sturm fegt waagerecht
            y = (n * 5 + 1 + f // 3 * (1 + n % 2)) % 14
            x = (n * 23 - 2.2 * f - n * n) % 72 - 4
            b.rechteck(round(x), y, 2, 1, (226, 234, 255))


def raum_gang(b, f):
    """Unter der Erde fährt die Bahn nach rechts, die Erde zieht nach links vorbei."""
    s = 0.9 * max(0, f - FAHRT)
    b.rechteck(0, 0, 64, 16, ERDE)
    for n in range(7):                                  # Steine und Wurzeln
        x = (n * 37 - s) % 84 - 8
        y = (0, 15, 1, 0, 15, 1, 0)[n % 7]
        b.rechteck(round(x), y, 3 if n % 3 else 5, 1, (ERDE_H, ERDE_D, (190, 180, 190))[n % 3])
    for x in range(0, 53):
        o = 3 + (1 if math.sin((x + s) * 0.35) > 0.6 else 0)
        b.rechteck(x, o, 1, 14 - o, GANG)
    b.rechteck(0, 13, 54, 1, (150, 156, 190))           # Schiene
    # der Wagen mit Hase, Maus und Laterne
    hase(b, 12, 11, f, froh=(f // 20) % 2 == 1)
    maus(b, 20, 9, f)
    b.rechteck(26, 5, 1, 6, (170, 120, 70))
    b.rechteck(25, 5, 3, 1, (170, 120, 70))
    scheibe(b, 28, 7, 1.7, (255, 225, 110) if (f // 7) % 4 else (255, 245, 180))
    b.rechteck(7, 9, 21, 3, (225, 60, 70))
    b.rechteck(7, 9, 21, 1, (255, 150, 90))
    for x in (11, 23):
        b.rechteck(x - 1, 12, 3, 1, (60, 60, 100))
        b.setze(x - 1 + (f // 3) % 3, 12, (220, 225, 245))
    strich(b, [(28, 11), (40, 10)], (230, 210, 170))    # Seil
    # der Maulwurf gräbt
    maulwurf(b, 45 + (f // 5) % 2, 12, f)
    for k in range(5):
        p = ((f + 4 * k) % 15) / 15
        b.setze(52 - 9 * p, 9 - (2 + k % 3) * 4 * p * (1 - p) + 4 * p, ERDE_H)


def raum_sonne(b, f):
    """Am anderen Ende: Wiese, Blumen, Sonne."""
    b.rechteck(0, 0, 64, 14, BLAU)
    scheibe(b, 7, 4, 3.2, (255, 230, 80))
    for k in range(8):
        w = k * math.pi / 4 + (f // 9) * 0.2
        b.setze(7 + 5.4 * math.cos(w), 4 + 5.4 * math.sin(w), (255, 235, 130))
    u = f - DA
    hoch = round(6 * weich(u, 2, 12))
    if hoch:
        maulwurf(b, HX, 8, f, hoch, True)
    for n, ziel in enumerate((24, 15)):
        p = (u - 14 - 12 * n) / 12
        if 0 < p < 1:
            x, y = bogen(p, HX, 11, ziel, 13, 4)
            (hase if n == 0 else maus)(b, x, y, f, True)
    huegel(b, ERDE, ERDE_H)
    b.rechteck(0, 14, 64, 1, WIESE)
    b.rechteck(0, 15, 64, 1, WIESE_D)
    for n, x in enumerate((3, 31, 52, 58)):
        b.rechteck(x, 12, 1, 2, WIESE_D)
        c = ((255, 90, 140), (255, 225, 80), (255, 255, 255), (230, 120, 255))[n]
        for dx, dy in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            b.setze(x + dx, 11 + dy, c)
        b.setze(x, 11, (255, 170, 40))
    for n, ziel in enumerate((24, 15)):
        if u >= 26 + 12 * n:
            (hase if n == 0 else maus)(b, ziel, 13 - huepft(f + 5 * n, 2, 8), f, True, froh=True) if n == 0 else maus(b, ziel, 13 - huepft(f + 5, 2, 8), f)


def hinten(bild, f, leer):
    raum_sturm(leer, 0, True)

    def raum(malt):
        b = Bild()
        malt(b, f)
        return b.px
    if f < AB:
        bild.px = raum(raum_sturm)
    elif f < FAHRT:                                     # die Kamera taucht in die Erde
        v = round(16 * weich(f, AB, FAHRT))
        bild.px = (raum(raum_sturm) + raum(raum_gang))[v:v + 16]
    elif f < AUF:
        bild.px = raum(raum_gang)
    elif f < DA:                                        # und wieder nach oben
        v = 16 - round(16 * weich(f, AUF, DA))
        bild.px = (raum(raum_sonne) + raum(raum_gang))[v:v + 16]
    else:
        bild.px = raum(raum_sonne)


bilder = gerafft(szene("kammer", [], [eff("ausruf", SCHAUT + 6, 14, 24, 1), eff("herz", DA + 40, 24, 30, 4)], ende=ENDE, hinten=hinten), 230)
