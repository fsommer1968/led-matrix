"""Figuren und Kniffe der achtundvierzigsten Welle in hellen Farben: Keks, Stier, Gespenst, eine Figur, die sich vorbeugt, und Spritzer."""
import math

from _form import mal
from _stell import zu

STIER = ["..........h..h.", "..........hsss.", ".sssss...sssss.", "ssssssssssssksm", "sssssssssssssmm", "ssssssssssssmmn", "sssssssssss.mm.", ".ssssssssss....", ".ss.ss..ss.ss..", ".dd.dd..dd.dd.."]
STIERF = {"h": (255, 240, 200), "s": (170, 70, 60), "k": (255, 255, 255), "m": (240, 170, 150), "n": (120, 40, 60), "d": (90, 40, 70)}
GEIST = ["..www..", ".wwwww.", "wwkwkww", "wwkwkww", "wwwwwww", "wwwwwww", "wwwwwww", "w.www.w"]
KEKS = [".kkk.", "kckkk", "kkkck", "kkckk", ".kkk."]
KEKSF = {"k": (240, 176, 90), "c": (120, 56, 30)}


def keks(b, x, y, rest=1.0):
    """Runder Keks, 5×5, Mitte bei (x, y); rest < 1 = von links angebissen."""
    x, y = round(x), round(y)
    for dy, z in enumerate(KEKS):
        for dx, c in enumerate(z):
            if c != "." and dx >= 5 * (1 - rest):
                b.setze(x - 2 + dx, y - 2 + dy, KEKSF[c])


def stier(b, x, y, f, links=False, scharrt=False, zu_=False, farben=None):
    """Stier von der Seite, 15 breit und 10 hoch, schaut nach rechts."""
    z = list(STIER)
    if zu_ or zu(f, 52, 12):
        z[3] = "sssssssssssssmm"
    if scharrt and (f // 3) % 2:
        z[-2], z[-1] = ".ss.ss..ss..ss.", ".dd.dd..dd...dd"
    mal(b, x, y, z, {**STIERF, **(farben or {})}, links)


def geist(b, x, y, f, farbe=(255, 255, 255), froh=False, schreck=False, versatz=0):
    """Kleines Gespenst, 7 breit und 8 hoch; der Saum weht."""
    z = list(GEIST)
    if zu(f, 50, 10 + versatz) or froh and (f // 9 + versatz) % 2:
        z[2] = "wwwwwww"
    if schreck:
        z[5] = "wwwkwww"
        z[4] = "wwwkwww"
    elif froh:
        z[4] = "wwkkkww"
    if (f // 5 + versatz) % 2:
        z[-1] = "ww.w.ww"
    mal(b, x + 0.5, y, z, {"w": farbe, "k": (40, 30, 90)})


def geneigt(b, x, y, zeilen, farben, weit, tief=0, links=False):
    """Figur, die sich oben um weit Spalten (nach rechts positiv) und tief Zeilen vorbeugt, unten fest steht; Mitte x, Füße y."""
    breit, n = max(map(len, zeilen)), len(zeilen)
    x0 = round(x - breit / 2)
    for k in range(n - 1, -1, -1):
        p = (n - 1 - k) / (n - 1)
        z = zeilen[k].ljust(breit, ".")
        b.figur(x0 + round(weit * p * p), round(y) - n + 1 + k + round(tief * p), [z], farben, spiegeln=links)


def spritzer(b, x, y, u, farbe, n=7, kraft=2.4, dauer=16):
    """Tropfen spritzen ab u = 0 nach oben auseinander und fallen wieder herunter."""
    if 0 <= u < dauer:
        for k in range(n):
            w = math.pi * (k + 0.5) / n
            v = kraft * (0.8 + 0.2 * (k % 2))
            py = y - v * math.sin(w) * u * 0.55 + 0.075 * u * u
            if py <= y + 1:
                b.setze(x + v * math.cos(w) * u * 0.5, py, farbe)
