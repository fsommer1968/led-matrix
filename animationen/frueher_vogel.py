"""Noch vor Sonnenaufgang sitzt der frühe Vogel vor dem Wurmloch und wartet, doch tief unter der Erde liegt der Wurm mit seiner Zipfelmütze im Bett, schaut auf den Wecker und dreht sich noch einmal um. Die Sonne geht auf und wieder unter, da schläft der Vogel im Sitzen ein, und nun steht der Wurm auf, schaut heraus und setzt ihm seine Zipfelmütze auf."""
import math

from szene import szene
from _beiwerk import zzz
from _buehne import scheibe, weich
from _form import mal, oval
from _manege import herzen
from _raffen import gerafft
from _schwenk import Blick
from _stell import mischen, zu

NAME = "frueher_vogel"
TITEL = "Der frühe Vogel"
MODELL = "Opus 5.6"

NACHT, MORGEN, TAG = (16, 24, 80), (192, 88, 128), (96, 168, 248)
SCHNEE, ERDE, STUBE, STUBE_D = (236, 242, 255), (74, 40, 92), (255, 216, 144), (206, 150, 90)
BODEN = 13                                              # Zeile der Schneedecke
VOGEL = ["...rrrr..", "..rrrrrr.", "..rrwkroo", "r.rrrrrr.", "rrrwwwwr.", ".rrwwww..", "...o..o.."]
VF = {"r": (240, 70, 60), "w": (255, 240, 220), "k": (10, 10, 40), "o": (255, 200, 60)}
VX, LOCH = 18, 36
KOMMT, HINAB, UNTEN, KLINGELT, DENKT, WEITER, HINAUF, SONNE, UNTER, AUF, MUETZE, ENDE = 4, 26, 38, 44, 58, 80, 92, 104, 172, 186, 204, 254
GRUEN, GRUEN_D = (130, 230, 90), (80, 170, 60)
TIEF = 17                                               # so weit schwenkt der Blick hinunter


def himmel(f):
    stufen = ((SONNE - 6, NACHT), (SONNE + 6, MORGEN), (SONNE + 18, TAG), (UNTER - 18, TAG), (UNTER - 6, MORGEN), (UNTER + 6, NACHT))
    if f <= stufen[0][0]:
        return NACHT
    for (t0, a), (t1, b) in zip(stufen, stufen[1:]):
        if f < t1:
            return tuple(8 * round(v / 8) for v in mischen(a, b, (f - t0) / (t1 - t0)))
    return NACHT


def muetz(b, x, y, s=1):
    """Blaue Zipfelmütze, 5 breit und 4 hoch; (x, y) = Mitte des weißen Randes, der Zipfel hängt nach s."""
    x, y = round(x), round(y)
    b.rechteck(x - 2, y, 5, 1, (255, 255, 255))
    b.rechteck(x - 2, y - 1, 5, 1, (70, 120, 255))
    b.rechteck(x - 1, y - 2, 3, 1, (70, 120, 255))
    b.rechteck(x if s > 0 else x - 1, y - 3, 2, 1, (70, 120, 255))
    b.setze(x + 3 * s, y - 2, (255, 235, 110))
    b.setze(x + 2 * s, y - 3, (70, 120, 255))


def wurmkopf(b, x, y, f, zu_=False, links=True):
    """Kopf des Wurms, 5 breit und 4 hoch, unterste Zeile y."""
    x, y, s = round(x), round(y), -1 if links else 1
    b.rechteck(x - 2, y - 3, 5, 4, GRUEN)
    if zu_:
        b.rechteck(x + s - (0 if s > 0 else 1), y - 2, 2, 1, GRUEN_D)
    else:
        b.rechteck(x + s, y - 3, 1, 2, (255, 255, 255))
        b.setze(x + s, y - 2, (16, 30, 40))
    b.setze(x + s, y, (200, 60, 90))


