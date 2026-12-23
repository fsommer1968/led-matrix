"""Figuren und Kniffe der fünfundfünfzigsten Welle in hellen Farben: Vielecke, kleiner Nikolaus, Christbaum mit Augen, Bauchpinguin, Pinguinkind, Seehund, Fisch, kleiner Elefant, Hase mit sichtbaren Augen und runde Kugel."""
import math

from _form import mal
from _stell import zu

NIKO = ["..rr..", ".rggr.", ".rrrr.", ".hkhk.", ".wwww.", "rrwwrr", "hrwwrh", ".rrrr."]
NIKOF = {"r": (235, 40, 60), "g": (255, 210, 60), "h": (245, 200, 165), "k": (20, 15, 40), "w": (255, 255, 255)}
BAUM = ["....g....", "...ggg...", "..ggggg..", "...ggg...", "..ggggg..", ".ggggggg.", "..ggggg..", ".ggggggg.", "ggggggggg", "...sss..."]
BAUMF = {"g": (0, 150, 66), "s": (206, 128, 76)}
KLEINPINGU = [".kkk.", "kwkwo", ".wwwg", "ggggg", ".ggg.", ".o.o."]
KPF = {"k": (52, 62, 122), "w": (255, 255, 255), "g": (176, 190, 226), "o": (255, 150, 30)}
BAUCHPINGU = [".......kkk.", ".kkkkkkkwkoo", "kkkkkkkkkwo.", "okwwwwwwww..", ".owwwwwww..."]
BPF = {"k": (52, 62, 122), "w": (255, 255, 255), "o": (255, 150, 30)}
SEEHUND = ["..ggg......", ".gkggg.....", "ngggggg....", "mmgggggg...", ".gggggggg..", ".ggggggggg.", "ff.ggggffgg"]
SHF = {"g": (150, 166, 212), "k": (16, 14, 40), "n": (50, 44, 90), "m": (226, 232, 255), "f": (110, 124, 180)}
FISCH = ["f..ff.", "ffffkf", "f..ff."]
ELEFANTCHEN = ["...bbbbbbb..", ".bbbeeebbbb.", "bbbbeeebkbb.", "bbbbeeebbbbb", "bbbbbebbb.bb", "bbbbbbbbb.bb", ".bbb..bbb.b.", ".ddd..ddd..."]
EF = {"b": (150, 170, 222), "e": (236, 165, 200), "k": (15, 15, 40), "d": (104, 122, 184)}


def vieleck(b, punkte, farbe):
    """Gefülltes Vieleck aus beliebigen (auch krummen) Eckpunkten."""
    xs, ys = [p[0] for p in punkte], [p[1] for p in punkte]
    for y in range(math.floor(min(ys)), math.ceil(max(ys)) + 1):
        for x in range(math.floor(min(xs)), math.ceil(max(xs)) + 1):
            drin = False
            for (x0, y0), (x1, y1) in zip(punkte, punkte[1:] + punkte[:1]):
                if (y0 > y + 0.01) != (y1 > y + 0.01) and x < (x1 - x0) * (y + 0.01 - y0) / (y1 - y0) + x0:
                    drin = not drin
            if drin:
                b.setze(x, y, farbe)


