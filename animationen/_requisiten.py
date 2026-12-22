"""Gemeinsame Figuren der sechsunddreißigsten Welle in hellen Farben: Weihnachtsmann, Katerkopf, Ente, Käse, Sprechzeichen und ein Fenster mit Rahmen."""
from _form import mal
from _stell import zu

SANTA = ["....ww..", "..rrrw..", ".rrrrr..", ".wwwwww.", ".hhkhkh.", ".hhhhnn.", ".wwwwww.", "rrwwwwr.", "rrrwwrrh", "rryyyrr.", ".rrrrrr.", ".kk..kk."]
SANTAF = {"w": (255, 255, 255), "r": (230, 35, 50), "h": (245, 200, 165), "k": (40, 28, 56), "n": (250, 140, 120), "y": (255, 205, 50)}
KATER = ["o.....o", "oo...oo", "ooooooo", "ogkogko", "oownwoo", "wwwwwww", ".ooooo."]
KATERF = {"o": (255, 140, 40), "g": (120, 255, 120), "k": (20, 12, 36), "w": (255, 245, 230), "n": (255, 90, 130)}
KAESE = ["....y.", "..yyyy", "yyyyoy", "yoyyyy", "yyyyoy"]
KAESEF = {"y": (255, 215, 60), "o": (214, 140, 30)}


def santa(bild, x, y, f, links=False, geht=False, froh=False, blinzelt=True, farben=None, zeilen=None):
    """Weihnachtsmann, 8 breit und 12 hoch."""
    z = list(zeilen or SANTA)
    if blinzelt and zu(f, 50, 20) or froh and (f // 9) % 2:
        z[4] = z[4].replace("k", "h")
    if geht and (f // 4) % 2:
        z[-1] = "..kkkk.."
    mal(bild, x, y, z, {**SANTAF, **(farben or {})}, links)


def katerkopf(bild, x, y, blick=0, zu_=False, zunge=False, farben=None):
    """Katerkopf von vorn, 7 breit und 7 hoch; blick = -1 (nach links) oder 0/1 (nach rechts), unterste Zeile y."""
    z = list(KATER)
    if blick < 0:
        z[3] = "okgokgo"
    if zu_:
        z[3] = "ooooooo"
    if zunge:
        z[5] = "wwwnwww"
        z[6] = ".oonoo."
    mal(bild, x, y, z, {**KATERF, **(farben or {})})


def kaese(bild, x, y):
    """Käseecke, 6 breit und 5 hoch."""
    mal(bild, x, y, KAESE, KAESEF)


def rahmen(bild, x, y, b, h, farbe, innen=None):
    """Rechteckiger Rahmen, ein Pixel dick, wahlweise gefüllt."""
    if innen:
        bild.rechteck(x + 1, y + 1, b - 2, h - 2, innen)
    bild.rechteck(x, y, b, 1, farbe)
    bild.rechteck(x, y + h - 1, b, 1, farbe)
    bild.rechteck(x, y, 1, h, farbe)
    bild.rechteck(x + b - 1, y, 1, h, farbe)
