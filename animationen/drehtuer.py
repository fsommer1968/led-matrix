"""Um Mitternacht dreht sich die große Drehtür ins neue Jahr, Opa geht links hinein und kommt rechts als kleiner Junge heraus, der große Hund kommt als Welpe heraus. Und als zuletzt die Henne hineinspaziert, rollt auf der anderen Seite nur ein Ei heraus."""
import math

from szene import szene
from _beiwerk import frage
from _buehne import huepft, weich
from _figurinen import kind
from _form import mal
from _raffen import gerafft
from _stell import stell

NAME = "drehtuer"
TITEL = "Die Drehtür ins neue Jahr"
MODELL = "Opus 5.6"

ALT, NEU, BODEN, BODEN_D = (40, 40, 92), (34, 84, 150), (170, 170, 214), (96, 96, 150)
GOLD, GOLD_D, GLAS, GLAS_H = (255, 205, 70), (190, 130, 40), (90, 150, 220), (190, 230, 255)
OPA = ["..ss..", ".ssss.", ".shkh.", ".hhhhn", ".wwww.", "..www.", ".rrrr.", "rrrrrh", ".rrr.b", ".ddd.b", ".d.d.b"]
OPA2 = OPA[:9] + [".ddd..b"[:6], "d..d.b"]
OPAF = {"s": (235, 238, 255), "h": (245, 200, 165), "k": (20, 15, 40), "n": (240, 170, 140), "w": (255, 255, 255), "r": (170, 60, 90), "d": (110, 110, 170), "b": (214, 142, 84)}
HENNE = [".r......", "rww.....", "wkw...ww", "owwwwwww", "rwwwwwww", ".wwwwww.", "..wwww..", "...o.o.."]
HENNEF = {"r": (240, 40, 60), "w": (250, 248, 255), "k": (24, 14, 34), "o": (255, 165, 40)}
HUND = [".......bb.", "b.....wwwb", "b.....wkwn", ".wwwwwwww.", ".wwwwwww..", ".wwwwwww..", ".w.w..w.w.", ".w.w..w.w."]
WELPE = {"a": (250, 236, 206), "b": (180, 100, 56), "c": (20, 12, 30), "d": (240, 60, 80), "e": (200, 180, 160), "f": (255, 100, 140)}
HUNDF = {"w": (250, 236, 206), "b": (180, 100, 56), "k": (20, 12, 30), "n": (60, 40, 60)}
L, R, O = 15, 34, 0                                     # Türrahmen
MITTE = 24.5
GAENGE = (10, 74, 134)                                  # Opa, Hund, Henne gehen los
ENDE = 254


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 24, 14, ALT)
        b.rechteck(24, 0, 40, 14, NEU)
        b.rechteck(0, 14, 64, 1, BODEN)
        b.rechteck(0, 15, 64, 1, BODEN_D)
    for k in range(9):                                  # im neuen Jahr rieselt schon Konfetti
        x = 37 + 3 * k
        y = (f // 4 + k * 3) % 15
        if y < 14:
            bild.setze(x, y, ((255, 90, 120), (255, 215, 60), (120, 235, 140), (255, 150, 230))[k % 4])
    if f < 1:
        tuer(leer, 0, None)


def drehwinkel(f):
    w = 0.0
    for t in GAENGE:
        w += math.pi * weich(f, t + 16, t + 46)
    return w


def tuer(bild, w, drin):
    """Drehtür von vorn: vier Flügel drehen sich um die Mitte; drin zeichnet, wer gerade darin steckt."""
    bild.rechteck(L, O + 2, R - L + 1, 12, GLAS)
    if drin:
        drin()
    for k in range(4):
        x = MITTE + 8 * math.cos(w + k * math.pi / 2)
        vorn = math.sin(w + k * math.pi / 2) >= -0.01
        c = GOLD if vorn else GOLD_D
        bild.rechteck(round(x), 2, 1, 12, c)
        if vorn and abs(x - MITTE) > 3:                 # ein Streifen Spiegelung auf dem Flügel
            bild.rechteck(round((x + MITTE) / 2), 4, 1, 6, GLAS_H)
    bild.rechteck(round(MITTE), 2, 1, 12, GOLD)
    bild.rechteck(L - 1, 0, R - L + 3, 2, GOLD)
    bild.rechteck(L - 1, 13, R - L + 3, 1, GOLD_D)
    for x in (L - 1, R + 1):
        bild.rechteck(x, 2, 1, 12, GOLD)


def extra(bild, f, leer):
    def drin():
        for n, t in enumerate(GAENGE):
            u = f - t
            if 14 <= u < 30:
                rein(n, 8 + 0.8 * (u - 14), u)
            elif 30 <= u < 48:
                raus(n, 27 + 0.75 * (u - 30), u)

    def rein(n, x, u):
        hopp = (f // 4) % 2
        if n == 0:
            mal(bild, x, 13, OPA2 if hopp else OPA, OPAF)
        elif n == 1:
            mal(bild, x, 13 - hopp, HUND, HUNDF)
        else:
            mal(bild, x, 13 - hopp, HENNE, HENNEF, links=True)

    def raus(n, x, u):
        if n == 0:
            kind(bild, x, 13 - (huepft(f, 2, 8) if u > 62 else 0), f, geht=u < 62, froh=u > 62, farben={"r": (170, 60, 90)})
        elif n == 1:
            y = 13 - (huepft(f + 5, 2, 7) if u > 58 else (f // 4) % 2)
            stell(bild, "welpe", x, y, "hechelt" if u > 58 else "steht", (f // 6) % 2, farben=WELPE)
        else:
            ei(x, u)

    def ei(x, u):
        """Das Ei rollt heraus: gesprenkelt, damit man das Rollen sieht."""
        x, y = round(x), 13
        w = min(u, 66) * 0.35
        liegt = u < 66 and int(w / (math.pi / 2)) % 2   # rollt: mal steht es, mal liegt es
        z = [".wwww.", "wwwwww", "wwwwww", "wwwwww", ".wwww."] if liegt else ["..ww..", ".wwww.", ".wwww.", "wwwwww", "wwwwww", ".wwww."]
        mal(bild, x, y, z, {"w": (255, 246, 226)})
        for k in range(3):
            v = w + k * 2.1
            bild.setze(x - 0.5 + 1.7 * math.cos(v), y - 2.2 + 1.5 * math.sin(v), (236, 150, 100))

    tuer(bild, drehwinkel(f), drin)
    for n, t in enumerate(GAENGE):
        u = f - t
        if u < 14:                                      # links stehen sie Schlange und rücken auf
            if n == 0:
                x = -6 + 14 * f / (t + 14)
            else:
                x = -8 + 16 * weich(f, t - 14, t + 14)
            if f >= (0 if n == 0 else t - 14):
                rein(n, x, u)
        if u >= 48:                                     # rechts laufen sie hinaus ins neue Jahr
            ziel = (60, 51, 42)[n]
            x = 40.5 + (ziel - 40.5) * weich(u, 48, 66)
            if n == 2 and u > 70 and f % 24 < 8:        # das Ei wackelt
                x += (f // 2) % 2
            raus(n, x, u)
    # Rahmen noch einmal davor, damit niemand über dem Pfosten hängt
    for x in (L - 1, R + 1):
        bild.rechteck(x, 2, 1, 12, GOLD)
    if f >= GAENGE[2] + 66:
        frage(bild, 45, 1)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 236)
