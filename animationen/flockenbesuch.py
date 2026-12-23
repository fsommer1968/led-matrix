"""Eine kleine Schneeflocke will den Christbaum sehen und schwebt zum Fenster herein, doch in der warmen Stube wird sie kleiner und kleiner. Da fängt die Maus sie auf und trägt sie schnell wieder hinaus in die Kälte, und dort wächst sie wieder und lacht glücklich zum Fenster herein."""
import math

from szene import szene
from _beiwerk import ausruf, herz
from _buehne import weich
from _figurinen import bogen
from _gestalten import huepft, maus
from _raffen import gerafft
from _schmuckkasten import flockengesicht
from _stell import weg, zimmer
from _truhe import Ausschnitt
from _zutaten import lichterbaum

NAME = "flockenbesuch"
TITEL = "Die Schneeflocke besucht den Christbaum"
MODELL = "Opus 5.6"

WAND, BODEN, BODEN_D = (112, 44, 66), (206, 128, 76), (134, 80, 60)
NACHT = (16, 34, 104)
FX, FY = 9, 5                                           # Mitte des Fensters
HIN, SCHAUT, WARM, KLEIN, FAELLT, TRAEGT, WIRFT, WAECHST, ENDE = 22, 58, 84, 104, 122, 134, 160, 170, 254
PLATZ = 25                                              # hier schwebt sie vor dem Baum


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, BODEN, BODEN_D)


def fenster(b, f):
    b.rechteck(2, 0, 15, 12, (240, 220, 190))
    b.rechteck(3, 1, 13, 10, NACHT)
    for k in range(5):                                  # draußen schneit es
        y = (f * 0.2 + 3.1 * k) % 12
        b.setze(4 + (k * 5) % 12, 1 + y if y < 10 else -1, (200, 214, 250))
    b.rechteck(1, 11, 17, 1, (255, 240, 214))


def ofen(b, f):
    b.rechteck(55, 5, 9, 9, (90, 84, 150))
    b.rechteck(54, 4, 11, 1, (130, 124, 196))
    b.rechteck(57, 0, 3, 4, (90, 84, 150))
    b.rechteck(57, 7, 5, 5, (255, 130, 30))
    for k in range(3):
        h = 1 + (f // 4 + k) % 3
        b.rechteck(57 + 2 * k, 12 - h, 1, h, (255, 230, 90))


def extra(bild, f, leer):
    fenster(bild, f)
    ofen(bild, f)
    lichterbaum(bild, 45, 4, 12, f)
    innen = Ausschnitt(bild, 3, 1, 15, 10)              # nur im Fenster zu sehen
    # die Flocke
    if f < HIN:
        flockengesicht(innen, FX, FY - 9 * (1 - weich(f, 0, 16)), f)
    elif f < FAELLT:
        p = weich(f, HIN, SCHAUT)
        x, y = FX + (PLATZ - FX) * p, FY - 1 * p + 0.8 * math.sin(f / 7) * p
        gr = 3 if f < WARM else 2 if f < KLEIN else 1
        flockengesicht(bild, x, y, f, gr, bang=f >= WARM - 8, froh=SCHAUT < f < WARM - 8)
        if f >= WARM - 10:                              # sie schmilzt und tropft
            for k in range(2):
                u = (f + 7 * k) % 14
                if u < 9:
                    bild.setze(round(x) - 2 + 4 * k, y + 4 + u * 0.6, (150, 210, 255))
        if SCHAUT < f < WARM - 10:
            herz(bild, 33, 1 + (f // 9) % 2)
    # die Maus
    mx, laeuft, links = weg(f, ((0, 35), (WARM, 35), (WARM + 14, PLATZ), (TRAEGT, PLATZ), (WIRFT - 4, 20), (WIRFT + 200, 20)))
    froh = f >= WAECHST + 24
    maus(bild, mx, 13 - (huepft(f, 2, 12) if froh else (f // 3) % 2 if laeuft else 0), f, links=f >= TRAEGT or WARM <= f < WARM + 14 or f < 20)
    if WARM - 8 <= f < WARM + 6:
        ausruf(bild, 35, 3)
    if FAELLT <= f < TRAEGT:
        p = (f - FAELLT) / (TRAEGT - FAELLT)
        flockengesicht(bild, PLATZ - 6 * p, 3 + 3 * p, f, 1)
    elif TRAEGT <= f < WIRFT:
        flockengesicht(bild, mx - 6, 6 - (f // 3) % 2, f, 1)
    elif WIRFT <= f < WAECHST:
        x, y = bogen((f - WIRFT) / (WAECHST - WIRFT), 14, 7, FX, FY + 1, 0.5)
        flockengesicht(bild, x, y, f, 1)
    elif f >= WAECHST:
        gr = 1 if f < WAECHST + 8 else 2 if f < WAECHST + 16 else 3
        flockengesicht(innen, FX, FY + (1 if gr < 3 else 0.5 + 0.5 * math.sin(f / 7)), f, gr, froh=froh)
        if froh:
            herz(bild, 22, 3 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)
