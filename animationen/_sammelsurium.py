"""Figuren und Kniffe der sechsundvierzigsten Welle in hellen Farben: kleiner Bär, Mond mit Gesicht, Hüte, Kreisblende und Laufhilfen."""
import math

from _buehne import scheibe
from _form import mal
from _stell import zu

BAERCHEN = [".b...b.", "bbbbbbb", "bkbbbkb", "bbnknbb", ".bbbbb.", ".booob.", ".bb.bb."]
BCF = {"b": (190, 114, 54), "o": (235, 180, 115), "n": (245, 208, 155), "k": (24, 14, 34)}
HUETE = {
    "pudel": (["..w..", ".rrr.", "rrrrr", "wwwww"], {"w": (255, 255, 255), "r": (240, 45, 60)}),
    "haube": (["..b..", ".bbb.", "bbbbb"], {"b": (255, 110, 190)}),
    "zylinder": (["hhh", "hhh", "ooo", "hhhhh"], {"h": (110, 60, 190), "o": (255, 200, 60)}),
    "krone": (["y.y.y", "yyyyy", "yryry"], {"y": (255, 215, 60), "r": (255, 80, 110)}),
    "party": (["..p..", "..y..", ".ppp.", ".yyy."], {"p": (255, 80, 160), "y": (255, 225, 90)}),
    "schlaf": (["..bb..", ".bybb.", "bbbbyb", "wwwwww"], {"b": (70, 110, 255), "y": (255, 225, 90), "w": (255, 255, 255)}),
}


def hut(b, x, y, art, links=False):
    """Kopfbedeckung, Mitte bei x, unterste Zeile y (Arten: siehe HUETE)."""
    z, fb = HUETE[art]
    if art == "zylinder":
        z = [".hhh.", ".hhh.", ".ooo.", "hhhhh"]
    mal(b, x + 0.5 * (max(map(len, z)) % 2), y, z, fb, links)


def baerchen(b, x, y, f, zu_=False, froh=False, geht=False, staunt=False):
    """Kleiner Bär von vorn, 7 breit und 7 hoch."""
    z = list(BAERCHEN)
    if zu_ or zu(f, 50, 14) or froh and (f // 9) % 2:
        z[2] = "bbbbbbb"
        if zu_ or froh:
            z[2] = "bobbbob"
    if staunt:
        z[3], z[4] = "bbnnnbb", ".bkkkb."
    if geht and (f // 4) % 2:
        z[-1] = "..bbb.."
    mal(b, x + 0.5, y, z, BCF)


def mond(b, x, y, r, f, blick=0, mund="froh", zu_=False, farbe=(255, 238, 176), dunkel=(226, 196, 120)):
    """Voller Mond mit Gesicht um (x, y); blick = Spalten, um die die Augen wandern; mund: froh, o, auf, zunge, kaut, zu."""
    x, y, k = round(x), round(y), (60, 40, 90)
    scheibe(b, x, y, r, farbe)
    for dx, dy in ((r - 2, -1), (1 - r, 2)):
        b.setze(x + dx, y + dy, dunkel)
    a = x + blick
    if zu_ or zu(f, 56, 18):
        b.rechteck(a - 2, y - 1, 2, 1, k)
        b.rechteck(a + 1, y - 1, 2, 1, k)
    else:
        b.rechteck(a - 2, y - 2, 1, 2, k)
        b.rechteck(a + 2, y - 2, 1, 2, k)
    if mund == "froh":
        b.setze(a - 2, y + 1, k)
        b.setze(a + 2, y + 1, k)
        b.rechteck(a - 1, y + 2, 3, 1, k)
    elif mund == "o":
        b.rechteck(a, y + 1, 1, 2, k)
    elif mund == "auf":
        b.rechteck(a - 2, y + 1, 4, 2, (150, 30, 70))
    elif mund == "zunge":
        b.rechteck(a - 1, y + 1, 3, 1, k)
        b.rechteck(a + (f // 5) % 3 - 1, y + 2, 1, 1, (255, 90, 130))
    elif mund == "kaut":
        b.rechteck(a - 1, y + 1 + (f // 4) % 2, 3, 1, k)
        b.setze(a - 3, y + 1, (255, 170, 150))
        b.setze(a + 3, y + 1, (255, 170, 150))
    else:
        b.rechteck(a - 1, y + 1, 3, 1, k)


def iris(bild, neu, cx, cy, r):
    """Kreisblende: innerhalb des Halbmessers r um (cx, cy) sieht man das Bild neu, außen das alte."""
    for y in range(16):
        for x in range(64):
            if math.hypot(x - cx, (y - cy) * 1.2) <= r:
                bild.px[y][x] = neu.px[y][x]


def laufweg(f, *punkte):
    """Ort auf einem Weg aus (Bild, x), sanft an jedem Halt; liefert (x, läuft gerade?, nach links?)."""
    from _buehne import weich
    if f <= punkte[0][0]:
        return punkte[0][1], False, False
    for (t0, a), (t1, b) in zip(punkte, punkte[1:]):
        if f < t1:
            return a + (b - a) * weich(f, t0, t1), abs(b - a) > 0.5, b < a
    return punkte[-1][1], False, False
