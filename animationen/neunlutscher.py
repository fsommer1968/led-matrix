"""Auf dem Türchen steht eine große 9, und der Kater findet, dass sie aussieht wie ein Lutscher. Sie hüpft in den Schnee und ist auf einmal rot-weiß geringelt, und er schleckt, bis nur noch der Stiel übrig ist. Verlegen schaut er weg, der Stiel hüpft zurück, und nun steht auf dem Türchen eine 1, und die Maus staunt."""
import math

from szene import szene
from _beiwerk import frage
from _figurinen import bogen, zittern
from _gestalten import maus
from _krimskrams import schneestaub, wegpunkt
from _raffen import gerafft
from _schatulle import seitenkater, tafel
from _setzkasten import nacht
from _wunderkammer import NEUN

NAME = "neunlutscher"
TITEL = "Die Neun ist ein Lutscher"
MODELL = "Opus 5.6"

STERNE = ((21, 2), (51, 1), (62, 7))
ROT, WEISS, STIEL, GELB = (244, 44, 66), (255, 255, 255), (255, 232, 190), (255, 214, 60)
FB = {"r": ROT, "w": WEISS, "s": STIEL, "y": GELB}
LX, TX = 28, 7                                          # Platz im Schnee und Mitte des Türchens
SPRUNG, DA, WIRD, FERTIG, LECKT, LEER, HEIM, DAHEIM, MAUS, ENDE = 34, 50, 56, 72, 80, 172, 188, 206, 206, 270


def lutscher(r):
    """Geringelter Lutscher als Muster, 9 breit und 13 hoch; r = Halbmesser der Scheibe (0 = nur noch der Stiel)."""
    z = [["."] * 9 for _ in range(13)]
    for y in range(4, 13):
        z[y][4] = "s"
        z[y][5] = "s"
    if r <= 0.4:                                        # ein Rest hängt noch schräg oben am Stiel
        for x, y in ((3, 5), (2, 6)):
            z[y][x] = "s"
        return ["".join(q) for q in z]
    for y in range(13):
        for x in range(9):
            d = math.hypot(x - 4, y - 4)
            if d <= r + 0.2:
                w = math.atan2(y - 4, x - 4) / (2 * math.pi)
                z[y][x] = "r" if (2 * w + d / 4.6) % 1 < 0.5 else "w"
    return ["".join(q) for q in z]


NEUN9 = ["........."] * 3 + ["." + z + "." for z in NEUN]


def hinten(bild, f, leer):
    nacht(bild, leer, STERNE)


def extra(bild, f, leer):
    tafel(bild, 1, 14, 0, 13)
    n = min(4, max(0, (f - LECKT) * 4 // (LEER - LECKT)))   # so oft ist er schon kleiner geworden
    r = (4.0, 3.2, 2.3, 1.3, 0)[n] if f < LEER else 0
    leckt = LECKT <= f < LEER
    if f < SPRUNG:
        bild.figur(4 + (zittern(f) if f >= SPRUNG - 12 else 0), 2, NEUN, FB)
    elif f < WIRD:
        x, y = bogen((f - SPRUNG) / (DA - SPRUNG), TX, 11, LX, 13, 1.2)
        bild.figur(round(x) - 3, max(0, round(y) - 9), NEUN, FB)
    elif f < FERTIG:                                    # sie dreht sich einmal um sich selbst, und hinten ist sie ein Lutscher
        p = (f - WIRD) / (FERTIG - WIRD)
        z, b = (NEUN9 if p < 0.5 else lutscher(4)), max(1, round(9 * abs(math.cos(math.pi * p))))
        for x in range(b):
            q = min(8, int((x + 0.5) * 9 / b))
            for y in range(13):
                if z[y][q] != ".":
                    bild.setze(LX - (b - 1) / 2 + x + 0.01, 1 + y, FB[z[y][q]])
    elif f < HEIM:
        bild.figur(LX - 4 + (1 if leckt and (f // 5) % 4 == 0 else 0), 1, lutscher(r), FB)
    else:                                               # der Stiel hüpft heim und ist dort eine 1
        x, y = bogen((f - HEIM) / (DAHEIM - HEIM), LX, 13, TX, 12, 1.2)
        bild.figur(round(x) - 4, max(-3, round(y) - 12), lutscher(0), FB)
    schneestaub(bild, LX, 13, f - DA, 4)
    # der Kater schleckt sich das Maul, kommt heran und schleckt den Lutscher weg
    kx = wegpunkt(f, ((FERTIG, 47), (LECKT, 39), (LEER - 30, 38), (LEER - 14, 36), (LEER + 4, 36), (HEIM, 45)))
    geht = FERTIG <= f < LECKT or LEER + 4 <= f < HEIM
    zunge = 10 <= f < 28 and (f // 5) % 2 or leckt and (f // 5) % 2 == 0
    links = f < HEIM - 4                                # er weicht zurück, dann dreht er sich verlegen weg
    hoch = -2 if leckt and (f // 5) % 2 == 0 else -1 if leckt else 0     # er reckt den Kopf zum Lutscher
    if hoch:
        bild.rechteck(round(kx) - 2, 8, 5, 3, (255, 140, 40))
    seitenkater(bild, kx, 13, f, links=links, geht=geht, augen="zu" if leckt and (f // 10) % 2 == 0 or LEER + 12 <= f < DAHEIM + 4 or f > DAHEIM + 24 and (f // 10) % 3 == 0 else "auf",
                nickt=hoch)
    if zunge:
        z = round(kx) - 5
        y = 7 if leckt else 10
        bild.rechteck(z if leckt else z + 3, y, 3 if leckt else 2, 1, (255, 96, 140))
    # die Maus kommt und staunt über die 1
    if f >= MAUS:
        mx = wegpunkt(f, ((MAUS, 68), (MAUS + 18, 58)))
        maus(bild, mx, 13, f, links=True, schal=(90, 210, 255))
        if f >= MAUS + 26:
            frage(bild, 57, 1)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 205)
