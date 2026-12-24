"""Das kleine Haus der Maus steht ganz allein im Schnee, und an der Tür hängt ein großer Kranz. Sie dreht daran wie an einem Lenkrad, da fährt das ganze Haus los, an allen Tannen vorbei, bis es neben dem Haus des Bären steht, und nun sind sie Nachbarn."""
import math

from szene import szene
from _beiwerk import BAER, BAERF
from _buehne import scheibe, weich
from _form import mal
from _gestalten import huepft, maus
from _raffen import gerafft
from _raritaeten import ring
from _setzkasten import FERNE, herzchen, nacht, tanne
from _truhe import Ausschnitt

NAME = "kranzlenkrad"
TITEL = "Das Haus fährt los"
MODELL = "Opus 5.6"

HX = 8                                                  # linke Kante des Hauses auf dem Bild
WEG = 135
BAEUME = (60, 74, 98, 112, 140)
NACHBAR = 174                                           # hier wohnt der Bär
DREHT, LOS, HALT, DA, ENDE = 44, 62, 176, 190, 254
HAUS = ((255, 206, 120), (228, 60, 70))
BAERHAUS = ((130, 190, 255), (90, 90, 210))


def hinten(bild, f, leer):
    nacht(bild, leer, ((5, 2), (30, 1), (45, 4), (58, 2)))


def haus(b, x, y, farben, licht=True):
    """Kleines Haus, 22 breit; y = unterste Zeile der Wand, das Dach reicht bis y - 10, der Schornstein bis y - 11."""
    wand, dach = farben
    b.rechteck(x + 16, y - 11, 3, 4, (196, 120, 100))
    b.rechteck(x, y - 6, 22, 7, wand)
    for k in range(4):
        b.rechteck(x - 2 + 3 * k, y - 7 - k, 26 - 6 * k, 1, dach if k < 3 else (244, 248, 255))
        b.rechteck(x - 2 + 3 * k, y - 7 - k, 3, 1, (244, 248, 255))
        b.rechteck(x + 21 - 3 * k, y - 7 - k, 3, 1, (244, 248, 255))
    if licht:
        b.rechteck(x + 2, y - 5, 7, 5, (150, 84, 70))
        b.rechteck(x + 3, y - 4, 5, 3, (255, 244, 170))


def kranz(b, x, y, w):
    """Türkranz mit roter Schleife, um den Winkel w gedreht."""
    ring(b, x, y, 3, 3, (0, 150, 70), 1.6)
    for k in range(4):
        a = w + k * math.pi / 2 + 0.8
        b.setze(x + 2.6 * math.cos(a), y + 2.6 * math.sin(a), (255, 226, 90))
    for d in (-0.35, 0, 0.35):
        for r in (2.4, 3.3):
            b.setze(x + r * math.sin(w + d), y - r * math.cos(w + d), (255, 40, 60))


def extra(bild, f, leer):
    q = min(1, max(0, (f - LOS) / (HALT - LOS)))
    s = WEG * (0.4 * q + 0.6 * q * q * (3 - 2 * q))
    faehrt = 0 < q < 1
    for x in BAEUME:
        if -6 < x - s < 70:
            tanne(bild, x - s, 13, FERNE, False)
    nx = round(NACHBAR - s)
    if nx < 66:
        haus(bild, nx, 13, BAERHAUS, False)
        bild.rechteck(nx + 4, 7, 14, 6, (90, 70, 150))
        bild.rechteck(nx + 5, 8, 12, 5, (255, 244, 170))
        z = list(BAER)
        froh = f >= DA
        if froh and (f // 9) % 2 or f % 50 < 3:
            z[2] = "bbnbbbbnbb"
        if froh:
            z[5] = ".bbbkkbbb."
        mal(Ausschnitt(bild, nx + 5, 8, nx + 16, 12), nx + 11, 18, z, BAERF)
    # das Haus der Maus: hebt sich, bekommt Räder und rollt
    auf = round(2 * (weich(f, LOS - 12, LOS) - weich(f, HALT, HALT + 12)))
    y = 13 - auf
    haus(bild, HX, y, HAUS)
    bild.rechteck(HX + 11, y - 6, 9, 7, (70, 120, 230))
    bild.rechteck(HX + 20, y, 12, 1, (206, 128, 76))    # Trittbrett vor der Tür
    w = 0
    if f >= DREHT:
        w = 1.4 * math.sin((min(f, LOS) - DREHT) * 0.35)
    if f >= LOS:
        w = 1.4 * math.sin((LOS - DREHT) * 0.35) + 1.7 * math.sin((f - LOS) * 0.13) * (1 - weich(f, HALT - 4, HALT + 8)) + 0.2 * weich(f, HALT, HALT + 8)
    kranz(bild, HX + 15, y - 3, w)
    froh = f >= DA
    mx = 70 - (70 - HX - 24) * weich(f, 0, DREHT - 8)
    my = y - 1 if mx < HX + 33 else 13
    maus(bild, mx + (1 if DREHT <= f < HALT and (f // 5) % 2 else 0), my - (huepft(f, 2, 10) if froh else 0), f, links=not froh, zu_=froh and (f // 10) % 2 == 0)
    if auf:                                             # richtige Räder, die sich drehen
        for x in (HX + 4, HX + 26):
            scheibe(bild, x, 12, 2.3, (140, 128, 236))
            bild.rechteck(x - 1, 11, 3, 3, (250, 240, 214))
            dx, dy = ((0, -1), (1, -1), (1, 0), (1, 1), (0, 1), (-1, 1), (-1, 0), (-1, -1))[int(s / 1.6) % 8]
            bild.setze(x + dx, 12 + dy, (90, 60, 140))
    if DREHT <= f < HALT:                               # ihre Pfoten am Kranz
        bild.setze(HX + 19, y - 2, (255, 150, 180))
        bild.setze(HX + 19, y - 4, (255, 150, 180))
    if f >= DA + 10:
        herzchen(bild, 36, 2 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 185)
