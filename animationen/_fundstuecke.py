"""Figuren und Kniffe der einundsechzigsten Welle in hellen Farben: große Ziffern, See, Schwan, Farbklecks mit Gesicht, Überblenden, Sprünge auf etwas hinauf, ohne es zu verdecken, und ein Rand, der Figuren vor bunten Dingen lesbar macht."""
import math

from _form import mal
from _stell import zu

ZWEI = [".yyyyy.", "yyyyyyy", "yy...yy", ".....yy", "....yyy", "...yyy.", "..yyy..", ".yyy...", "yyyyyyy", "yyyyyyy"]
DREI = [".yyyyy.", "yyyyyyy", "yy...yy", ".....yy", "..yyyy.", "..yyyy.", ".....yy", "yy...yy", "yyyyyyy", ".yyyyy."]
SCHWAN = [".www.......", "wwkww......", "oowwww.....", "o...ww.....", "....ww.....", "...www.....", "..www....ww", ".wwwwwwwwww", ".wwwwwwwww.", "..wwwwwww.."]
SCHWANF = {"w": (255, 255, 255), "k": (24, 18, 50), "o": (255, 140, 30), "y": (255, 214, 60)}


def see(b, x0, x1, f, y=13, wasser=(30, 92, 190), hell=(120, 180, 240)):
    """Wasser von Spalte x0 bis x1 ab Zeile y mit zwei wandernden Glanzstrichen."""
    b.rechteck(x0, y, x1 - x0 + 1, 16 - y, wasser)
    for k in range(3):
        x = x0 + (7 + 13 * k + f // 8) % max(1, x1 - x0 - 2)
        b.rechteck(x, y + 1 + k % 2, 3, 1, hell)


def klecks(b, x, y, f, farbe, augen="auf", mund="", versatz=0):
    """Farbklecks mit Gesicht, 9 breit und 8 hoch, Füße auf y; mund: froh, traurig oder nichts."""
    from _form import oval
    x, y = round(x), round(y)
    oval(b, x, y - 3.5, 4, 3.5, farbe)
    k = (24, 14, 50)
    if augen == "zu" or augen == "auf" and zu(f, 50, 12 + versatz):
        for s in (-2, 2):
            b.rechteck(x + s - (s > 0), y - 4, 2, 1, k)
    else:
        for s in (-2, 2):
            b.rechteck(x + s, y - 5, 1, 2, k)
    if mund:
        b.rechteck(x - 1, y - 2 + (mund == "froh"), 3, 1, k)
        for s in (-2, 2):
            b.setze(x + s, y - 2 + (mund == "traurig"), k)


def drehpunkt(x, y, laenge, winkel):
    """Endpunkt einer Strecke ab (x, y); winkel im Bogenmaß, 0 = nach rechts, im Uhrzeigersinn."""
    return x + laenge * math.cos(winkel), y + laenge * math.sin(winkel)


def mischbild(ziel, a, p):
    """Legt das Bild a mit dem Anteil p über ziel (grob gestuft)."""
    from _stell import mischen
    p = round(p * 6) / 6
    for y in range(16):
        for x in range(64):
            ziel.px[y][x] = mischen(ziel.px[y][x], a.px[y][x], p)


def malfest(b, x, y, zeilen, farben, links=False):
    """Wie mal, aber x ist die linke Spalte."""
    breit = max(map(len, zeilen))
    mal(b, round(x) + breit / 2, y, zeilen, farben, links)


def hoch_dann_rueber(p, x0, y0, x1, y1, drueber=1):
    """Sprung auf etwas Hohes, ohne es unterwegs zu verdecken: erst steil hinauf, dann hinüber und aufsetzen (p von 0 bis 1)."""
    p = min(1, max(0, p))
    if p < 0.5:
        q = p * 2
        return x0 + (x1 - x0) * 0.12 * q, y0 + (y1 - drueber - y0) * (1 - (1 - q) ** 2)
    q = p * 2 - 1
    return x0 + (x1 - x0) * (0.12 + 0.88 * q), y1 - drueber + drueber * q * q


def rueber_dann_tief(p, x0, y0, x1, y1):
    """Der Weg zurück: erst zur Seite, dann im Fallen hinunter."""
    x, y = hoch_dann_rueber(1 - p, x1, y1, x0, y0)
    return x, y


def abgesetzt(b, zeichne, rand):
    """Zeichnet eine Figur mit zeichne(ebene) und legt ringsum einen Rand in der Farbe rand, damit sie vor bunten Dingen lesbar bleibt."""
    from _fundus import ebene
    e = ebene()
    zeichne(e)
    voll = [(x, y) for y in range(16) for x in range(64) if e.px[y][x] is not None]
    for x, y in voll:
        for dx, dy in ((1, 0), (-1, 0), (0, -1)):
            b.setze(x + dx, y + dy, rand)
    for x, y in voll:
        b.setze(x, y, e.px[y][x])
