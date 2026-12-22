"""Der Pinguin dreht auf dem Eis eine Pirouette, schneller und schneller, bis er sich wie ein Korkenzieher durch das Eis bohrt und verschwindet. Daneben taucht er wieder auf, ganz schwindelig und mit einem Fisch im Schnabel."""
import math

from szene import eff, szene
from _buehne import weich

NAME = "pirouettenbohrer"
TITEL = "Der Pirouettenbohrer"
MODELL = "Opus 5.6"

HIMMEL, EIS, EIS_D, WASSER, SPLITTER = (20, 40, 118), (225, 240, 255), (150, 190, 240), (0, 70, 170), (255, 255, 255)
F = {"w": (255, 255, 255), "r": (235, 20, 45), "s": (50, 70, 170), "k": (8, 8, 18), "o": (255, 140, 0)}
VORN = ["...w...", "..rrr..", ".rrrrr.", ".wwwww.", ".sksks.", ".ssoss.", "sswwwss", "s.www.s", ".swwws.", ".oo.oo."]
SEITE = ["...w...", "..rrr..", ".rrrrr.", ".wwwww.", ".sssks.", ".ssssoo", ".sswww.", ".sswww.", ".sswww.", "..ooo.."]
HINTEN = ["...w...", "..rrr..", ".rrrrr.", ".wwwww.", ".sssss.", ".sssss.", "sssssss", "s.sss.s", ".sssss.", ".oo.oo."]
HOCH = ["...w...", "..rrr..", ".rrrrr.", ".wwwww.", "ssksks.", ".ssosss", ".swwws.", ".swwws.", ".swwws.", ".oo.oo."]
FISCH = ["d..aa.", "ddaaka", "d..aa."]
FF = {"a": (90, 220, 255), "d": (30, 140, 230), "k": (8, 8, 18)}
LX, RX, EY = 17, 45, 10                                 # die beiden Löcher, Oberkante des Eises
ANLAUF, DREHT, BOHRT, WEG, KNACK, AUF, STEHT, VERBEUGT, ENDE = 10, 26, 96, 128, 158, 166, 182, 204, 246


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, EY, HIMMEL)
        b.rechteck(0, EY, 64, 1, EIS)
        b.rechteck(0, EY + 1, 64, 2, EIS_D)
        b.rechteck(0, EY + 3, 64, 3, WASSER)
    tief = weich(f, BOHRT, WEG - 10)
    if tief > 0:                                        # das Loch wird tiefer
        bild.rechteck(LX - 4, EY, 9, round(3 * tief), WASSER)
    if f >= KNACK:
        bild.rechteck(RX - 4, EY, 9, 3, WASSER if f >= AUF else EIS_D)
        if f < AUF:                                     # Risse
            for k in range(4):
                bild.setze(RX - 3 + 2 * k, EY + k % 3, WASSER)


def pinguin(bild, f):
    if f < DREHT:
        x = -9 + (LX + 6) * weich(f, 0, DREHT - 4)
        bild.figur(round(x), 0, SEITE, F)
        return
    if f < WEG:                                         # immer schneller im Kreis herum
        u = f - DREHT
        phase = 0.05 * u + 0.0052 * u * u
        k = int(phase) % 4
        y = round(11 * weich(f, BOHRT, WEG))
        schnell = f >= BOHRT - 24
        x = LX - 3
        z = (VORN, SEITE, HINTEN, [r[::-1] for r in SEITE])[k]
        if schnell:                                     # nur noch ein bunter Wirbel
            for dy, h in enumerate((0, 1, 2, 2, 3, 3, 3, 2, 2, 1)):
                yy = y + dy
                if yy < EY + (3 if f >= BOHRT else 0):
                    farbe = F["w"] if dy in (0, 3) else F["r"] if dy < 3 else F["o"] if dy == 9 else (F["s"], F["w"], (110, 130, 220))[(dy + f) % 3]
                    bild.rechteck(LX - h, yy, 2 * h + 1, 1, farbe)
        else:
            bild.figur(x, y, z, F)
        if f >= BOHRT:                                  # Eissplitter fliegen
            for n in range(7):
                v = (f + n * 3) % 14
                s = -1 if n % 2 else 1
                yy = EY - 1 - 1.3 * v + 0.13 * v * v
                bild.setze(LX + s * (4 + 0.7 * v), yy, SPLITTER)
        elif u > 30:                                    # Windringe
            for s in (-1, 1):
                bild.rechteck(LX + s * (6 + (f // 2) % 3) - 1, 4 + (f // 3) % 5, 2, 1, (150, 180, 240))
        return
    if f < KNACK + 4:                                   # unter dem Eis wandern Blasen hinüber
        p = weich(f, WEG, KNACK)
        x = LX + (RX - LX) * p
        for n in range(4):
            bild.setze(x - 3 * n + math.sin(f * 0.4 + n), EY + 3 + (n + f // 4) % 3, (170, 220, 255))
        if f < WEG + 6:
            bild.figur(LX - 2, 6 + (f - WEG), ["..w..", ".rrr.", "rrrrr"][: max(0, 4 - (f - WEG) // 2)], F)
        return
    if f < AUF:
        return
    # schwupp, da ist er wieder
    p = min(1, (f - AUF) / (STEHT - AUF))
    y = EY * (1 - p) - 14 * p * (1 - p) if p < 1 else 0
    x = RX - 3
    dreh = (VORN, SEITE, HINTEN, [r[::-1] for r in SEITE])[(f // 3) % 4] if f < STEHT + 6 else None
    schwindelt = STEHT <= f < VERBEUGT
    if schwindelt:
        x += round(1.5 * math.sin((f - STEHT) * 0.4))
    beugt = 1 if VERBEUGT <= f < VERBEUGT + 12 or f >= VERBEUGT + 22 and (f // 8) % 2 else 0
    z = dreh or (HOCH if f >= VERBEUGT and not beugt else VORN)
    if p >= 1:                                          # eine Scholle trägt ihn
        bild.rechteck(RX - 4, EY, 9, 2, EIS)
    y = round(y) + beugt
    for dy, r in enumerate(z):
        if y + dy < EY:
            bild.figur(round(x), y + dy, [r], F)
    if f >= STEHT + 6:                                  # der Fisch zappelt quer im Schnabel
        bild.figur(round(x) + 4, y + 4 + (f // 4) % 2, FISCH, FF)
    if schwindelt:
        for n in range(3):
            w = f * 0.35 + n * 2.1
            bild.setze(round(x) + 3 + 5 * math.cos(w), max(0, 1.6 + 1.4 * math.sin(w)), (255, 220, 60))
    if f < STEHT:                                       # Tropfen
        for n in range(6):
            s = -1 if n % 2 else 1
            v = f - AUF
            bild.setze(RX + s * (3 + 0.6 * v), EY - 1 - v * 0.9 + 0.1 * v * v, (170, 220, 255))


def extra(bild, f, leer):
    pinguin(bild, f)


bilder = szene("kammer", [], [eff("ausruf", AUF - 6, 10, 34, 1), eff("herz", VERBEUGT + 4, 26, 32, 4)], ende=ENDE, hinten=hinten, extra=extra)
