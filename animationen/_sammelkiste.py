"""Figuren und Kniffe der dreiundfünfzigsten Welle in hellen Farben: um den Fuß gekippte Figuren, Ziege, Otter, Specht, Rabe, Niesen und Schneebuckel."""
import math

from _form import mal

ZIEGE = [".......h.h...", "......hh.hh..", "......wwwww..", ".....ewwwkww.", "......wwwwwwp", ".wwwwwwwwwwww", "swwwwwwww.b..", "swwwwwwww.b..", ".wwwwwwww....", ".gg.g.gg.....", ".gg.g.gg....."]
ZIEGEF = {"w": (250, 246, 255), "h": (255, 200, 110), "e": (255, 170, 190), "k": (24, 14, 34), "p": (255, 120, 150), "b": (200, 190, 230), "s": (214, 206, 240), "g": (150, 130, 190)}
OTTER = ["............aaa..", "...........akaaa.", "...aaaaaaaaaacccn", "ddaaaaaaaaaaccc..", "d..ccccccccc....."]
OTTERF = {"a": (196, 120, 70), "k": (20, 12, 30), "c": (250, 214, 170), "n": (60, 34, 50), "d": (150, 88, 60)}
SPECHT = ["..rr..", ".rrkoo", ".www..", "bwww..", "bbww..", ".b...."]
SPECHTF = {"r": (255, 50, 60), "k": (20, 14, 34), "o": (255, 210, 90), "w": (255, 255, 255), "b": (90, 110, 210)}
RABE = ["..rrrr....", ".rrrwrg...", ".rrrrrrggg", "rrrrrr....", "rrrrrrr...", "rrrrrrr...", "dd.rrr....", "...g.g...."]
RABEF = {"r": (96, 84, 176), "w": (255, 255, 255), "g": (255, 196, 60), "d": (70, 60, 140)}


def um_fuss(b, x, y, zeilen, farben, winkel):
    """Figur als starres Brett um die Mitte ihrer untersten Zeile (x, y) gekippt; winkel im Bogenmaß, im Uhrzeigersinn."""
    n, breit = len(zeilen), max(map(len, zeilen))
    c, s = math.cos(winkel), math.sin(winkel)
    weit = n + breit
    for py in range(round(y) - weit, round(y) + weit + 1):
        for px in range(round(x) - weit, round(x) + weit + 1):
            dx, dy = px - round(x), py - round(y)
            u, v = c * dx + s * dy, -s * dx + c * dy        # zurückdrehen: v < 0 liegt über dem Fuß
            zeile, spalte = n - 1 + round(v), round(u + (breit - 1) / 2)
            if 0 <= zeile < n and 0 <= spalte < breit and zeilen[zeile][spalte] != ".":
                b.setze(px, py, farben[zeilen[zeile][spalte]])


def ziege(b, x, y, f, links=False, geht=False, zu_=False, kaut=False):
    """Weiße Ziege, 13 breit und 11 hoch, schaut nach rechts."""
    z = list(ZIEGE)
    if zu_ or f % 52 in (18, 19, 20):
        z[3] = z[3].replace("k", "w")
    if kaut and (f // 4) % 2:
        z[5] = ".wwwwwwwwwww."
    if geht and (f // 4) % 2:
        z[-2] = z[-1] = "..gg...gg...."
    mal(b, x + 0.5, y, z, ZIEGEF, links)


def specht(b, x, y, links=False, zu_=False):
    """Kleiner Buntspecht, 6 breit und 6 hoch, schaut nach rechts."""
    z = list(SPECHT)
    if zu_:
        z[1] = ".rrroo"
    mal(b, x, y, z, SPECHTF, links)


def rabe(b, x, y, f, links=False, schreck=False):
    """Rabe, 10 breit und 8 hoch, schaut nach rechts."""
    z = list(RABE)
    if schreck:
        z[1], z[2] = ".rrrwrgg..", ".rrrrr.gg."
    mal(b, x, y, z, RABEF, links)


def niesen(b, x, y, u, links=False, farbe=(220, 240, 255), weit=12):
    """Tröpfchen eines Niesers fliegen ab u = 0 von der Nase (x, y) weg."""
    if 0 <= u < 10:
        s = -1 if links else 1
        for k, (dy, q) in enumerate(((-1.6, 0.9), (-0.7, 0.6), (0, 1), (0.8, 0.7), (1.7, 0.85))):
            r = 1 + weit * q * (u / 9) ** 0.7
            b.setze(x + s * r, y + dy * (0.4 + u / 8), farbe)


def huegel(b, x0, x1, hoch, farbe, rand, boden=13):
    """Runder Buckel von Spalte x0 bis x1, Mitte hoch Zeilen über dem Boden; liefert seine Höhe je Spalte."""
    h = {}
    for x in range(round(x0), round(x1) + 1):
        p = (x - x0) / max(1, x1 - x0)
        q = round(hoch * math.sin(math.pi * p) ** 0.7) if 0 < p < 1 else 0
        h[x] = q
        if q > 0:
            b.rechteck(x, boden - q + 1, 1, q, farbe)
            b.setze(x, boden - q + 1, rand)
    return h
