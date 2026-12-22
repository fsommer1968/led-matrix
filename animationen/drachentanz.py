"""Ein langer bunter Drache tanzt durch die Neujahrsnacht und schüttelt wild den Kopf. Da reißt ihm der Wind das Tuch vom Leib, und darunter stehen fünf kleine Mäuse, die verlegen winken."""
import math

from szene import eff, szene
from _buehne import draussen, weich

NAME = "drachentanz"
TITEL = "Der Drachentanz"
MODELL = "Opus 5.6"

HIMMEL = (14, 20, 78)
STREIFEN = [(255, 60, 60), (255, 200, 40), (60, 200, 90), (60, 160, 255), (240, 90, 200)]
K = {"r": (235, 30, 45), "y": (255, 215, 50), "w": (255, 255, 255), "k": (12, 10, 30), "g": (40, 180, 80), "m": (120, 10, 40)}
KOPF = ["..y.......y..", "..yy.yyy.yy..", "..rrrrrrrrr..", ".rwwwrrrwwwr.", ".rwwkrrrwwkr.", ".rwwwrrrwwwr.", "rrrrryyyrrrrr", "gwwrwwrwwrwwg", "gmmmmmmmmmmmg"]
KIEFER = ["gwwrwwrwwrwwg", ".ggggggggggg."]
M = {"g": (190, 190, 215), "r": (255, 130, 160), "k": (12, 12, 30), "s": (0, 0, 0)}
MAUS = ["gg...gg", "grg.grg", ".ggggg.", ".gkgkg.", ".ggrgg.", "..sss..", ".gsssg.", "..g.g.."]
PLATZ = [5, 16, 27, 38, 49]
DA, WIND, WEG, STAUNT, WINKT, ENDE = 44, 112, 146, 150, 176, 246


def hinten(bild, f, leer):
    draussen(bild, leer, himmel=HIMMEL)


def tuch(bild, f):
    """Der Drache; ab WIND hebt er ab und weht nach links oben davon."""
    dx = -66 * (1 - weich(f, 0, DA))
    dy = 0
    if f >= WIND:
        u = f - WIND
        dx, dy = -0.075 * u * u, -0.012 * u * u - 0.12 * u
    schwung = 1.4 if f < WIND else 2.2
    if f >= WEG:
        return
    for k in range(46):                                 # der lange Leib in Wellen
        x = round(3 + k + dx)
        if not 0 <= x < 64:
            continue
        y = 5 + schwung * math.sin(k * 0.24 - f * 0.22) + dy
        y = round(y)
        farbe = STREIFEN[(k // 6) % 5]
        unten = 11 + round(dy) if f < WIND else y + 6
        bild.rechteck(x, y, 1, max(1, unten - y), farbe)
        if k % 6 in (2, 3):
            bild.setze(x, y - 1, K["y"])
    # der Kopf schüttelt sich
    kx = 47 + dx
    ky = 1 + dy + 0.9 * math.sin(f * 0.22)
    if DA + 10 <= f < WIND:
        kx += 1.6 * math.sin(f * 0.55)
    kx, ky = round(kx), round(ky)
    bild.figur(kx, ky, KOPF, K)
    auf = 1 if (f // 8) % 2 else 0
    if auf:
        bild.rechteck(kx, ky + 9, 13, 1, K["m"])
    bild.figur(kx, ky + 9 + auf, KIEFER, K)


def maeuse(bild, f):
    dx = -66 * (1 - weich(f, 0, DA))
    for n, px in enumerate(PLATZ):
        x = round(px + dx)
        huepf = 1 if f < WIND and (f // 5 + n) % 2 else 0
        if f < WIND:                                    # nur die Füßchen schauen heraus
            bild.rechteck(x + 1, 12 - huepf, 2, 2, M["r"])
            bild.rechteck(x + 5, 11 + huepf, 2, 2, M["r"])
            continue
        farben = dict(M, s=STREIFEN[n])
        y = 6
        if f >= WINKT + 26 and (f // 6 + n) % 2:
            y -= 1
        bild.figur(x, y, MAUS, farben)
        if f < WIND + 20:                               # die Arme sind noch oben
            for s in (0, 6):
                bild.rechteck(x + s, y + 3, 1, 3, M["g"])
        elif STAUNT <= f < WINKT:                       # große Augen und rote Backen
            for ax in (x + 1, x + 4):
                bild.rechteck(ax, y + 2, 2, 2, (255, 255, 255))
                bild.setze(ax + ((f // 9 + n) % 2), y + 3, M["k"])
            bild.setze(x + 1, y + 4, (255, 70, 90))
            bild.setze(x + 5, y + 4, (255, 70, 90))
        elif f >= WINKT:
            hoch = (f // 5 + n) % 2
            bild.rechteck(x + 6, y + 4 - hoch, 1, 3, M["g"])
            bild.setze(x + 1, y + 4, (255, 70, 90))
            bild.setze(x + 5, y + 4, (255, 70, 90))


def extra(bild, f, leer):
    if WIND - 8 <= f < WEG:                             # der Windstoß
        for k in range(5):
            x = 64 - ((f - WIND + 8) * 3 + 13 * k) % 80
            bild.rechteck(x, 1 + 3 * k, 6, 1, (190, 215, 255))
    maeuse(bild, f)
    tuch(bild, f)


bilder = szene("kammer", [], [eff("ausruf", STAUNT, 18, 31, 0), eff("herz", WINKT + 14, 26, 24, 3), eff("herz", WINKT + 34, 26, 46, 3)], ende=ENDE, hinten=hinten, extra=extra)
