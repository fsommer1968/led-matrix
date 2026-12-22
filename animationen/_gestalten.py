"""Kleine Gestalten der achtundzwanzigsten Welle: winzige Maus, Bär von vorn, Kuh und ein paar Bewegungen."""
import math

from _form import mal
from _stell import zu

MAUS = [".aa...", ".bbbb.", ".bbkba", ".bbbb.", "abbb.."]
MF = {"a": (255, 120, 160), "b": (185, 188, 210), "k": (10, 10, 20)}

BAER = [".bb.......bb.", "bobb.bbb.bbob", ".bbbbbbbbbbb.", ".bbkbbbbbkbb.", ".bbbbnnnbbbb.", "..bbnnknnbb..", "..bbbnnnbbb..", ".bbbbbbbbbbb.", "bbbbooooobbbb", "bbbbooooobbbb", ".bbbooooobbb.", ".bbbb...bbbb."]
BF = {"b": (178, 104, 48), "o": (235, 175, 110), "n": (245, 205, 150), "k": (15, 10, 15)}


def maus(bild, x, y, f, links=False, schal=None, versatz=0, zu_=False):
    """Winzige Maus, 6 breit und 5 hoch, Mitte bei x, Füße auf y; schal = Farbe des Halstuchs."""
    z = list(MAUS)
    if zu_ or zu(f, 44, 8 + versatz):
        z[2] = z[2].replace("k", "b")
    if schal:
        z[3] = ".sssb."
    mal(bild, x, y, z, {**MF, "s": schal or (0, 0, 0)}, links)


def baer(bild, x, y, f, farben=None, froh=False, schreck=False):
    """Dicker Bär von vorn, 13 breit und 12 hoch."""
    z = list(BAER)
    if froh or zu(f, 50) and not schreck:
        z[3] = z[3].replace("k", "o")
    if froh or schreck:
        z[6] = "..bbbkkkbbb.."
    mal(bild, x, y, z, {**BF, **(farben or {})})


def huepft(f, hoch=2, takt=11, versatz=0):
    return round(hoch * abs(math.sin((f + versatz) * math.pi / takt)))


def wurf(p, x0, y0, x1, y1, hoch):
    """Ort auf einem Wurfbogen, p von 0 bis 1."""
    return x0 + (x1 - x0) * p, y0 + (y1 - y0) * p - 4 * hoch * p * (1 - p)
