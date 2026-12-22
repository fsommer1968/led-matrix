"""Die Maus lässt oben eine goldene Kugel los, die rollt im Zickzack die Girlande am Christbaum hinunter und knipst dabei Licht um Licht an. Unten fliegt sie von der Schanze hoch hinauf und bleibt leuchtend auf der Spitze sitzen."""
import math

from szene import eff, szene
from _buehne import huepft, weich
from _figurinen import stern
from _form import glanz
from _gestalten import maus
from _raffen import gerafft
from _stell import zimmer

NAME = "kugelbahn"
TITEL = "Die Kugelbahn am Christbaum"
MODELL = "Opus 5.6"

WAND = (52, 26, 96)
TANNE, STAMM = (0, 112, 50), (120, 70, 35)
SEIL, SEIL_B = (245, 228, 170), (190, 200, 90)
GOLD, GOLD_H = (255, 200, 40), (255, 250, 200)
BUNT = ((255, 60, 70), (70, 170, 255), (255, 220, 70), (255, 100, 210), (90, 240, 140), (255, 150, 50))
MX = 32                                                 # Stamm des Baums
BAHN = [(55, 5), (25, 6), (44, 9), (14, 12), (9, 11.4), (7, 9.6), (6, 7)]   # die Girlande, zuletzt die Schanze
START, ENDE = 28, 236
TEMPO = 0.72


def _strecke():
    """Weg in kleinen Schritten: (x, y) je 1 Pixel."""
    p = []
    for (x0, y0), (x1, y1) in zip(BAHN, BAHN[1:]):
        n = max(1, round(math.hypot(x1 - x0, y1 - y0)))
        p += [(x0 + (x1 - x0) * k / n, y0 + (y1 - y0) * k / n) for k in range(n)]
    return p + [BAHN[-1]]


WEG = _strecke()
LAMPEN = [i for i in range(6, len(WEG) - 8, 6) if WEG[i][1] < 10.6]    # alle sechs Pixel ein Lämpchen
HALB = (1, 2, 4, 6, 9, 8, 11, 15, 13, 17, 21, 24)               # halbe Breite des Baums, Zeile für Zeile
UNTEN = START + round(len(WEG) / TEMPO)
OBEN = UNTEN + 26


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, boden=(160, 92, 48), dunkel=(98, 52, 28))


def ort(f):
    return min(len(WEG) - 1, max(0, (f - START) * TEMPO))


def extra(bild, f, leer):
    # der Baum: breit, in Stufen
    for k, h in enumerate(HALB):
        bild.rechteck(MX - h, 2 + k, 2 * h + 1, 1, TANNE)
    bild.rechteck(MX - 2, 14, 5, 1, STAMM)
    # das Regal der Maus
    bild.rechteck(53, 6, 11, 1, (220, 150, 80))
    bild.rechteck(61, 7, 2, 7, (150, 90, 48))
    # Girlande und Lichter
    for x, y in WEG:
        bild.setze(x, y + 1, SEIL_B if bild.hole(x, y + 1) in (TANNE, SEIL_B) else SEIL)
    s = ort(f)
    fertig = f >= OBEN
    for n, i in enumerate(LAMPEN):
        x, y = WEG[i]
        x, y = round(x), round(y) + 2
        an = f >= START and i <= s
        c = BUNT[n % len(BUNT)]
        if an and fertig and (f // 6 + n) % 3 == 0:
            c = (255, 255, 230)
        if an:
            bild.rechteck(x, y, 2, 2, c)
        if an and s - i < 5 and not fertig:             # sie blitzen beim Vorbeirollen auf
            bild.rechteck(x - 1, y, 4, 1, (255, 255, 230))
    # die Kugel
    if f < START:
        x, y = WEG[0]
    elif f < UNTEN:
        x, y = WEG[int(s)]
    else:
        p = min(1, (f - UNTEN) / (OBEN - UNTEN))        # in hohem Bogen auf die Spitze
        x = BAHN[-1][0] + (MX - BAHN[-1][0]) * p
        y = 7 - 6 * p - 9 * p * (1 - p)
        y = max(1, y)
    x, y = round(x), round(y)
    if fertig:
        stern(bild, MX, 2, GOLD, GOLD_H)
        for gx, gy in ((MX - 6, 2), (MX + 6, 1), (MX - 11, 4), (MX + 12, 4)):
            glanz(bild, f, gx, gy, (255, 245, 180))
    else:
        bild.rechteck(x - 1, y - 2, 3, 3, GOLD)
        dreh = (f // 3) % 4 if START <= f else 0        # der Glanzpunkt wandert: sie rollt
        gx, gy = ((-1, -2), (-1, 0), (1, 0), (1, -2))[dreh]
        bild.setze(x + gx, y + gy, GOLD_H)
    # die Maus stupst sie an und jubelt
    kommt = weich(f, 4, 20)
    stups = 2 if START - 5 <= f < START + 2 else 0
    hoch = huepft(f, 1, 7) if fertig else 0
    maus(bild, 66 - 6 * kommt - stups, 5 - hoch, f, links=True)


bilder = gerafft(szene("kammer", [], [eff("ausruf", UNTEN + 2, 14, 50, 0), eff("herz", OBEN + 12, 24, 49, 3)], ende=ENDE, hinten=hinten, extra=extra), 196)
