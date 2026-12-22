"""Der kleine Engel wäscht seine Flügel im Zuber und hängt sie auf die Leine, doch sie sind winzig eingelaufen. Nun muss er flattern wie eine Hummel, kommt aber schneller voran als der große Engel."""
import math

from szene import eff, szene
from _buehne import weich

NAME = "fluegelwaesche"
TITEL = "Die Flügelwäsche"
MODELL = "Opus 5.6"

LID = (150, 84, 60)
HIMMEL, WOLKE, WOLKE_D = (30, 60, 150), (235, 240, 255), (165, 182, 230)
F = {"y": (255, 215, 0), "h": (255, 190, 70), "s": (240, 194, 160), "k": (20, 12, 24), "m": (200, 40, 60), "w": (255, 255, 255), "g": (205, 215, 245), "r": (255, 120, 170), "b": (120, 200, 255)}
# Engel von vorn: Heiligenschein, Haare, Gesicht, Kleid
ENGEL = [".yyyyy.", ".......", ".hhhhh.", "hhssshh", "hsksksh", "hsssssh", ".ssmss.", "..rrr..", ".rrrrr.", ".rrrrr.", "rrrrrrr", "..s.s.."]
FLUEGEL = [".ww...", "wwww..", "wwwww.", "gwwwww", ".gwwww", "..gwww", "...gg."]
KLEIN = ["ww", "gw"]
ZUBER, ZUBER_D, SCHAUM, LEINE, PFAHL = (180, 110, 50), (120, 66, 24), (225, 245, 255), (200, 205, 230), (150, 96, 50)
EX, ZX = 10, 25                                         # Mitte des Engels, linke Kante des Zubers
AB, WAESCHT, HOLT, HAENGT, TROCKEN, STAUNT, STECKT, HEBT, RENNT, ENDE = 14, 26, 66, 80, 96, 116, 134, 150, 172, 246


def hinten(bild, f, leer):
    weg = 0 if f < RENNT else (f - RENNT) * 0.7
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, HIMMEL)
    if f < RENNT:
        for b in (bild, leer):
            b.rechteck(0, 13, 64, 3, WOLKE)
            b.rechteck(0, 15, 64, 1, WOLKE_D)
    else:                                               # beim Wettflug ziehen die Wolken vorbei
        s = round(3 * weich(f, RENNT, RENNT + 10))
        for b in (bild, leer):
            for k in range(2):
                x = round((k * 40 - weg * 2) % 84) - 20
                b.rechteck(x, 12 + s, 22, 3, WOLKE)


def fluegelpaar(bild, x, y, offen=True, klein=False, schlag=0):
    """Beide Flügel hinter dem Rücken; (x, y) ist die Schulterhöhe in der Mitte."""
    z = KLEIN if klein else FLUEGEL
    b = len(z[0])
    for s in (-1, 1):
        for dy, reihe in enumerate(z):
            for dx, c in enumerate(reihe):
                if c != ".":
                    px = x + s * (2 + b - dx) if s < 0 else x + 2 + b - dx
                    bild.setze(px, y + dy - schlag, F[c])


def engel(bild, x, y, f, art="da"):
    bild.figur(x - 3, y, ENGEL, F)
    if art == "froh" or f % 53 < 3:
        bild.rechteck(x - 2, y + 4, 2, 1, LID)
        bild.rechteck(x + 1, y + 4, 2, 1, LID)
    elif art == "staunt":
        bild.rechteck(x - 2, y + 3, 2, 2, F["w"])
        bild.rechteck(x + 1, y + 3, 2, 2, F["w"])
        bild.setze(x - 1, y + 4, F["k"])
        bild.setze(x + 2, y + 4, F["k"])


