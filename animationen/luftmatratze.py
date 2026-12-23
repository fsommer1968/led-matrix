"""Der kleine Bär liegt mit Sonnenbrille auf der Luftmatratze mitten im Schnee, da zieht die Maus am Stöpsel. Es pfeift, und die Luftmatratze saust mit ihm im Zickzack über den Himmel, bis sie leer ist und er weich im Schneehaufen landet, und die Maus pustet die Matratze schon wieder auf, denn jetzt will sie auch."""
import math

from szene import szene
from _beiwerk import ausruf
from _buehne import draussen, scheibe, weich
from _gestalten import MAUS, MF, maus
from _raffen import gerafft
from _sammelkiste import huegel
from _sammelsurium import BAERCHEN, BCF
from _stell import weg
from _truhe import Ausschnitt
from _form import mal
from _werkbank import gedreht
from _wunderkiste import spritzer

NAME = "luftmatratze"
TITEL = "Der Stöpsel der Luftmatratze"
MODELL = "Opus 5.6"

HIMMEL = (70, 140, 226)
BAER = [".b...b........", "bbbbbbb.......", "bsssssbbbbbb..", "bbnknbbbbbbbbb", ".bbbbbbbbbbbbb"]
FARBEN = {"b": (190, 114, 54), "n": (245, 208, 155), "s": (24, 14, 44), "k": (24, 14, 44), "w": (255, 255, 255), "r": (240, 60, 80)}
MATTE = ["wwrrrwwwrrrwwwrrrw", "wwrrrwwwrrrwwwrrrw", ".wrrrwwwrrrwwwrrr."]
KOMMT, ZIEHT, LOS, FALL, PLUMPS, KOPF, PUMPE, VOLL, ENDE = 26, 58, 68, 146, 156, 166, 178, 222, 254
STARTX, HAUFEN = 15, 50


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL)


def bahn(f):
    """Ort der Luftmatratze im Flug: saust nach links los, dann in Schleifen hin und her."""
    u = (f - LOS) / (FALL - LOS)
    w = 2 * math.pi * 1.62 * u + 0.4
    x = 32 + 21 * math.cos(w + 2.2) * (0.86 + 0.14 * u)
    y = 4.2 + 0.9 * math.sin(2.6 * w + 0.6)
    p = min(1, u * 8)
    return STARTX + (x - STARTX) * p, 10 + (y - 10) * p


def matte(dick):
    """Zeilen der Matratze; dick = 3 (prall) bis 1 (leer)."""
    return MATTE[:max(1, round(dick))]


def paar(dick, mit_baer=True):
    z = [r.center(18, ".") for r in BAER] if mit_baer else []
    return z + matte(dick)


def gekippt(b, x, y, zeilen, winkel, links):
    """Figur um ihre Mitte gedreht, nach links oder gespiegelt nach rechts unterwegs."""
    gedreht(b, x, y, zeilen, FARBEN, winkel, links)


