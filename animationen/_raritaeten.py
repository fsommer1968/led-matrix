"""Figuren und Kniffe der achtundfünfzigsten Welle in hellen Farben: Falten, parkendes Auto, kleine Tanne mit Augen und Korb, kleiner Frosch, Außerirdischer, Walross, Wal von der Seite, Ringe und ein Kreis aus Punkten."""
import math

from _form import mal
from _stell import zu

AUTO = ["...cccccc....", "..cffcffcc...", ".cfffcfffcc..", "cccccccccccc.", "cycccccccccrc", "ccccccccccccc", ".kkk....kkk..", "..k......k..."]


def auto(b, x, y, farbe, links=False, schnee=True):
    """Parkendes Auto von der Seite, 13 breit und 8 hoch, auf Wunsch mit Schnee auf dem Dach."""
    mal(b, x + 0.5, y, AUTO, {"c": farbe, "f": (190, 226, 255), "y": (255, 236, 140), "r": (255, 90, 90), "k": (60, 60, 110)}, links)
    if schnee:
        x = round(x)
        b.rechteck(x - 3, round(y) - 8, 6, 1, (245, 248, 255))


def falten(zeilen, p, achse="x"):
    """Muster als Zeilen, dessen rechte (achse x) oder obere Hälfte (achse y) um die Mitte auf die andere klappt; p von 0 bis 1.
    Liefert die Zeilen des gefalteten Musters (die Rückseite bekommt Großbuchstaben)."""
    if achse == "y":
        gedreht = ["".join(z[k] for z in reversed(zeilen)) for k in range(len(zeilen[0]))]
        g = falten(gedreht, p)
        return ["".join(z[k] for z in g) for k in reversed(range(len(g[0])))]
    breit = max(map(len, zeilen))
    zeilen = [z.ljust(breit, ".") for z in zeilen]
    m = (breit + 1) // 2
    c = math.cos(math.pi * min(1, max(0, p)))
    aus = []
    for z in zeilen:
        fest, lappen = list(z[:m]), z[m:]
        n = round(len(lappen) * abs(c))
        teil = [lappen[min(len(lappen) - 1, int((k + 0.5) * len(lappen) / n))] for k in range(n)] if n else []
        if c >= 0:
            aus.append("".join(fest + teil + ["."] * (breit - m - n)))
        else:                                           # die Rückseite liegt schon auf der linken Hälfte
            for k, t in enumerate(teil):
                if t != ".":
                    fest[m - 1 - k] = t.upper()
            aus.append("".join(fest) + "." * (breit - m))
    return aus


TANNCHEN = ["...h...", "..ghg..", ".ggggh.", "..kgk..", ".ggggh.", "ggggggg", "...s..."]


