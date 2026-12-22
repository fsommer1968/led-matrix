"""Der Pfau schaut neidisch auf das prächtige Feuerwerk, das alle bestaunen. Da schlägt er sein Rad auf, so groß und bunt wie keine Rakete, und die Tiere drehen sich um und jubeln ihm zu."""
import math

from szene import blume, eff, gestalt, szene
from _buehne import draussen, huepft, weich

NAME = "pfauenrad"
TITEL = "Das Pfauenrad"
MODELL = "Opus 5.6"

HIMMEL = (8, 12, 52)
F = {"b": (0, 90, 255), "h": (80, 190, 255), "k": (8, 8, 20), "w": (255, 255, 255), "g": (255, 180, 0), "t": (0, 150, 110), "o": (190, 140, 60)}
# der Pfau von vorn und mit zusammengelegter Schleppe, Blick nach rechts
PFAU = [".h.h.h...", "..h.h....", "..bbb....", ".bbwkb...", ".bbbbggg.", "..bbb....", "..bbb....", ".bbbbb...", ".bbbbbb..", ".bbbbbb..", "..bbbb...", "..g..g..."]
VORN = [".h.h.h.", "..h.h..", "..bbb..", ".wkbkw.", ".bbgbb.", "..bbb..", "..bbb..", ".bbbbb.", ".bbbbb.", ".bbbbb.", "..bbb..", "..g.g.."]
GRUEN, GRUEN_D, AUGE1, AUGE2, AUGE3 = (0, 170, 90), (0, 96, 70), (255, 190, 0), (40, 90, 255), (240, 40, 160)
CX, CY = 20, 13                                         # Fuß des Rades
TIERE = (("hase", 43, "maennchen"), ("maeuschen", 55, "steht"))
RAKETEN = ((8, 36, 4, (255, 60, 80)), (22, 58, 4, (90, 210, 255)), (38, 50, 3, (255, 210, 0)), (52, 36, 4, (110, 240, 120)))
NEID, SAMMELT, AUF, VOLL, DREHEN, JUBEL, ENDE = 40, 72, 84, 108, 118, 130, 218


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL)
    for t, x, y, farbe in RAKETEN:
        blume(bild, f, t, x, y, farbe, 5 if y > 3 else 4)


def rad(bild, f):
    """Der Fächer öffnet sich aus der Mitte zum halben Kreis, auf jeder Feder ein buntes Auge."""
    if f < AUF:
        return
    p = weich(f, AUF, VOLL)
    weit = 8 + 84 * p                                   # halber Öffnungswinkel
    r = 6 + 8.4 * p
    for y in range(0, 14):
        for x in range(CX - 16, CX + 17):
            d = math.hypot(x - CX, (y - CY) * 1.06)
            if 3 <= d <= r and abs(math.degrees(math.atan2(x - CX, CY - y + 0.001))) <= weit:
                bild.setze(x, y, AUGE1 if d > r - 1.2 else GRUEN if d > r * 0.5 else GRUEN_D)
    if p > 0.5:
        for k, a in enumerate((-78, -52, -26, 26, 52, 78)):         # die Pfauenaugen
            w = math.radians(a * weit / 92)
            x, y = CX + (r - 3.6) * math.sin(w), CY - (r - 3.6) * 0.94 * math.cos(w)
            bild.rechteck(round(x) - 1, round(y) - 1, 3, 3, AUGE3)
            bild.setze(round(x), round(y), AUGE1 if (f // 12 + k) % 3 == 0 else AUGE2)


def pfau(bild, f):
    if f < AUF:
        # die Schleppe liegt hinter ihm am Boden
        n = 14
        hebt = 3 * weich(f, SAMMELT, AUF)
        for k in range(n):
            y = 9 + min(3, k * 0.35) - hebt * k / n
            bild.rechteck(CX - 3 - k, round(y), 1, 2, GRUEN if k % 3 else AUGE1)
        neidisch = NEID <= f < SAMMELT
        senkt = 1 if neidisch and (f // 14) % 2 else 0
        bild.figur(CX - 4, 2 + senkt, PFAU[: 12 - senkt], F)
        if neidisch or f % 53 < 3:                      # mit schmalen Augen
            bild.setze(CX - 1, 5 + senkt, F["b"])
        return
    stolz = f >= VOLL
    hopp = 1 if stolz and (f // 12) % 2 else 0
    bild.figur(CX - 3, 2 - hopp, VORN, F)
    if stolz and f % 40 < 26:
        bild.setze(CX - 2, 5 - hopp, F["b"])
        bild.setze(CX + 2, 5 - hopp, F["b"])


def tiere(bild, f):
    for k, (name, x, haltung) in enumerate(TIERE):
        gedreht = f >= DREHEN + 4 * k
        zeilen, farben = gestalt(name, haltung)
        if name == "hase":
            farben = {**farben, "a": (255, 150, 170)}
        breit = max(map(len, zeilen))
        hopp = huepft(f + 4 * k, 2.4, 10) if f >= JUBEL else 1 if any(t <= f < t + 6 for t, *_ in RAKETEN) else 0
        bild.figur(x - breit // 2, 14 - len(zeilen) - hopp, zeilen, farben, spiegeln=gedreht)


def extra(bild, f, leer):
    rad(bild, f)
    pfau(bild, f)
    tiere(bild, f)
    if f >= VOLL:                                       # es glitzert
        for k in range(3):
            if (f // 6 + k) % 4 == 0:
                w = math.radians(-70 + ((f // 24 + k * 2) % 6) * 28)
                x, y = CX + 14.8 * math.sin(w), CY - 13 * math.cos(w)
                for dx, dy in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)):
                    bild.setze(x + dx, y + dy, F["w"])


bilder = szene("kammer", [], [eff("ausruf", DREHEN - 2, 12, 50, 1), eff("herz", JUBEL + 4, 26, 50, 4), eff("herz", JUBEL + 40, 26, 59, 4)], ende=ENDE, hinten=hinten, extra=extra)
