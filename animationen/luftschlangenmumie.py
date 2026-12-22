"""Mitten im Silvesterfest tappt eine unheimliche bunt gewickelte Mumie herein, und alle Mäuse verstecken sich, nur die kleinste zieht an einem Ende. Da dreht sich die Mumie wie ein Kreisel, und aus den Luftschlangen kommt der schwindelige Hund."""
import math

from szene import eff, szene
from _buehne import huepft, weich
from _figurinen import paket
from _form import mal
from _gestalten import maus
from _raffen import gerafft
from _stell import zimmer, zu

NAME = "luftschlangenmumie"
TITEL = "Die Luftschlangenmumie"
MODELL = "Opus 5.6"

WAND = (30, 26, 96)
STREIFEN = ((255, 90, 120), (255, 220, 80), (100, 225, 150), (110, 190, 255), (255, 140, 225))
# Umriss der Mumie: (linker Rand, Breite) je Zeile, 13 hoch
UMRISS = ((3, 6), (2, 8), (1, 10), (1, 10), (2, 8), (1, 10), (0, 12), (0, 12), (1, 10), (1, 10), (2, 8), (2, 3, 7, 3), (2, 3, 7, 3))
HUND = ["....bb....", "...aaaab..", "..baakaab.", "..baaaaaak", "...aaarr..", "...aaaa...", "..aaaaaa..", "..aaaaaa..", ".aaaaaaaa.", ".aaa.aaaa."]
HF = {"a": (255, 214, 150), "b": (176, 96, 48), "k": (24, 18, 44), "r": (255, 80, 120)}
HUETE = ((255, 215, 60), (90, 220, 255), (255, 90, 160))
KOMMT, DA, ZIEHT, DREHT, FREI, JUBEL, ENDE = 34, 84, 112, 126, 176, 200, 254
TISCH = 8                                               # hinter dem Geschenk verstecken sich die Mäuse


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, boden=(150, 86, 48), dunkel=(92, 50, 30))
    for k in range(5):                                  # bunte Wimpel an der Wand
        x = 4 + 13 * k
        bild.rechteck(x, 0, 3, 1, STREIFEN[k % 5])
        bild.setze(x + 1, 1, STREIFEN[k % 5])


