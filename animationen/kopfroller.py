"""Oben auf dem Hügel wartet ein Schneemann ohne Kopf, ein winziger Käfer rollt eine Schneekugel zu ihm hinauf, zweimal rollt sie wieder hinunter und wird dabei größer. Beim dritten Mal schiebt die Maus mit, und als der Kopf sitzt, macht der Schneemann die Augen auf und lächelt."""
import math

from szene import eff, szene
from _buehne import huepft, scheibe, weich
from _figurinen import bogen
from _form import strich
from _gestalten import maus
from _raffen import gerafft
from _stell import zu

NAME = "kopfroller"
TITEL = "Der Kopfroller"
MODELL = "Opus 5.6"

HIMMEL = (58, 116, 220)
SCHNEE, SCHNEE_D, SCHATTEN = (206, 220, 250), (160, 182, 235), (120, 146, 215)
WEISS, KOHLE, ZWEIG = (255, 255, 255), (30, 24, 54), (130, 80, 50)
SX = 53                                                 # der Schneemann
# (Anfang, oben, rollt zurück, unten): drei Versuche
A1, A2, A3 = (16, 50, 58, 78), (84, 122, 128, 148), (164, 204)
HEBT, SITZT, WACH, ENDE = 206, 222, 226, 254


def hang(x):
    """Zeile der Schneeoberfläche: links unten, rechts der Hügel."""
    p = min(1, max(0, (x - 12) / 32))
    return 15 - 3 * p * p * (3 - 2 * p)


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, HIMMEL)
        for x in range(64):
            y = round(hang(x))
            b.rechteck(x, y, 1, 1, (240, 246, 255))
            b.rechteck(x, y + 1, 1, 15 - y, SCHNEE_D if y > 13 else SCHNEE)
        b.rechteck(20, 2, 9, 1, (150, 190, 245))
        b.rechteck(18, 3, 13, 1, (150, 190, 245))