def niko(b, x, y, f, links=False, geht=False, froh=False, stab=True):
    """Kleiner Nikolaus mit Bischofsmütze und Stab, 6 breit und 8 hoch."""
    z = list(NIKO)
    if zu(f, 52, 20) or froh and (f // 9) % 2:
        z[3] = ".hhhh."
    if geht and (f // 4) % 2:
        z[-1] = "..rr.."
    mal(b, x, y, z, NIKOF, links)
    if stab:
        s = -1 if links else 1
        x = round(x) + (3 if not links else -4)
        b.rechteck(x, round(y) - 6, 1, 7, NIKOF["g"])
        b.setze(x + s, round(y) - 7, NIKOF["g"])
        b.setze(x, round(y) - 7, NIKOF["g"])
        b.setze(x + 2 * s, round(y) - 6, NIKOF["g"])


def baeumchen(b, x, y, f, licht=False, augen=False, froh=False):
    """Kleiner Christbaum, 9 breit und 10 hoch, auf Wunsch mit Augen und mit Lichtern."""
    mal(b, x + 0.5, y, BAUM, BAUMF)
    x, y = round(x), round(y)
    if augen:
        if zu(f, 46, 12) or froh and (f // 9) % 2:
            b.setze(x - 1, y - 4, (0, 60, 40))
            b.setze(x + 1, y - 4, (0, 60, 40))
        else:
            for s in (-1, 1):
                b.setze(x + s, y - 4, (20, 14, 40))
                b.setze(x + s, y - 5, (255, 255, 255))
    if licht:
        for k, (dx, dy, c) in enumerate(((-3, -1, (255, 70, 80)), (1, -1, (90, 190, 255)), (4, -1, (255, 215, 60)), (-3, -4, (255, 120, 220)), (3, -4, (255, 90, 60)),
                                         (-1, -7, (255, 215, 60)), (2, -7, (120, 200, 255)))):
            b.setze(x + dx, y + dy, c if (f // 9 + k) % 3 else tuple(v // 2 for v in c))
        for dx, dy in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)):
            b.setze(x + dx, y - 10 + dy, (255, 225, 90))


def kleinpinguin(b, x, y, f, links=False, froh=False, versatz=0):
    """Graues Pinguinkind, 5 breit und 6 hoch."""
    z = list(KLEINPINGU)
    if zu(f, 50, 10 + versatz) or froh and (f // 8) % 2:
        z[1] = "kwwwo"
    mal(b, x + 0.5, y, z, KPF, links)


def seehund(b, x, y, f, links=True, froh=False, weit=0):
    """Seehund, 11 breit und 7 hoch, schaut im Muster nach links; weit = um so viele Spalten reckt er den Kopf vor."""
    z = list(SEEHUND)
    if zu(f, 52, 16) or froh and (f // 9) % 2:
        z[1] = z[1].replace("k", "g")
    if not weit:
        mal(b, x, y, z, SHF, not links)
        return
    s = -1 if links else 1
    mal(b, x, y, [r if n > 3 else "." * 11 for n, r in enumerate(z)], SHF, not links)
    for k in range(round(weit) + 1):
        mal(b, x + s * k, y - 3, z[:4], SHF, not links)


def fisch(b, x, y, farbe=(255, 150, 70), links=False):
    """Fisch, 6 breit und 3 hoch, Mitte bei (x, y)."""
    mal(b, x, y + 1, FISCH, {"f": farbe, "k": (20, 14, 40)}, links)


def elefantchen(b, x, y, f, links=False, froh=False, zu_=False, ruessel=0):
    """Kleiner Elefant, 12 breit und 8 hoch, schaut nach rechts; ruessel = 1: er hebt ihn."""
    z = list(ELEFANTCHEN)
    if zu_ or zu(f, 52, 14) or froh and (f // 9) % 2:
        z[2] = z[2].replace("k", "b")
    if ruessel:
        z[2], z[3], z[4], z[5], z[6] = z[2][:11] + "b", "bbbbeeebbbbb", "bbbbbebbb...", "bbbbbbbbb...", ".bbb..bbb..."
    mal(b, x, y, z, EF, links)
    if ruessel:
        s = -1 if links else 1
        x = round(x) + (6 if not links else -7)
        b.rechteck(x, round(y) - 7, 1, 3, EF["b"])
        b.setze(x + s, round(y) - 7, EF["b"])


def laeuft(f, t0, t1, a, e):
    """Gleichmäßiger Weg von a nach e; liefert (x, läuft gerade?)."""
    p = min(1, max(0, (f - t0) / (t1 - t0)))
    return a + (e - a) * p, 0 < p < 1


HAESCHEN = [".w..w.", ".p..p.", ".wwww.", "wkwwkw", "wwppww", ".wwww.", "wwwwww", ".w..w."]
HAF = {"w": (246, 246, 255), "p": (255, 150, 180), "k": (20, 15, 40)}


def haeschen(b, x, y, f, froh=False, versatz=0):
    """Hase von vorn wie in _figurinen, 6 breit und 8 hoch, aber mit breitem Kopf: die Augen bleiben auch vor dunklem Grund sichtbar."""
    z = list(HAESCHEN)
    if froh and (f // 10) % 2 or zu(f, 52, 10 + versatz):
        z[3] = "wpwwpw"
    mal(b, x, y, z, HAF)


def ball(b, x, y, farbe):
    """Runde Kugel, 4 breit und 4 hoch, mit Glanzpunkt; unterste Zeile y."""
    mal(b, x, y, [".cc.", "cccc", "cccc", ".cc."], {"c": farbe})
    b.setze(round(x - 2) + 1, round(y) - 2, (255, 255, 255))
