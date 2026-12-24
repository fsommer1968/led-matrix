"""Figuren und Kniffe der sechzigsten Welle in hellen Farben: starr gedrehte Muster und Ziffern, sitzender kleiner Bär, winzige Maus für Kamerafahrten, Rentierkopf und Sonne von vorn, Himmel in Stufen, Wölkchen, Schneestaub und sanfte Wege mit Halten."""
import math

from _form import mal
from _sammelsurium import BAERCHEN, BCF
from _stell import mischen, zu

GELB = {"y": (255, 214, 60), "d": (142, 20, 48)}


def dreh(b, x, y, zeilen, farben, winkel):
    """Muster um seine Mitte (x, y) gedreht, im Uhrzeigersinn; bei geraden Breiten oder Höhen halbe Orte angeben (x = 12.5)."""
    hoch, breit = len(zeilen), max(map(len, zeilen))
    c, s = math.cos(winkel), math.sin(winkel)
    r = int(math.hypot(hoch, breit) / 2) + 2
    for py in range(math.floor(y) - r, math.floor(y) + r + 2):
        for px in range(math.floor(x) - r, math.floor(x) + r + 2):
            u, v = px - x, py - y
            ix = math.floor(c * u + s * v + (breit - 1) / 2 + 0.501)
            iy = math.floor(-s * u + c * v + (hoch - 1) / 2 + 0.501)
            if 0 <= iy < hoch and 0 <= ix < len(zeilen[iy]) and zeilen[iy][ix] != ".":
                b.setze(px, py, farben[zeilen[iy][ix]])


def baersitzt(b, x, y, f, zu_=False, froh=False, bang=False, farben=None, fuss=0):
    """Kleiner Bär im Sitzen von vorn, 9 breit und 6 hoch; fuss = so viele Zeilen baumeln die Füße tiefer."""
    z = list(BAERCHEN[:-1])
    if zu_ or zu(f, 50, 14) or froh and (f // 9) % 2:
        z[2] = "bobbbob" if zu_ or froh else "bbbbbbb"
    if bang:
        z[4] = ".bkkkb."
    fb = {**BCF, **(farben or {})}
    mal(b, x + 0.5, y, z, fb)
    x, y = round(x), round(y)
    if fuss:
        for s in (-2, 1):
            b.rechteck(x + s, y + 1, 2, fuss, fb["o"])
    else:
        b.rechteck(x - 4, y, 2, 1, fb["o"])
        b.rechteck(x + 3, y, 2, 1, fb["o"])


def mausklecks(b, x, y, schal=None):
    """Winzige Maus für den Blick aus der Ferne, 3 breit und 3 hoch, Mitte unten bei (x, y)."""
    x, y = round(x), round(y)
    b.setze(x - 1, y - 2, (255, 120, 160))
    b.setze(x + 1, y - 2, (255, 120, 160))
    b.rechteck(x - 1, y - 1, 3, 1, (196, 200, 226))
    b.rechteck(x - 1, y, 3, 1, schal or (196, 200, 226))


RENKOPF = ["ggg.g.....g.ggg", "..ggg.....ggg..", ".ebbbbbbbbbbbe.", "..eebwbbbwbee..", "....bkbbbkb....", "....bbbbbbb....", "...mmmmmmmmm...", "...mmmmmmmmm...", "...mmmmmmmmm...", "...mmmmmmmmm...", "....mmmmmmm...."]
RENKOPFF = {"g": (250, 226, 170), "b": (206, 132, 68), "e": (240, 190, 140), "w": (255, 255, 255), "k": (30, 16, 34), "m": (246, 208, 160), "l": (128, 70, 34)}


def schneestaub(b, x, y, u, weit=5, farbe=(238, 242, 255), dauer=12):
    """Beim Aufprall stiebt links und rechts ein wenig Schnee weg; u = Bilder seit dem Aufprall, weit = halbe Breite des Dings."""
    if 0 <= u < dauer:
        for s in (-1, 1):
            for k, (v, h) in enumerate(((0.35, 2.6), (0.6, 1.8), (0.22, 1.5))):
                yy = y - h * math.sin(math.pi * u / dauer)
                b.setze(x + s * (weit + 1 + v * u), yy, farbe)


def himmelsfarbe(stufen, p):
    """Farbe auf dem Weg durch die Liste stufen, p = 0 bis 1, in 12 groben Schritten."""
    p = round(min(1, max(0, p)) * 12) / 12 * (len(stufen) - 1)
    k = min(len(stufen) - 2, int(p))
    return mischen(stufen[k], stufen[k + 1], p - k)


def wegpunkt(f, punkte):
    """Wert auf einem Weg aus (Bild, Wert), an jedem Halt sanft anlaufend und auslaufend."""
    if f <= punkte[0][0]:
        return punkte[0][1]
    for (t0, a), (t1, b) in zip(punkte, punkte[1:]):
        if f < t1:
            p = (f - t0) / (t1 - t0)
            return a + (b - a) * p * p * (3 - 2 * p)
    return punkte[-1][1]


def puffchen(b, x, y, u, farbe=(236, 240, 255), weit=6, dauer=12):
    """Kleines Wölkchen: fünf Tupfer fliegen auseinander und werden kleiner; u = Bilder seit dem Puff."""
    if 0 <= u < dauer:
        for k in range(5):
            w = math.pi * k / 4
            r = 1.5 + weit * u / dauer
            px, py = round(x - r * math.cos(w)), round(y - 0.55 * r * math.sin(w))
            g = 2 if u < dauer * 0.6 else 1
            b.rechteck(px, py, g, g, farbe)


def sonnengesicht(b, x, y, f, zu_=False):
    """Runde Sonne mit ruhigem Gesicht und acht kurzen Strahlen, Mitte bei (x, y)."""
    from _buehne import scheibe
    x, y = round(x), round(y)
    for k in range(8):
        w = k * math.pi / 4
        r = 5 + (f // 10 + k) % 2 * 0.8
        b.setze(x + r * math.cos(w), y + r * math.sin(w), (255, 180, 40))
    scheibe(b, x, y, 3.2, (255, 214, 50))
    for s in (-1, 1):
        b.setze(x + s, y - 1 + zu_, (120, 50, 20))
    b.rechteck(x - 1, y + 1, 3, 1, (230, 90, 60))
