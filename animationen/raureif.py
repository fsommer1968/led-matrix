"""Über Nacht wächst Raureif an jedem Zweig des kahlen Baums. Am Morgen glitzert er in der Sonne, bis ein Rotkehlchen landet und alles herunterrieselt."""
import random

from basis import Bild, GELB, WEISS, mischen
from szene import P, eff, fig, szene, zwischen

NAME = "raureif"
TITEL = "Raureif"
MODELL = "Opus 5.5"

MORGEN, LANDET, SCHUETTELT = 124, 176, 192
NACHT, TAG = [(4, 6, 30)] * 13, [(70, 110, 190)] * 4 + [(130, 150, 205)] * 4 + [(220, 170, 150)] * 5
HOLZ = (70, 50, 40)
AESTE = [(31, 13, 31, 4), (31, 9, 22, 4), (31, 10, 40, 3), (31, 7, 26, 2), (31, 7, 36, 1), (24, 5, 20, 3), (38, 4, 43, 2), (31, 5, 31, 1)]
_b = Bild(None)
for a in AESTE:
    _b.linie(*a, HOLZ)
ZWEIGE = sorted({(x, y) for y in range(16) for x in range(64) if _b.px[y][x]})
random.seed(4)
REIF = sorted(((x, y - 1) for x, y in ZWEIGE if (x, y - 1) not in ZWEIGE and y > 0), key=lambda p: random.random())
WANN = {p: 10 + i * 100 // len(REIF) for i, p in enumerate(REIF)}
GESCHUETTELT = [p for p in REIF if p[0] >= 33 and p[1] <= 6]


def hinten(bild, f, leer):
    t = zwischen(f, MORGEN, MORGEN + 30, 0, 1)
    for b in (bild, leer):
        for y in range(13):
            b.rechteck(0, y, 64, 1, mischen(NACHT[y], TAG[y], round(t * 4) / 4))
        b.rechteck(0, 13, 64, 1, (215, 225, 250))
        b.rechteck(0, 14, 64, 2, (120, 130, 175))
        b.rechteck(31, 4, 2, 10, HOLZ)
        for x, y in ZWEIGE:
            b.setze(x, y, HOLZ)
    if f < MORGEN:
        bild.kreis(52, 2, 1, (220, 220, 240))
    else:
        bild.kreis(54, round(zwischen(f, MORGEN, MORGEN + 40, 13, 3)), 2, GELB)


def extra(bild, f, leer):
    for p in REIF:
        if f < WANN[p]:
            continue
        x, y = p
        if p in GESCHUETTELT and f >= SCHUETTELT:
            u = f - SCHUETTELT
            if u < 20 and (x + u) % 3:
                bild.setze(x + (u // 6) % 2, y + 1 + u // 2, (230, 240, 255))
            continue
        glitzer = f >= MORGEN + 30 and (x * 7 + y * 3 + f // 3) % 23 == 0
        bild.setze(x, y, WEISS if glitzer else (200, 215, 245))


bilder = szene("kammer", [fig("rotkehlchen", P(LANDET - 22, 70, y=6, haltung="fliegt"), P(LANDET, 40, y=2, haltung="fliegt"), P(LANDET + 2, 40, y=2), P(SCHUETTELT, 40, y=2, bewegung="wackeln"), P(SCHUETTELT + 10, 40, y=2), P(246, 40, y=2))],
    [eff("stern", MORGEN + 40, 18, 20, 3), eff("ausruf", SCHUETTELT + 4, 16, 44, 0)], ende=246, hinten=hinten, extra=extra)
