"""Figuren und Kniffe der sechsundsechzigsten Welle in hellen Farben: Robbenkopf im Eisloch, kleiner Engel, Giraffe, Päckchen mit Band, große Köpfe mit wanderndem Blick, Dunkelheit im Zimmer, Träne, Klopfstriche, kleiner Mond und Stern mit Gesicht, deutliches Schlaf-Z und Lagerfeuer."""
import math

from _form import mal
from _stell import mischen, zu

DUNKEL = (30, 14, 36)
ROBBE = ["..ggggg..", ".ggggggg.", "ggkgggkgg", "ggkgggkgg", "gmmmnmmmg", "gmmmmmmmg", ".gmmmmmg."]
ROBBEF = {"g": (150, 166, 212), "k": (18, 14, 44), "n": (60, 40, 80), "m": (226, 232, 255)}


def robbenkopf(b, x, y, f, froh=False, oben=None):
    """Kopf einer Robbe von vorn, 9 breit und 7 hoch, Mitte unten bei (x, y); oben = nur so viele Zeilen schauen aus dem Wasser."""
    z = list(ROBBE)
    if zu(f, 50, 16) or froh and (f // 9) % 2:
        z[2] = "ggggggggg"
    if oben is not None:
        z = z[:max(0, oben)]
    if z:
        mal(b, x + 0.5, y, z, ROBBEF)


ENGEL = ["...yyy...", "..yyyyy..", "..ykhky..", "w..hhh..w", "wwwpppwww", ".wwpppww.", "..ppppp..", "..ppppp.."]
ENGELF = {"y": (206, 112, 50), "h": (250, 208, 176), "k": (40, 20, 50), "l": (190, 110, 110), "w": (226, 236, 255), "p": (255, 120, 170)}


def engel(b, x, y, f, fliegt=False, zu_=False, froh=False, muede=False):
    """Kleiner Engel von vorn im rosa Kleid, 9 breit und 8 hoch; fliegt = er schlägt mit den Flügeln."""
    z = list(ENGEL)
    if zu_ or muede or zu(f, 48, 12) or froh and (f // 9) % 2:
        z[2] = "..ylhly.."
    if fliegt and (f // 3) % 2:
        z[2], z[3], z[4], z[5] = "w" + z[2][1:-1] + "w", "ww.hhh.ww", ".wwpppww.", "...ppp..."
    mal(b, x + 0.5, y, z, ENGELF)


GIRAFFE = ["..........h.h..", "..........yyy..", "..........ykyy.", "..........yyymm", "..........yy...", ".........oyy...", ".........yyo...", ".........oyy...", ".yyooyyoyyyy...", "yyyooyyyyooy...", "y.yyyyooyyyy...", "..yy....yy.....", "..yy....yy.....", "..oo....oo....."]
GIRAFFEF = {"y": (255, 206, 70), "o": (206, 116, 40), "h": (170, 90, 50), "k": (24, 14, 34), "m": (255, 232, 170)}


def giraffe(b, x, y, f, zu_=False, froh=False):
    """Giraffe von der Seite, 15 breit und 14 hoch, schaut nach rechts; y = Zeile der Füße."""
    z = list(GIRAFFE)
    if zu_ or zu(f, 52, 18) or froh and (f // 9) % 2:
        z[2] = z[2].replace("k", "y")
    mal(b, x, y, z, GIRAFFEF)


def paeckchen(b, x, y, breit, hoch, farbe, band, schleife=True):
    """Päckchen mit Band: linke Spalte x, unterste Zeile y."""
    x, y = round(x), round(y)
    b.rechteck(x, y - hoch + 1, breit, hoch, farbe)
    m = x + (breit - 1) // 2
    w = 1 if breit % 2 else 2
    b.rechteck(m, y - hoch + 1, w, hoch, band)
    if schleife:
        b.setze(m - 1, y - hoch, band)
        b.setze(m + w, y - hoch, band)


def blickkopf(b, art, x, y, blick=0, augen="auf"):
    """Kopf von vorn wie _zauberkiste.kopf, aber die Augen wandern um blick Spalten."""
    from _zauberkiste import KOEPFE, KOPFF, NASE_IN, kopf
    if not blick or augen != "auf":
        kopf(b, art, x, y, augen=augen)
        return
    fell = "w" if art == "hase" else "b"
    z = []
    for r in KOEPFE[art]:
        if "k" in r:
            orte = [k for k, c in enumerate(r) if c == "k"]
            r = [fell if c == "k" else c for c in r]
            for k in orte:
                r[k + blick] = "k"
            r = "".join(r)
        z.append(r)
    fb = dict(KOPFF)
    if art in ("baer", "rentier"):
        fb["b"] = (190, 114, 54) if art == "baer" else (206, 132, 68)
    mal(b, x + 0.5, y, z, fb)
    x, oben = round(x), round(y) - len(z) + 1
    zeile, c, breit = NASE_IN[art]
    b.rechteck(x - breit // 2, oben + zeile, breit, 1, c)
    if breit == 3:
        b.setze(x, oben + zeile + 1, c)


def gedimmt(b, p, dunkel=(10, 10, 34), ausser=()):
    """Es wird dunkel: jede Farbe rückt um den Anteil p zur Farbe dunkel (in vier Stufen); ausser = Farben, die weiterleuchten."""
    p = round(min(1, max(0, p)) * 4) / 4
    if p <= 0:
        return
    merk = {}
    for z in b.px:
        for k, c in enumerate(z):
            if c not in ausser:
                if c not in merk:
                    merk[c] = mischen(c, dunkel, p * 0.86)
                z[k] = merk[c]


def tropfen_rollt(b, x, y, u, farbe=(120, 210, 255)):
    """Eine Träne kullert von (x, y) drei Zeilen hinunter und beginnt wieder von vorn."""
    u %= 14
    if u < 11:
        b.rechteck(round(x), round(y) + u // 5 - 1, 1, 2, farbe)


def klopfstriche(b, x, y, seite, an, farbe=(255, 236, 160)):
    """Drei kurze Striche am Ort des Klopfens; seite = in diese Richtung fliegen sie weg."""
    if an:
        for dy in (-2, 0, 2):
            x0 = x + seite * (2 + (dy == 0))
            b.rechteck(min(x0, x0 + seite), y + dy, 2, 1, farbe)


def kleiner_mond(b, x, y, f, blick=0, augen="auf", mund="froh", farbe=(255, 236, 164)):
    """Runder kleiner Mond mit freundlichem Gesicht, 7 breit und 7 hoch, um (x, y); augen: auf, zu; mund: froh, o, zu."""
    from _buehne import scheibe
    x, y, k = round(x), round(y), (96, 50, 70)
    scheibe(b, x, y, 3.3, farbe)
    b.setze(x + 2, y - 2, (226, 196, 120))
    b.setze(x - 2, y + 2, (226, 196, 120))
    a = x + blick
    for s in (-1, 1):
        b.setze(a + s, y - 1, (206, 160, 96) if augen == "zu" or zu(f, 56, 18) else k)
    if mund == "froh":
        b.rechteck(a - 1, y + 1, 3, 1, (226, 80, 90))
    elif mund == "o":
        b.setze(a, y + 1, k)


STERN9 = ["....y....", "....y....", "...yyy...", "yyyyyyyyy", ".yykykyy.", "..yymyy..", "..yyyyy..", ".yyyyyyy.", ".yy...yy."]


def stern9(b, x, y, f, augen="auf", mund="froh", farbe=(255, 214, 60)):
    """Stern mit Gesicht, 9 breit und 9 hoch, um (x, y); augen: auf, zu, ohne; mund: froh, o, ohne."""
    z = list(STERN9)
    if augen != "auf" or zu(f, 54, 20):
        z[4] = ".yyyyyyy."
        if augen != "ohne":
            z[4] = ".yydydyy."
    if mund == "ohne":
        z[5] = "..yyyyy.."
    mal(b, x + 0.5, y + 4, z, {"y": farbe, "k": (60, 26, 50), "d": (196, 120, 40), "m": (226, 60, 90) if mund == "froh" else (60, 26, 50)})


def schlafz(b, f, x, y, farbe=(200, 210, 255)):
    """Deutliches Schlaf-Z, 4×4, linke Spalte x, oberste Zeile y; steigt zwei Zeilen auf und beginnt wieder von vorn."""
    u = f % 40
    if u < 32:
        x, y = round(x) + u // 16, round(y) - u // 12
        for dy, z in enumerate(("zzzz", "..z.", ".z..", "zzzz")):
            for dx, c in enumerate(z):
                if c == "z":
                    b.setze(x + dx, y + dy, farbe)


def lagerfeuer(b, x, y, f):
    """Loderndes Lagerfeuer, 11 breit und bis 9 hoch, auf zwei gekreuzten Scheiten; Mitte unten bei (x, y)."""
    hoehen = (2, 4, 5, 7, 8, 7, 5, 4, 2)
    for k, h in enumerate(hoehen):
        h += round(math.sin(f * 0.5 + k * 1.9))
        dx = k - 4
        for r in range(h):
            innen = h - r > 2 + abs(dx) // 2 and abs(dx) < 3
            c = (255, 240, 150) if innen and r < 3 and abs(dx) < 2 else (255, 206, 60) if innen else (255, 120, 30)
            b.setze(x + dx, y - 2 - r, c)
    for k in range(11):
        b.setze(x - 5 + k, y - (k > 5), (176, 100, 66))
        b.setze(x + 5 - k, y - (k > 5), (140, 78, 56))
