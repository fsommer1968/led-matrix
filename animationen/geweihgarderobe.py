"""Dem Wanderer ist vom Gehen warm geworden, und er hängt Mütze und Schal an die kahlen Äste, die hinter einer Schneewehe herausragen. Da heben sich die Äste, ein Rentier steht auf, und es trottet mitsamt seinen Sachen auf dem Geweih davon."""
from szene import eff, gestalt, szene
from _winterbild import winterhimmel
from _pfad import pfad

NAME = "geweihgarderobe"
TITEL = "Die Geweihgarderobe"
MODELL = "Opus 5.5"

SCHNEE, KANTE = (200, 215, 240), (240, 245, 255)
MUETZE, BOMMEL, SCHAL = (255, 210, 0), (255, 255, 255), (0, 210, 170)
WEHE = {35: 12, 36: 12, **{x: 11 for x in range(37, 55)}, 55: 12, 56: 12}
RENTIER = ["..a...a..a..",
           "...a.a..a.a.",
           "....aa.a.a..",
           ".....aaaa...",
           ".......bbb..",
           ".......bcbd.",
           "e......bb...",
           "ebbbbbbff...",
           ".bbbbbbbg...",
           ".b.b..b.b...",
           ".b.b..b.b...",
           ".b.b..b.b..."]
TRABT = RENTIER[:9] + [".b.b..b.b...", "..b.b..b.b..", "..b....b...."]
RF = dict(gestalt("rentier")[1], a=(205, 170, 115))
WF = dict(gestalt("wanderer")[1], s=SCHAL)
MIT = ["..a...", ".bbb..", ".ccd..", "esss..", "effsag", "efff.g", ".hhh.g", ".h.h.g", ".h.h.g"]
OHNE = ["......", ".ddd..", ".ccd..", "efff..", "efffag", "efff.g", ".hhh.g", ".h.h.g", ".h.h.g"]
GEHT = [".h.h.g", "..hh.g", "..h..g"]
WX = 27                                             # linke Kante des Wanderers, wenn er steht
MUETZE_AB, SCHAL_AB, ZUCKT, AUF, LOS = 66, 84, 108, 122, 150
WEG = [(AUF, 39, 7), (AUF + 15, 39, 2), (LOS, 39, 2), (210, 66, 2)]


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=False, boden=13)
        wehe(b)


def wehe(bild):
    for x, oben in WEHE.items():
        bild.rechteck(x, oben, 1, 16 - oben, SCHNEE)
        bild.setze(x, oben, KANTE)
    bild.rechteck(30, 14, 34, 2, SCHNEE)


def sachen(bild, f, rx, ry):
    """Mütze und Schal: erst am Wanderer, dann im Bogen hinüber, dann am Geweih."""
    if f < MUETZE_AB:
        pass
    elif f < MUETZE_AB + 10:
        p = (f - MUETZE_AB) / 10
        mx, my = round(WX + 1 + (rx + 1 - WX - 1) * p), round(5 + (ry - 5) * p - 4 * p * (1 - p) * 2)
        bild.rechteck(mx, my, 3, 1, MUETZE)
        bild.setze(mx + 1, my - 1, BOMMEL)
    else:
        bild.rechteck(rx + 1, ry, 3, 1, MUETZE)
        bild.setze(rx + 2, ry - 1, BOMMEL)
    if f < SCHAL_AB:
        pass
    elif f < SCHAL_AB + 10:
        p = (f - SCHAL_AB) / 10
        sx, sy = round(WX + 1 + (rx + 9 - WX - 1) * p), round(8 + (ry + 1 - 8) * p - 3 * p * (1 - p) * 2)
        bild.rechteck(sx, sy, 3, 1, SCHAL)
    else:
        bild.rechteck(rx + 8, ry + 1, 3, 1, SCHAL)     # über die Sprosse gelegt, beide Enden hängen
        bild.rechteck(rx + 8, ry + 2, 1, 2, SCHAL)
        bild.rechteck(rx + 10, ry + 2, 1, 3, SCHAL)


def extra(bild, f, leer):
    if f < AUF:
        rx, ry = 39, 7
        if ZUCKT <= f < ZUCKT + 8 and (f // 2) % 2:   # die "Äste" zucken
            rx += 1
    else:
        rx, ry = (round(v) for v in pfad(f, WEG))
    zeilen = TRABT if f >= LOS and (f // 4) % 2 else RENTIER
    bild.figur(rx, ry, zeilen, RF)
    sachen(bild, f, rx, ry)
    wehe(bild)
    if f < 56:                                          # kommt warm gelaufen
        x = round(pfad(f, [(8, -7, 0), (56, WX, 0)])[0])
        zeilen = MIT[:6] + (GEHT if (f // 4) % 2 else MIT[6:])
        bild.figur(x, 5, zeilen, WF)
        return
    zeilen = list(MIT if f < MUETZE_AB else OHNE)
    if MUETZE_AB <= f < SCHAL_AB:                       # Mütze ab, Schal noch um
        zeilen[3:5] = MIT[3:5]
    dx = (f // 2) % 2 if f >= 196 else 0                # am Ende friert ihn ohne Mütze und Schal
    bild.figur(WX + dx, 5, zeilen, WF)


bilder = szene("kammer", [],
    [eff("rauch", MUETZE_AB + 6, 36, 29, 5), eff("ausruf", AUF + 2, 14, 30, 0), eff("frage", 170, 24, 30, 0)],
    ende=240, hinten=hinten, extra=extra)
