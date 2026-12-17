"""Der kleine Engel malt mit einem großen Pinsel Strahl für Strahl eine bunte Feuerwerksblüte an den Nachthimmel. Doch eine Wolke zieht vorbei und wischt das ganze Bild weg, und so malt er gleich eine noch viel größere."""
import math

from szene import P, R, L, eff, fig, gestalt, szene
from _winterbild import winterhimmel

NAME = "himmelsmaler"
TITEL = "Der Himmelsmaler"
MODELL = "Opus 5.5"

STIEL, BORSTEN = (170, 170, 185), (255, 255, 255)
WOLKE, WOLKENRAND = (46, 50, 80), (90, 95, 130)
M1, M2 = (30, 6), (40, 7)                           # Mitten der beiden Blüten
MALT1, MALT2, ZIEHT, GROSS = 14, 166, 88, 146
WOLKENFORM = ["...xxxx.......",
              ".xxxxxxxx.xx..",
              "xxxxxxxxxxxxx.",
              "xxxxxxxxxxxxxx",
              "xxxxxxxxxxxxxx",
              "xxxxxxxxxxxxxx",
              ".xxxxxxxxxxxx.",
              "..xxxxxxxxxx..",
              "....xxxxxx...."]
WY = 2                                              # obere Zeile der Wolke


def striche(mitte, strahlen, je):
    """Liste (Startbild, Bilder je Punkt, Punkte, Farbe) der Pinselstriche einer Blüte."""
    cx, cy = mitte
    liste, t = [], 0
    for k, (r, farbe) in enumerate(strahlen):
        w = k * 2 * math.pi / len(strahlen)
        punkte = [(round(cx + d * math.cos(w)), round(cy + d * math.sin(w))) for d in range(1, r + 1)]
        liste.append((t, punkte, farbe))
        t += je * len(punkte) + 1
    return liste, t


ROSA, GOLD, TUERKIS, LILA = (255, 0, 160), (255, 200, 0), (0, 210, 255), (180, 80, 255)
KLEIN, DAUER1 = striche(M1, [(4, (ROSA, GOLD)[k % 2]) for k in range(8)], 1.5)
GROSSE, DAUER2 = striche(M2, [(6 if k % 2 == 0 else 4, (TUERKIS, GOLD, ROSA, LILA)[k % 4]) for k in range(16)], 0.5)


def gemalt(f, start, liste, je):
    """Bis Bild f gemalte Punkte und die Pinselspitze (oder None)."""
    punkte, spitze = [], None
    u = f - start
    for t, strich, farbe in liste:
        if u < t:
            break
        n = min(len(strich), int((u - t) / je) + 1)
        punkte += [(x, y, farbe) for x, y in strich[:n]]
        if n < len(strich) or u - t < je * len(strich) + 1:
            spitze = strich[n - 1]
    return punkte, spitze


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=True, boden=14)


def engel(bild, f, ex, spitze):
    """Engel schwebt links neben der Blüte; der lange Pinselstiel reicht von seiner Hand bis zur Spitze."""
    ey = 4 + round(math.sin(f / 7)) + ((spitze[1] - 6) // 3 if spitze else 0)
    bild.figur(ex, ey, *gestalt("engel", "geht"))
    hand = (ex + 6, ey + 3)
    if spitze:
        bild.linie(*hand, spitze[0] - 1, spitze[1], STIEL)
    else:                                           # Pinsel locker erhoben
        bild.linie(*hand, hand[0] + 3, hand[1] - 3, STIEL)
        bild.setze(hand[0] + 4, hand[1] - 4, BORSTEN)


def wolke(bild, x):
    for dy, z in enumerate(WOLKENFORM):
        for dx, c in enumerate(z):
            if c == "x":
                oben = dy == 0 or WOLKENFORM[dy - 1][dx] != "x"
                bild.setze(x + dx, WY + dy, WOLKENRAND if oben else WOLKE)


def wolkenx(f):
    return 66 - (f - ZIEHT) * 84 / (GROSS - ZIEHT - 6)


def extra(bild, f, leer):
    punkte, spitze = gemalt(f, MALT1, KLEIN, 1.5)
    groesse, spitze2 = gemalt(f, MALT2, GROSSE, 0.5)
    links1, links2 = M1[0] - 4 - 12, M2[0] - 6 - 12   # Platz des Engels neben der kleinen und der großen Blüte
    if ZIEHT <= f < GROSS:
        wolke(bild, round(wolkenx(f)))
    if f < MALT1 + DAUER1:
        engel(bild, f, links1, spitze)
    elif f < GROSS + 6:
        engel(bild, f, links1, None)
    elif f < MALT2:                                     # schwebt hinüber zur neuen Stelle
        engel(bild, f, round(links1 + (f - GROSS - 6) * (links2 - links1) / (MALT2 - GROSS - 6)), None)
    else:
        engel(bild, f, links2, spitze2 if f < MALT2 + DAUER2 else None)
    if f >= ZIEHT:                                      # die Wolke wischt alles, worüber sie gezogen ist
        punkte = [(x, y, c) for x, y, c in punkte if x < wolkenx(f) + 1]
    if f < GROSS:
        for x, y, c in punkte:
            bild.setze(x, y, c)
        if punkte and f < ZIEHT:
            bild.setze(*M1, (255, 255, 255))
    for x, y, c in groesse:
        bild.setze(x, y, c)
    if groesse:
        bild.setze(*M2, (255, 255, 255))
    for sp in (spitze if f < MALT1 + DAUER1 else None, spitze2):
        if sp:
            bild.setze(*sp, BORSTEN)


bilder = szene("kammer", [],
    [eff("herz", MALT1 + DAUER1 + 2, 16, 17, 0), eff("ausruf", 122, 12, 27, 0), eff("frage", 134, 16, 27, 0),
     eff("ausruf", 154, 10, 27, 0), eff("herz", MALT2 + 58, 16, 25, 0)],
    ende=240, hinten=hinten, extra=extra)
