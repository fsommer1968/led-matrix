"""Mitten im Schnee schiebt sich ein kleines Schneeglöckchen heraus, und der Wind schaukelt es. Da läutet es wirklich, erst leise und dann kräftig, und ringsum gehen im Schnee die Deckel auf, und Bär, Igel und Hase schauen verschlafen heraus, denn es läutet den Frühling ein."""
import math

from basis import mischen
from szene import szene
from _allerlei import sonne
from _beiwerk import herz
from _buehne import weich
from _flohmarkt import schallwelle
from _form import mal
from _manege import IGEL, IGELF
from _raffen import gerafft
from _sammelsurium import baerchen
from _spielkiste import haeschen
from _stell import zu
from _truhe import Ausschnitt

NAME = "glockenbluemchen"
TITEL = "Das Schneeglöckchen läutet"
MODELL = "Opus 5.6"

HIMMEL, HELL = (60, 90, 176), (110, 176, 250)
SCHNEE, SCHATTEN, WIESE, WIESE_D = (236, 242, 255), (150, 166, 214), (90, 204, 84), (44, 134, 60)
BX = 32
WAECHST, WIND, LEISE, LAUT, GRUEN, ENDE = 14, 50, 66, 104, 186, 254
GLOCKE = ["..g..", ".www.", ".www.", "wwwww", "wgwgw"]
GF = {"w": (255, 255, 255), "g": (70, 200, 90)}
# Schläge: ab wann der Ton hörbar ist
SCHLAG = tuple(LEISE + 19 * k for k in range(9))
WER = ((6, 112), (17, 130), (50, 148))                  # Bär, Igel, Hase: Ort und Zeit des Aufwachens


def hinten(bild, f, leer):
    p = round(weich(f, GRUEN - 30, GRUEN + 10) * 8) / 8
    for b, q in ((bild, p), (leer, 0)):
        b.rechteck(0, 0, 64, 14, mischen(HIMMEL, HELL, q))
        b.rechteck(0, 14, 64, 1, SCHNEE)
        b.rechteck(0, 15, 64, 1, SCHATTEN)
    r = 40 * weich(f, GRUEN - 10, GRUEN + 30)
    for x in range(64):
        if r > 0.5 and abs(x - BX) <= r:
            bild.setze(x, 14, WIESE)
            bild.setze(x, 15, WIESE_D)


def deckel(b, x, y, breit=9):
    """Runder Schneedeckel, der wie ein Hut auf dem Kopf liegen bleibt."""
    x, y = round(x), round(y)
    b.rechteck(x - breit // 2, y, breit, 1, SCHNEE)
    b.rechteck(x - breit // 2 + 1, y - 1, breit - 2, 1, (255, 255, 255))
    b.rechteck(x - breit // 2 + 3, y - 2, breit - 6, 1, (255, 255, 255))


def schwung(f):
    """Auslenkung des Glöckchens in Spalten."""
    if f < WIND:
        return 0
    stark = 1.2 + 1.8 * weich(f, LEISE, LAUT)
    return stark * math.sin((f - WIND) * 2 * math.pi / 38) * weich(f, WIND, WIND + 12)


def extra(bild, f, leer):
    if f >= GRUEN - 24:
        sonne(bild, 59, round(-6 + 10 * weich(f, GRUEN - 24, GRUEN + 8)), f, froh=True)
    # die drei Schläfer unter ihren Deckeln
    fenster = Ausschnitt(bild, 0, 0, 63, 13)
    for k, (x, t) in enumerate(WER):
        hoch = (7, 6, 8)[k]
        p = weich(f, t, t + 22)
        y = 13 + round((hoch + 1) * (1 - p))
        wach = f >= t + 26
        if p > 0:
            if k == 0:
                baerchen(fenster, x, y, f, zu_=not wach, froh=f >= GRUEN)
            elif k == 1:
                z = list(IGEL)
                if not wach or zu(f, 50, 9):
                    z[2] = z[2].replace("k", "g")
                mal(fenster, x, y, z, IGELF)
            else:
                haeschen(fenster, x, y, f, froh=not wach and (f // 10) % 2 == 0 or f >= GRUEN)
        weg = weich(f, GRUEN - 6, GRUEN + 10)            # der Schneehut schmilzt
        if weg < 0.9:
            ruck = 1 if t - 14 <= f < t and (f // 4) % 2 else 0
            top = y - hoch + (1 if k != 2 else 2)
            deckel(bild, x, min(13, top) - ruck, 9 if weg < 0.4 else 7)
    # Stängel: ein Haken, an dem das Glöckchen hängt
    p = weich(f, WAECHST, WAECHST + 26)
    h = round(12 * p)
    s = schwung(f)
    if h > 0:
        for k in range(h):
            bild.setze(BX - 4, 13 - k, (60, 190, 80))
        for k in range(min(h, 6)):                       # zwei Blätter
            bild.setze(BX - 4 - (k + 1) // 2, 13 - k, (40, 150, 70))
            if k < 4:
                bild.setze(BX - 4 + (k + 1) // 2, 13 - k, (40, 150, 70))
        if h >= 11:
            bild.rechteck(BX - 3, 1, 3, 1, (60, 190, 80))
            bild.setze(BX, 2, (60, 190, 80))
            n = round(5 * weich(f, WAECHST + 20, WAECHST + 32))
            for dy, z in enumerate(GLOCKE[:n]):
                q = round(s * (dy + 0.5) / 4.5)
                for dx, c in enumerate(z):
                    if c != ".":
                        bild.setze(BX - 2 + dx + q, 3 + dy, GF[c])
            if n == 5:                                  # der goldene Klöppel schwingt nach
                bild.setze(BX + round(s * 1.35), 8, (255, 200, 40))
    # Wind und Klang
    if WIND - 14 <= f < WIND + 16:
        for k in range(3):
            x = (f - WIND + 14) * 2.6 - 8 * k
            bild.rechteck(round(x), 3 + 3 * k, 5, 1, (170, 200, 255))
    for k, t in enumerate(SCHLAG):
        if f < GRUEN + 30 and f - t < 7:                # nur bis vor den Igel, nie über sein Gesicht
            schallwelle(bild, f - t, BX + 1, 6, rechts=True, r0=4, n=1 if t < LAUT else 2)
            schallwelle(bild, f - t, BX - 3, 6, rechts=False, r0=4, n=1 if t < LAUT else 2)
    if f >= GRUEN + 14:
        herz(bild, 13, 1 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 190)
