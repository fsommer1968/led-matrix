"""Der Wichtel schießt an Silvester Raketen in den Himmel, und der kleine Drache will auch ein Feuerwerk machen. Zweimal pustet er nur graue Rauchwölkchen, doch beim dritten Mal holt er tief Luft, und ein Funke steigt auf und platzt zu einem bunten Stern."""
import math

from basis import BUNT, mischen
from szene import eff, gestalt, blume, szene
from _winterbild import winterhimmel

NAME = "drachenfeuerwerk"
TITEL = "Drachenfeuerwerk"
MODELL = "Opus 5.5"

DX, MX, MY = 44, 44, 8                              # Drache (linke Kante) und sein Maul
RAKETEN = ((14, 16, 3, (255, 0, 160)), (44, 21, 4, (0, 200, 255)))
PUSTE = (80, 118)                                   # zwei Versuche, nur Rauch
HOLT, SPUCKT, PLATZT = 150, 160, 174
SX, SY = 34, 5                                      # wo der bunte Stern platzt
ROT, GELB, RAUCH = (255, 40, 20), (255, 210, 0), (120, 120, 135)


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=True, boden=13)


def rauch(bild, f, t, stark):
    """Ein paar graue Wölkchen quellen aus dem Maul und steigen auf."""
    for k in range(stark):
        u = f - t - k * 4
        if 0 <= u < 26:
            x, y = MX - 2 - u // 4 - k, MY - 1 - u // 3
            farbe = mischen((4, 6, 30), RAUCH, 1 if u < 14 else 0.5)
            x, y = round(x), round(y)
            bild.rechteck(x - 1, y, 3, 2, farbe)            # ein rundes Wölkchen
            bild.rechteck(x, y - 1, 2, 4, farbe)


def stern(bild, f):
    """Der bunte Stern: acht Strahlen in allen Farben, wachsen, funkeln, verglühen."""
    u = f - PLATZT
    if not 0 <= u < 48:
        return
    lang = min(5, 1 + u // 2)
    hell = 1 if u < 30 else 0.5 if u < 40 else 0.25
    for k in range(8):
        w = k * math.pi / 4
        weit = lang if k % 2 == 0 else lang * 0.6
        for r in range(1, round(weit) + 1):
            bild.setze(SX + r * math.cos(w), SY + r * math.sin(w), mischen((0, 0, 0), BUNT[k], hell))
    bild.setze(SX, SY, mischen((0, 0, 0), (255, 255, 255), hell))


def extra(bild, f, leer):
    for t, x, y, farbe in RAKETEN:                      # die Raketen des Wichtels
        u = f - t
        if -16 <= u < 0:                                # steht bereit, die Lunte glimmt
            bild.rechteck(x, 11, 1, 2, ROT)
            bild.setze(x, 10, (255, 255, 255))
            if u >= -8 and f % 2:
                bild.setze(x, 13, GELB)
        if 0 <= u < 12:
            bild.setze(x, 10 - u * (10 - y) // 12, (255, 200, 120))
            bild.setze(x, 11 - u * (10 - y) // 12, (255, 90, 0))
        blume(bild, f, t + 12, x, y, farbe, 4)
    for k, t in enumerate(PUSTE):
        rauch(bild, f, t + 4, 2 + k)
    if HOLT <= f < SPUCKT:                              # Funken im Maul
        if f % 3:
            bild.setze(MX - 1, MY + (f % 2), GELB)
    if SPUCKT <= f < PLATZT:                            # der Funke steigt auf
        p = (f - SPUCKT) / (PLATZT - SPUCKT)
        x, y = MX - 1 + (SX - MX + 1) * p, MY - (MY - SY) * p - 3 * math.sin(math.pi * p)
        bild.setze(x, y, GELB)
        bild.setze(x + 1, y + 1, ROT)
    stern(bild, f)
    blume(bild, f, PLATZT + 10, SX - 12, 3, (255, 220, 0), 4)
    blume(bild, f, PLATZT + 18, SX + 2, 3, (120, 255, 80), 4)
    # der Drache: hüpft vor Freude, pustet mit Anlauf, duckt sich vor dem großen Versuch
    y = 6
    for t in PUSTE:
        if t <= f < t + 4:
            y = 7
    if HOLT <= f < SPUCKT:
        y = 7
    if f >= PLATZT + 6 and (f // 6) % 2:
        y = 5
    if 60 <= f < 70 and (f // 3) % 2:
        y = 5
    bild.figur(DX, y, *gestalt("drache"), spiegeln=True)
    zeilen, farben = gestalt("wichtel", "jubelt" if f >= PLATZT + 4 and (f // 8) % 2 else "steht")
    bild.figur(6, 6, zeilen, farben)


bilder = szene("kammer", [],
    [eff("frage", PUSTE[0] + 30, 20, DX + 4, 0), eff("frage", PUSTE[1] + 26, 12, DX + 4, 0),
     eff("ausruf", PLATZT + 2, 12, 9, 0), eff("herz", PLATZT + 40, 30, DX + 4, 3)],
    ende=240, hinten=hinten, extra=extra)
