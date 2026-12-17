"""Der Pinguin beugt sich neugierig über das Eisloch, darunter taucht ein Wal auf und bläst seine Fontäne mitten hindurch. Sie schleudert den Pinguin in hohem Bogen auf den Eisberg, wo er begeistert mit den Flügeln schlägt, und sofort stellt sich der nächste Pinguin ans Loch."""
import math

from szene import eff, szene
from _winterbild import winterhimmel
from _pfad import pfad

NAME = "walfontaene"
TITEL = "Pinguin-Fontäne"
MODELL = "Opus 5.5"

LOCH = (24, 31)                                     # Spalten des Eislochs
WASSER, WELLE = (0, 45, 135), (50, 120, 215)
WAL, GLANZ = (70, 80, 115), (150, 165, 200)
STRAHL, SPRITZER = (235, 245, 255), (150, 205, 255)
EIS, EIS_SCHATTEN, EIS_KANTE = (175, 205, 245), (130, 170, 230), (240, 248, 255)
BERG = {44: 12, 45: 11, 46: 10, 47: 8, 48: 7, 49: 7, 50: 7, 51: 7, 52: 7, 53: 7, 54: 7, 55: 7, 56: 7, 57: 6, 58: 5,
        59: 4, 60: 3, 61: 3, 62: 4, 63: 5}       # Oberkante des Eisbergs je Spalte
TAUCHT, BLAST, FLIEGT, LANDET, FLOSSE = 74, 86, 92, 114, 118

STEHT = ["..mm.", ".kkwo", ".kww.", "kkww.", ".kww.", ".o.o."]
GEHT = ["..mm.", ".kkwo", ".kww.", "kkww.", ".kww.", "..oo."]
BEUGT = [".....", "..mm.", "..kkwo", ".kkww.", ".kww.", ".o.o."]   # schaut ins Loch
FLUG = ["k.mm.k", ".kkkwo", "..kww.", "..kww.", "..kww.", "..o.o."]
FARBEN = {"k": (35, 50, 130), "w": (255, 255, 255), "o": (255, 130, 0)}
MUETZEN = ((230, 0, 30), (255, 200, 0), (255, 0, 160), (0, 200, 60))
# Wege der Wartenden (Bild, linke Kante): der erste, zweite, dritte und ein Nachzügler
WEGE = [[(0, 13), (12, 13), (36, 19)],
        [(0, 6), (130, 6), (160, 19)],
        [(0, 0), (136, 0), (166, 12)],
        [(150, -7), (180, 5)]]


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=False, boden=13)
        b.rechteck(LOCH[0], 13, LOCH[1] - LOCH[0] + 1, 3, WASSER)
        b.rechteck(LOCH[0] + 1, 13, LOCH[1] - LOCH[0] - 1, 1, WELLE)
        for x, oben in BERG.items():
            b.rechteck(x, oben, 1, 13 - oben, EIS_SCHATTEN if x >= 58 else EIS)
            b.setze(x, oben, EIS_KANTE)


def pinguin(bild, x, y, zeilen, k, links=False):
    bild.figur(x, y, zeilen, dict(FARBEN, m=MUETZEN[k]), spiegeln=links)


def wal(bild, f):
    if TAUCHT <= f < BLAST + 26:                        # der Rücken hebt sich ins Loch
        y = max(13, 15 - (f - TAUCHT) // 4)
        bild.rechteck(LOCH[0] + 1, y + 1, 6, 3, WAL)
        bild.rechteck(LOCH[0] + 2, y, 4, 1, GLANZ)
    elif FLOSSE <= f < FLOSSE + 30:                     # taucht ab, die Schwanzflosse winkt
        u = f - FLOSSE
        y = 9 + abs(u - 15) // 3
        for dy, z in enumerate(["ww....ww", ".ww..ww.", "..wwww..", "...ww...", "...ww...", "...ww..."]):
            for dx, c in enumerate(z):
                if c == "w" and y + dy < 14:
                    bild.setze(LOCH[0] + dx, y + dy, WAL)
    if 58 <= f < TAUCHT or 200 <= f < 232:              # Blasen steigen auf
        for k in range(2):
            if (f + k * 5) % 10 < 6:
                bild.setze(LOCH[0] + 2 + k * 3, 15 - ((f + k * 5) % 10) // 3, SPRITZER)


def fontaene(bild, f):
    """Die Fontäne schießt bis ganz nach oben und regnet dann als Tropfen ins Loch zurück; liefert ihre Oberkante."""
    u = f - BLAST
    if not 0 <= u < 34:
        return 13
    x0 = LOCH[0] + 2
    if u < 20:
        oben = max(0, 12 - u)
        bild.rechteck(x0, oben + 1, 4, 13 - oben, STRAHL)
        bild.rechteck(x0, oben + 2, 1, 12 - oben, SPRITZER)
        for k in range(5):                              # Krone aus Tropfen
            bild.setze(x0 - 2 + k * 2 + (f // 2 + k) % 2, oben + (k % 2), STRAHL if k % 2 else SPRITZER)
        return oben
    for k in range(6):                                  # Tropfen regnen zurück ins Loch
        y = (u - 20) + (k * 3) % 5
        if y < 13:
            bild.setze(x0 - 2 + k * 2 - (k > 2), y, SPRITZER if k % 2 else STRAHL)
    return 13


def erster(bild, f):
    """Der erste Pinguin: zum Loch, hineinschauen, hochgeschleudert, auf dem Eisberg."""
    if f < BLAST:
        x = round(pfad(f, [(t, x, 0) for t, x in WEGE[0]])[0])
        if f >= 44:
            zeilen = BEUGT
        elif 12 <= f < 36:
            zeilen = GEHT if (f // 4) % 2 else STEHT
        else:
            zeilen = STEHT
        pinguin(bild, x, 8, zeilen, 0)
    elif f < FLIEGT:                                    # reitet auf der Fontäne nach oben
        u = f - BLAST
        pinguin(bild, 19 + u, 6 - u, FLUG, 0)
    elif f < LANDET:                                    # und segelt im Bogen hinüber
        p = (f - FLIEGT) / (LANDET - FLIEGT)
        pinguin(bild, round(25 + 25 * p), max(0, round(2 * p * p)), FLUG, 0)
    else:
        links = f >= 168                                # schaut dem Nächsten zu
        if f < LANDET + 4:
            zeilen = BEUGT
        elif 126 <= f < 166 and (f // 4) % 2:            # schlägt begeistert mit den Flügeln
            pinguin(bild, 49, 2, FLUG, 0)
            return
        else:
            zeilen = STEHT
        pinguin(bild, 50, 2, zeilen, 0, links)


def extra(bild, f, leer):
    wal(bild, f)
    fontaene(bild, f)
    for k, weg in enumerate(WEGE[1:], 1):
        if f < weg[0][0]:
            continue
        x = round(pfad(f, [(t, x, 0) for t, x in weg])[0])
        geht = any(a[0] <= f < b[0] and a[1] != b[1] for a, b in zip(weg, weg[1:]))
        zeilen = (GEHT if (f // 4) % 2 else STEHT) if geht else STEHT
        if k == 1 and f >= 176:
            zeilen = BEUGT
        pinguin(bild, x, 8, zeilen, k)
    erster(bild, f)


bilder = szene("kammer", [],
    [eff("frage", 50, 20, 22, 2), eff("stern", LANDET, 10, 49, 1), eff("stern", LANDET + 3, 10, 56, 3),
     eff("herz", 136, 30, 46, 4), eff("frage", 184, 22, 22, 2)],
    ende=240, hinten=hinten, extra=extra)
