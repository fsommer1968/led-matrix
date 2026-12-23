"""Die kleine Lok dampft durch die Stube, doch vor ihr hören die Schienen auf. Da legt die Maus vorn auf der Lok blitzschnell eine Zuckerstange nach der anderen vor die Räder, immer im allerletzten Augenblick, bis die Lok am Christbaum ankommt und alle Lichter angehen."""
import math

from szene import szene
from _beiwerk import ausruf, herz
from _gestalten import MAUS, MF
from _form import mal
from _naehkaestchen import dampf, lok
from _raffen import gerafft
from _stell import zu, zimmer
from _zutaten import lichterbaum

NAME = "zuckergleis"
TITEL = "Schienen aus Zuckerstangen"
MODELL = "Opus 5.6"

WAND = (70, 60, 150)
X0, VORN = 12, 33                                       # linke Spalte der Lok, Platz der Maus
SCHIENE_ENDE, TEIL = 62, 8                               # hier (Bühnenspalte) hören die Schienen auf
AB, AN, WEITE, ENDE = 14, 206, 128, 254
BAUM = 52 + WEITE


def gefahren(f):
    """Gefahrene Spalten: kurz anfahren, gleichmäßig rollen, sanft halten."""
    if f <= AB:
        return 0
    if f >= AN:
        return WEITE
    p = (f - AB) / (AN - AB)
    a = 0.08
    if p < a:
        q = p * p / (2 * a)
    elif p > 1 - a:
        q = 1 - a - (1 - p) ** 2 / (2 * a)
    else:
        q = p - a / 2
    return WEITE * q / (1 - a)


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, (206, 128, 76), (134, 80, 60))


def stange(b, x, y):
    for k in range(TEIL):
        b.setze(x + k, y, (255, 60, 80) if (k // 2) % 2 == 0 else (255, 255, 255))


def extra(bild, f, leer):
    s = gefahren(f)
    # die Streifen der Tapete ziehen vorbei
    for k in range(12):
        x = round(6 + 18 * k - s)
        if -2 < x < 64:
            bild.rechteck(x, 0, 2, 13, (88, 76, 176))
    lichterbaum(bild, round(BAUM - s), 2, 12, f, an=f >= AN + 6, hell=f >= AN + 6)
    # Schienen und die gelegten Zuckerstangen
    for px in range(64):
        w = px + s
        if w < SCHIENE_ENDE:
            bild.setze(px, 13, (196, 206, 240))
            if int(w) % 4 == 0:
                bild.setze(px, 14, (110, 66, 60))
    wurf = 0
    for k in range(int((WEITE + 40 - SCHIENE_ENDE) / TEIL) + 2):
        w = SCHIENE_ENDE + TEIL * k
        if w > BAUM - 12:
            break
        frei = w - s - (X0 + 18)                       # so weit ist die Lok noch von der Lücke weg
        if frei <= 6:
            q = min(1, (6 - frei) / 4.5)               # sie fliegt von den Pfoten auf den Boden
            zx, zy = w - s, 13
            sx, sy = VORN + 4, 9
            if q < 1:
                wurf = 1
            stange(bild, round(sx + (zx - sx) * q), round(sy + (zy - sy) * q - 1.5 * math.sin(q * math.pi)))
    # Tender mit Zuckerstangen, Lok und Maus
    faehrt = AB < f < AN
    for k, x in enumerate((9, 6, 3)):
        if s > WEITE * (0.4 + 0.3 * k):                 # der Vorrat wird kleiner
            continue
        for dy in range(5):
            bild.setze(x, 9 - dy, (255, 60, 80) if (dy + k) % 3 == 0 else (255, 255, 255))
        bild.setze(x + 1, 5, (255, 60, 80))
    bild.rechteck(1, 9, 10, 2, (90, 130, 250))
    bild.rechteck(1, 9, 10, 1, (150, 184, 255))
    for x in (3, 8):
        bild.rechteck(x - 1, 11, 3, 2, (255, 170, 60))
        bild.setze(x, 11 + (f // 3 % 2 if faehrt else 0), (150, 60, 50))
    lok(bild, X0, 12, f, faehrt)
    bild.rechteck(X0 + 16, 10, 7, 1, (240, 60, 70))
    if faehrt or f >= AN:
        dampf(bild, X0 + 9, 1.6, f if faehrt else f // 2, n=3, weht=-0.7 if faehrt else -0.25)
    z = list(MAUS)
    froh = f >= AN + 10
    if zu(f, 44) or froh and (f // 9) % 2:
        z[2] = z[2].replace("k", "b")
    huepf = round(1.4 * abs(math.sin(f * 0.3))) if froh else 0
    mal(bild, VORN + wurf, 9 - huepf, z, MF)
    if AB + 14 <= f < AB + 40:
        ausruf(bild, VORN + 2, 0)
    if froh:
        herz(bild, 41, 1 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 180)
