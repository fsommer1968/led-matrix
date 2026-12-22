"""Der Wichtel wirft dem Rentier ein krummes Päckchen zu, doch es fliegt in weitem Bogen immer wieder zurück. Beim dritten Mal reißt das Papier ab, und es ist ein Bumerang, den nun das Rentier mit dem Geweih fängt."""
import math

from szene import eff, szene
from _buehne import draussen, weich

NAME = "bumerangpaket"
TITEL = "Das Bumerangpaket"
MODELL = "Opus 5.6"

HIMMEL = (24, 58, 140)
WF = {"w": (250, 250, 255), "r": (0, 160, 80), "h": (236, 190, 156), "k": (20, 12, 10), "g": (225, 30, 50), "b": (110, 56, 20)}
WICHTEL = ["...w..", "..rr..", ".rrrr.", "rrrrrr", ".hkhk.", ".wwww.", ".gwwg.", ".gggg.", ".b..b."]
RF = {"g": (240, 205, 140), "b": (176, 96, 36), "d": (110, 52, 16), "h": (226, 176, 124), "k": (12, 8, 12), "w": (255, 255, 255), "n": (255, 20, 40), "r": (225, 15, 30), "y": (255, 210, 0)}
# das Rentier rechts, Blick nach links
RENTIER = ["g..g.g..g......", ".gg...gg.......", "..gg.gg........", "...bbbbd.......", "..bbkbbdd......", "nhbbbbb........", "hhhbbbb........", "....bbb.......d", "....bbbbbbbbbbd", "....rrbbbbbbbb.", ".....bbbbbbbbb.", ".....bb.dd.bb..", ".....bb.dd.bb..", ".....kk.kk.kk.."]
PAPIER, BAND, HOLZ, HOLZ_H = (110, 130, 255), (255, 210, 0), (255, 140, 30), (255, 230, 120)
WX, RX = 5, 44                                          # linke Kanten
W1, W2, W3, FLUG, REISST, W4, FANGT, FROH, ENDE = 24, 76, 128, 34, 142, 186, 208, 214, 250


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL)


def bumerang(bild, x, y, w, paket):
    """Ein Winkel aus zwei Armen, um w Grad gedreht."""
    x, y = round(x), round(y)
    k = int(((w + 22.5) % 360) // 45)
    formen = {0: ((-3, 2), (-2, 1), (-1, 0), (0, -1), (1, 0), (2, 1), (3, 2)), 1: ((-1, -3), (0, -2), (1, -1), (1, 0), (0, 1), (-1, 2), (-2, 2))}
    punkte = formen[k % 2]
    for _ in range(k // 2):                             # um 90 Grad weiterdrehen
        punkte = tuple((-b, a) for a, b in punkte)
    for i, (a, b) in enumerate(punkte):
        if paket:
            bild.rechteck(x + a, y + b, 2, 2, PAPIER)
        else:
            bild.rechteck(x + a, y + b, 2, 2, HOLZ)
    for i, (a, b) in enumerate(punkte):
        if i in (1, 5):
            bild.setze(x + a, y + b, BAND if paket else HOLZ_H)
    if paket:
        bild.rechteck(x + punkte[3][0], y + punkte[3][1], 2, 2, BAND)
        bild.setze(x + punkte[3][0], y + punkte[3][1] - 1, BAND)


def bahn(p):
    """Hinaus bis vor das Rentier und im hohen Bogen zurück."""
    w = 2 * math.pi * p
    return 13 + 14 * (1 - math.cos(w)), 7 - 4.4 * math.sin(w - 0.5) - 1.2


def wichtel(bild, f):
    hopp, duckt = 0, 0
    froh = f >= FROH
    if froh:
        hopp = round(2.4 * abs(math.sin((f - FROH) * 0.27)))
    for t in (W1, W2):                                  # klonk! es trifft ihn an der Mütze
        if t + FLUG <= f < t + FLUG + 10:
            duckt = 1
    x = WX + (1 if duckt and (f // 2) % 2 else 0)
    bild.figur(x, 5 - hopp + duckt, WICHTEL[: 9 - duckt], WF)
    # der Wurfarm
    haelt = any(a <= f < t for a, t in ((0, W1), (W1 + FLUG, W2), (W2 + FLUG, W3), (W3 + FLUG, W4)))
    wirft = any(t <= f < t + 6 for t in (W1, W2, W3, W4))
    if haelt or wirft:
        bild.linie(x + 5, 11 + duckt, x + 7, 9 + duckt if haelt else 7, WF["g"])
        bild.setze(x + 7, 8 + duckt if haelt else 6, WF["h"])
    return haelt, x, duckt


def rentier(bild, f):
    bild.figur(RX, 0, RENTIER, RF)
    weg = None
    for t in (W1, W2, W3):
        if t <= f < t + FLUG:
            weg = bahn((f - t) / FLUG)[1]
    if weg is not None:                                 # die Augen folgen dem Flug
        bild.rechteck(RX + 4, 3, 2, 2, RF["w"])
        bild.setze(RX + 4, 3 if weg < 6 else 4, RF["k"])
    elif f >= FROH:
        bild.rechteck(RX + 4, 4, 2, 1, RF["k"])
        bild.rechteck(RX + 1, 7, 3, 1, (200, 40, 50))


def extra(bild, f, leer):
    haelt, x, duckt = wichtel(bild, f)
    rentier(bild, f)
    offen = f >= REISST
    if f < W4 and haelt:
        bumerang(bild, x + 9, 7 + duckt, 90, not offen)
    for t in (W1, W2, W3):
        u = f - t
        if 0 <= u < FLUG:
            bx, by = bahn(u / FLUG)
            bumerang(bild, bx, max(3, min(10, by)), u * 45, not offen)
            if u % 3 == 0:
                bild.setze(bx - 6, max(2, by), (170, 200, 255))
    if REISST <= f < REISST + 26:                       # ratsch, das Papier fliegt davon
        u = f - REISST
        bx, by = bahn((REISST - W3) / FLUG)
        for k in range(8):
            s = -1 if k % 2 else 1
            y = by + (k % 3 - 1) * 2 + 0.02 * u * u - 0.2 * u
            if 0 <= y < 14:
                bild.rechteck(round(bx + s * (1 + 0.35 * u + 0.6 * k)), round(y), 2, 1, PAPIER if k % 3 else BAND)
    if W4 <= f < FANGT:                                 # diesmal wirft er höher: genau ins Geweih
        p = (f - W4) / (FANGT - W4)
        bumerang(bild, 13 + (RX + 4 - 13) * p, 7 - 5 * p - 6 * p * (1 - p), f * 45, False)
    elif f >= FANGT:
        bumerang(bild, RX + 4 + (1 if f < FANGT + 6 and f % 2 else 0), 2, 180, False)


bilder = szene("kammer", [], [eff("frage", W1 + FLUG + 4, 14, 24, 3), eff("frage", W2 + FLUG + 4, 14, 24, 3), eff("ausruf", W3 + FLUG + 2, 14, 24, 2), eff("herz", FROH + 2, 26, 28, 4)], ende=ENDE, hinten=hinten, extra=extra)