def stube(b, f):
    """Das Zimmer unter der Erde."""
    b.rechteck(LOCH - 16, BODEN + 5, 44, 13, STUBE)
    b.rechteck(LOCH - 16, BODEN + 17, 44, 2, STUBE_D)
    b.rechteck(LOCH - 2, BODEN, 5, 6, (46, 24, 62))     # der Gang nach oben
    # der Wecker
    klingelt = KLINGELT <= f < DENKT
    w = (f // 2) % 2 if klingelt else 0
    b.rechteck(24, 27, 9, 1, (180, 100, 60))
    b.rechteck(25, 28, 1, 2, (180, 100, 60))
    b.rechteck(31, 28, 1, 2, (180, 100, 60))
    scheibe(b, 28 + w, 23, 3, (235, 50, 70))
    scheibe(b, 28 + w, 23, 1.8, (255, 255, 255))
    b.linie(28 + w, 23, 28 + w, 22, (40, 40, 90))
    b.setze(29 + w, 23, (40, 40, 90))
    b.rechteck(25 + w, 19, 2, 1, (255, 170, 40))
    b.rechteck(30 + w, 19, 2, 1, (255, 170, 40))
    if klingelt and (f // 3) % 2:
        for x, y in ((22, 20), (22, 23), (35, 20), (35, 23)):
            b.setze(x, y, (235, 50, 70))
    # das Bett
    b.rechteck(41, 28, 21, 1, (170, 90, 60))
    b.rechteck(41, 27, 1, 3, (170, 90, 60))
    b.rechteck(61, 22, 1, 8, (170, 90, 60))
    b.rechteck(54, 26, 7, 2, (255, 255, 255))


def bettwurm(b, f):
    wach = KLINGELT + 3 <= f < WEITER
    hoch = 1 if wach else 0
    links = f < WEITER
    wurmkopf(b, 56, 26 - hoch, f, zu_=not wach, links=links)
    muetz(b, 56, 22 - hoch, 1 if links else -1)
    a = (f // 12) % 2 if not wach else 0
    zug = round(2 * weich(f, WEITER, WEITER + 8))       # er zieht die Decke höher
    b.rechteck(42, 25 - a, 12 + zug, 3 + a, (80, 80, 235))
    b.rechteck(42, 25 - a, 12 + zug, 1, (160, 180, 255))
    for x in range(44, 53 + zug, 4):
        b.setze(x, 27 - a, (255, 225, 120))
    if not wach and f < HINAUF + 10:
        zzz(b, f, 47, 20, (90, 80, 200))
    if DENKT <= f < WEITER:                             # er weiß, wer da oben wartet
        oval(b, 46, 20, 5, 2.4, (255, 255, 255))
        b.setze(52, 22, (255, 255, 255))
        mal(b, 46.5, 21, [".rr..", "rrkoo", "rrr..", ".rr.."][:3], VF)


def hinten(bild, f, leer):
    leer.rechteck(0, 0, 64, BODEN, NACHT)
    leer.rechteck(0, BODEN, 64, 1, SCHNEE)
    leer.rechteck(0, BODEN + 1, 64, 2, ERDE)
    dy = TIEF * (weich(f, HINAB, UNTEN) - weich(f, HINAUF, HINAUF + 12))
    b = Blick(bild, 0, dy)
    b.rechteck(0, 0, 64, BODEN, himmel(f))
    b.rechteck(0, BODEN + 1, 64, 24, ERDE)
    if SONNE <= f < UNTER + 4:                          # die Sonne wandert über den Himmel
        p = (f - SONNE) / (UNTER - SONNE)
        scheibe(b, 60 - 28 * p, 14.5 - 11 * math.sin(p * math.pi), 2.6, (255, 220, 60))
        b.rechteck(0, BODEN + 1, 64, 3, ERDE)
    elif f < SONNE or f > UNTER + 4:
        for x, y in ((4, 3), (35, 3), (43, 6), (52, 1), (60, 8), (9, 1)):
            b.setze(x, y, (200, 206, 255))
    b.rechteck(0, BODEN, 64, 1, SCHNEE)
    b.rechteck(LOCH - 2, BODEN, 5, 3, (46, 24, 62))
    stube(b, f)
    if f < SONNE:
        bettwurm(b, f)
    # der Wurm kommt herauf
    if f >= AUF:
        y = 18 - 10 * weich(f, AUF, AUF + 14)
        neigt = 9 * (weich(f, AUF + 12, MUETZE) - weich(f, MUETZE + 4, MUETZE + 14))
        hoch = 3 * (weich(f, AUF + 12, MUETZE) - weich(f, MUETZE + 4, MUETZE + 14))
        kopf = (LOCH - neigt, y - hoch)
        for q in range(11):                             # der Leib biegt sich hinüber
            p = q / 10
            x = kopf[0] + neigt * p ** 0.7
            yy = kopf[1] + (BODEN + 1 - kopf[1]) * p
            if yy <= BODEN:
                b.rechteck(round(x) - 1, round(yy), 3, 1, GRUEN if q % 3 else (104, 200, 74))
        b.rechteck(LOCH - 1, BODEN, 3, 3, GRUEN)
        wurmkopf(b, *kopf, f, zu_=f > MUETZE + 14 and (f // 14) % 2 == 0)
        if f < MUETZE:
            muetz(b, kopf[0], kopf[1] - 4, 1)
    # der Vogel
    schlaeft = f >= UNTER - 6
    muede = f >= UNTER - 34
    z = list(VOGEL)
    if schlaeft or zu(f, 46, 4) or muede and (f // 9) % 2:
        z[2] = "..rrrrroo"
    x = -8 + (VX + 8) * min(1, max(0, (f - KOMMT) / 14))
    hops = round(2 * abs(math.sin(f * 0.6))) if f < KOMMT + 14 else 0
    mal(b, x, BODEN - 1 - hops, z, VF)
    if f >= MUETZE:
        muetz(b, VX, BODEN - 8, -1)
    if schlaeft and f < AUF + 8:
        zzz(b, f, VX + 7, 3, (220, 226, 255))
    if f >= MUETZE + 16:
        herzen(b, f, MUETZE + 16, ((26, 5),))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten), 208)