def mumie(bild, x, y, f, dreh, hoch=13):
    """Gewickelte Gestalt; dreh verschiebt die Streifen, hoch = so viele Zeilen sind noch gewickelt."""
    for k, zeile in enumerate(UMRISS[:hoch]):
        for a, b in zip(zeile[::2], zeile[1::2]):
            for dx in range(b):
                bild.setze(x - 6 + a + dx, y - 12 + k, STREIFEN[((k * 5 + (a + dx) // 3 + dreh) // 3) % 5])
    if not dreh:                                        # zwei leuchtende Augen im Spalt
        bild.rechteck(x - 4, y - 10, 8, 2, (24, 18, 44))
        for ax in (x - 3, x + 1):
            bild.rechteck(ax, y - 10, 2, 2, (255, 255, 160))


def huetchen(bild, x, y, c):
    bild.rechteck(round(x) - 2, round(y), 3, 1, c)
    bild.setze(round(x) - 1, round(y) - 1, c)


def extra(bild, f, leer):
    # die Mumie tappt von rechts herein
    mx = 72 - 28 * weich(f, KOMMT, DA)
    schritt = (f // 6) % 2 if KOMMT < f < DA else 0
    if f < DREHT:
        mumie(bild, round(mx) + schritt, 13 - schritt, f, 0)
        if f >= DA - 30:                                # ein Ende hängt lose herunter
            for k in range(5):
                bild.setze(mx - 7 - k * 0.7, 9 + k, STREIFEN[0])
    elif f < FREI:                                      # sie dreht sich und wird von unten nach oben ausgewickelt
        p = (f - DREHT) / (FREI - DREHT)
        rest = max(0, 13 - round(13 * max(0, p - 0.12) / 0.88))
        wackelt = round(math.sin(f * 0.8))
        mal(bild, 44 + wackelt, 13, HUND, HF, links=(f // 4) % 2 == 0)
        mumie(bild, 44 + wackelt, 13, f, int(f * 1.7) + 1, rest)
    # das Band wird länger und länger
    if f >= ZIEHT:
        p = weich(f, DREHT, FREI)
        kx = 33 - 11 * p                                # hier zieht die kleinste Maus
        ende = 38
        if f < FREI:
            for k in range(int(kx) + 3, ende):
                y = 11 + (1 if p > 0 and (k + f) % 6 < 3 else 0)
                bild.setze(k, y, STREIFEN[(k // 4 + f // 3) % 5])
        # der bunte Haufen am Boden wächst
        n = int(12 * p)
        for k in range(n):
            bild.rechteck(24 + k, 13 - (k % 3 == 1) - (k % 4 == 2 and p > 0.6), 1, 1 + (k % 3 == 1) + (k % 4 == 2 and p > 0.6), STREIFEN[k % 5])
    # drei Mäuse: zwei verstecken sich hinter dem Geschenk
    for n, (x0, xv) in enumerate(((14, 5), (22, 11))):
        flieht = weich(f, KOMMT + 16 + 5 * n, KOMMT + 30 + 5 * n) * (1 - weich(f, FREI + 6 + 5 * n, JUBEL + 4 * n))
        x = x0 + (xv - x0) * flieht
        versteckt = flieht > 0.95
        hopp = huepft(f + 6 * n, 2, 8) if f < KOMMT + 12 or f > JUBEL else 0
        y = 13 - hopp
        if versteckt and (f + 20 * n) % 44 < 26:        # nur ab und zu lugt eine hervor
            y = 9
        elif versteckt:
            y = 13
        zittert = (f // 2) % 2 if versteckt and f < DREHT else 0
        maus(bild, x + zittert, y, f, links=KOMMT + 16 < f < KOMMT + 34, versatz=5 * n)
        huetchen(bild, x + zittert, y - 5, HUETE[n])
    # das große Geschenk davor
    paket(bild, TISCH, 13, 13, 4, (235, 60, 80), (255, 225, 110))
    # die kleinste geht hin und zieht
    if f < DA:
        x, hopp = 30, huepft(f + 12, 2, 8) if f < KOMMT + 12 else 0
        maus(bild, x, 13 - hopp, f, versatz=11)
    elif f < ZIEHT:
        x, hopp = 30 + 3 * weich(f, DA + 8, ZIEHT), 0
        maus(bild, x, 13, f, versatz=11)
    else:
        p = weich(f, DREHT, FREI)
        x = 33 - 11 * p + 5 * weich(f, FREI + 4, JUBEL)
        hopp = huepft(f, 2, 7) if f > JUBEL else 0
        maus(bild, x, 13 - hopp, f, versatz=11)
    huetchen(bild, x, 8 - hopp, HUETE[2])
    # der Hund: schwindelig, dann froh
    if f >= FREI:
        schwindel = f < JUBEL + 8
        z = list(HUND)
        if schwindel or zu(f, 40, 8):
            z[2] = z[2].replace("k", "b" if schwindel else "a")
        if not schwindel:
            z[4] = "...aaaa..."
        dx = round(1.4 * math.sin(f * 0.35)) if schwindel else 0
        hopp = huepft(f, 1, 8) if not schwindel else 0
        mal(bild, 44 + dx, 13 - hopp, z, HF, links=True)
        if schwindel:
            for k in range(3):
                w = f * 0.4 + k * 2.1
                bild.setze(44 + 6 * math.cos(w), 3 + 1.2 * math.sin(w), (255, 230, 90))


bilder = gerafft(szene("kammer", [], [eff("note", 8, 24, 38, 5), eff("ausruf", KOMMT + 12, 14, 26, 3), eff("ausruf", DREHT + 2, 14, 34, 3), eff("herz", JUBEL + 12, 24, 35, 4)], ende=ENDE, hinten=hinten, extra=extra), 206)
