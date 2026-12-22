"""Der kleine Eisbär treibt gemütlich auf seiner Scholle, da steht plötzlich ein rot-weiß geringelter Mast neben ihm im Meer, und das Wasser sinkt und sinkt. Der Blick geht zurück: Das Meer ist ein Glas Limonade, und ein Kind trinkt mit dem Strohhalm."""
import math

from szene import eff, szene
from _buehne import weich
from _form import mal, zeichen
from _raffen import gerafft

NAME = "eiswuerfelbaer"
TITEL = "Der Eiswürfelbär"
MODELL = "Opus 5.6"

WAND, SAFT, SAFT_H = (30, 40, 120), (40, 180, 225), (150, 235, 250)
GLASRAND, TISCH = (190, 215, 250), (190, 110, 60)
EIS, EIS_D, FELL, AUGE, ROT, WEISS_ = (225, 245, 255), (150, 200, 240), (255, 252, 240), (20, 18, 40), (240, 40, 60), (255, 255, 255)
BAER = ["....wwwww.......", "..wwwwwwwwww.ww.", ".wwwwwwwwwwwwwww", ".wwwwwwwwwwwwkww", "wwwwwwwwwwwwwwwn", ".wwwwwwwwwwww...", ".www.ww..www...."]
MINI = [".www.w..", "wwwwwwww", "wwwwwwkw", "wwwwww.."]
MINI_W = [".www.w.w", "wwwwwwww", "wwwwwwkw", "wwwwww.."]
KIND = ["....rrrrrrrr....", "...rrrrrrrrrr...", "..rrrrrrrrrrrr..", ".wwwwwwwwwwwwww.", "..hhhhhhhhhhhh..", ".hhkkhhhhkkhhhh.", ".hhkkhhhhkkhhhhh",
        "hhhhhhhhhhhhhhhh", ".hpphhhhhhpphhh.", "omhhhhhhhhhhhhh.", ".hhhhhhhhhhhhh..", "...hhhhhhhhhh...", "..gggggggggggg..", ".gggggggggggggg."]
KF = {"r": (240, 60, 80), "w": WEISS_, "h": (246, 204, 170), "k": (28, 20, 46), "p": (255, 150, 150), "m": (200, 50, 70), "o": (200, 50, 70), "g": (70, 190, 110)}
# Maße im großen Bild: Glas, Scholle, Halm
LINKS, RECHTS, RAND_O, BODEN = 4, 31, 4, 14
BX, NAH = 15.0, 0.4                                     # Mitte des Bären; so viele Glasspalten zeigt eine Spalte der Nahsicht
HALM, FRAGT, SINKT, ZOOM, DA, MERKT, ENDE = 34, 50, 66, 118, 150, 184, 252


def spiegel(f):
    """Zeile des Wasserspiegels im großen Bild: sinkt in vier Schlucken."""
    s = 6.7
    for k in range(5):
        s += 0.55 * weich(f, SINKT + 20 * k, SINKT + 20 * k + 10)
    return s


def halm(x, y, f):
    """Farbe des Strohhalms am Ort (x, y), sonst None: aus dem Glas schräg hinauf, dann der Knick zum Mund."""
    ab = 14 * (1 - weich(f, HALM, HALM + 12))           # er taucht von oben ein
    y = y + ab
    # untere Hälfte: (21, 13) – (33, 2); obere: (33, 2) – (43, 9)
    for (x0, y0), (x1, y1) in (((21, 13), (33, 1.5)), ((33, 1.5), (43, 9))):
        lx, ly = x1 - x0, y1 - y0
        n = math.hypot(lx, ly)
        q = ((x - x0) * lx + (y - y0) * ly) / n
        ab_ = abs((x - x0) * ly - (y - y0) * lx) / n
        if -0.4 <= q <= n + 0.4 and ab_ <= 0.95:
            return ROT if int((q + 40) / 1.6) % 2 else WEISS_
    return None


