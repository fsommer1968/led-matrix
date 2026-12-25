"""Figuren und Kniffe der zweiundsiebzigsten Welle in hellen Farben: kräftige kleine Ziffern, dicker Fisch, Eisbär im Sitzen und auf dem Rücken, winziges Schaf, Punktlinie im Halbkreis und Feuerwerk, das Figuren frei lässt."""
import math

from _form import mal
from _stell import mischen, zu

DUNKEL = (24, 14, 40)
ZIFFERN = {
    "3": ["yyyy.", "...yy", "...yy", ".yyy.", "...yy", "...yy", "yyyy."],
    "2": [".yyy.", "yy.yy", "...yy", "..yy.", ".yy..", "yy...", "yyyyy"],
    "1": ["..yy.", ".yyy.", "..yy.", "..yy.", "..yy.", "..yy.", ".yyyy"],
    "0": [".yyy.", "yy.yy", "yy.yy", "yy.yy", "yy.yy", "yy.yy", ".yyy."]}


def ziffer(b, z, x, y, farbe):
    """Kräftige Ziffer, 5 breit und 7 hoch: Mitte bei x, unterste Zeile y."""
    mal(b, x + 0.5, y, ZIFFERN[z], {"y": farbe})


DICKFISCH = ["....oooo...", "oo.ooooooo.", "ooooooooWko", "oo.oyyyyoor", "o...yyyyy.."]


def dickfisch(b, x, y, f, links=False, froh=False, farbe=(255, 146, 50)):
    """Dicker Fisch mit großem Auge, 11 breit und 5 hoch, schaut nach rechts; y = unterste Zeile; die Schwanzflosse schlägt."""
    z = list(DICKFISCH)
    if (f // 4) % 2:
        z[1], z[4] = "." + z[1][1:], "." + z[4][1:]
    if froh and (f // 9) % 2 or zu(f, 50, 14):
        z[2] = z[2].replace("Wk", "dd")
    mal(b, x + 0.5, y, z, {"o": farbe, "d": (170, 72, 30), "y": (255, 214, 110), "W": (255, 255, 255), "k": DUNKEL, "r": (214, 60, 70)}, links)


EISBAER = [".ww....ww.", "wwwwwwwwww", "wwkwwwwkww", "wwwwggwwww", ".wwgkkgww.", ".wwwggwww.", "wwwwwwwwww", "wwwggggwww", "gwwggggwwg"]
EF = {"w": (246, 249, 255), "g": (196, 210, 244), "k": (30, 24, 60)}


def eisbaer(b, x, y, f, staunt=False, froh=False):
    """Eisbär sitzt von vorn, 10 breit und 9 hoch."""
    z = list(EISBAER)
    if froh and (f // 9) % 2 or zu(f, 50, 16) and not staunt:
        z[2] = "wwgwwwwgww"
    if staunt:
        z[5] = ".wwwkkwww."
    mal(b, x, y, z, EF)


def eisbaer_treibt(b, x, y, f):
    """Eisbär liegt auf dem Rücken im Wasser: links das Gesicht, dann der runde Bauch, rechts die Füße; y = Wasserlinie, der Bauch endet fünf Zeilen darüber."""
    x, y = round(x), round(y)
    w, g = EF["w"], EF["g"]
    for k, (a, e) in enumerate(((-6, 8), (-8, 10), (-9, 11), (-9, 12), (-9, 12))):
        b.rechteck(x + a, y - 4 + k, e - a + 1, 1, w)
    b.rechteck(x - 4, y - 1, 12, 1, g)
    for dx in (11, 15):                                 # zwei Füße mit grauen Sohlen
        b.rechteck(x + dx, y - 5, 3, 5, w)
        b.rechteck(x + dx + 1, y - 4, 1, 2, g)
    z = EISBAER[:6]
    if (f // 11) % 2:
        z = [*z[:2], "wwgwwwwgww", *z[3:]]
    mal(b, x - 13, y - 1, z, EF)


LAMM = [".www..", "kwwww.", "kkwwww", ".wwww.", ".k..k."]


def lamm(b, x, y, f, links=True, geht=False, zu_=False, beine=True):
    """Winziges Schaf, 6 breit und 5 hoch, schaut im Muster nach links."""
    z = list(LAMM)
    if geht and (f // 3) % 2:
        z[-1] = "..kk.."
    if not beine:
        z = z[:-1]
    mal(b, x, y, z, {"w": (252, 252, 255), "k": (104, 92, 160)}, links=not links)


def himmelsfeuer(b, f, blumen, grund):
    """Bunte Blumen platzen der Reihe nach; blumen = (Bild, x, y, Halbmesser, Farbe) – die Orte so wählen, dass sie keine Figur berühren."""
    for t, x, y, r, c in blumen:
        u = f - t
        if not 0 <= u < 28:
            continue
        aussen = min(r, u * r / 8)
        innen = 0 if u < 14 else r * (u - 14) / 14
        for k in range(8):
            sx, sy = round(math.cos(k * math.pi / 4)), round(math.sin(k * math.pi / 4))
            for q in range(1, int(aussen) + 1):
                if q >= innen and (k % 2 == 0 or aussen >= q + 0.6):
                    d = q if k % 2 == 0 else round(q * 0.75)
                    f_ = (255, 250, 210) if q < r * 0.5 else c
                    b.setze(x + d * sx, y + d * sy, f_ if u < 20 else mischen(grund, f_, 0.6))
        if u < 12:                                      # erst ein Punkt, dann ein kleiner runder Kern
            b.setze(x, y, (255, 250, 210))


def halbkreis(x, y, rx, ry, n, unten=False):
    """n Orte in gleichen Winkeln auf einem halben Oval über (oder unter) der Linie y."""
    s = 1 if unten else -1
    return [(x - rx * math.cos(math.pi * k / (n - 1)), y + s * ry * math.sin(math.pi * k / (n - 1))) for k in range(n)]
