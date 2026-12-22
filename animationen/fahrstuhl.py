"""Der Weihnachtsmann mag nicht mehr klettern und nimmt den Fahrstuhl, die Tür geht auf, und dahinter liegt ein Strand mit Palme, beim zweiten Mal schaut ihn ein dicker Fisch aus dem Meer an. Erst beim dritten Mal leuchtet dahinter der Christbaum, und er geht zufrieden hinein."""
import math

from szene import szene
from _beiwerk import ausruf, frage, herz
from _buehne import huepft, weich
from _figurinen import paket
from _form import mal, tannenbaum
from _gestalten import maus
from _raffen import gerafft
from _requisiten import santa
from _stell import zimmer, zu

NAME = "fahrstuhl"
TITEL = "Der Fahrstuhl des Weihnachtsmanns"
MODELL = "Opus 5.6"

WAND, STAHL, STAHL_H, STAHL_D, GOLD = (74, 34, 84), (150, 164, 206), (206, 216, 244), (92, 104, 156), (255, 205, 70)
L, R = 23, 60                                           # erste und letzte Spalte hinter der Tür
SX = 10
# (Tür geht auf, Tür geht zu)
TUER = ((34, 78), (96, 136), (154, 999))
DRUECKT, HINEIN, DRIN, ENDE = (22, 84, 142), 176, 204, 254


def offen(f):
    """(Stockwerk, 0 bis 1 geöffnet)"""
    for n, (a, z) in enumerate(TUER):
        if f < z + 10:
            return n, weich(f, a, a + 12) - weich(f, z, z + 10)
    return 2, 1


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, boden=(196, 120, 66), dunkel=(116, 62, 40))
    aufzug(leer, 0, 0, 0)