def farbe(x, y, f, s, nah):
    """Farbe am Ort (x, y) des großen Bildes."""
    h = halm(x, y, f) if f >= HALM else None
    innen = LINKS < x < RECHTS and y < BODEN
    wiegt = 0.25 * math.sin(f * 0.13)
    # Scholle und Bär
    oben = s - 0.75 + wiegt
    if innen and abs(x - BX) < 4 and oben <= y < oben + 1.7:
        return EIS if y < oben + 0.8 else EIS_D
    if nah:
        bx, by = (x - (BX - 3.2)) / 0.4, (y - (oben - 2.8)) / 0.4
        if 0 <= bx < 16 and 0 <= by < 7:
            c = BAER[int(by)][int(bx)]
            if c != ".":
                return {"w": FELL, "k": AUGE, "n": AUGE}[c]
    if h:
        return h if not (innen and y > s) else tuple((2 * a + b) // 3 for a, b in zip(h, SAFT))
    if innen and y >= s:
        return SAFT_H if y < s + NAH * 1.1 else SAFT
    if RAND_O <= y < BODEN + 1 and (LINKS - 1 <= x <= LINKS or RECHTS <= x <= RECHTS + 1) or (LINKS <= x <= RECHTS and BODEN <= y < BODEN + 1):
        return GLASRAND
    if y >= BODEN + 1:
        return TISCH
    return WAND


def hinten(bild, f, leer):
    leer.rechteck(0, 0, 64, 16, WAND)


def extra(bild, f, leer):
    p = weich(f, ZOOM, DA)
    m = NAH + (1 - NAH) * p                             # Glasspalten je Matrixspalte
    s = spiegel(f)
    mx, my = 17.0 + (32 - 17.0) * p, 6.4 + (8 - 6.4) * p
    for y in range(16):
        for x in range(64):
            bild.setze(x, y, farbe(mx + (x + 0.5 - 32) * m, my + (y + 0.5 - 8) * m, f, s, p < 0.98))
    if p >= 0.98:                                       # von Weitem: winziger Bär, handgezeichnet
        winkt = f >= MERKT + 10 and (f // 6) % 2
        oben = round(s - 0.75 + 0.25 * math.sin(f * 0.13))
        mal(bild, BX + 0.5, oben, MINI_W if winkt else MINI, {"w": FELL, "k": AUGE})
    if p > 0:                                           # das Kind kommt von rechts ins Bild
        z = list(KIND)
        x = 52 + 60 * (1 - p)
        if DA < f < MERKT:                              # trinkt mit geschlossenen Augen
            if (f // 14) % 3:
                z[5] = ".hhhhhhhhhhhhhh."
        elif f >= MERKT + 12:                           # lacht
            z[5] = ".hhkkhhhhkkhhhh."
            z[6] = ".hkhhkhhkhhkhhhh"
            z[9] = ".hmmmmhhhhhhhhh."
            z[10] = ".hhmmhhhhhhhhh.."
        elif f >= MERKT:                                # staunt
            z[4] = "..hwwhhhhwwhhh.."
            z[5] = ".hhkwhhhhkwhhhh."
            z[6] = ".hhwwhhhhwwhhhhh"
        mal(bild, x, 15, z, KF)
    if SINKT <= f < ZOOM:                               # Luftblasen am Halm
        for k in range(3):
            u = (f + 7 * k) % 21
            bild.setze(47 + 3 * k + round(math.sin(u)), 15 - u // 4, SAFT_H)
    zeichen(bild, f, "frage", FRAGT, 16, 9, 1, (255, 225, 90))
    zeichen(bild, f, "ausruf", SINKT + 26, 16, 9, 1, (255, 225, 90))


bilder = gerafft(szene("kammer", [], [eff("ausruf", MERKT, 12, 39, 0), eff("herz", MERKT + 22, 24, 24, 3)], ende=ENDE, hinten=hinten, extra=extra), 240)
