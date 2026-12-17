"""Ein Skifahrer nimmt Anlauf und springt über eine Schneekuppe, und eine Gämse springt ihm einfach hinterher. Sie überholt ihn mitten in der Luft, landet ein ganzes Stück weiter und schaut sich dann seelenruhig nach ihm um."""
from szene import eff, gestalt, szene
from _winterbild import winterhimmel

NAME = "gaemse_schanze"
TITEL = "Weiter gesprungen"
MODELL = "Opus 5.5"

SCHNEE, KANTE, DELLE = (200, 215, 240), (240, 245, 255), (150, 165, 205)
BERG, BERGSCHNEE = (95, 120, 170), (170, 190, 225)
KX, KB, KH = 26, 9, 4                               # Mitte, halbe Breite und Höhe der Kuppe
GF = {"a": (0, 0, 0), "b": (58, 24, 4), "c": (232, 222, 190), "d": (20, 8, 2), "e": (33, 11, 0)}
STEHT = ["....a...", ".....acd", "bbbbbbc.", "cbbbbbb.", ".e.e.e.e", ".e.e.e.e"]
LAEUFT = ["....a...", ".....acd", "bbbbbbc.", "cbbbbbb.", "..ee.e..", ".e....e."]
SPRINGT = ["....a...", ".....acd", "bbbbbbc.", "cbbbbbbe", "e......."]
SKI, TIEF = gestalt("skifahrer"), gestalt("skifahrer", "tief")
LOS, AB_S, AN_S = 28, 72, 100                       # Skifahrer: los, Absprung, Landung
KOMMT, AB_G, AN_G = 50, 84, 102                     # Gämse: kommt, Absprung, Landung
LANDE_S, LANDE_G = 44, 56                           # Landestellen (Mitte)
DREHT, WEG = 116, 186


def kuppe(x):
    d = (x - KX) / KB
    return round(KH * (1 - d * d)) if abs(d) < 1 else 0


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=False, boden=13)
        for x in range(64):                             # ferne Berge
            h = max(0, 5 - abs(x - 12) // 2, 7 - abs(x - 46) // 2)
            if h:
                b.rechteck(x, 13 - h, 1, h, BERG)
                b.setze(x, 13 - h, BERGSCHNEE)
        b.rechteck(0, 13, 64, 3, SCHNEE)
        b.rechteck(0, 13, 64, 1, KANTE)
        for x in range(KX - KB + 1, KX + KB):          # die Schneekuppe
            h = kuppe(x)
            if h:
                b.rechteck(x, 13 - h, 1, h, SCHNEE)
                b.setze(x, 13 - h, KANTE)


def skifahrer(f):
    """(Mitte, Fußzeile, geduckt?) des Skifahrers."""
    if f < LOS:
        return 4, 13, False
    if f < AB_S:                                        # Anlauf, immer schneller, über die Kuppe hinauf
        p = (f - LOS) / (AB_S - LOS)
        x = 4 + (KX - 4) * p * p
        return x, 13 - kuppe(round(x)), True
    if f < AN_S:
        p = (f - AB_S) / (AN_S - AB_S)
        return KX + (LANDE_S - KX) * p, 13 - KH + KH * p - 4 * p * (1 - p), True
    if f < AN_S + 10:                                   # rutscht aus
        return LANDE_S + (f - AN_S) * 0.3, 13, f < AN_S + 4
    return LANDE_S + 3, 13, False


def gaemse(f):
    """(linke Kante, oberste Zeile, Zeilen, nach links?) der Gämse; None, solange sie nicht da ist."""
    if f < KOMMT:
        return None
    if f < AB_G:                                        # rennt hinterher und die Kuppe hinauf
        p = (f - KOMMT) / (AB_G - KOMMT)
        x = -8 + (KX + 8) * p
        zeilen = LAEUFT if (f // 3) % 2 else STEHT
        boden = 13 - kuppe(round(x))
        return round(x) - 4, boden - 5, zeilen, False
    if f < AN_G:                                        # weiter und höher als der Skifahrer
        p = (f - AB_G) / (AN_G - AB_G)
        x = KX + (LANDE_G - KX) * p
        y = 13 - KH + KH * p - 26 * p * (1 - p)
        return round(x) - 4, round(y) - 4, SPRINGT, False
    if f < DREHT:
        return LANDE_G - 4, 8, STEHT, False
    if f < WEG:                                         # schaut zurück und hüpft zweimal stolz
        hops = 1 if 140 <= f < 170 and (f - 140) % 15 < 7 else 0
        return LANDE_G - 4, 8 - hops * 2, SPRINGT if hops else STEHT, True
    x = LANDE_G - 4 + (f - WEG) * 0.6
    return round(x), 8, LAEUFT if (f // 3) % 2 else STEHT, False


def extra(bild, f, leer):
    if f >= AN_S:                                       # Landespuren im Schnee
        bild.rechteck(LANDE_S - 1, 13, 3, 1, DELLE)
    if f >= AN_G:
        bild.rechteck(LANDE_G - 2, 13, 4, 1, DELLE)
    g = gaemse(f)
    if g:
        x, y, zeilen, links = g
        bild.figur(x, y, zeilen, GF, spiegeln=links)
    x, fuss, tief = skifahrer(f)
    zeilen, farben = TIEF if tief else SKI
    bild.figur(round(x) - 3, round(fuss) - len(zeilen) + 1, zeilen, farben)
    if AB_S <= f < AB_S + 6 or AB_G <= f < AB_G + 6:   # Schnee stiebt von der Kuppe
        for k in range(3):
            bild.setze(KX + 2 + k - (f % 2), 8 - k, KANTE)


bilder = szene("kammer", [],
    [eff("ausruf", 100, 14, 43, 1), eff("frage", AN_S + 16, 30, LANDE_S + 5, 2),
     eff("stern", AN_G + 1, 8, LANDE_G, 4), eff("frage", 200, 30, LANDE_S + 5, 2)],
    ende=240, hinten=hinten, extra=extra)
