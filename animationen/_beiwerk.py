"""Kleinkram der fünfunddreißigsten Welle: Zeichen, Herz, Note, Tropfen und ein paar Figuren in hellen Farben."""
from _form import mal
from _stell import zu

GELB, ROSA = (255, 215, 0), (255, 60, 110)
KINDSITZT = ["..ww..", ".rrrr.", "rrrrrr", "hhkhk.", "hhhhh.", ".bbbb.", ".bbbdd"]
KINDSITZTF = {"w": (255, 255, 255), "r": (235, 45, 60), "h": (245, 200, 165), "k": (20, 15, 40), "b": (50, 130, 245), "d": (120, 100, 200)}
BAER = [".bb....bb.", "bbbbbbbbbb", "bbkbbbbkbb", "bbbbnnbbbb", ".bbnkknbb.", ".bbbnnbbb.", "bbbbbbbbbb", "bbboooobbb", "bbboooobbb", ".bboooobb.", ".bbb..bbb."]
BAERF = {"b": (190, 114, 54), "o": (235, 180, 115), "n": (245, 208, 155), "k": (24, 14, 34)}


def ausruf(bild, x, y=0, farbe=GELB):
    bild.rechteck(x, y, 1, 3, farbe)
    bild.setze(x, y + 4, farbe)


def frage(bild, x, y=0, farbe=GELB):
    for dx, dy in ((0, 0), (1, 0), (2, 1), (1, 2), (1, 4)):
        bild.setze(x + dx, y + dy, farbe)


def herz(bild, x, y, farbe=ROSA, gross=False):
    """Herz mit der Mitte bei x, oberste Zeile y: 3×3 oder 5×5."""
    z = [".r.r.", "rrrrr", "rrrrr", ".rrr.", "..r.."] if gross else ["r.r", "rrr", ".r."]
    mal(bild, x + 0.5, y + len(z) - 1, z, {"r": farbe})


def note(bild, f, x, y, farbe=(255, 235, 120), takt=20):
    """Eine Note, die im Takt auf- und abhüpft."""
    y -= (f // (takt // 2)) % 2
    bild.rechteck(x + 1, y, 1, 4, farbe)
    bild.setze(x + 2, y, farbe)
    bild.rechteck(x, y + 3, 1, 1, farbe)


def tropfen(bild, f, x, y, farbe=(150, 220, 255), weit=1):
    """Schweiß: ein Tropfen springt schräg weg und beginnt wieder von vorn."""
    u = f % 9
    if u < 7:
        bild.setze(x + weit * (u // 2), y + (u * u) // 12 - u // 3, farbe)


def kind_sitzt(bild, x, y, f, links=False, froh=False, farben=None):
    """Kind mit Bommelmütze, sitzend, 6 breit und 7 hoch, schaut nach rechts."""
    z = list(KINDSITZT)
    if zu(f, 56, 12) or froh and (f // 10) % 2:
        z[3] = "hhhhh."
    mal(bild, x, y, z, {**KINDSITZTF, **(farben or {})}, links)


def baer(bild, x, y, f, froh=False, schreck=False, zu_=False, farben=None):
    """Bär von vorn, 10 breit und 11 hoch."""
    z = list(BAER)
    if zu_ or froh and (f // 9) % 2 or zu(f, 50, 16) and not schreck:
        z[2] = "bbnbbbbnbb"
    if froh:
        z[5] = ".bbbkkbbb."
    if schreck:
        z[1], z[2] = "bbwbbbbwbb", "bbkbbbbkbb"
        z[5] = ".bbbkkbbb."
    mal(bild, x, y, z, {**BAERF, "w": (255, 255, 255), **(farben or {})})


def zzz(bild, f, x, y=2, farbe=(200, 210, 255)):
    """Ein Schlaf-Z (3×3), steigt nur zwei Zeilen und bleibt dabei ganz im Bild."""
    u = f % 40
    if u < 32:
        x, y = round(x) + u // 12, round(y) - u // 12
        for dx, dy in ((0, 0), (1, 0), (2, 0), (1, 1), (0, 2), (1, 2), (2, 2)):
            bild.setze(x + dx, y + dy, farbe)
