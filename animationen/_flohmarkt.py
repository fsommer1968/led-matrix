"""Figuren und Kniffe der neunundvierzigsten Welle in hellen Farben: Hahn, Eule, kleine Tanne, geringelter Stab, Klangbogen und eine Landschaft, die vorbeizieht."""
import math

from _form import mal
from _stell import zu

HAHN = [".....r.r..", ".....rrr..", "g....wwww.", "gg...wwkoo", "ggg..wwwr.", ".gwwwwwwr.", ".wwwwwww..", "..wwwww...", "...o.o...."]
HAHNF = {"w": (255, 250, 240), "r": (240, 45, 60), "k": (24, 16, 40), "o": (255, 175, 40), "g": (50, 190, 140)}
EULE = ["e.....e", "eeeeeee", "ewkekwe", "eweoewe", "feeeeef", "efefefe", ".eeeee.", "..o.o.."]
EULEF = {"e": (210, 130, 66), "f": (255, 205, 140), "w": (255, 255, 255), "k": (20, 14, 34), "o": (255, 190, 50)}
TANNE = ["..g..", ".ggg.", ".ggg.", "ggggg", "ggggg", "..s.."]


def hahn(b, x, y, f, links=False, geht=False, kraeht=False, zu_=False):
    """Hahn, 10 breit und 9 hoch, schaut nach rechts."""
    z = list(HAHN)
    if zu_ or zu(f, 50, 17):
        z[3] = "gg...wwwoo"
    if kraeht:
        z[0], z[1], z[2], z[3] = ".....r.r.o", ".....rrro.", "g....wkw..", "gg...wwwoo"
    if geht and (f // 4) % 2:
        z[-1] = "....oo...."
    mal(b, x, y, z, HAHNF, links)


def eule(b, x, y, f, zu_=False, froh=False, weit=False, blick=0, farben=None):
    """Eule von vorn, 7 breit und 8 hoch; blick = -1 (links) bis 1 (rechts)."""
    z = list(EULE)
    if zu_ or zu(f, 54, 30) or froh and (f // 9) % 2:
        z[2], z[3] = "ewwewwe", "ekkokke"
    elif blick < 0:
        z[2] = "ekwekwe"
    elif blick > 0:
        z[2] = "ewkewke"
    if weit:
        z[2], z[3] = "ewkekwe", "ewkokwe"
    mal(b, x + 0.5, y, z, {**EULEF, **(farben or {})})


def tanne(b, x, y, farbe=(24, 104, 110), stamm=(90, 70, 110)):
    """Kleine Tanne in der Ferne, 5 breit und 6 hoch."""
    mal(b, x + 0.5, y, TANNE, {"g": farbe, "s": stamm})


def zuckerstab(b, x0, y0, x1, y1):
    """Rot-weiß geringelter Stab von der Pfote (x0, y0) bis zur Spitze (x1, y1)."""
    n = max(1, round(max(abs(x1 - x0), abs(y1 - y0))))
    for k in range(n + 1):
        b.setze(x0 + (x1 - x0) * k / n, y0 + (y1 - y0) * k / n, (255, 60, 70) if (k // 2) % 2 == 0 else (255, 255, 255))


def schallwelle(b, u, x, y, rechts=True, farbe=(255, 225, 90), r0=4, n=2):
    """Klangbögen, die von (x, y) nach einer Seite laufen; u = Bilder seit dem Schlag."""
    if 0 <= u < 14:
        for k in range(n):
            r = r0 + u * 0.55 - 3 * k
            if r >= r0:
                for dy in range(-2 - (r > 7), 3 + (r > 7)):
                    b.setze(x + (1 if rechts else -1) * math.sqrt(r * r - dy * dy), y + dy, farbe)


def strecke(b, s, muster, y=13):
    """Landschaft, die vorbeizieht: muster = [(Ort, zeichne(b, x))], s = gefahrene Spalten."""
    for ort, zeichne in muster:
        x = ort - s
        if -14 < x < 78:
            zeichne(b, x)