def strand(b, f):
    b.rechteck(L, 2, R - L + 1, 7, (120, 205, 255))
    b.rechteck(L, 7, R - L + 1, 3, (30, 130, 230))
    b.rechteck(L, 10, R - L + 1, 4, (250, 220, 140))
    b.rechteck(51, 2, 4, 3, (255, 235, 90))             # Sonne
    for k in range(4):
        b.setze(L + 3 + 10 * k + (f // 8) % 3, 8, (220, 245, 255))
    for k in range(7):                                  # Palme
        b.rechteck(35 + (k // 3), 12 - k, 2, 1, (170, 104, 50))
    for dx, dy in ((-5, 1), (-4, 0), (-3, 0), (-2, 0), (-1, 0), (0, 0), (1, 0), (2, 0), (3, 0), (4, 0), (5, 0), (6, 1), (-3, 2), (-2, 1), (3, 1), (4, 2), (-1, -1), (0, -1), (1, -1), (2, -1)):
        b.setze(37 + dx, 5 + dy, (40, 190, 80))
    b.rechteck(36, 6, 2, 1, (120, 70, 30))
    b.rechteck(50, 11, 5, 1, (255, 90, 110))            # Handtuch
    b.rechteck(52, 11, 1, 1, (255, 255, 255))


FISCH = ["......oooo.....", "...ooooooooo..o", "..owwoooooooo.o", ".oowkoooooooooo", "ooooooooowooooo", "rrooooooowwoooo", "ooooooooowooo.o", ".ooooooooooo..o", "...ooooooo.....", ".....oo.oo....."]


def meer(b, f):
    b.rechteck(L, 2, R - L + 1, 12, (20, 80, 190))
    b.rechteck(L, 12, R - L + 1, 2, (220, 190, 120))
    for x in (27, 57):
        for k in range(6):
            b.setze(x + round(math.sin(f * 0.08 + k * 0.8)), 11 - k, (60, 210, 130))
    z = list(FISCH)
    if zu(f, 22, 8):
        z[2], z[3] = "..ooooooooooo.o", ".ookkoooooooooo"
    mal(b, 43 + round(math.sin(f * 0.09)), 11, z, {"o": (255, 140, 50), "w": (255, 250, 235), "k": (20, 14, 40), "r": (255, 90, 110)})
    for k in range(3):
        u = (f + 9 * k) % 27
        b.setze(33 - k, 9 - u // 4 + 2, (180, 225, 255))


def stube(b, f):
    b.rechteck(L, 2, R - L + 1, 11, (150, 40, 60))
    b.rechteck(L, 13, R - L + 1, 1, (206, 130, 70))
    tannenbaum(b, 51, 3, 12)
    b.rechteck(50, 2, 3, 2, (255, 230, 90))
    for n, (x, y) in enumerate(((50, 6), (53, 8), (48, 9), (55, 11), (50, 11))):
        b.rechteck(x, y, 2, 1, ((255, 70, 90), (255, 220, 80), (110, 190, 255))[(n + f // 12) % 3])
    paket(b, 41, 12, 5, 4, (90, 160, 255), (255, 240, 160))


def aufzug(b, f, stock, auf):
    b.rechteck(L - 2, 0, R - L + 5, 14, GOLD)
    b.rechteck(L - 1, 1, R - L + 3, 13, STAHL_D)
    if auf > 0:
        (strand, meer, stube)[stock](b, f)
    halb = (R - L + 1) // 2
    breit = round(halb * (1 - auf))
    if breit:                                           # die beiden Türhälften
        for x0, innen in ((L, L + breit - 1), (R - breit + 1, R - breit + 1)):
            b.rechteck(x0, 2, breit, 12, STAHL)
            b.rechteck(innen, 2, 1, 12, STAHL_H)
    for n in range(3):                                  # drei Lämpchen: so weit ist er gefahren
        an = f >= DRUECKT[n] and (n == stock if n == 2 or f < DRUECKT[n + 1] else False)
        b.rechteck(L + 11 + 6 * n, 0, 3, 1, (255, 60, 70) if an else (120, 80, 30))


def extra(bild, f, leer):
    stock, auf = offen(f)
    aufzug(bild, f, stock, auf)
    # Knopf neben der Tür
    drueckt = any(t <= f < t + 6 for t in DRUECKT)
    bild.rechteck(18, 6, 2, 3, (230, 235, 250))
    bild.rechteck(18, 7, 2, 1, (120, 255, 130) if drueckt else (230, 50, 60))
    faehrt = any(t + 6 <= f < a for t, (a, _) in zip(DRUECKT, TUER))
    # der Weihnachtsmann
    if f < 18:
        x = -6 + (SX + 6) * f / 18
    elif f < HINEIN:
        x = SX
        if 98 <= f < TUER[1][1]:                        # weicht vor dem Fisch zurück
            x = SX - 3 * weich(f, 104, 110)
    else:
        x = SX + 20 * weich(f, HINEIN, DRIN)
    schuettelt = 56 <= f < 76 or 118 <= f < 134         # nein, hier nicht
    links = schuettelt and (f // 5) % 2 == 0
    froh = f >= 166
    y = 13 - (huepft(f, 1, 7) if froh and f < HINEIN or f > DRIN + 6 else 0)
    santa(bild, x, y, f, links=links, geht=f < 18 or HINEIN <= f < DRIN, froh=froh)
    if drueckt:                                         # der Handschuh am Knopf
        bild.rechteck(14, 8, 4, 1, (230, 35, 50))
        bild.setze(17, 8, (245, 200, 165))
    if 48 <= f < 56 or 76 <= f < 78:
        frage(bild, 16, 0)
    if 106 <= f < 118:
        ausruf(bild, 13, 0)
    if faehrt and (f // 3) % 2:                         # der Aufzug rumpelt
        bild.rechteck(L + (R - L) // 2, 2, 2, 12, STAHL_D)
    # drinnen freut sich die Maus
    if f >= 166:
        maus(bild, 37, 13 - huepft(f, 2, 9), f, links=True)
    if f >= DRIN + 8:
        herz(bild, 36, 3 - (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 232)
