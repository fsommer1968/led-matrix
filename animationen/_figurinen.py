"""Kleine Figuren der neunundzwanzigsten Welle: Kind, Wichtel, Hase, Pinguin, Päckchen, Stern und Schlaf-Z in hellen Farben."""
import math

from _form import mal
from _stell import zu

KIND = ["..w...", ".rrrr.", "rrrrrr", ".hkhk.", ".hhhh.", "bbbbbb", "hbbbbh", ".d..d."]
KINDF = {"w": (255, 255, 255), "r": (235, 45, 60), "h": (245, 200, 165), "k": (20, 15, 40), "b": (50, 130, 245), "d": (90, 70, 130)}
WICHTEL = ["...r..", "..rr..", ".rrrr.", ".hkhk.", ".hhhh.", ".wwww.", "ggwwgg", "hggggh", ".d..d."]
WICHTELF = {"r": (235, 45, 60), "h": (245, 200, 165), "k": (20, 15, 40), "w": (255, 255, 255), "g": (50, 190, 90), "d": (120, 80, 60)}
HASE = [".w..w.", ".p..p.", ".wwww.", ".kwwk.", ".wppw.", "wwwwww", ".wwww.", ".w..w."]
HASEF = {"w": (246, 246, 255), "p": (255, 150, 180), "k": (20, 15, 40)}
PINGU = ["..kkkk.", ".kkkkk.", ".kwkwoo", "kkwwwk.", "kwwwwwk", "kwwwwwk", ".wwwww.", ".oo.oo."]
PINGUF = {"k": (52, 62, 122), "w": (255, 255, 255), "o": (255, 150, 30)}


def _figur(bild, x, y, f, zeilen, farben, links, versatz, geht, froh, auge):
    z = list(zeilen)
    if froh and (f // 10) % 2 or zu(f, 52, 10 + versatz):
        z = [r.replace("k", auge) if n == 3 else r for n, r in enumerate(z)]
    if geht and (f // 4) % 2:
        z[-1] = z[-1][1:] + "."
    mal(bild, x, y, z, farben, links)


def kind(bild, x, y, f, links=False, geht=False, froh=False, versatz=0, farben=None):
    """Kind mit Bommelmütze, 6 breit und 8 hoch."""
    _figur(bild, x, y, f, KIND, {**KINDF, **(farben or {})}, links, versatz, geht, froh, "h")


def wichtel(bild, x, y, f, links=False, geht=False, froh=False, versatz=0, farben=None):
    """Wichtel mit Zipfelmütze, 6 breit und 9 hoch."""
    _figur(bild, x, y, f, WICHTEL, {**WICHTELF, **(farben or {})}, links, versatz, geht, froh, "h")


def hase(bild, x, y, f, links=False, geht=False, froh=False, versatz=0):
    """Hase von vorn, 6 breit und 8 hoch."""
    _figur(bild, x, y, f, HASE, HASEF, links, versatz, geht, froh, "p")


def pinguin(bild, x, y, f, links=False, geht=False, froh=False, versatz=0):
    """Pinguin, 7 breit und 8 hoch."""
    z = list(PINGU)
    if froh and (f // 10) % 2 or zu(f, 52, 10 + versatz):
        z[2] = ".kwwwoo"
    if geht and (f // 4) % 2:
        z[-1] = "..oo.oo"
    mal(bild, x, y, z, PINGUF, links)


def paket(bild, x, y, b, h, farbe, band):
    """Päckchen mit Band und Schleife: Mitte bei x, Boden auf Zeile y."""
    x, y = round(x), round(y)
    bild.rechteck(x - b // 2, y - h + 1, b, h, farbe)
    bild.rechteck(x - b // 2 + (b - 1) // 2, y - h + 1, 1 if b % 2 else 2, h, band)
    m = x - b // 2 + (b - 1) // 2
    bild.setze(m - 1, y - h, band)
    bild.setze(m + (1 if b % 2 else 2), y - h, band)


def stern(bild, x, y, farbe=(255, 220, 70), kern=(255, 250, 200), gross=True):
    """Stern mit fünf Zeilen (gross) oder als Kreuzchen, Mitte bei (x, y)."""
    x, y = round(x), round(y)
    if gross:
        for dx, dy, b in ((0, -2, 1), (-2, -1, 5), (-1, 0, 3), (-2, 1, 2), (1, 1, 2), (-2, 2, 1), (2, 2, 1)):
            bild.rechteck(x + dx, y + dy, b, 1, farbe)
        bild.rechteck(x, y - 1, 1, 2, kern)
    else:
        for dx, dy in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)):
            bild.setze(x + dx, y + dy, farbe)


def kugel(bild, x, y, farbe, kappe=True):
    """Christbaumkugel 3×3 mit Glanzpunkt, Mitte bei (x, y)."""
    x, y = round(x), round(y)
    bild.rechteck(x - 1, y - 1, 3, 3, farbe)
    bild.setze(x - 1, y - 1, tuple(min(255, c + 110) for c in farbe))
    if kappe:
        bild.setze(x, y - 2, (255, 220, 110))


def schlaf(bild, f, x, y, farbe=(190, 200, 250)):
    """Ein kleines z steigt auf und beginnt immer wieder von vorn."""
    u = f % 36
    if u < 28:
        x, y = round(x + u // 9), round(y - u // 9)
        for dx, dy in ((0, 0), (1, 0), (2, 0), (1, 1), (0, 2), (1, 2), (2, 2)):
            bild.setze(x + dx, y + dy, farbe)


def bogen(p, x0, y0, x1, y1, hoch):
    """Ort auf einem Wurfbogen; p wird auf 0 bis 1 begrenzt."""
    p = min(1, max(0, p))
    return x0 + (x1 - x0) * p, y0 + (y1 - y0) * p - 4 * hoch * p * (1 - p)


def zittern(f, stark=1):
    return stark if (f // 2) % 2 else 0


def kreisen(f, n, takt):
    """Winkel des n-ten von mehreren Dingen, die gleichmäßig kreisen."""
    return 2 * math.pi * (f / takt + n)