def kugel_ort(f):
    """(x, Halbmesser, rollt?, zurück?)"""
    if f < A1[0]:
        return 9, 1.2, False, False
    if f < A1[1]:
        return 9 + 23 * weich(f, *A1[:2]), 1.2 + 0.4 * weich(f, *A1[:2]), True, False
    if f < A1[2]:
        return 32 + (f // 2) % 2 * 0.5, 1.6, False, False
    if f < A1[3]:
        p = (f - A1[2]) / (A1[3] - A1[2])
        return 32 - 22 * p * p, 1.6 + 0.4 * p, True, True
    if f < A2[0]:
        return 10, 2.0, False, False
    if f < A2[1]:
        return 10 + 27 * weich(f, *A2[:2]), 2.0 + 0.2 * weich(f, *A2[:2]), True, False
    if f < A2[2]:
        return 37 + (f // 2) % 2 * 0.5, 2.2, False, False
    if f < A2[3]:
        p = (f - A2[2]) / (A2[3] - A2[2])
        return 37 - 26 * p * p, 2.2 + 0.3 * p, True, True
    if f < A3[0]:
        return 11, 2.5, False, False
    return 11 + 33 * weich(f, *A3), 2.5 + 0.4 * weich(f, *A3), f < A3[1], False


def kaefer(bild, x, y, f, links=False, krabbelt=False):
    """Marienkäfer, 4 breit und 3 hoch."""
    x, y, r = round(x), round(y), -1 if links else 1
    d = (f // 3) % 2 if krabbelt else 0
    for k, zeile in enumerate((".rr.", "rkrs", "s.s." if not d else ".s.s")):
        for i, c in enumerate(zeile):
            if c != ".":
                bild.setze(x + r * (i - 1), y - 2 + k, (255, 60, 50) if c == "r" else KOHLE)


def extra(bild, f, leer):
    wach = f >= WACH
    boden = round(hang(SX))
    hopp = 1 if wach and (f // 8) % 2 else 0
    # der Rumpf des Schneemanns mit Schal und Zweigarmen
    for k, h in enumerate((3, 4, 5, 5, 5, 4)):
        bild.rechteck(SX - h, boden - 6 + k, 2 * h + 1, 1, WEISS)
    bild.rechteck(SX - 3, boden - 6, 7, 1, (240, 60, 80))
    bild.rechteck(SX + 2, boden - 5, 2, 2, (240, 60, 80))
    for k in (0, 2):
        bild.setze(SX, boden - 4 + k, KOHLE)
    x, r, rollt, zurueck = kugel_ort(f)
    ky = hang(x) - r - 0.3
    hebt = f >= HEBT
    if hebt:                                            # mit beiden Zweigarmen hebt er sich den Kopf auf
        p = weich(f, HEBT, SITZT)
        x, ky = bogen(p, 44, boden - 3.2, SX, 3, 0.5)
    if f < HEBT:
        winkt = 1 if f % 40 > 20 else 0
        strich(bild, [(SX - 6, boden - 4), (SX - 8, boden - 5 - winkt)], ZWEIG)
        strich(bild, [(SX + 6, boden - 4), (SX + 8, boden - 5 - winkt)], ZWEIG)
    elif f < SITZT + 4:
        strich(bild, [(SX - 6, boden - 4), (x - 3, ky + 1)], ZWEIG)
        strich(bild, [(SX + 6, boden - 4), (x + 3, ky + 1)], ZWEIG)
    else:
        strich(bild, [(SX - 6, boden - 4), (SX - 8, boden - 6 - 2 * hopp)], ZWEIG)
        strich(bild, [(SX + 6, boden - 4), (SX + 8, boden - 6 - 2 * hopp)], ZWEIG)
    # die Kugel; ein Tupfen zeigt, wie sie rollt
    if f < SITZT:
        r = 1.3 if r < 1.55 else 2.1 if r < 2.55 else 3.0   # diese Halbmesser ergeben glatte Kreise
        scheibe(bild, round(x), round(ky), r, WEISS)
        if r > 1.4:
            w = x * 0.55
            bild.setze(round(x) + round((r - 0.8) * math.cos(w)), round(ky) + round((r - 0.8) * math.sin(w)), SCHATTEN)
    else:                                               # der Kopf sitzt: erst die Augen zu, dann auf und ein Lächeln
        z = [".wwwww.", "wwwwwww", "wwkwkww", "wwwooow", "wwwwwww", ".wwwww."]
        if wach:
            z[4] = "wkkkkkw" if (f // 16) % 2 else "wwkkkww"
        if not wach or zu(f, 30, 20):
            z[2] = "wwswsww"
        bild.figur(SX - 3, 0, z, {"w": WEISS, "k": KOHLE, "s": SCHATTEN, "o": (255, 140, 30)})
    # der Käfer
    if f < A1[0]:
        kx, links, kr = -6 + 11 * weich(f, 0, 12), False, True
    elif hebt:
        kx, links, kr = 40, False, False
    elif zurueck:                                       # die Kugel rollt über ihn hinweg, er purzelt hinterher
        kx, links, kr = max(5, x - r - 3), True, True
    else:
        kx, links, kr = x - r - 2.5, False, rollt
    if hebt:
        kaefer(bild, 40, round(hang(40)) - 1 - huepft(f, 2, 7), f)
    else:
        kaefer(bild, kx, round(hang(kx)) - 1 - (0 if not zurueck else huepft(f, 2, 5)), f, links, kr)
    # die Maus hilft beim dritten Mal
    if f >= A2[3] - 4:
        if f < A3[0]:
            mx = -6 + 5 * weich(f, A2[3] - 4, A3[0])
        elif not hebt:
            mx = kx - 5.5
        else:
            mx = 33
        froh = f > SITZT
        maus(bild, mx, round(hang(max(0, mx))) - 1 - (huepft(f, 2, 8) if froh else (f // 3) % 2 if rollt or f < A3[0] else 0), f, schal=(255, 210, 70))


bilder = gerafft(szene("kammer", [], [eff("ausruf", A1[1], 12, 28, 1), eff("ausruf", A2[1], 12, 32, 1), eff("herz", WACH + 4, 22, 41, 4)], ende=ENDE, hinten=hinten, extra=extra), 236)
