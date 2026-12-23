"""Figuren und Kniffe der fünfundvierzigsten Welle in hellen Farben: gerade Fäden, Elefant mit freiem Rüssel, Herzen aus Punkten und Abspann."""
from _form import mal, strich
from _stell import zu
from _tiere import ELEFANT, ELEFANTF


def faden(b, x0, y0, x1, y1, farbe):
    """Linie zwischen beliebigen (auch krummen) Punkten."""
    b.linie(round(x0), round(y0), round(x1), round(y1), farbe)


def elefant(b, x, y, f, ruessel, links=False, geht=False, zu_=False, froh=False, dick=2, beine=True):
    """Elefant ohne festen Rüssel, 16 breit und 11 hoch; ruessel = Punkte, bezogen auf die Rüsselwurzel (nach vorn positiv)."""
    z = [r if n < 5 else r[:14 if n < 9 else 12].ljust(16, ".") for n, r in enumerate(ELEFANT)]
    if zu_ or zu(f, 52, 10) or froh and (f // 9) % 2:
        z[3] = z[3].replace("k", "b")
    if geht and (f // 5) % 2:
        z[-2], z[-1] = "...bbb.bbb......", "...ddd.ddd......"
    if not beine:
        z = z[:-2]
    mal(b, x, y, z, ELEFANTF, links)
    s = -1 if links else 1
    wx, wy = round(x) + (6 if not links else -8), round(y) - (6 if beine else 4)
    if ruessel:
        strich(b, [(wx + s * dx, wy + dy) for dx, dy in ruessel], ELEFANTF["b"], dick)
    return wx, wy


def zahnrad(b, x, y, r, winkel, farbe, nabe, zaehne=8, bisse=()):
    """Zahnrad um (x, y); bisse = Löcher (Winkel, Abstand, Halbmesser), die sich mitdrehen."""
    import math
    for py in range(int(y - r - 2), int(y + r + 3)):
        for px in range(int(x - r - 2), int(x + r + 3)):
            dx, dy = px - x, py - y
            d, w = math.hypot(dx, dy), math.atan2(dy, dx) - winkel
            if d <= r + 0.2 or d <= r + 1.25 and math.cos(zaehne * w) > 0.1:
                if any(math.hypot(dx - q * math.cos(a + winkel), dy - q * math.sin(a + winkel)) <= s for a, q, s in bisse):
                    continue
                b.setze(px, py, nabe if d < 1.2 else farbe)


def ebene():
    """Leeres, durchsichtiges Bild zum Vorzeichnen."""
    from basis import Bild
    return Bild(None)


def auflegen(ziel, quelle, tiefer=lambda x: 0, dx=0):
    """Legt die Ebene quelle auf ziel; tiefer(x) = um so viele Zeilen sinkt die Spalte x."""
    for y, z in enumerate(quelle.px):
        for x, c in enumerate(z):
            if c is not None:
                ziel.setze(x + dx, y + tiefer(x), c)
