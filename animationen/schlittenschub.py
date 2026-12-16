"""Der Schlitten des Weihnachtsmanns steckt in einer Schneewehe fest, und der Wichtel und zwei Kinder stemmen sich mit aller Kraft dagegen. Beim letzten großen Schubs hebt er plötzlich ab und fliegt davon, und die drei Schieber purzeln der Länge nach in den Schnee."""
import math

from szene import P, R, L, eff, fig, gestalt, sternchen, szene
from _winterbild import winterhimmel

NAME = "schlittenschub"
TITEL = "Anschieben!"
MODELL = "Opus 5.5"

SX, SY = 26, 5                                      # Schlitten, eingesunken
LOS, FORT, AUF, JUBEL = 112, 140, 160, 172
SCHNEE, KANTE = (200, 215, 240), (240, 245, 255)
SCHIEBER = (("wichtel", 21, 26), ("kind_rot", 14, 17), ("kind_gelb", 7, 8))   # linke Kanten: schiebend, liegend


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=True, boden=13)


def schub(f):
    """Rhythmisches Drücken: 1 während eines Stoßes, sonst 0."""
    return 1 if 20 <= f < LOS and (f - 20) % 22 < 9 else 0


def extra(bild, f, leer):
    d = schub(f)
    if f < LOS:                                         # steckt fest und ruckelt nur ein wenig
        bild.figur(SX + d, SY, *gestalt("weihnachtsschlitten"))
    elif f < FORT:                                      # hebt ab und fliegt schräg nach oben davon
        p = (f - LOS) / (FORT - LOS)
        x, y = SX + round(44 * p * p + 6 * p), SY - round(16 * p)
        bild.figur(x, y, *gestalt("weihnachtsschlitten"))
        for k in range(1, 4):                           # Funkenspur
            if (f + k) % 3:
                bild.setze(x - 2 * k, y + 8 + k, (255, 220, 120))
    elif f >= AUF and f % 40 < 30:                      # weit oben am Himmel ein kleiner Lichtpunkt
        sternchen(bild, 56 - (f - AUF) // 10, 2, gross=False, farbe=(255, 230, 150))
    for x in range(SX + 7, SX + 22):                    # Schneewehe vor dem Schlitten, Kufen im Schnee
        h = max(0, 4 - abs(x - SX - 13) // 2)
        if h:
            bild.rechteck(x, 13 - h, 1, h + 3, SCHNEE)
            bild.setze(x, 13 - h, KANTE)
    bild.rechteck(SX, 13, 16, 3, SCHNEE)
    bild.rechteck(SX, 13, 7, 1, KANTE)
    for name, x, xl in SCHIEBER:
        if f < LOS + 2:
            bild.figur(x + d, 6, *gestalt(name))
        elif f < AUF:                                   # der Länge nach in den Schnee gefallen
            zeilen, farben = gestalt(name, liegend=True)
            zeilen = zeilen[::-1]                       # Kopf nach rechts: vornüber gefallen
            bild.figur(xl, 14 - len(zeilen), zeilen, farben)
        else:
            haltung = "jubelt" if f >= JUBEL and (f // 10 + x) % 2 else "steht"
            bild.figur(x + 3, 6, *gestalt(name, haltung))


bilder = szene("kammer", [],
    [eff("frage", 88, 18, 16, 0), eff("ausruf", LOS - 2, 12, 32, 0), eff("stern", LOS + 4, 16, 18, 9),
     eff("stern", LOS + 10, 16, 11, 9), eff("herz", JUBEL + 10, 40, 18, 1)],
    ende=240, extra=extra, hinten=hinten)
