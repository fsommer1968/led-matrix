"""Von oben sieht man das dunkle Eis, und die winzige Maus läuft Schlittschuh und zieht eine lange weiße Linie hinter sich her. Zwei Zacken werden es und ein runder Bogen, und auf einmal ist es der Kopf einer Katze. Da gehen zwei grüne Augen auf, und die Maus saust davon. Doch die Katze blinzelt nur freundlich, da kommt sie wieder."""
from szene import szene
from _beiwerk import ausruf
from _form import anteil, strich
from _gestalten import huepft, maus
from _kramkiste import abgetastet
from _krimskrams import wegpunkt
from _raffen import gerafft
from _setzkasten import herzchen
from _stell import zu

NAME = "gezeichnete_katze"
TITEL = "Eine Linie auf dem Eis"
MODELL = "Opus 5.6"

EIS, EIS_H, LINIE, FELL = (18, 56, 132), (30, 74, 156), (244, 249, 255), (52, 110, 200)
GRUEN, DUNKEL, ROSA = (120, 255, 130), (14, 18, 50), (255, 130, 170)
# Umriss vom Katzenkopf in einem Zug, unten links angefangen
ECKEN = [(23, 14), (19, 12), (17, 9), (17, 6), (18, 1), (24, 4), (38, 4), (44, 1), (45, 6), (45, 9), (43, 12), (39, 14), (23, 14)]
N = 120
ORTE = abgetastet(ECKEN, N + 1)
LOS, FERTIG, WEG, AUF, FLUCHT, FORT, KOMMT, DA, ENDE = 12, 134, 150, 158, 178, 188, 222, 236, 292


def innen(x, y):
    """Liegt der Ort im Umriss?"""
    drin = False
    for (x0, y0), (x1, y1) in zip(ECKEN, ECKEN[1:]):
        if (y0 > y) != (y1 > y) and x < x0 + (y - y0) * (x1 - x0) / (y1 - y0):
            drin = not drin
    return drin


FLAECHE = [(x, y) for y in range(16) for x in range(64) if innen(x, y)]


def extra(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, EIS)
        for x, y, n in ((3, 3, 5), (52, 2, 6), (6, 12, 4), (54, 13, 5), (28, 9, 4)):
            b.rechteck(x, y, n, 1, EIS_H)
    lebt = f >= AUF
    if lebt:                                            # das Fell bekommt Farbe
        for x, y in FLAECHE:
            bild.setze(x, y, FELL)
        for s in (-1, 1):                               # rosa Ohren
            bild.rechteck(31 + s * 12 - (s > 0), 3, 2, 2, ROSA)
    k = round(N * anteil(f, LOS, FERTIG))
    if k:
        strich(bild, ORTE[:k + 1], LINIE)
    if lebt:
        blick = -1 if f >= FLUCHT + 2 else 0
        lid = anteil(f, AUF, AUF + 10)
        for x in (25, 37):
            if lid < 0.5 or zu(f, 46, 20) or f > DA + 6 and (f // 11) % 2:
                bild.rechteck(x - 2, 8, 5, 1, DUNKEL)
            else:
                for dy, w in ((0, 3), (1, 5), (2, 5), (3, 3)) if lid >= 1 else ((1, 5), (2, 5)):
                    bild.rechteck(x - w // 2, 6 + dy, w, 1, GRUEN)
                bild.rechteck(x + blick, 6 + (lid < 1), 1, 4 if lid >= 1 else 2, DUNKEL)
        bild.rechteck(30, 10, 3, 1, ROSA)
        bild.setze(31, 11, ROSA)
        for dx, dy in ((-3, 11), (-2, 12), (-1, 12), (0, 11), (1, 12), (2, 12), (3, 11)):
            if dx:
                bild.setze(31 + dx, dy, DUNKEL)
        for s in (-1, 1):                               # Schnurrhaare
            for dy, y in ((0, 9), (1, 11)):
                strich(bild, [(31 + s * 11, y), (31 + s * 18, y - 1 + 2 * dy)], LINIE)
    # die Maus läuft an der Spitze der Linie
    if f < FERTIG:
        x, y = ORTE[k]
        vor = ORTE[min(N, k + 2)][0] - x
        links = vor < -0.2 or abs(vor) <= 0.2 and k < 40
    elif f < FLUCHT:
        x = wegpunkt(f, ((FERTIG, 23), (WEG, 9)))
        y, links = 14, f < WEG
    else:                                               # sie saust davon, dann traut sie sich wieder her
        x, y, links = wegpunkt(f, ((FLUCHT, 9), (FORT, -8), (KOMMT, -8), (DA, 7))), 14, f < FORT
        if f < FORT:
            for q in range(3):
                bild.rechteck(round(x) + 5 + 4 * q + f % 3, 11 + q % 3, 3, 1, (170, 206, 255))
    hop = 1 if AUF + 4 <= f < FLUCHT and (f // 4) % 2 else huepft(f, 2, 9) if f >= DA else 0
    maus(bild, x, max(4, min(15, y + 1)) - hop, f, links=links, schal=(255, 60, 90))
    if AUF + 4 <= f < FLUCHT:
        ausruf(bild, 9, 3)
    if f >= DA + 8:
        herzchen(bild, 7, 1 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 210)