def tannchen(b, x, y, f, augen="auf", blick="vorn", licht=False):
    """Kleiner Christbaum mit Augen, 7 breit und 7 hoch; blick: vorn oder oben; licht = er strahlt."""
    z = list(TANNCHEN)
    if blick == "oben":                                 # die Augen rutschen eine Zeile höher
        z[2], z[3] = ".gkgkh.", "..ggg.."
    if augen == "froh" and (f // 9) % 2 or augen == "zu" or zu(f, 46, 12):
        z[2], z[3] = ".ggggh.", "..ggg.."
    mal(b, x + 0.5, y, z, {"g": (0, 150, 66), "h": (70, 210, 110), "k": (10, 16, 40), "s": (214, 132, 78)})
    if licht:
        x, y = round(x), round(y)
        for k, (dx, dy, c) in enumerate(((-3, -1, (255, 80, 90)), (0, -1, (255, 220, 70)), (3, -1, (90, 200, 255)), (-2, -2, (255, 130, 220)), (2, -2, (255, 150, 60)), (0, -5, (255, 90, 90)))):
            b.setze(x + dx, y + dy, c if (f // 6 + k) % 3 else (255, 255, 255))
        for dx, dy in ((0, 0), (1, 0), (-1, 0), (0, -1)):
            b.setze(x + dx, y - 6 + dy, (255, 226, 90))


def korb(b, x, y, inhalt=None):
    """Einkaufskorb mit Henkel, 7 breit und 6 hoch; inhalt(b) malt etwas zwischen Henkel und Korb."""
    x, y = round(x), round(y)
    g, d = (255, 190, 90), (206, 118, 50)
    for dx, dy in ((-3, -3), (-3, -4), (-2, -5), (-1, -6), (0, -6), (1, -6), (2, -5), (3, -4), (3, -3)):
        b.setze(x + dx, y + dy, d)
    if inhalt:
        inhalt(b)
    for k in range(3):
        b.rechteck(x - 3 + (k == 2), y - 2 + k, 7 - 2 * (k == 2), 1, g)
        for dx in range(-3 + k % 2, 4, 2):
            if k < 2:
                b.setze(x + dx, y - 2 + k, d)


FROESCHLEIN = [".wg.gw.", "gkgggkg", "ggggggg", "gg.g.gg"]


def froeschlein(b, x, y, f, kugel=None, versatz=0, zu_=False, maul=False, traurig=False):
    """Kleiner Frosch von vorn, 7 breit und 4 hoch; kugel = Farbe der Christbaumkugel vor seinem Bauch."""
    z = list(FROESCHLEIN)
    if zu_ or zu(f, 50, 8 + versatz):
        z[0], z[1] = ".gg.gg.", "gkgggkg"
    if maul:
        z[2] = "ggrrrgg"
    mal(b, x + 0.5, y, z, {"g": (60, 206, 84), "w": (255, 255, 255), "k": (12, 24, 50), "r": (220, 50, 90)})
    if kugel:
        x, y = round(x), round(y)
        b.rechteck(x - 1, y - 1, 3, 2, kugel)
        b.setze(x - 1, y - 1, tuple(min(255, c + 110) for c in kugel))


def alien(b, x, y, f, froh=False, staunt=False, zu_=False):
    """Kleiner grüner Außerirdischer, 7 breit und 9 hoch, große Augen und zwei Fühler."""
    z = ["y.....y", ".g...g.", ".ggggg.", "gkwgkwg", "gkkgkkg", ".ggggg.", "..ggg..", ".ggggg.", ".g...g."]
    if zu_ or zu(f, 50, 26) or froh and (f // 9) % 2:
        z[3] = "ggggggg"
    if staunt:
        z[5] = ".gmmmg."
    mal(b, x + 0.5, y, z, {"g": (120, 240, 100), "k": (24, 20, 70), "w": (255, 255, 255), "y": (255, 230, 90) if (f // 6) % 2 else (255, 150, 220), "m": (200, 40, 110)})


WAL = ["......wwwwwwww......", "...wwwwwwwwwwwww....", "..wwwwwwwwwwwwwwww..", ".wwwwwwwwwwwwwkwwww.", "wwwwwwwwwwwwwwwwwwww", "wwwwwwbbbbbbbbbbbbbb", ".wwwbbbbbbbbbbbbbbb.", "...bbbbbbbbbbbbbb..."]
WALF = {"w": (70, 130, 236), "b": (214, 232, 255), "k": (12, 16, 50)}


def ring(b, x, y, rx, ry, farbe, dick=1.0, muster=None):
    """Hohler, ovaler Ring um (x, y); muster(winkel) kann die Farbe je Punkt wählen."""
    for py in range(math.floor(y - ry - 1), math.ceil(y + ry + 2)):
        for px in range(math.floor(x - rx - 1), math.ceil(x + rx + 2)):
            dx, dy = px - x, py - y
            aussen = (dx / (rx + 0.25)) ** 2 + (dy / (ry + 0.25)) ** 2
            innen = (dx / max(0.1, rx - dick + 0.25)) ** 2 + (dy / max(0.1, ry - dick + 0.25)) ** 2
            if aussen <= 1 < innen:
                b.setze(px, py, muster(math.atan2(dy, dx)) if muster else farbe)


WALROSS = ["............................ddddd..", "....ddddddddddddddddddddd..dddkdddd.", "..ddddddddddddddddddddddddddddddwwww", ".dddddddddddddddddddddddddddddddwwnn", "ddddddddddddddddddddddddddddddddwwww", "f.dddddddddddddddddddddddddddd.t..t.", "ff....fff...............fff....t..t."]


def katzengesicht(b, x, y, augen="auf", maul="zu", farben=None):
    """Katerkopf von vorn, 7 breit und 7 hoch, mit rosa Zunge statt schwarzem Maul; augen: auf, zu, weit; maul: zu, auf."""
    from _requisiten import KATER, KATERF
    z = list(KATER)
    if augen == "zu":
        z[3] = "okkokko"
    elif augen == "weit":
        z[2], z[3] = "oggoggo", "ogkogko"
    if maul == "auf":
        z[5], z[6] = "wwrrrww", ".owzwo."
    mal(b, x, y, z, {**KATERF, "r": (150, 20, 60), "z": (255, 130, 160), **(farben or {})})


LIEGEPINGU = [".kkk....o", "kwsswggg.", "kwwwwgggo"]


def liegepinguin(b, x, y):
    """Pinguinkind mit Sonnenbrille auf dem Rücken, 9 breit und 3 hoch, der Kopf links."""
    mal(b, x + 0.5, y, LIEGEPINGU, {"k": (52, 62, 122), "w": (255, 255, 255), "s": (20, 16, 44), "g": (196, 206, 236), "o": (255, 150, 30)})
