"""Die Maus erzählt dem Bären vom Christbaum und dann von der Torte, doch in seiner Denkblase fährt jedes Mal nur eine Eisenbahn, und er strahlt dazu. Die Maus schüttelt den Kopf, da pfeift es, und wirklich kommt eine kleine Eisenbahn mitten durch die Stube gefahren, und auf ihren Wagen stehen der Christbaum und die Torte."""
import math

from szene import szene
from _beiwerk import baer
from _buehne import huepft, scheibe, weich
from _form import mal, oval
from _gestalten import maus
from _kramladen import kreuz
from _manege import herzen
from _raffen import gerafft
from _sammelsurium import laufweg
from _stell import zimmer

NAME = "nur_bahnhof"
TITEL = "Nur Bahnhof verstanden"
MODELL = "Opus 5.6"

WAND = (150, 70, 110)
LOK = [".bbbbb...gg..", ".bfffb...gg..", ".bfffb..bbbb.", ".bbbbbbbbbbbb", ".bbbbbbbbbbbb", ".bbbbbbbbbbmm", "yyyyyyyyyyyyy", ".rr..rr..rr..", ".rr..rr..rr.."]
LOK2 = LOK[:7] + ["r..rr..rr..r.", "r..rr..rr..r."]
LF = {"b": (50, 130, 250), "f": (255, 235, 150), "g": (255, 205, 60), "m": (240, 50, 70), "y": (255, 205, 60), "r": (40, 24, 60)}
KLEIN = ["bbb..g.", "bfb..g.", "bbbbbbb", "bbbbbbb", ".r.r.r."]
BAUM = ["...y...", "...g...", "..ggg..", "..grg..", ".ggggg.", ".gyggg.", "ggggbgg", "...s..."]
BAF = {"y": (255, 225, 60), "g": (20, 160, 70), "r": (255, 60, 70), "b": (90, 170, 255), "s": (150, 90, 50)}
TORTE = ["...r...", "..www..", ".ppppp.", ".wwwww.", "ppppppp", "wwwwwww"]
TOF = {"r": (255, 40, 60), "w": (255, 214, 110), "p": (255, 90, 160)}
BLASE = (236, 244, 255)
B1, D1, B2, D2, NEIN, PFIFF, KOMMT, STEHT, ENDE = 12, 32, 72, 92, 128, 146, 158, 202, 254


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND)


def blase(b, x, u, dauer, richtung):
    """Blase wächst und vergeht; liefert, ob sie ganz offen ist."""
    q = weich(u, 0, 6) - weich(u, dauer - 6, dauer)
    if q <= 0:
        return False
    oval(b, x, 3, 9 * q, 3.6 * q, BLASE)
    if richtung < 0:                                    # Sprechblase der Maus: ein Zipfel
        b.rechteck(x - 3, 7, 2, 1, BLASE)
        b.setze(x - 3, 8, BLASE)
    else:                                               # Denkblase: zwei Kügelchen
        b.rechteck(x + 10, 5, 2, 2, BLASE)
    return q > 0.95


def extra(bild, f, leer):
    # die echte Eisenbahn
    if f >= KOMMT:
        lx = -8 + 35 * weich(f, KOMMT, STEHT)
        rollt = f < STEHT - 4
        for k, (ware, fb, h) in enumerate(((BAUM, BAF, 8), (TORTE, TOF, 6))):
            wx = lx - 12 - 11 * k
            mal(bild, wx + 0.5, 10, ware, fb)
            bild.rechteck(round(wx) - 4, 11, 9, 1, (255, 90, 60) if k else (90, 210, 90))
            bild.rechteck(round(wx) + 5, 11, 2, 1, (60, 40, 80))
            for s in (-3, 2):
                bild.rechteck(round(wx) + s, 12, 2, 2, LF["r"])
        mal(bild, lx, 13, LOK2 if rollt and (f // 3) % 2 else LOK, LF)
        for k in range(3):                              # Rauch
            u = (f + 9 * k) % 27
            if u < 18:
                scheibe(bild, round(lx + 3 - u * (0.5 if rollt else 0.15)), 3 - u // 7, 0.6 + u / 18, (245, 240, 255))
    # der Bär
    froh = D1 + 6 <= f < D1 + 40 or D2 + 6 <= f < D2 + 36 or f >= KOMMT + 10
    baer(bild, 54, 13 - (huepft(f, 1, 7) if f > STEHT else 0), f, froh=froh)
    # die Maus
    mx, geht, links = laufweg(f, (PFIFF + 2, 8), (KOMMT + 10, 42))
    kopf = NEIN <= f < PFIFF - 2
    maus(bild, mx, 13 - (huepft(f, 1, 4) if geht else huepft(f + 4, 1, 7) if f > STEHT else 0), f, links=kopf and (f // 5) % 2 == 1 or f > KOMMT + 10)
    if kopf:
        kreuz(bild, 9, 4)
    if PFIFF <= f < KOMMT + 6:                          # es pfeift
        for k in range(3):
            u = (f - PFIFF + 4 * k) % 12
            bild.rechteck(1 + u, 3 + 3 * k, 3, 1, (255, 235, 120))
    # die Blasen
    for t, ware, fb in ((B1, BAUM[:7], BAF), (B2, TORTE, TOF)):
        if t <= f < t + 48 and blase(bild, 13, f - t, 48, -1):
            mal(bild, 13.5, 6, ware, fb)
    for t in (D1, D2):
        u = f - t
        if 0 <= u < 40 and blase(bild, 36, u, 40, 1):
            x = 36 + round(1.5 * math.sin(u * 0.3))
            mal(bild, x + 0.5, 5, KLEIN, LF)
            if (f // 4) % 2:
                bild.setze(x + 1, 0, (150, 160, 200))
    if f >= STEHT + 6:
        herzen(bild, f, STEHT + 6, ((40, 3),), farbe=(255, 120, 190))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)
