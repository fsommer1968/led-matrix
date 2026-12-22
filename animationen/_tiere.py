"""Tiere und Leute der vierunddreißigsten Welle in hellen Farben: Rentier, Elefant und König."""
from _form import mal
from _stell import zu

RENTIER = ["g..g.g.g....", "gg.g.gg.....", ".ggg.g......", "...bbbb.....", "...wkbbb....", "..bbbbbb....", ".nbbbbbb....", ".nmmbbbbbbbb", ".....bbbbbbw", ".....bbbbbb.", ".....b.b.b.b", ".....d.d.d.d"]
RENTIERF = {"g": (240, 214, 150), "b": (206, 132, 68), "w": (255, 255, 255), "k": (24, 14, 34), "m": (240, 200, 150), "d": (120, 72, 50), "n": (70, 40, 50)}

# Elefant, schaut nach rechts
ELEFANT = ["....bbbbbbbb....", "..bbbbbbbbbbbb..", ".bbbbbeeebbbbbb.", ".bbbbeeeeebbkbb.", "bbbbbeeeeebbbbbb", "b.bbbeeeeebbbzbb", "b.bbbbeeebbbzzbb", "d.bbbbbbbbbb..bb", "..bbbbbbbbbb..bb", "..bbb...bbb..bb.", "..ddd...ddd....."]
ELEFANTF = {"b": (150, 170, 222), "e": (236, 165, 200), "k": (15, 15, 40), "d": (104, 122, 184), "z": (255, 255, 245)}

KOENIG = ["y.y.y", "yyyyy", ".hhk.", ".hhh.", ".rrr.", "rrrrr", "rrwrr", "rrwrr"]
KOENIGF = ({"r": (235, 45, 65), "h": (245, 200, 165)}, {"r": (70, 140, 255), "h": (170, 108, 66)}, {"r": (70, 205, 105), "h": (225, 170, 125)})


def rentier(bild, x, y, f, links=True, geht=False, zu_=False, frisst=False, farben=None):
    """Rentier, 12 breit und 12 hoch; schaut im Muster nach links."""
    z = list(RENTIER)
    if zu_ or zu(f, 56, 22):
        z[4] = z[4].replace("wk", "bb")
    if frisst and (f // 5) % 2:
        z[7] = ".nn" + z[7][3:]
    if geht and (f // 4) % 2:
        z[-2], z[-1] = "....b.b.b.b.", "....d.d.d.d."
    mal(bild, x, y, z, {**RENTIERF, **(farben or {})}, links=not links)


def koenig(bild, x, y, f, n, links=False, geht=False, rot=False):
    """König mit Krone, 5 breit und 8 hoch; n = 0 bis 2."""
    z = list(KOENIG)
    if zu(f, 48, 9 + 6 * n):
        z[2] = ".hhh."
    if geht and (f // 4 + n) % 2:
        z[-1] = ".rwr."
    farben = {**KOENIGF[n], "y": (255, 205, 50), "k": (15, 10, 15), "w": (255, 250, 235)}
    if rot:
        farben["h"] = (255, 120, 110)
    mal(bild, x, y, z, farben, links)