def zuber(bild, f):
    if f >= HEBT + 8:
        return
    d = 1 if WAESCHT <= f < HOLT and (f // 3) % 2 else 0
    bild.rechteck(ZX, 9, 12, 4, ZUBER)
    bild.rechteck(ZX, 11, 12, 1, ZUBER_D)
    bild.rechteck(ZX - 1, 8, 14, 1, ZUBER_D)
    n = 5 if WAESCHT <= f else 3
    for k in range(n):
        bild.rechteck(ZX + 1 + 2 * k + d, 7 - (k + d) % 2, 2, 2, SCHAUM)
    if WAESCHT <= f < HOLT:
        for k in range(4):
            u = (f + 7 * k) % 28
            bild.setze(ZX + 2 + 3 * k + math.sin(u * 0.3), 6 - u * 0.25, F["b"])


def leine(bild, f):
    if f >= HEBT + 8:
        return
    bild.rechteck(43, 3, 1, 10, PFAHL)
    bild.rechteck(62, 3, 1, 10, PFAHL)
    bild.rechteck(43, 3, 20, 1, LEINE)
    if HAENGT <= f < STECKT:                            # an der Leine laufen sie ein
        p = weich(f, TROCKEN, STAUNT)
        cx = 53
        breit, hoch = round(6 - 4 * p), round(7 - 5 * p)
        for s in (-1, 1):
            for dy in range(hoch):
                h = max(1, round(breit * (1 - 0.7 * dy / max(1, hoch))))
                a = cx + 1 if s > 0 else cx - h
                bild.rechteck(a, 4 + dy, h, 1, F["w"] if dy < hoch - 1 else F["g"])
        bild.rechteck(cx - 1, 3, 3, 1, (255, 90, 120))
        if f < TROCKEN + 6 and (f // 5) % 2:            # es tropft
            bild.setze(cx - 3, 11 + (f // 3) % 2, F["b"])
            bild.setze(cx + 4, 11, F["b"])


def extra(bild, f, leer):
    if f >= RENNT:
        rennen(bild, f)
        return
    leine(bild, f)
    # der kleine Engel
    x = round(EX + 6 * weich(f, AB, WAESCHT) + 24 * weich(f, HOLT, HAENGT))
    y = 1
    art = "da"
    if f < AB:
        fluegelpaar(bild, x, y + 5)
    elif f < WAESCHT:
        p = (f - AB) / (WAESCHT - AB)                   # Flügel ab und hinein in den Schaum
        fluegelpaar(bild, round(EX + (ZX + 6 - EX) * p), round(6 - 9 * p * (1 - p)))
    if WAESCHT <= f < HOLT:
        y += (f // 3) % 2
    if STAUNT <= f < STECKT:
        art = "staunt"
    if f >= STECKT:                                     # zu klein, aber es hilft ja nichts
        fluegelpaar(bild, x, y + 7, klein=True, schlag=(f // 2) % 2 if f >= HEBT else 0)
    if f >= HEBT:
        art = "froh"
        y -= round(1.4 * abs(math.sin((f - HEBT) * 0.3)))
    zuber(bild, f)
    if WAESCHT <= f < HOLT:                             # die Arme rubbeln im Zuber
        bild.linie(x + 3, y + 8, ZX + 3 + (f // 3) % 3, 7, F["s"])
    elif HOLT <= f < HAENGT:                            # tropfnass zur Leine
        fluegelpaar(bild, x + 9, 6)
    engel(bild, x, y, f, art)


def rennen(bild, f):
    """Der Kleine flattert wie eine Hummel, der Große schlägt gemächlich."""
    u = f - RENNT
    xk = 16 + 34 * weich(f, RENNT + 6, RENNT + 50)
    xg = 38 - 22 * weich(f, RENNT + 10, RENNT + 56)
    for k in range(3):                                  # so schnell!
        bild.rechteck(round(xk) - 9 - 3 * k - f % 2, 5 + 3 * k, 3, 1, (150, 190, 255))
    # der große Engel mit weiten Schwingen
    s = round(1.6 * math.sin(u * 0.16))
    fluegelpaar(bild, round(xg), 5 + s // 2, schlag=s)
    engel(bild, round(xg), 1, f, "staunt" if u > 20 else "da")
    # der kleine saust an ihm vorbei
    y = 2 + 1.5 * math.sin(u * 0.5)
    fluegelpaar(bild, round(xk), round(y) + 7, klein=True, schlag=(f % 2) * 2 - 1)
    engel(bild, round(xk), round(y), f, "froh")


bilder = szene("kammer", [], [eff("ausruf", STAUNT + 2, 14, 33, 0), eff("herz", RENNT + 50, 20, 58, 3)], ende=ENDE, hinten=hinten, extra=extra)
