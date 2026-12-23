"""Das Pinguinkind sitzt hungrig am Rand der tiefen Schneerinne, und drüben auf der anderen Seite hat die Robbe einen Fisch. Der große Pinguin rutscht auf dem Bauch hinunter und drüben hinauf, doch er kommt nicht ganz hoch und rutscht zurück, beim nächsten Schwung streckt sich die Robbe und lässt den Fisch fallen, er schnappt ihn und pendelt damit wieder zu seinem Kind."""
import math

from szene import szene
from _beiwerk import herz
from _buehne import weich
from _figurinen import pinguin
from _raffen import gerafft
from _gestalten import huepft
from _truhe import Ausschnitt
from _spielkiste import BAUCHPINGU, BPF, fisch, kleinpinguin, seehund
from _werkbank import gedreht

NAME = "fischpendel"
TITEL = "Der Pinguin schaukelt zum Fisch"
MODELL = "Opus 5.6"

HIMMEL, EIS, EIS_H, EIS_D = (48, 100, 200), (130, 196, 246), (236, 248, 255), (84, 146, 220)
RAND = 8                                                # Zeile der Ränder
LINKS, RECHTS, MITTE = 17, 52, 34.5                     # hier beginnt die Rinne, hier endet sie
START, T = 26, 25                                       # Abstoß, Bilder je halbem Schwung
SCHNAPP = START + 3 * T                                 # beim zweiten Mal drüben
HEIM = START + 4 * T
FROH, ENDE = 172, 254


def boden(x):
    """Zeile der Eisoberfläche in Spalte x."""
    if x <= LINKS or x >= RECHTS:
        return RAND
    p = abs(x - MITTE) / (RECHTS - MITTE)
    return RAND + 6.4 * (1 - p ** 2.4)


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, HIMMEL)
        for x in range(64):
            y = round(boden(x))
            b.rechteck(x, y, 1, 16 - y, EIS)
            b.setze(x, y, EIS_H)
        b.rechteck(0, 15, 64, 1, EIS_D)


def ort(f):
    """Spalte des Rutschenden: er pendelt zwischen den Umkehrpunkten, links ist negativ."""
    a = (-17.0, 7.0, -14.0, 9.5, -17.5)
    u = min(3.999, max(0, (f - START) / T))
    k = int(u)
    p = 0.5 - 0.5 * math.cos(math.pi * (u - k))
    return MITTE + a[k] + (a[k + 1] - a[k]) * p


def extra(bild, f, leer):
    froh = f >= FROH
    hat = f >= SCHNAPP - 2
    # das Kind sitzt am Rand
    kleinpinguin(bild, 3, RAND - 1 - (huepft(f, 1, 7) if froh else 1 if f < START and (f // 6) % 2 else 0), f, froh=froh)
    # der Seehund mit dem Fisch: beim zweiten Mal streckt er sich
    reckt = 3 * weich(f, SCHNAPP - 20, SCHNAPP - 10) * (1 - weich(f, SCHNAPP + 6, SCHNAPP + 18))
    seehund(bild, 58, RAND - 1, f, froh=f >= SCHNAPP + 14, weit=reckt)
    if f < SCHNAPP - 9:
        fisch(bild, 51 - reckt, 4)
    # der große Pinguin
    if f < START - 6:
        pinguin(bild, 13, RAND - 1, f)
    elif f < HEIM + 4:
        x = ort(f)
        if f < START:                                   # er legt sich auf den Bauch
            x = 14 + 3.5 * weich(f, START - 6, START)
        steig = math.atan2(boden(x + 3) - boden(x - 3), 6)
        x0, y0 = x + 2.6 * math.sin(steig), boden(x) - 2.6 * math.cos(steig)
        gedreht(bild, x0, y0, BAUCHPINGU, BPF, steig)
        fx, fy = x0 + 7 * math.cos(steig) + 1.5 * math.sin(steig), y0 + 7 * math.sin(steig) - 1.5 * math.cos(steig)
        if hat:                                         # der Fisch quer im Schnabel
            fisch(bild, fx, fy)
        elif f >= SCHNAPP - 9:                          # der Seehund lässt ihn fallen
            q = (f - SCHNAPP + 9) / 8
            fisch(bild, 48 + (fx - 48) * q, 4 + (fy - 4) * q * q)
        v = abs(ort(f + 1) - ort(f))
        if v > 1.2:                                     # Fahrtwind
            s = -1 if ort(f + 1) > ort(f) else 1
            for k in range(3):
                bild.setze(x0 + s * (8 + 2 * k) * math.cos(steig), y0 + s * (8 + 2 * k) * math.sin(steig) - k % 2, EIS_H)
    else:
        pinguin(bild, 15, RAND - 1, f, links=True, froh=froh)
        weg = max(0, (f - HEIM - 20) // 5)              # so viel hat das Kind schon verspeist
        if weg < 6:
            fisch(Ausschnitt(bild, 6, 0, 13, 9), 9 - weg, 4)
    if froh:
        herz(bild, 24, 1 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)
