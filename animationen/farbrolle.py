"""Der Wichtel streicht mit einer großen Farbrolle die bunte Herbstlandschaft weiß, das Dach, den Baum und aus Versehen auch den braunen Hasen. Da nimmt der weiße Hase die Rolle und streicht den Wichtel an, und fertig ist der Schneemann."""
from basis import Bild
from szene import eff, szene
from _buehne import huepft, scheibe, weich
from _figurinen import HASE, WICHTEL, WICHTELF
from _form import mal, oval

NAME = "farbrolle"
TITEL = "Die Winterrolle"
MODELL = "Opus 5.6"

HIMMEL = (90, 160, 235)
WEISS_, KALT = (250, 252, 255), (176, 194, 236)
HERBST = {"boden": (150, 150, 40), "tief": (110, 100, 30), "dach": (215, 70, 50), "laub": (245, 140, 30), "wand": (240, 205, 130), "stamm": (120, 66, 34)}
WINTER = {"boden": WEISS_, "tief": KALT, "dach": WEISS_, "laub": WEISS_, "wand": (240, 205, 130), "stamm": (120, 66, 34)}
FELL = {"w": (176, 104, 54), "p": (255, 160, 150), "k": (20, 15, 40)}
SCHNEEFELL = {"w": WEISS_, "p": (255, 150, 180), "k": (20, 15, 40)}
HX = 49                                                 # hier sitzt der Hase
MALT, FERTIG, GEMERKT, HOLT, STREICHT, SCHNEEMANN, ENDE = 14, 104, 112, 136, 156, 184, 244


def landschaft(b, c):
    b.rechteck(0, 0, 64, 13, HIMMEL)
    b.rechteck(0, 13, 64, 1, c["boden"])
    b.rechteck(0, 14, 64, 2, c["tief"])
    b.rechteck(12, 8, 11, 5, c["wand"])                 # Haus
    b.rechteck(14, 10, 2, 2, (90, 60, 120))
    b.rechteck(19, 10, 2, 3, (150, 80, 40))
    for k, h in enumerate((2, 4, 6)):
        b.rechteck(17 - h, 5 + k, 2 * h + 1, 1, c["dach"])
    b.rechteck(35, 9, 2, 4, c["stamm"])                 # Baum
    scheibe(b, 35.5, 5, 4, c["laub"])


_A, _W = Bild(), Bild()
landschaft(_A, HERBST)
landschaft(_W, WINTER)


def rollort(f):
    """Bis hierher (x) ist schon alles weiß."""
    return -4 + 60 * min(1, max(0, (f - MALT) / (FERTIG - MALT)))


def hinten(bild, f, leer):
    rx = round(rollort(f)) + 2 if f < FERTIG else 64
    for y in range(16):
        for x in range(64):
            leer.px[y][x] = _A.px[y][x]
            bild.px[y][x] = (_W if x < rx else _A).px[y][x]


def rolle(bild, gx, gy, x, y, senkrecht=True):
    """Farbrolle: Stiel vom Griff (gx, gy) zur Walze bei (x, y)."""
    bild.linie(round(gx), round(gy), round(x), round(y), (120, 70, 160))
    if senkrecht:
        bild.rechteck(round(x) + 1, round(y) - 2, 3, 5, WEISS_)
        bild.rechteck(round(x) + 3, round(y) - 2, 1, 5, (200, 212, 245))
    else:
        bild.rechteck(round(x) - 2, round(y) - 3, 5, 3, WEISS_)
        bild.rechteck(round(x) - 2, round(y) - 3, 5, 1, (200, 212, 245))