def extra(bild, f, leer):
    huegel(bild, HAUFEN - 10, HAUFEN + 10, 4.4, (250, 252, 255), (255, 255, 255), 13)
    # Matratze mit Bär
    if f < LOS:
        z = paar(3)
        mal(bild, STARTX, 13, z, FARBEN)
        if f % 40 < 26 and f < ZIEHT:                   # er pfeift ein Liedchen
            u = f % 40
            nx, ny = 2 + u // 9, 5 - u // 7
            bild.rechteck(nx + 1, ny, 1, 3, (255, 240, 130))
            bild.setze(nx + 2, ny, (255, 240, 130))
            bild.setze(nx, ny + 2, (255, 240, 130))
    elif f < FALL:
        x, y = bahn(f)
        x2, y2 = bahn(f + 0.6)
        rechts = x2 > x
        winkel = math.atan2(y2 - y, abs(x2 - x) + 0.4) * (1 if rechts else -1)
        winkel = max(-0.24, min(0.24, winkel))
        dick = 3 - 2 * weich(f, LOS + 20, FALL)
        for k in range(1, 7):                           # die Luft pfeift hinten heraus
            if f - 1.3 * k > LOS:
                px, py = bahn(f - 1.3 * k)
                s = -1 if rechts else 1
                scheibe(bild, px + s * (8 + k * 0.7), py + 2 + (k % 2), 0.4 if k > 3 else 1, (255, 255, 255))
        gekippt(bild, x, y, paar(dick), winkel, rechts)
    elif f < PLUMPS:                                    # leer: er fällt in den Schneehaufen
        p = (f - FALL) / (PLUMPS - FALL)
        x, y = bahn(FALL)
        gekippt(Ausschnitt(bild, 0, 0, 63, 11), x + (HAUFEN - x) * p, y + (13 - y) * p * p, [r.center(18, ".") for r in BAER], 0.6 * p, False)
        mal(bild, x - 6 * p, y + 3 + (13 - y - 3) * p, matte(1), FARBEN)
    if PLUMPS <= f < PLUMPS + 16:
        for q in (-5, 5):
            spritzer(bild, HAUFEN + q, 9, f - PLUMPS, (255, 255, 255), 6, 2.6)
    # sein Kopf schaut heraus
    if f >= KOPF:
        z = list(BAERCHEN)[:5]
        z[2] = "bsssssb"
        if (f // 10) % 3 == 0:
            z[3] = "bbnknbb"
        y = 13 - 7 * weich(f, KOPF, KOPF + 8)
        mal(Ausschnitt(bild, 0, 0, 63, 9), HAUFEN + 0.5, y + 3, z, {**BCF, "s": (24, 14, 44)})
        huegel(bild, HAUFEN - 10, HAUFEN + 10, 4.4, (250, 252, 255), (255, 255, 255), 13)
        mal(Ausschnitt(bild, 0, 0, 63, 9), HAUFEN + 0.5, y + 3, z, {**BCF, "s": (24, 14, 44)})
    # die leere Matratze liegt im Schnee und wird wieder aufgepumpt
    if f >= PLUMPS:
        x0, _ = bahn(FALL)
        x = x0 - 6 + (22 - x0 + 6) * weich(f, PLUMPS, PLUMPS + 14)
        mal(bild, x, 13, matte(1 + 2 * weich(f, PUMPE + 6, VOLL)), FARBEN)
    # die Maus
    if f < LOS:
        mx, laeuft, _ = weg(f, ((0, 70), (KOMMT, 70), (ZIEHT - 8, 29), (300, 29)))
        ruck = (f // 2) % 2 if ZIEHT - 6 <= f < LOS else 0
        maus(bild, mx + ruck, 13 - ((f // 3) % 2 if laeuft else 0), f, links=True)
        if f >= ZIEHT + 5:                              # plopp
            bild.rechteck(25, 9, 2, 2, (60, 40, 110))
    elif f < FALL + 4:                                  # sie duckt sich in den Schnee
        maus(Ausschnitt(bild, 0, 0, 63, 13), 31, 13 + 2.4 * weich(f, LOS, LOS + 5), f, links=bahn(f)[0] < 31)
    elif f < PUMPE:
        mx, laeuft, links = weg(f, ((LOS, 29), (LOS + 6, 31), (PLUMPS + 6, 31), (PUMPE - 2, 9), (300, 9)))
        maus(bild, mx, 13, f, links=links)
    elif f < VOLL + 2:                                  # sie pustet sie selbst wieder auf
        u = (f - PUMPE) % 11
        pustet = u > 4
        mal(bild, 9 + (1 if pustet else 0), 13, MAUS, {**MF, "b": (244, 160, 160) if pustet else MF["b"]})
        if pustet:                                      # dicke Backen
            bild.rechteck(11, 11, 2, 2, (244, 160, 160))
    else:
        p = min(1, (f - VOLL - 2) / 8)
        x, y = round(9 + 13 * p), round(13 - 3 * p - 3 * math.sin(math.pi * p))
        maus(bild, x, y, f)
        if p == 1:                                      # auch sie hat eine Sonnenbrille
            bild.rechteck(x, y - 2, 3, 1, (24, 14, 44))
    if ZIEHT + 5 <= f < LOS:
        ausruf(bild, 31, 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 210)
