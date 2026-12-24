"""Figuren und Kniffe der achtundsechzigsten Welle in hellen Farben: heller Wintertag, zwei Hälften eines Herzens, verschneite Maus, fliegende Schneebrocken, Zylinder zum Umdrehen, großes Auto mit Fahrgast, blinkende Lämpchen und Stern für die Baumspitze."""
import math

from _form import mal
from _gestalten import MAUS
from _setzkasten import SCHATTEN, SCHNEE
from _stell import zu

TAG, FERN = (92, 164, 240), (70, 132, 206)
BUNT = ((255, 80, 90), (255, 214, 60), (90, 190, 255), (120, 230, 130), (255, 130, 220), (255, 150, 60))


def wintertag(b, leer, himmel=TAG, tannen=()):
    """Heller Himmel und Schnee auf beide Ebenen, auf Wunsch mit blassen Tannen in der Ferne."""
    from _setzkasten import tanne
    for e in (b, leer):
        e.rechteck(0, 0, 64, 14, himmel)
        for x in tannen:
            tanne(e, x, 13, FERN, False)
        e.rechteck(0, 14, 64, 1, SCHNEE)
        e.rechteck(0, 15, 64, 1, SCHATTEN)


HERZ = [".rrr.rrr.", "rrrrrrrrr", "rwrrrrrrr", "rrrrrrrrr", ".rrrrrrr.", "..rrrrr..", "...rrr..."]
BRUCH = (5, 4, 5, 4, 5, 4, 5)


def herzteil(b, x, y, teil="ganz", farbe=(255, 60, 90), hell=(255, 200, 210)):
    """Großes Herz, 9 breit und 7 hoch, linke Spalte x, oberste Zeile y; teil: ganz, links oder rechts (mit gezackter Bruchkante)."""
    x, y = round(x), round(y)
    for dy, z in enumerate(HERZ):
        for dx, c in enumerate(z):
            if c != "." and (teil == "ganz" or (dx < BRUCH[dy]) == (teil == "links")):
                b.setze(x + dx, y + dy, hell if c == "w" else farbe)


def maus_verschneit(b, x, y, f, links=False):
    """Die kleine Maus, über und über voll Schnee: nur Auge und Ohren schauen heraus."""
    z = list(MAUS)
    if zu(f, 44, 8):
        z[2] = z[2].replace("k", "b")
    mal(b, x, y, z, {"a": (255, 190, 214), "b": (250, 252, 255), "k": (10, 10, 20)}, links)


def brocken(b, u, dauer, orte, ziel, hoch=4, farbe=(250, 252, 255)):
    """Schneebrocken fliegen von den orten im Bogen zu ziel (x, y, breit); u = Bilder seit dem Abwurf, sie starten kurz nacheinander."""
    zx, zy, weit = ziel
    for k, (x, y) in enumerate(orte):
        p = (u - k) / dauer
        if 0 <= p < 1:
            ex = zx + ((k * 5) % 7 - 3) * weit / 3
            px, py = x + (ex - x) * p, y + (zy - y) * p - 4 * hoch * p * (1 - p)
            b.rechteck(round(px), round(py), 2, 2, farbe)


HUTAUF = ["..hhhhhhh..", "..hhhhhhh..", "..hhhhhhh..", "..ooooooo..", "..hhhhhhh..", "ggggggggggg"]


def zauberhut(b, x, y, offen=True):
    """Zylinder, 11 breit und 6 hoch, Mitte bei x, unterste Zeile y; offen = er steht mit der Öffnung nach oben."""
    mal(b, x + 0.5, y, HUTAUF[::-1] if offen else HUTAUF, {"h": (122, 80, 216), "g": (176, 142, 255), "o": (255, 196, 60)})


GAUTO = ["...cccccccc......", "..cffffcfffcc....", "..cffffcffffcc...", ".ccffffcfffffccc.", "cccccccccccccccca", "rcccccccccccccccy", "cccccccccccccccca", "..kkk......kkk...", "..kgk......kgk..."]


def grosses_auto(b, x, y, farbe, fahrer=None, links=False):
    """Großes Auto von der Seite, 17 breit und 9 hoch, Mitte unten bei (x, y); fahrer = (Fell, Ohr) zeigt einen Kopf im vorderen Fenster."""
    dunkel = tuple(v * 3 // 4 for v in farbe)
    mal(b, x + 0.5, y, GAUTO, {"c": farbe, "a": dunkel, "f": (196, 228, 255), "y": (255, 240, 150), "r": (255, 110, 110), "k": (66, 58, 110), "g": (190, 196, 226)}, links)
    if fahrer:                                          # Kopf von der Seite im vorderen Fenster: Ohr, Auge, Nase
        fell, ohr = fahrer
        s, m, oben = -1 if links else 1, round(x), round(y) - 8
        for dy, orte in ((1, "..oo"), (2, ".bkb"), (3, "nbbb")):
            for k, c in enumerate(orte):
                if c != ".":
                    b.setze(m + s * (4 - k), oben + dy, {"o": ohr, "b": fell, "k": (18, 12, 34), "n": ohr}[c])


def lampen(b, orte, f, an=True, takt=9):
    """Lämpchen an festen Orten, die gemächlich im Wechsel blinken."""
    if an:
        for k, (x, y) in enumerate(orte):
            c = BUNT[k % 6]
            b.setze(x, y, c if (f // takt + k) % 4 else tuple(v * 3 // 5 for v in c))


def spitzenstern(b, x, y, farbe=(255, 214, 60)):
    """Stern für die Baumspitze, 5 breit und 4 hoch, oberste Zeile y; kein Kreuz."""
    mal(b, x + 0.5, y + 3, ["..s..", "sssss", ".sss.", ".s.s."], {"s": farbe})