def wichtel(bild, x, y, f, bis, links, froh=False):
    """bis = so viele Zeilen von unten sind schon weiß gestrichen."""
    z = [r for r in WICHTEL]
    if f % 50 < 3 or froh and (f // 10) % 2:
        z[3] = z[3].replace("k", "h")
    n = len(z)
    for r, zeile in enumerate(z):
        weiss = n - r <= bis
        farben = WICHTELF if not weiss else {"r": WEISS_, "h": WEISS_, "k": (20, 15, 40), "w": WEISS_, "g": WEISS_, "d": KALT}
        mal(bild, x, y - (n - 1 - r), [zeile], farben, links)


def extra(bild, f, leer):
    r = rollort(f)
    # Hase: braun, bis die Rolle über ihn geht
    getroffen = r > HX - 1
    hx, hy = HX, 13
    if f >= GEMERKT and f < GEMERKT + 14:
        hy -= huepft(f, 3, 7)
    if HOLT <= f:
        hx = HX - 3 * weich(f, HOLT, HOLT + 10)
    if f >= SCHNEEMANN + 6:
        hy -= huepft(f, 2)
    z = list(HASE)
    if f % 46 < 3:
        z[3] = z[3].replace("k", "w")
    mal(bild, hx, hy, z, SCHNEEFELL if getroffen else FELL)
    # Wichtel
    wx, wy, links = r - 4, 13, False
    bis = 0
    if f < FERTIG:
        wy -= (f // 5) % 2
    else:
        wx, links = 57, False
        if f >= GEMERKT:
            links = True
        if f < FERTIG + 8:
            wx = 52 + 5 * weich(f, FERTIG, FERTIG + 8)
            wy -= huepft(f, 2, 8)
        bis = round(9 * min(1, max(0, (f - STREICHT) / (SCHNEEMANN - 4 - STREICHT))))
    if f < FERTIG:                                      # die Walze fährt auf und ab
        ry = 7 + 5 * (abs((f * 0.09) % 2 - 1) * 2 - 1)
        wichtel(bild, wx, wy, f, 0, False)
        rolle(bild, wx + 3, wy - 3, r + 1, ry)
    else:
        wichtel(bild, wx, wy, f, bis, links, f > SCHNEEMANN + 10)
        if f < HOLT:
            rolle(bild, wx - 4 if links else wx + 3, 11, wx - 5 if links else wx + 3, 5, False)
        elif f < SCHNEEMANN + 4:                        # nun streicht der Hase, von unten nach oben
            p = weich(f, HOLT, HOLT + 12)
            hoch = 13 - 11 * min(1, max(0, (f - STREICHT) / (SCHNEEMANN - 4 - STREICHT)))
            rx = 52 + (f // 3) % 2
            ry = 5 * (1 - p) + (hoch if f >= STREICHT else 11) * p
            rolle(bild, hx + 3, 10, rx, min(12, max(2, ry)))
        else:                                           # die Rolle liegt im Schnee
            bild.rechteck(30, 13, 7, 1, (120, 70, 160))
            bild.rechteck(37, 12, 4, 2, (200, 212, 245))
        if f >= SCHNEEMANN:                             # rund, mit Möhre, Knöpfen, Zweigarmen und Farbeimer als Hut
            x, y = round(wx) - 1, round(wy)
            oval(bild, x, y - 2, 4, 2.4, WEISS_)
            bild.rechteck(x - 2, y - 8, 5, 4, WEISS_)
            zu = f % 50 < 3 or f > SCHNEEMANN + 10 and (f // 10) % 2
            for s in (-1, 1):
                bild.setze(x + s, y - 7, KALT if zu else (20, 15, 40))
            bild.rechteck(x - 3, y - 6, 3, 1, (255, 130, 30))
            bild.setze(x, y - 3, (20, 15, 40))
            bild.setze(x, y - 1, (20, 15, 40))
            for s in (-1, 1):
                bild.linie(x + s * 4, y - 3, x + s * 6, y - 5, (120, 66, 34))
            ey = min(y - 9, -4 + (f - SCHNEEMANN))
            bild.rechteck(x - 2, ey - 2, 5, 3, (120, 70, 200))
            bild.rechteck(x - 3, ey, 7, 1, (170, 130, 235))


bilder = szene("kammer", [], [eff("ausruf", GEMERKT - 6, 16, HX, 0), eff("herz", SCHNEEMANN + 14, 26, 51, 4)], ende=ENDE, hinten=hinten, extra=extra)
