"""Hinter der hohen Mauer platzt das Feuerwerk, und die kleinen Tiere sehen nichts davon. Da beugt die Giraffe ihren langen Hals herunter, alle klettern hinauf, schauen über die Mauer und rutschen danach jubelnd wieder herunter."""
import math

from szene import eff, szene
from _buehne import draussen, rakete, weich

NAME = "giraffenhals"
TITEL = "Der Giraffenhals"
MODELL = "Opus 5.6"

HIMMEL = (14, 20, 78)
GELB, FLECK, HUF, KOPF = (255, 200, 70), (195, 105, 35), (120, 70, 40), (255, 215, 110)
STEIN, FUGE, KAPPE = (150, 90, 90), (115, 65, 72), (235, 242, 255)
MAUER = 51                                              # linke Kante der Mauer
SX, SY, LANG = 13, 9, 17                                # Halsansatz und Halslänge
T = {"g": (190, 195, 220), "r": (255, 130, 160), "k": (12, 12, 30), "y": (255, 225, 40), "o": (255, 110, 0), "f": (245, 100, 40), "w": (255, 255, 255)}
TIERE = [["gg.gg", "grgrg", "gkgkg", ".grg."], [".yyy.", "ykyky", "yyoyy", ".yyy."], ["f...f", "fffff", "fkfkf", ".wkw."]]
START = (34, 40, 45)
PLATZ = (4, 9.5, 15)                                    # Abstand vom Halsansatz, das vorderste Tier klettert am weitesten
OBENW, UNTENW = 22, -13
SENKT, UNTEN, KLETTERT, HEBT, OBEN, SENKT2, UNTEN2, RUTSCHT, FERTIG, ENDE = 38, 54, 56, 94, 112, 158, 172, 174, 200, 216


def hinten(bild, f, leer):
    draussen(bild, leer, himmel=HIMMEL)


def feuerwerk(bild, f):
    for n, (x, y, farbe) in enumerate(((58, 4, (255, 80, 90)), (59, 5, (90, 230, 120)), (58, 5, (255, 210, 60)), (59, 4, (255, 120, 220)), (58, 4, (110, 200, 255)), (59, 5, (255, 160, 60)), (58, 4, (90, 230, 120)))):
        rakete(bild, f, 4 + 27 * n, x, y, farbe, 4, 11)


def mauer(bild):
    bild.rechteck(MAUER, 7, 3, 8, STEIN)
    bild.rechteck(MAUER - 1, 6, 5, 1, KAPPE)
    bild.rechteck(MAUER, 10, 3, 1, FUGE)


def winkel(f):
    """Neigung des Halses in Grad: oben schaut er über die Mauer, unten liegt der Kopf auf dem Schnee."""
    unten = weich(f, SENKT, UNTEN) - weich(f, HEBT, OBEN) + weich(f, SENKT2, UNTEN2)
    return OBENW + (UNTENW - OBENW) * unten


def halspunkt(f, d):
    w = math.radians(winkel(f))
    return SX + d * math.cos(w), SY - d * math.sin(w)


def giraffe(bild, f):
    bild.rechteck(1, 8, 14, 4, GELB)
    for x in (3, 9):
        bild.rechteck(x, 9, 3, 2, FLECK)
    for x in (1, 4, 10, 13):
        bild.rechteck(x, 12, 2, 2, GELB)
        bild.rechteck(x, 13, 2, 1, HUF)
    bild.rechteck(0, 9, 1, 3, FLECK)
    for k in range(round(LANG * 1.2)):                  # der lange Hals
        x, y = halspunkt(f, k / 1.2)
        bild.rechteck(round(x), min(12, round(y)), 2, 2, FLECK if k % 8 == 5 else GELB)
    x, y = halspunkt(f, LANG)
    x, y = round(x), min(11, round(y))
    bild.rechteck(x, y - 1, 3, 3, KOPF)
    bild.rechteck(x + 3, y, 2, 2, KOPF)
    bild.setze(x + 4, y, FLECK)
    bild.rechteck(x, y - 2, 1, 1, FLECK)
    bild.setze(x + 2, y, (15, 15, 30))


def tier(bild, f, n):
    t, t2 = KLETTERT + 9 * n, RUTSCHT + 5 * (2 - n)
    vorn = halspunkt(f, LANG)
    if f < t:
        x, y = START[n], 10
        if f < SENKT and (f // 6 + n) % 3 == 0:
            y -= 1                                      # sie hüpfen vergeblich
    elif f < t2:
        hx, hy = halspunkt(f, PLATZ[n])
        p = min(1, (f - t) / 18)
        if p < 0.35:                                    # hopp, auf den Kopf der Giraffe
            q = p / 0.35
            x = START[n] + (vorn[0] - START[n]) * q
            y = 10 + (vorn[1] - 5 - 10) * q - 2 * math.sin(math.pi * q)
        else:                                           # und den Hals entlang
            hx, hy = halspunkt(f, LANG + (PLATZ[n] - LANG) * (p - 0.35) / 0.65)
            x, y = hx - 2, hy - 4
        if OBEN <= f < SENKT2 and (f // 7 + n) % 3 == 0:
            y -= 1
    else:                                               # huiii, hinunter
        p = min(1, (f - t2) / 14)
        if p < 0.6:
            hx, hy = halspunkt(f, PLATZ[n] + (LANG - PLATZ[n]) * p / 0.6)
            x, y = hx - 2, hy - 4
        else:
            q = (p - 0.6) / 0.4
            x = vorn[0] - 2 + (START[n] - vorn[0] + 2) * q
            y = vorn[1] - 4 + (14 - vorn[1]) * q
        if f >= FERTIG and (f // 5 + n) % 2:
            y -= 1
    bild.figur(round(x), min(10, max(0, round(y))), TIERE[n], T)


def extra(bild, f, leer):
    feuerwerk(bild, f)
    mauer(bild)
    giraffe(bild, f)
    for n in range(3):
        tier(bild, f, n)


bilder = szene("kammer", [], [eff("frage", 12, 24, 41, 3), eff("herz", OBEN + 14, 26, 38, 4)], ende=ENDE, hinten=hinten, extra=extra)
