"""Die Wintersonne schaut über den Berg, bibbert vor Kälte und taucht gleich wieder unter. Dann kommt sie mit roter Bommelmütze und Schal zurück und strahlt über das ganze Tal."""
import math

from szene import eff, szene
from _pfad import pfad
from basis import mischen

NAME = "sonnenmuetze"
TITEL = "Die Sonne mit der Mütze"
MODELL = "Opus 5.6"

FRUEH, TAG = (24, 22, 74), (70, 140, 225)           # Himmel in der Dämmerung und am hellen Tag
SONNE, KALT, RAND, STRAHL = (255, 200, 0), (235, 215, 130), (255, 150, 0), (255, 225, 90)
AUGE, MUND, WANGE, BLAU = (60, 25, 0), (190, 30, 10), (255, 120, 60), (90, 150, 255)
MUETZE, MUETZE_D, KREMPE, SCHAL, SCHAL_D = (230, 0, 40), (150, 0, 30), (250, 250, 255), (0, 90, 230), (120, 190, 255)
BERG, SCHNEE, KANTE = (62, 84, 160), (185, 203, 240), (242, 246, 255)
SX = 32
HALB = (3, 4, 5, 6, 6, 6, 6, 6, 5, 4, 3)            # die runde Sonne, 11 Zeilen
MANN = [".hhh.", "hhhhh", ".www.", ".kwo.", "wwwww", "wwkww", "wwwww"]
MF = {"h": (150, 60, 210), "w": (255, 255, 255), "k": (0, 0, 0), "o": (255, 110, 0)}
# Mitte der Sonne: sie schaut heraus, taucht unter, probiert hinter dem Berg die Mütze an und kommt damit wieder
AUF = [(0, 20, 0), (14, 20, 0), (44, 7, 0), (92, 7, 0), (102, 20, 0), (108, 20, 0), (114, 15, 0), (124, 15, 0), (128, 20, 0),
       (134, 20, 0), (160, 7, 0), (240, 7, 0)]
FRIERT, WEG_T, MIT, OBEN = 48, 92, 104, 160


def berge(bild):
    """Zwei Berge links und rechts, dazwischen der verschneite Sattel."""
    for mitte, hoch in ((9, 10), (56, 9)):
        for k in range(hoch):
            y = 13 - hoch + k
            bild.rechteck(mitte - 2 * k - 1, y, 4 * k + 3, 1, KANTE if k < 3 else BERG)
        bild.rechteck(mitte - 5, 13 - hoch + 3, 3, 1, KANTE)
        bild.rechteck(mitte + 1, 13 - hoch + 3, 4, 1, KANTE)
    bild.rechteck(0, 13, 64, 1, KANTE)
    bild.rechteck(0, 14, 64, 2, SCHNEE)


def himmel(f):
    return mischen(FRUEH, TAG, round(pfad(f, [(0, 0, 0), (OBEN - 6, 0, 0), (OBEN + 12, 1, 0), (222, 1, 0), (232, 0, 0)])[0] * 4) / 4)


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, himmel(f))
        berge(b)


def sonne(bild, f, cy, muetze):
    zittert = (f // 2) % 2 if FRIERT <= f < WEG_T else 0
    cx = SX + zittert
    kalt = FRIERT <= f < WEG_T + 10
    farbe = KALT if kalt else SONNE
    strahlt = muetze and f >= OBEN
    # die Strahlen
    if strahlt or not muetze and 30 <= f < FRIERT:
        lang = 2 + (f // 8) % 2 if strahlt else 1
        for k in range(16):
            w = k * math.pi / 8 + (f // 8 % 2) * math.pi / 16 * strahlt
            if muetze and -2.3 < w - 2 * math.pi < -0.8 or muetze and 3.9 < w < 5.5:
                continue                            # oben sitzt die Mütze
            for r in range(8, 8 + lang):
                bild.setze(cx + r * math.cos(w) * 1.12, cy + r * math.sin(w), STRAHL)
    for k, halb in enumerate(HALB):
        y = cy - 5 + k
        bild.rechteck(cx - halb, y, 2 * halb + 1, 1, farbe)
        bild.setze(cx + halb, y, RAND if not kalt else (190, 160, 90))
    # das Gesicht
    if strahlt:
        for ax in (cx - 4, cx + 2):                 # lachende Augen
            bild.setze(ax, cy, AUGE)
            bild.setze(ax + 1, cy - 1, AUGE)
            bild.setze(ax + 2, cy, AUGE)
        bild.rechteck(cx - 2, cy + 2, 5, 1, MUND)
        bild.rechteck(cx - 1, cy + 3, 3, 1, MUND)
        bild.rechteck(cx - 5, cy + 1, 2, 1, WANGE)
        bild.rechteck(cx + 4, cy + 1, 2, 1, WANGE)
    elif kalt:                                      # zusammengekniffene Augen, der Mund bibbert, die Backen sind blau
        for ax in (cx - 4, cx + 2):
            bild.rechteck(ax, cy - 1, 3, 1, AUGE)
        for k in range(7):
            bild.setze(cx - 3 + k, cy + 2 + (k + f // 2) % 2, MUND)
        bild.rechteck(cx - 5, cy + 1, 2, 1, BLAU)
        bild.rechteck(cx + 4, cy + 1, 2, 1, BLAU)
    else:
        zu = f % 46 < 3
        for ax in (cx - 3, cx + 2):
            bild.rechteck(ax, cy - 1 + (1 if zu else 0), 2, 1 if zu else 2, AUGE)
        bild.rechteck(cx - 1, cy + 3, 3, 1, MUND)
        bild.setze(cx - 2, cy + 2, MUND)
        bild.setze(cx + 2, cy + 2, MUND)
    if muetze:
        oben = cy - 5
        bild.rechteck(cx - 6, oben + 1, 13, 2, KREMPE)
        bild.rechteck(cx - 5, oben, 11, 1, MUETZE_D)
        bild.rechteck(cx - 4, oben - 1, 9, 1, MUETZE)
        bild.rechteck(cx - 1, oben - 3, 3, 2, KREMPE)
        bild.rechteck(cx - 6, cy + 4, 13, 2, SCHAL)     # der Schal
        for k in range(3):
            bild.rechteck(cx - 5 + 4 * k, cy + 4, 2, 2, SCHAL_D)


def extra(bild, f, leer):
    cy = round(pfad(f, AUF)[0])
    if cy < 20:
        sonne(bild, f, cy, f >= MIT)
    # Berge und Schnee stehen davor
    berge(bild)
    if FRIERT <= f < WEG_T and (f // 5) % 3:        # es rieselt eisig um sie herum
        for k, x in enumerate((20, 44)):
            bild.setze(x, (f // 3 + k * 5) % 11, KANTE)
    # der Schneemann im Tal winkt der Sonne zu
    my = 7
    bild.figur(47, my, MANN, MF)
    if f >= OBEN + 10:
        ay = 9 - (f // 6) % 2 * 2
        bild.linie(46, 11, 44, ay, (150, 85, 25))
    else:
        bild.linie(46, 11, 44, 12, (150, 85, 25))


bilder = szene("kammer", [],
    [eff("herz", OBEN + 24, 34, 51, 5)],
    ende=232, hinten=hinten, extra=extra)
