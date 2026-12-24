"""Die Maus friert und hat kein Haus, und auf dem Türchen leuchtet eine 8 aus sieben Stäben. Sie zieht einen Stab nach dem anderen heraus, da wird aus der 8 eine 9 und dann eine 3 und eine 7. Zuletzt steht nur noch eine 1 da, und aus den fünf Stäben ist ein kleines Haus geworden, und drinnen geht das Licht an."""
import math

from szene import szene
from _beiwerk import tropfen
from _buehne import weich
from _figurinen import zittern
from _form import strich
from _gestalten import maus
from _krimskrams import wegpunkt
from _raffen import gerafft
from _setzkasten import SCHNEE, herzchen, nacht
from _spielkiste import vieleck
from _stoeberkiste import stab
from _naehkaestchen import minimaus

NAME = "balkenhaus"
TITEL = "Ein Haus aus einer Acht"
MODELL = "Opus 5.6"

STERNE = ((23, 2), (35, 1), (61, 3))
GELB = (255, 214, 60)
# Stäbe der Acht: Mitte, Winkel, Länge (oben, Mitte, unten, links oben, links unten, rechts oben, rechts unten)
ACHT = {"a": (9, 1, 0, 6), "g": (9, 6, 0, 6), "d": (9, 11, 0, 6), "f": (4, 3, 90, 2), "e": (4, 9, 90, 2), "b": (14, 3, 90, 2), "c": (14, 9, 90, 2)}
# wohin sie fliegen: Wände, Boden, Dach
HAUS = {"e": (42, 10, 90, 2), "f": (52, 10, 90, 2), "d": (47, 12, 0, 6), "g": (44.5, 5.5, -45, 7.1), "a": (49.5, 5.5, 45, 7.1)}
# Bild, in dem die Maus am Stab zieht
ZIEHT = {"e": 48, "f": 76, "g": 104, "d": 118, "a": 146}
FLUG, REIN, LICHT, ENDE = 18, 176, 210, 280
MX = 23


def hinten(bild, f, leer):
    nacht(bild, leer, STERNE)


def extra(bild, f, leer):
    # die dunkle Tafel mit der Acht
    bild.rechteck(1, 0, 19, 14, (255, 190, 80))
    bild.rechteck(2, 1, 17, 13, (206, 36, 62))
    hell = f >= LICHT and (f >= LICHT + 6 or (f // 2) % 2)
    if f >= ZIEHT["a"] + FLUG:                          # das Innere des Hauses, erst dunkel, dann warm
        vieleck(bild, [(44, 12), (44, 8), (47, 5), (48.5, 5), (52, 8), (52, 12)], (176, 96, 150) if hell else (44, 40, 104))
        if hell:                                        # ein Lämpchen unter dem Dach
            bild.rechteck(47, 6, 2, 1, (255, 250, 200))
    drin = f >= REIN + 22
    if drin:
        minimaus(bild, 48, 11, f)
    for n, (x, y, w, l) in ACHT.items():
        t = ZIEHT.get(n)
        if t is None or f < t:
            ruckt = zittern(f) if t and f >= t - 8 else 0
            if t is None:                               # was übrig bleibt, rückt zur Eins zusammen
                y += (1 if n == "b" else -1) * weich(f, REIN - 6, REIN + 2)
            stab(bild, x + ruckt, y, w, l, GELB)
            continue
        if n == "e" and f >= REIN - 6:                  # die linke Wand klappt als Brücke auf und hinter ihr wieder zu
            auf = weich(f, REIN - 6, REIN + 2) - weich(f, REIN + 20, REIN + 28)
            c, s = math.cos(math.radians(90 * auf)), math.sin(math.radians(90 * auf))
            strich(bild, [(42 - s, 12), (42 - 4 * s, 12 - 3 * c)], GELB, 2)
            continue
        p = min(1, (f - t) / FLUG)
        hx, hy, hw, hl = HAUS[n]
        q = p * p * (3 - 2 * p)
        zx, zy = x + (hx - x) * q, y + (hy - y) * q - (3 if n in "eg" else 1.5) * math.sin(math.pi * p) * (y > 5)
        stab(bild, zx, max(2.5, zy) if p < 1 else zy, w + (hw - w) * q, l + (hl - l) * q, GELB)
    # ein paar Flocken, es ist bitterkalt
    for k in range(5):
        y = (f * 0.22 + 5.3 * k) % 17 - 1
        x = (25, 29, 39, 57, 61)[k] + (1 if (f // 12 + k) % 2 else 0)
        if y < 14:
            bild.setze(x, y, (190, 206, 250))
    bild.rechteck(0, 14, 64, 1, SCHNEE)
    # die Maus: sie friert, geht zur Acht, zieht und läuft dann ins Haus
    if f < REIN + 22:
        x = wegpunkt(f, ((22, 33), (36, MX), (REIN - 10, MX), (REIN + 2, 34), (REIN + 18, 48)))
        links = f < REIN - 10
        y = 13 if f < REIN + 6 else 11
        for t in ZIEHT.values():
            if t - 8 <= f < t + 6:
                y = 13 - round(3 * math.sin(math.pi * (f - t + 8) / 14))
        friert = f < 22
        maus(bild, x + (zittern(f) if friert else 0), y, f, links=links, zu_=friert and (f // 7) % 2 == 0)
        if friert:
            tropfen(bild, f, 38, 6)
    if f >= LICHT + 20:
        herzchen(bild, 34, 4 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 205)
