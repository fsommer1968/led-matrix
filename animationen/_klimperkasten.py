"""Figuren der zweiundfünfzigsten Welle in hellen Farben: Hirschkäfer, Schlitten und Biene."""

from _form import mal

KAEFER = ["........g..g", "...rrr...gg.", "..rhrrrr.g..", ".rrhrrrwkg..", ".rrrrrrrkkk.", "..d..d..d..."]
KAEFERF = {"r": (214, 74, 60), "h": (255, 170, 150), "k": (120, 44, 60), "g": (255, 205, 90), "d": (150, 70, 80), "w": (255, 255, 255)}

SCHLITTEN = ["rr.............", "rrr.........rr.", "rrrrrrrrrrrrrr.", "rgrgrgrgrgrgrr.", ".rrrrrrrrrrr.y.", "..y....y....yy.", "yyyyyyyyyyyyy.."]
SCHLITTENF = {"r": (232, 40, 60), "g": (255, 200, 70), "y": (255, 215, 110)}


def kaefer(b, x, y, f, links=False, geht=False, fliegt=False):
    """Hirschkäfer mit goldenem Geweih, 12 breit und 6 hoch, schaut nach rechts."""
    z = list(KAEFER)
    if geht and (f // 3) % 2:
        z[-1] = "...d..d.d..."
    if fliegt:
        z[-1] = "............"
    mal(b, x, y, z, KAEFERF, links)
    if fliegt:                                          # die Flügel schwirren
        s, x, y = -1 if links else 1, round(x), round(y)
        for k in range(4):
            b.setze(x - s * (2 + k), y - 5 - (k if f % 2 else k // 2), (190, 235, 255))
            b.setze(x - s * (1 + k), y - 5 - (k if f % 2 else k // 2), (230, 248, 255))


def schlitten(b, x, y, zeichne=None):
    """Schlitten, 15 breit und 7 hoch, fährt nach rechts; zeichne(b) malt vorher den Fahrgast."""
    if zeichne:
        zeichne(b)
    mal(b, x, y, SCHLITTEN, SCHLITTENF)


def biene(b, x, y, f, links=False, schlaeft=False, versatz=0):
    """Runde Biene, 7 breit und 5 hoch, schaut nach rechts; schlafend liegen die Flügel an."""
    z = ["...ww..", "..www..", "..kykyy", ".ykykey", "..kykyy"]
    if schlaeft:
        z = ["...www.", ".ykykyy", "yykykyz", ".ykyky."]
    elif (f // 2 + versatz) % 2:
        z[0], z[1] = ".......", ".wwww.."
    mal(b, x, y, z, {"w": (200, 235, 255), "k": (150, 66, 30), "y": (255, 210, 50), "e": (24, 14, 34), "z": (255, 210, 50)}, links)
