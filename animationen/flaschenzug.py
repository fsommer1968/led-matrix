"""Der Wichtel hält ein großes Paket am Seil unter der Decke, doch es ist schwerer als er, es saust hinunter und er saust hinauf, da geht unten der Boden auf, und er saust wieder hinunter und die leere Schachtel hinauf. Zwei Teddys sitzen da, vor Freude lässt er das Seil los und läuft hin, und die Schachtel fällt ihm über den Kopf."""
from szene import szene
from _beiwerk import ausruf
from _buehne import huepft
from _figurinen import WICHTEL, WICHTELF, wichtel
from _form import mal
from _gestalten import maus
from _manege import funkeln, note
from _raffen import gerafft
from _stell import zimmer, zu
from _werkbank import wichtelsitzt

NAME = "flaschenzug"
TITEL = "Rauf und runter am Seil"
MODELL = "Opus 5.6"

WAND = (40, 62, 150)
SEIL, BALKEN, ROLLE = (255, 226, 150), (200, 124, 74), (220, 226, 245)
PAKET, PAKET_H, BAND, INNEN = (230, 50, 80), (255, 120, 140), (255, 220, 80), (110, 20, 60)
TEDDY = ["bb..bb", "bbbbbb", "bkbbkb", "bbnnbb", ".bnnb.", "bb..bb"]
TF = {"b": (222, 146, 78), "n": (255, 224, 176), "k": (24, 14, 34)}
PX, WX = 20, 40                                         # Paket und Wichtel am Seil
RUTSCHT, UNTEN, HOCH, LANDET, SIEHT, LOS, DA, FAELLT, SITZT, ENDE = 34, 44, 72, 82, 92, 100, 122, 138, 145, 254


def fall(f, a, b):
    """0 bis 1, immer schneller."""
    p = min(1, max(0, (f - a) / (b - a)))
    return p * p


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND)
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 1, BALKEN)
        for x in (PX, WX):
            b.rechteck(x - 1, 1, 3, 1, ROLLE)


def schachtel(b, x, oben, leer=False):
    x, oben = round(x), round(oben)
    b.rechteck(x - 5, oben, 11, 7, PAKET)
    b.rechteck(x - 5, oben, 11, 1, PAKET_H)
    b.rechteck(x, oben, 1, 7, BAND)
    b.rechteck(x - 5, oben + 3, 11, 1, BAND)
    if leer:
        b.rechteck(x - 4, oben + 6, 9, 1, INNEN)


def haengt(b, x, y, f, blick_zu=False, schreck=False):
    """Der Wichtel hält sich mit beiden Händen am Seil fest."""
    z = list(WICHTEL)
    z[5], z[6], z[7] = "h.ww.h", "gg..gg"[:6], ".gggg."
    z[6] = "ggwwgg"
    if blick_zu:
        z[3] = ".hhhh."
    if schreck:
        z[4] = ".hkkh."
    mal(b, x, y, z, WICHTELF, True)


def extra(bild, f, leer):
    # Höhe des Pakets (oben 1, unten 7) und des Wichtels (Füße 13, oben 8)
    if f < UNTEN:
        p = fall(f, RUTSCHT, UNTEN)
    elif f < HOCH:
        p = 1
    elif f < FAELLT:
        p = 1 - fall(f, HOCH, LANDET)
    else:
        p = 0
    oben = 1 + 6 * p
    wy = 13 - 5 * p
    if f < RUTSCHT and f > 14:
        wy -= (f // 3) % 2                              # er strampelt schon
    # die Teddys sitzen da, wo das Paket stand
    if f >= HOCH:
        w = min(1, max(0, (f - LANDET) / 16))           # und hopsen nach links zur Seite
        for k, (x0, x1) in enumerate(((PX - 3, 4), (PX + 4, 11))):
            y = 13 - (huepft(f + 4 * k, 1, 9) if f > SITZT + 10 else huepft(f, 2, 8) if 0 < w < 1 else 0)
            mal(bild, x0 + (x1 - x0) * w, y, TEDDY, TF)
    # Seil
    if f < LOS:
        bild.rechteck(PX, 1, WX - PX + 1, 1, SEIL)
        for x in (PX, WX):
            bild.rechteck(x - 1, 1, 1, 1, ROLLE)
            bild.rechteck(x + 1, 1, 1, 1, ROLLE)
        bild.rechteck(PX, 1, 1, max(0, round(oben) - 1), SEIL)
        bild.rechteck(WX, 1, 1, max(1, round(wy) - 7), SEIL)
    elif f < FAELLT:                                    # das lose Ende rutscht langsam hoch
        bild.rechteck(PX, 1, WX - PX + 1, 1, SEIL)
        bild.rechteck(PX, 1, 1, 1, SEIL)
        bild.rechteck(WX, 1, 1, max(1, 9 - (f - LOS) // 4), SEIL)
    # der Wichtel
    if f < LOS:
        haengt(bild, WX + 0.5, wy, f, blick_zu=zu(f, 50, 20), schreck=RUTSCHT <= f < LANDET)
    elif f < DA:
        wichtel(bild, WX + 0.5 - (WX - PX) * (f - LOS) / (DA - LOS), 13, f, links=True, geht=True, froh=True)
    elif f < SITZT:
        wichtelsitzt(bild, PX + 0.5, 13, f, links=True, froh=True)
    # die Schachtel
    if f < FAELLT:
        z = (f // 2) % 2 if UNTEN + 6 < f < HOCH else 0
        schachtel(bild, PX + z, oben, leer=f >= HOCH)
    elif f < SITZT:
        schachtel(bild, PX, 1 + 4 * fall(f, FAELLT, SITZT), leer=True)
    else:                                               # sie steckt über ihm, nur Beine und Augen schauen heraus
        u = f - SITZT
        dx = 0 if u < 30 else (u // 12) % 2 * 3
        for q in (-2, 2):
            bild.rechteck(PX + dx + q - (1 if q > 0 else 0), 12, 2, 2 if (f // 6 + q) % 2 or u < 30 else 1, WICHTELF["d"])
        schachtel(bild, PX + dx, 5)
        if u > 12 and not zu(f, 40, 6):                 # zwei Gucklöcher
            for q in (-3, 2):
                bild.rechteck(PX + dx + q, 6, 2, 2, (255, 255, 255))
                bild.setze(PX + dx + q + (f // 16) % 2, 7, (24, 14, 34))
        elif u > 12:
            for q in (-3, 2):
                bild.rechteck(PX + dx + q, 7, 2, 1, INNEN)
        if u < 14:
            funkeln(bild, f, PX, 3, (255, 240, 150), 8)
    if UNTEN <= f < UNTEN + 8:                          # es staubt
        for q in (-1, 1):
            bild.rechteck(PX + q * (6 + (f - UNTEN) // 2), 13, 2, 1, (220, 226, 245))
    if UNTEN + 4 <= f < HOCH:
        ausruf(bild, WX + 6, 1)
    # die Maus schaut zu
    lacht = f > SITZT + 4
    maus(bild, 57, 13 - (huepft(f, 2, 8) if lacht else 0), f, links=True)
    if lacht and (f // 18) % 2:
        note(bild, 50, 3 + (f // 6) % 2, (255, 235, 120))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
