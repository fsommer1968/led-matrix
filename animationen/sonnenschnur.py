"""Im hohen Norden will die Sonne nicht untergehen, da zieht der müde Eisbär an ihrer Schnur, und sie geht aus. Doch der Pinguin will spielen und zieht wieder, hell und dunkel, bis die Sonne selbst gähnt und die Augen schließt."""
import math

from basis import mischen
from szene import eff, schnarchen, szene
from _buehne import scheibe, weich
from _stell import stell, weg

NAME = "sonnenschnur"
TITEL = "Die Sonnenschnur"
MODELL = "Opus 5.6"

TAG, NACHT = (60, 120, 200), (8, 14, 64)
EIS, EIS_N, WASSER, WASSER_N = (235, 242, 255), (130, 150, 215), (120, 150, 215), (50, 66, 140)
SONNE, SONNE_H, AUS, GESICHT = (255, 205, 40), (255, 240, 150), (70, 78, 140), (150, 70, 10)
SX = 32
ZU = {"k": (45, 65, 150)}                                # Augen zu
ZUEGE = [54, 96, 128, 148]                              # Bär, Pinguin, Bär, Pinguin: aus, an, aus, an
MUEDE, SINKT, WEG, KUSCHELT, ENDE = 172, 196, 220, 214, 250


def an(f):
    return sum(f >= t for t in ZUEGE) % 2 == 0


def tag(f):
    return an(f) and f < SINKT + 12


def hinten(bild, f, leer):
    h = 1 if tag(f) else 0
    if f > ENDE - 16:                                   # ein neuer Morgen: So schließt die Runde
        h = round(min(1, (f - ENDE + 16) / 14) * 6) / 6
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, mischen(NACHT, TAG, h))
        b.rechteck(0, 14, 64, 1, mischen(EIS_N, EIS, h))
        b.rechteck(0, 15, 64, 1, mischen(WASSER_N, WASSER, h))
        if not h:
            for x, y in ((6, 2), (15, 5), (47, 2), (58, 5)):
                b.setze(x, y, (230, 235, 255))


def sonne(bild, f):
    sinkt = weich(f, SINKT, WEG)
    if sinkt >= 1:
        return
    y = round(4 + 14 * sinkt)
    hell = an(f)
    zug = max((2 if 0 <= f - t < 6 else 0) for t in ZUEGE)
    if hell:                                            # Strahlen
        for k in range(8):
            w = k * math.pi / 4 + (0.2 if (f // 12) % 2 else 0)
            bild.setze(SX + 6.4 * math.cos(w), y + 6.4 * math.sin(w), SONNE_H)
    scheibe(bild, SX, y, 4.2, SONNE if hell else AUS)
    if not sinkt:                                       # die Schnur mit Knauf
        bild.rechteck(SX, 9, 1, 2 + zug, (255, 255, 255) if hell else (170, 180, 225))
        bild.rechteck(SX - 1, 10 + zug, 3, 1, (255, 60, 80))
    c = GESICHT if hell else (30, 36, 90)
    if not hell or f >= MUEDE + 18:                     # Augen zu
        bild.rechteck(SX - 3, y, 2, 1, c)
        bild.rechteck(SX + 2, y, 2, 1, c)
    else:
        schwer = MUEDE <= f
        for dx in (-2, 2):
            bild.rechteck(SX + dx, y - (0 if schwer else 1), 1, 1 if schwer else 2, c)
    if MUEDE + 2 <= f < MUEDE + 20:                     # sie gähnt
        bild.rechteck(SX - 1, y + 1, 3, 3, (190, 60, 40))
    elif hell:
        bild.rechteck(SX - 1, y + 2, 3, 1, c)
    else:
        bild.setze(SX, y + 2, c)


def baer(bild, f):
    # (Bild, x): schläft links, geht zur Schnur, zieht, geht zurück …
    punkte = [(0, 11), (34, 11), (50, 22), (62, 22), (78, 11), (108, 11), (124, 22), (136, 22), (146, 14), (150, 14), (160, 11), (ENDE, 11)]
    x, laeuft, links = weg(f, punkte)
    nacht = not tag(f)
    schlaeft = 80 <= f < 96 or f >= KUSCHELT
    if schlaeft or f < 30:
        stell(bild, "eisbaer_gross", x, 13, "liegt", 0)
        if f < 30 and (f // 10) % 2 == 0:               # er kneift die Augen zu und findet keine Ruhe
            bild.setze(x + 5, 10, (120, 110, 100))
    else:
        stell(bild, "eisbaer_gross", x, 13, "geht" if laeuft else "steht", f // 5, links)
    # die Schlafmütze
    lie = schlaeft or f < 30
    kopf = (x + 3, 8) if lie else (x + (3 if not links else -6), 6)
    bild.rechteck(round(kopf[0]), kopf[1], 4, 1, (255, 255, 255))
    bild.rechteck(round(kopf[0]), kopf[1] - 1, 3, 1, (235, 50, 80))
    bild.rechteck(round(kopf[0]) - 1, kopf[1] - 2, 2, 1, (235, 50, 80))
    if 80 <= f < 96 or f >= KUSCHELT + 6:
        schnarchen(bild, f, 22 if f < 96 else 3, 4 if f < 96 else 3)


def pinguin(bild, f):
    punkte = [(0, 53), (78, 53), (92, 41), (104, 41), (114, 53), (138, 53), (146, 41), (156, 41), (SINKT, 41), (KUSCHELT, 25), (ENDE, 25)]
    x, laeuft, links = weg(f, punkte)
    spielt = tag(f) and not laeuft and f < MUEDE and x > 46 and not any(-4 <= f - t < 10 for t in ZUEGE)
    if f >= SINKT and not laeuft:                       # er schmiegt sich an den Bären
        stell(bild, "pinguin", x, 13, "steht", 0, True, farben=ZU if f >= KUSCHELT + 6 else None)
        return
    stell(bild, "pinguin", x, 13, "geht" if laeuft else "jubelt" if spielt and (f // 6) % 2 else "steht", f // 5, True if not laeuft else links)
    if spielt:                                          # mit einem bunten Ball
        hub = abs(math.sin(f * 0.2))
        bild.rechteck(round(x) - 8, round(11 - 7 * hub), 3, 3, (255, 70, 90))
        bild.setze(round(x) - 7, round(12 - 7 * hub), (255, 255, 255))


def extra(bild, f, leer):
    sonne(bild, f)
    if SINKT <= f < WEG:                                  # sie sinkt hinter das Eis
        for y, (a, b) in ((14, (EIS, EIS_N)), (15, (WASSER, WASSER_N))):
            bild.rechteck(0, y, 64, 1, a if tag(f) else b)
    pinguin(bild, f)
    baer(bild, f)


bilder = szene("kammer", [], [eff("ausruf", 32, 14, 22, 1), eff("frage", ZUEGE[0] + 8, 14, 53, 0), eff("ausruf", ZUEGE[1] + 4, 12, 11, 1), eff("frage", ZUEGE[2] + 2, 10, 53, 0)], ende=ENDE, hinten=hinten, extra=extra)
