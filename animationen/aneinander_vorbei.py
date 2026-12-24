"""Die rote und die blaue Maus wollen sich besuchen, die eine läuft über den Berg und die andere gleichzeitig durch den Tunnel darunter, und jede klopft an ein leeres Haus. Auf dem Rückweg setzen sich beide traurig hin, die eine oben auf dem Gipfel, die andere genau darunter, da gibt der Schnee nach, und sie plumpst ihr direkt in die Arme."""
import math

from szene import szene
from _beiwerk import frage, tropfen
from _gestalten import huepft, maus
from _krimskrams import puffchen, wegpunkt
from _raffen import gerafft
from _setzkasten import herzchen, nacht

NAME = "aneinander_vorbei"
TITEL = "Oben drüber, unten durch"
MODELL = "Opus 5.6"

BERG, TUNNEL, FELS, STEIN = (240, 244, 255), (48, 34, 92), (128, 142, 206), (196, 206, 240)
STERNE = ((14, 2), (21, 1), (46, 1), (50, 5))
ROT, BLAU = (255, 60, 80), (70, 150, 255)
LOS, AN, KLOPF, ZURUECK, MITTE, KNACKT, FAELLT, UNTEN, ENDE = 18, 66, 70, 96, 126, 156, 166, 174, 254
LOCH = 29                                               # hier gibt der Schnee nach


def hoehe(x):
    """Oberste Schneezeile des Bergs an der Spalte x."""
    d = abs(x - 32)
    return 14 if d >= 16 else round(14 - 9 * math.sqrt(1 - (d / 16.2) ** 2))


def hinten(bild, f, leer):
    nacht(bild, leer, STERNE)


def haus(b, x, dach, licht):
    """Häuschen, 10 breit und 11 hoch; x = linke Spalte."""
    for k in range(4):
        b.rechteck(x + 4 - k - (k > 2), 3 + k, 2 + 2 * k + 2 * (k > 2), 1, dach)
    b.rechteck(x + 1, 7, 8, 7, (255, 214, 160))
    b.rechteck(x + 2, 8, 2, 2, licht)
    b.rechteck(x + 5, 9, 3, 5, dach)


def extra(bild, f, leer):
    offen = f >= FAELLT
    for x in range(16, 49):                             # der runde Berg, außen Schnee, darunter Fels
        h = hoehe(x)
        if h < 14:
            bild.rechteck(x, h, 1, 14 - h, FELS)
            bild.rechteck(x, h, 1, 2 if (x // 3) % 2 else 1, BERG)
    for x in range(16, 49):                             # der Tunnel mit einem Bogen aus hellen Steinen
        oben = max(8, hoehe(x))
        if oben < 14:
            bild.rechteck(x, oben, 1, 14 - oben, TUNNEL)
            bild.rechteck(x, oben, 1, 1 if 18 < x < 46 else 2, STEIN)
    for x in (22, 32, 42):                              # drei Lämpchen
        bild.rechteck(x, 9, 1, 1, (255, 224, 110))
    for x in range(19, 45, 3):                          # Schwellen am Boden
        bild.rechteck(x, 13, 2, 1, (96, 78, 160))
    haus(bild, 0, (232, 50, 66), (255, 236, 140) if f < LOS else (90, 100, 170))
    haus(bild, 54, (60, 110, 240), (255, 236, 140) if f < LOS else (90, 100, 170))
    if KNACKT <= f < FAELLT:                            # Risse im Schnee
        for dx, dy in ((-3, 5), (-2, 6), (-3, 7), (-3, 8), (3, 5), (2, 6), (3, 7), (3, 8)):
            bild.setze(LOCH + dx, dy, (30, 30, 96))
    if offen:
        bild.rechteck(LOCH - 3, 4, 7, 5, (14, 22, 84))
    # Rot läuft oben hinüber, Blau unten hindurch
    rx = wegpunkt(f, ((LOS, 13), (AN, 51), (ZURUECK, 51), (MITTE, LOCH), (999, LOCH)))
    bx = wegpunkt(f, ((LOS, 51), (AN, 13), (ZURUECK, 13), (MITTE, 36), (999, 36)))
    zurueck = f >= ZURUECK
    sitzt = MITTE <= f
    froh = f >= UNTEN + 8
    klopft = KLOPF <= f < ZURUECK - 12
    if f < LOS:                                         # beide haben dieselbe Idee
        herzchen(bild, 13, 1 + (f // 9) % 2)
        herzchen(bild, 51, 1 + (f // 9 + 1) % 2)
    if f < FAELLT:
        ry = min(13, hoehe(rx) - 1)
        maus(bild, rx + (klopft and (f // 5) % 2), ry, f, links=zurueck, schal=ROT, zu_=sitzt and (f // 12) % 3 > 0)
    else:
        p = min(1, (f - FAELLT) / (UNTEN - FAELLT))
        maus(bild, LOCH, 4 + 9 * p * p - (huepft(f, 1, 9) if froh else 0), f, schal=ROT, zu_=froh and (f // 10) % 2 == 0)
        puffchen(bild, LOCH, 8, f - FAELLT - 2, weit=5)
    maus(bild, bx - (klopft and (f // 5) % 2), 13 - (huepft(f + 5, 1, 9) if froh else 0), f, links=not zurueck or sitzt, schal=BLAU, versatz=9, zu_=sitzt and not froh and (f // 12 + 1) % 3 > 0 and f < FAELLT or froh and (f // 10) % 2 == 1)
    if klopft:                                          # Klopfzeichen, dann ein Fragezeichen
        for s, x in ((1, 53), (-1, 10)):
            if (f // 5) % 2:
                for dy in (0, 2, 4):
                    bild.setze(x, 8 + dy, (255, 255, 255))
    if ZURUECK - 14 <= f < ZURUECK + 4:
        frage(bild, 50, 2)
        frage(bild, 12, 3)
    if MITTE + 4 <= f < KNACKT:                         # Tränen
        tropfen(bild, f, LOCH - 4, 3, weit=-1)
        tropfen(bild, f + 4, 40, 11)
    if froh:
        herzchen(bild, 32, 0 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 180)
