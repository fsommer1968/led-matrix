"""Die Maus nimmt Abschied vom Schneemann und wandert in die weite Welt, an der Tanne vorbei, an der Palme und am Kaktus, und die Erde dreht sich unter ihren Füßen. Da steht vor ihr auf einmal wieder ein Schneemann, und es ist ihrer, denn sie ist einmal ganz herumgelaufen, und er freut sich."""
import math

from szene import szene
from _beiwerk import ausruf
from _form import mal
from _fundstuecke import abgesetzt
from _gestalten import huepft, maus
from _raffen import gerafft
from _schwenk import flaeche
from _setzkasten import herzchen, tanne
from _stell import zu

NAME = "kleiner_planet"
TITEL = "Einmal rundherum"
MODELL = "Opus 5.6"

ALL = (10, 14, 58)
R = 78                                                  # so rund ist die Erde
OBEN = 10                                               # oberste Zeile des Bodens in der Mitte
UMFANG = 190                                            # Spalten für einmal rundherum
STERNE = ((3, 2), (15, 0), (28, 3), (44, 1), (58, 3), (62, 0))
MANN = ["..hhh..", ".hhhhh.", ".wwwww.", ".wkwkw.", ".wwoow.", ".rrrrr.", "wwwwwww", "wwwkwww", "wwwwwww"]
MF = {"h": (120, 70, 210), "w": (255, 255, 255), "k": (24, 18, 50), "o": (255, 130, 30), "r": (235, 45, 65)}
WINKT, GEHT, DA, FROH, ENDE = 14, 44, 206, 216, 264
MX = 24
START = 12                                              # hier steht der Schneemann am Anfang: hinter ihr
# Orte der Dinge auf dem Rundweg; der Schneemann steht bei 0 und damit auch bei UMFANG
DINGE = ((0, "mann"), (32, "tanne"), (52, "tanne"), (82, "palme"), (108, "kaktus"), (140, "haus"), (164, "tanne"))
# Farbe des Bodens: ab welchem Ort was liegt
BODEN = ((0, (238, 242, 255), (150, 168, 226)), (62, (250, 206, 110), (206, 146, 66)), (128, (90, 200, 90), (40, 140, 70)), (158, (238, 242, 255), (150, 168, 226)))


def hinten(bild, f, leer):
    flaeche(leer, ALL)
    flaeche(bild, ALL)
    for x, y in STERNE:
        bild.setze(x, y, (190, 200, 250))


def kuppe(x):
    """Oberste Bodenzeile in der Spalte x."""
    d = x - 31.5
    return OBEN + round(R - math.sqrt(R * R - d * d))


def palme(b, x, y):
    b.rechteck(x, y - 6, 1, 7, (190, 120, 80))
    for dx, dy in ((-1, 0), (1, 0), (-2, 0), (2, 0), (-3, 1), (3, 1), (0, -1), (-1, -1), (1, -1), (-2, -2), (2, -2)):
        b.setze(x + dx, y - 6 + dy, (40, 180, 90))
    b.setze(x + 1, y - 5, (255, 150, 60))


def kaktus(b, x, y):
    g = (30, 170, 90)
    b.rechteck(x - 1, y - 7, 2, 8, g)
    b.rechteck(x - 4, y - 5, 1, 3, g)
    b.rechteck(x - 4, y - 2, 3, 1, g)
    b.rechteck(x + 3, y - 6, 1, 3, g)
    b.rechteck(x + 1, y - 3, 3, 1, g)
    b.setze(x, y - 8, (255, 90, 170))


def haus(b, x, y):
    b.rechteck(x - 4, y - 4, 9, 5, (240, 200, 130))
    for k in range(4):
        b.rechteck(x - 5 + k, y - 5 - k, 11 - 2 * k, 1, (220, 60, 60))
    b.rechteck(x - 2, y - 2, 2, 2, (255, 250, 190))
    b.rechteck(x + 2, y - 3, 2, 4, (150, 80, 60))


def schneemann(b, x, y, f, traurig, froh):
    z = list(MANN)
    if zu(f, 50, 20) or froh and (f // 9) % 2:
        z[3] = ".wwwww."
    mal(b, x + 0.5, y - (huepft(f, 1, 9) if froh else 0), z, MF)
    if traurig:
        b.setze(round(x) - 2, y - 4 + (f // 4) % 3, (100, 180, 255))


def extra(bild, f, leer):
    weg = (UMFANG - 24) * min(1, max(0, (f - GEHT) / (DA - GEHT)))
    for x in range(64):
        ort = (weg + x - START) % UMFANG
        hell, dunkel = [(h, d) for t, h, d in BODEN if ort >= t][-1]
        y = kuppe(x)
        bild.rechteck(x, y, 1, 1, hell)
        bild.rechteck(x, y + 1, 1, 16, dunkel)
    for ort, art in DINGE:
        for runde in (0, UMFANG):
            x = round(ort + runde - weg + START)
            if not -8 < x < 72:
                continue
            y = kuppe(max(0, min(63, x))) - 1
            if art == "mann":
                schneemann(bild, x, y, f, runde == 0 and f > WINKT or runde and f < FROH, f >= FROH)
            elif art == "tanne":
                tanne(bild, x, y)
            else:
                {"palme": palme, "kaktus": kaktus, "haus": haus}[art](bild, x, y)
    # die Maus läuft auf der Stelle, die Erde dreht sich unter ihr
    laeuft = GEHT <= f < DA
    y = kuppe(MX) - (1 if laeuft and (f // 4) % 2 else 0)
    if WINKT <= f < WINKT + 18 or f >= FROH + 4:
        y -= huepft(f, 2, 9)
    links = f < GEHT - 4                                # erst schaut sie noch zu ihm zurück
    abgesetzt(bild, lambda b: maus(b, MX, y, f, links=links, schal=(90, 230, 140), zu_=f >= FROH + 4 and (f // 9) % 2 == 0), ALL)
    if WINKT <= f < GEHT - 4:
        herzchen(bild, 19, 0)
    if DA - 6 <= f < FROH + 2:
        ausruf(bild, MX, 0)
    if f >= FROH + 6:
        herzchen(bild, 30, 0 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 205)
