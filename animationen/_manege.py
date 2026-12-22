"""Figuren der einundvierzigsten Welle in hellen Farben: Gans, Schneemann mit Laune, Wolf im Bett, Esel, Igel, Fuchs, Rabe, Storch, Löwe, Affe, Nilpferd und ein paar Kniffe."""
import math

from _form import mal
from _stell import zu

GANS = [".......yy.", "......ykyo", "......yyyo", ".......yy.", ".y....yyy.", "yyyyyyyyy.", ".yyyyyyyy.", "..yyyyyy..", "...o..o..."]
GANSF = {"y": (255, 205, 40), "k": (30, 16, 30), "o": (255, 120, 40)}

SCHNEEMANN = ["...hhhhh...", "...hhhhh...", "..hhhhhhh..", "..wwwwwww..", "..wkwwwkw..", "..wwwoooo..", "..wmwwwmw..", "..wwmmmww..", "..rrrrrrr..", ".wwwwwwwww.", "wwwwwkwwwww", "wwwwwwwwwww", "wwwwwkwwwww", ".wwwwwwwww."]
SCHNEEMANNF = {"h": (70, 50, 130), "w": (255, 255, 255), "k": (24, 18, 50), "o": (255, 130, 30), "m": (90, 60, 120), "r": (235, 45, 65)}

ESEL = ["........g.g..", "........g.g..", "........ggg..", ".......ggkgg.", "......ggggggw", ".ggggggggg.ww", "ggggggggg....", "ggggggggg....", "g.gg...gg....", "..gg...gg...."]
ESELF = {"g": (160, 168, 206), "k": (20, 14, 40), "w": (240, 240, 250)}

IGEL = [".S.S.S....", ".ssSssSg..", "sSssssggk.", "sssSssgggn", ".sSsssggg.", "..g...g..."]
IGELF = {"s": (168, 100, 66), "S": (236, 188, 140), "g": (252, 214, 172), "k": (24, 14, 34), "n": (60, 24, 44)}

FUCHS = ["..........f..f.", "ww........ffff.", "wffff....fffff.", ".ffffffffffkffk", "...fffffffffww.", "...ffffffff....", "...f.f...f.f..."]
FUCHSSITZT = ["....f..f..", "....ffff..", "....fkfff.", "....fffffn", "....ffww..", "t..ffww...", "tt.fffw...", "ttfffff...", ".wwff.ff.."]
FUCHSF = {"f": (255, 120, 30), "w": (255, 250, 240), "k": (24, 14, 30), "t": (255, 120, 30), "n": (24, 14, 30), "r": (220, 50, 80)}

LOEWE = ["..mmmmmmm..", ".mmhhhhhmm.", "mmfffffffmm", "mhfkfffkfhm", "mhffwnwffhm", "mhfwwwwwfhm", ".mmfwwwfmm.", "..mmmmmmm..", "...fffff...", "..fffffff..", "..fffffff..", "..ww...ww.."]
LOEWEF = {"m": (214, 90, 26), "h": (245, 140, 44), "f": (255, 205, 100), "w": (255, 240, 200), "k": (30, 16, 30), "n": (190, 70, 60), "r": (150, 24, 50)}

NILKOPF = ["..hh...hh..", "...hhhhh...", "..hkhhhkh..", ".mmmmmmmmm.", ".mmnmmmnmm.", ".mmmmmmmmm."]
NILLEIB = [".hhhhhhhhh.", "hhhhhhhhhhh", "hhhhmmmhhhh", ".hhhmmmhhh.", "..hh...hh.."]
NILF = {"h": (150, 140, 215), "m": (196, 186, 242), "n": (90, 76, 140), "k": (20, 14, 40), "r": (120, 24, 60), "z": (255, 120, 150)}


def tier(b, x, y, f, zeilen, farben, links=False, geht=False, zu_=False, versatz=0, haut=None, takt=54):
    """Beliebige Figur: Mitte unten bei (x, y); blinzelt (haut = Farbzeichen der Lider) und hebt beim Gehen die Füße."""
    z = list(zeilen)
    if haut and (zu_ or zu(f, takt, 12 + versatz)):
        z = [r.replace("k", haut) for r in z]
    if geht and (f // 4) % 2:
        z[-1] = z[-1][1:] + "."
    mal(b, x, y, z, farben, links)


def schneemann(b, x, y, f, froh=False, traurig=False, wackelt=0, links=True, zu_=False):
    """Schneemann mit Laune, 11 breit und 14 hoch; wackelt = Ausschlag des Bauchs."""
    z = list(SCHNEEMANN)
    if traurig:
        z[6], z[7] = "..wwmmmww..", "..wmwwwmw.."
    if zu_ or zu(f, 54, 20) or froh and (f // 8) % 2:
        z[4] = "..wwwwwww.."
    if not wackelt:
        mal(b, x, y, z, SCHNEEMANNF, links)
        return
    s = wackelt if (f // 3) % 2 else -wackelt
    mal(b, x, y - 5, z[:9], SCHNEEMANNF, links)
    mal(b, x + s, y, z[9:], SCHNEEMANNF, links)


def funkeln(b, f, x, y, farbe=(255, 240, 150), weit=4):
    """Kleiner Kranz aus Funken, die im Wechsel aufleuchten."""
    for k in range(6):
        if (f // 3 + k) % 2:
            w = k * math.pi / 3
            b.setze(x + weit * math.cos(w), y + weit * 0.8 * math.sin(w), farbe)


def herzen(b, f, t, orte, takt=26, farbe=(255, 70, 120)):
    """Kleine Herzen steigen ab t an den Orten auf und beginnen wieder von vorn."""
    for k, (x, y) in enumerate(orte):
        u = f - t - 7 * k
        if u >= 0:
            u %= takt
            if u < takt - 6:
                yy = y - u // 6
                for dx, dy in ((0, 0), (2, 0), (0, 1), (1, 1), (2, 1), (1, 2)):
                    b.setze(x + dx, yy + dy, farbe)


def note(b, x, y, farbe, gross=False):
    """Achtelnote, 3 breit und 4 hoch (gross: 5 breit und 7 hoch)."""
    x, y = round(x), round(y)
    if gross:
        b.rechteck(x + 2, y, 1, 6, farbe)
        b.rechteck(x + 3, y, 2, 2, farbe)
        b.rechteck(x, y + 5, 3, 2, farbe)
    else:
        b.rechteck(x + 1, y, 1, 3, farbe)
        b.setze(x + 2, y, farbe)
        b.rechteck(x, y + 3, 2, 1, farbe)


def blase(b, x, y, rx, ry, farbe=(250, 250, 255), nach=None):
    """Denkblase um (x, y); nach = Ort des Kopfes, zu dem zwei Pünktchen führen."""
    from _form import oval
    oval(b, x, y, rx, ry, farbe)
    if nach:
        for p in (0.55, 0.85):
            b.setze(x + (nach[0] - x) * p, y + (nach[1] - y) * p, farbe)
