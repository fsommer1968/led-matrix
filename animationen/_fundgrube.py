"""Figuren und Kniffe der einundfünfzigsten Welle in hellen Farben: liegender Kater, schlafender Bär, Schaf, Hamster, Flamingo, Dackel, Küken, Locke, Reibe, Hüpfball, Pfannkuchen, Eichel, Duftband und ein nachfedernder Zeiger."""
import math

from _form import mal

LIEGT = [".o..o......", ".ooooooooo.", "ookkooooooo", "ownwooooooo", ".ooooooooo."]
LIEGTWACH = [".o..o......", ".ooooooooo.", "gkogkoooooo", "ownwooooooo", ".ooooooooo."]
LF = {"o": (255, 140, 40), "g": (150, 255, 150), "k": (30, 14, 36), "w": (255, 245, 230), "n": (255, 90, 130)}


def katerliegt(b, x, y, f, wach=False, rechts=False):
    """Kater liegt auf dem Bauch, 11 breit und 5 hoch, der Kopf links (rechts = gespiegelt)."""
    z = list(LIEGTWACH if wach else LIEGT)
    if not wach and (f // 14) % 2:
        z[1] = ".oooooooooo"
    mal(b, x, y, z, LF, rechts)


def kleinkeks(b, x, y, farbe=(240, 176, 90)):
    """Kleiner Keks 3×3 mit Schokoladenpunkt, Mitte bei (x, y)."""
    x, y = round(x), round(y)
    b.rechteck(x - 1, y - 1, 3, 3, farbe)
    b.setze(x + 1, y - 1, (120, 56, 30))
    b.setze(x - 1, y + 1, (120, 56, 30))


def feder(f, ziel, zug=0.16, reibung=0.72):
    """Winkel eines Zeigers, der dem Winkel ziel(k) mit leichtem Nachschwingen folgt (immer auf dem kürzesten Weg)."""
    w, v = ziel(0), 0.0
    for k in range(1, f + 1):
        d = (ziel(k) - w + math.pi) % (2 * math.pi) - math.pi
        v = (v + zug * d) * reibung
        w += v
    return w


def duftband(b, x0, x1, y, f, farben=((255, 120, 180), (255, 190, 220)), hub=1.4):
    """Zwei Zeilen dickes, wehendes Band von x0 bis x1 um Zeile y; wandert nach links."""
    for x in range(round(min(x0, x1)), round(max(x0, x1)) + 1):
        yy = round(y + hub * math.sin((x + f * 0.5) * 0.42))
        b.setze(x, yy, farben[0])
        b.setze(x, yy + 1, farben[1])


LOCKE = ["..www..", ".wdddw.", "wdwwwdw", "wdwdwdw", "wdwddww", ".wwwww.", "..www.."]


def locke(b, x, y, links=False, hell=(250, 250, 255), dunkel=(150, 168, 224)):
    """Dicke Haarlocke, 7×7, Mitte bei (x, y)."""
    mal(b, x + 0.5, y + 3, LOCKE, {"w": hell, "d": dunkel}, links)


REIBE = ["..hhhh..", ".h....h.", "ssssssss", "sksskssk", "ssssssss", "skssksss", "ssssssss", "sksskssk", "ssssssss", "dddddddd"]


def reibe(b, x, y):
    """Küchenreibe mit Griff, 8 breit und 10 hoch."""
    mal(b, x, y, REIBE, {"h": (255, 90, 110), "s": (196, 208, 236), "k": (70, 84, 140), "d": (130, 146, 196)})


FLAMINGO = ["......ppp.", "......pkpw", "......p..n", "......pp..", ".......p..", ".ppppppp..", "pppppppp..", "pddddpp...", "..pppp...."]
FLAMINGOF = {"p": (255, 120, 170), "d": (255, 180, 205), "k": (40, 20, 50), "w": (255, 250, 235), "n": (60, 40, 80)}


def flamingo(b, x, y, beine=2, zu_=False, links=False, angewinkelt=1.0):
    """Flamingo, 10 breit und 14 hoch, Füße auf y; beine = 2, 1 (das andere ist angezogen) oder 0 (er schwebt)."""
    z = list(FLAMINGO)
    if zu_:
        z[1] = z[1].replace("k", "d")
    x, y, s = round(x), round(y), -1 if links else 1
    mal(b, x + (0 if not links else 0), y - 5, z, FLAMINGOF, links)
    bein, m = (255, 90, 120), x - s - (1 if not links else 0)
    if beine >= 1:
        b.rechteck(m, y - 4, 1, 5, bein)
        b.setze(m + s, y, bein)
    if beine == 2:
        b.rechteck(m + 2 * s, y - 4, 1, 5, bein)
        b.setze(m + 3 * s, y, bein)
    elif beine == 1:                                    # Knie nach vorn, Fuß unter dem Bauch
        b.rechteck(min(m + 2 * s, m + 3 * s), y - 4, 2, 1, bein)
        b.setze(m + 2 * s, y - 3, bein)
        b.setze(m + s, y - 2, bein)


def pfannkuchen(b, x, y, n, breit=9):
    """Stapel aus n Pfannkuchen, Mitte bei x, der unterste auf Zeile y."""
    for k in range(n):
        weg = (0, 1, -1)[k % 3] if 0 < k else 0
        b.rechteck(round(x) - breit // 2 + weg, y - k, breit, 1, (255, 200, 100) if k % 2 == 0 else (206, 118, 50))


BAERLIEGT = ["..bb.......", ".bbbbbbbb..", "bbkkbbbbbbb", "nnbbbbbbbbb", ".bbbbbbbbbb"]
BLF = {"b": (190, 114, 54), "k": (70, 34, 30), "n": (245, 208, 155)}
IGELF = {"s": (168, 100, 66), "h": (236, 188, 140), "g": (252, 214, 172), "k": (24, 14, 34), "n": (60, 24, 44)}


def baerliegt(b, x, y, f):
    """Schlafender kleiner Bär auf der Seite, 11 breit und 5 hoch, der Rücken hebt sich beim Atmen."""
    z = list(BAERLIEGT)
    if (f // 14) % 2:
        z[1] = ".bbbbbbbbb."
    mal(b, x, y, z, BLF)


SCHAF = ["...wwwwww.", ".wwwwwwwww", "kkwwwwwwww", "kekwwwwwww", "kkkwwwwww.", ".wwwwwwww.", "..k.k..k.k"]


def schaf(b, x, y, f, links=True, geht=False, froh=False, zu_=False):
    """Schaf, 10 breit und 7 hoch, schaut im Muster nach links."""
    z = list(SCHAF)
    if zu_ or f % 52 in (10, 11, 12) or froh and (f // 10) % 2:
        z[3] = z[3].replace("e", "k")
    if geht and (f // 4) % 2:
        z[-1] = "...kk..kk."
    mal(b, x, y, z, {"w": (250, 250, 255), "k": (96, 84, 150), "e": (255, 255, 255)}, links=not links)


HAMSTER = [".h...h.", "hhhhhhh", "hkhhhkh", "hwwnwwh", "hwwwwwh", ".hwwwh.", ".hhhhh.", ".p...p."]
HAMSTERF = {"h": (255, 176, 84), "k": (24, 14, 34), "w": (255, 244, 226), "n": (255, 90, 120), "p": (255, 130, 150)}


def hamster(b, x, y, f, backen=0.0, zu_=False, kaut=False):
    """Hamster von vorn, 7 breit und 8 hoch; backen = Halbmesser der vollen Backen (0 bis 3)."""
    x, y = round(x), round(y)
    if backen > 0.4:
        for s in (-1, 1):
            r = backen + (0.3 if kaut and (f // 3) % 2 else 0)
            for py in range(y - 7, y + 1):
                for px in range(x - 9, x + 10):
                    if math.hypot(px - x - s * (2 + backen * 0.9), py - (y - 3.4)) <= r + 0.3:
                        b.setze(px, py, HAMSTERF["h"] if math.hypot(px - x - s * (2 + backen * 0.9), py - (y - 3.4)) > r - 0.9 else (255, 214, 150))
    z = list(HAMSTER)
    if zu_ or f % 50 in (12, 13, 14):
        z[2] = "hhhhhhh"
    mal(b, x + 0.5, y, z, HAMSTERF)


def nuss(b, x, y):
    """Eichel mit Käppchen, 3×4, Mitte bei (x, y)."""
    x, y = round(x), round(y)
    b.setze(x, y - 2, (150, 74, 40))
    b.rechteck(x - 1, y - 1, 3, 1, (150, 74, 40))
    b.rechteck(x - 1, y, 3, 1, (255, 180, 80))
    b.setze(x, y + 1, (255, 180, 80))
    b.setze(x - 1, y, (255, 224, 150))


def huepfball(b, x, y, farbe, platt=0.0):
    """Runder Hüpfball mit Streifen und Griff, 7 breit und 6 hoch, Boden auf Zeile y; liefert die oberste Zeile."""
    x, y = round(x), round(y)
    hell = tuple(min(255, c + 100) for c in farbe)
    breiten = (2, 3, 3, 3, 3, 2) if platt < 0.4 else (3, 4, 4, 4, 3)
    for k, w in enumerate(breiten):
        b.rechteck(x - w, y - k, 2 * w + 1, 1, hell if k == 2 else farbe)
    oben = y - len(breiten) + 1
    b.rechteck(x + 3, oben - 1, 1, 2, farbe)                # der Griff
    b.setze(x + 4, oben - 2, farbe)
    return oben



DACKEL = ["...........dd...", "s.........bddd..", ".s........bdkddn", "..ddddddddbdddd.", "..dddddddddd....", "..dd.....dd....."]
DACKELF = {"d": (226, 140, 72), "b": (150, 76, 44), "k": (20, 12, 30), "n": (60, 34, 50), "s": (226, 140, 72)}


def dackel(b, x, y, f, links=False, froh=False, geht=False):
    """Dackel, 16 breit und 6 hoch, schaut nach rechts; froh = er wedelt."""
    z = list(DACKEL)
    if f % 48 in (10, 11, 12) or froh and (f // 9) % 2:
        z[2] = z[2].replace("k", "b")
    if froh and (f // 3) % 2:
        z[1], z[2] = ".s........bddd..", ".s" + z[2][2:]
    if geht and (f // 4) % 2:
        z[-1] = "...dd...dd......"
    mal(b, x, y, z, DACKELF, links)


KUEKEN = [".yy..", "ykyo.", "yyyy.", ".o.o."]
KUEKENF = {"y": (255, 226, 70), "k": (30, 16, 30), "o": (255, 130, 40)}


def kueken(b, x, y, f, links=False, geht=False, zu_=False, versatz=0):
    """Winziges Küken, 4 breit und 4 hoch, schaut nach rechts."""
    z = list(KUEKEN)
    if zu_ or (f + versatz) % 44 in (6, 7, 8):
        z[1] = "yyyo."
    if geht and ((f + versatz) // 3) % 2:
        z[-1] = "..o.."
    mal(b, x, y, z, KUEKENF, links)
