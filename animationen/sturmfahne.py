"""Der Sturm ist so stark, dass der Bär sich am Laternenpfahl festhält, der Hase am Bären und die Maus am Hasen, und alle drei flattern waagerecht im Wind wie eine lange Fahne. Unten kriecht die Schnecke seelenruhig gegen den Sturm, und als er plötzlich aufhört, plumpsen alle drei in den Schnee."""
import math

from szene import szene
from _buehne import draussen, weich
from _form import mal
from _gestalten import maus
from _kramladen import benommen
from _raffen import gerafft
from _sammelsurium import baerchen
from _spielkiste import haeschen
from _wunderkiste import spritzer

NAME = "sturmfahne"
TITEL = "Festhalten!"
MODELL = "Opus 5.6"

HIMMEL = (50, 74, 150)
MAST, LICHT = (150, 160, 214), (255, 226, 110)
BAER = [".b....b.........", ".bbbbbb.........", "bbkbbkbbbbbbbbb.", "bbbnnbbbbbbbbbbb", ".bnkknbooobbbbb.", ".bbbbbb.....bbbb"]
HASE = ["....wwwwpp...", "..wwww.......", ".wwwwwwpppp..", "wwkwwkwwwwww.", "wwwppwwwwwwww", ".wwwwwwwww.ww"]
MAUSF = ["..aa......", ".abbbb....", "bbkbbkbbb.", ".bbabbbbbb", "..bbb....a"]
FB = {"b": (190, 114, 54), "o": (235, 180, 115), "n": (245, 208, 155), "k": (24, 14, 34)}
FH = {"w": (246, 246, 255), "p": (255, 150, 180), "k": (20, 15, 40)}
SCHNECK = ["..sss..f", ".sttss.f", ".stsssff", "ffffffff"]
FM = {"b": (196, 200, 226), "a": (255, 120, 160), "k": (18, 12, 34)}
STILL, ENDE = 168, 254


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL)
    bild.rechteck(4, 2, 1, 12, MAST)
    bild.rechteck(3, 13, 3, 1, MAST)
    bild.rechteck(2, 0, 5, 1, MAST)
    bild.rechteck(3, 1, 3, 2, LICHT)


def flatternd(b, x0, y, z, farben, f, phase):
    """Figur waagerecht im Wind: jede Spalte schwingt wie ein Tuch, weiter hinten stärker."""
    for dy, zeile in enumerate(z):
        for dx, c in enumerate(zeile):
            if c != ".":
                x = x0 + dx
                stark = min(1.6, (x - 5) * 0.035)
                b.setze(x, y + dy + round(stark * math.sin(f * 0.42 - x * 0.16)), farben[c])


def extra(bild, f, leer):
    stark = 1 - weich(f, STILL, STILL + 4)
    # Wind: lange Striche und Flocken, von links nach rechts
    if f < STILL + 4:
        for k in range(8):
            x = (f * (3.1 + 0.5 * (k % 3)) + 23 * k) % 84 - 14
            y = (0, 11, 1, 9, 0, 10, 1, 12)[k]
            bild.rechteck(round(x), y, 6 if k % 2 else 2, 1, (190, 214, 255) if k % 2 else (255, 255, 255))
    # die Schnecke kriecht gegen den Sturm
    sx = 68 - 80 * min(1, f / (STILL - 6))
    if f < STILL:
        y = 2
        # der Bär hält den Pfahl, der Hase die Bärenfüße, die Maus die Hasenfüße
        flatternd(bild, 6, y, BAER, FB, f, 0)
        flatternd(bild, 22, y, HASE, FH, f, 1)
        flatternd(bild, 34, y, MAUSF, FM, f, 2)
        for k in (4, 6):                                # seine Pfoten umklammern den Mast
            bild.rechteck(3, k, 4, 1, FB["b"])
    else:                                               # plumps
        for n, (x, y0, wer) in enumerate(((14, 8, "b"), (29, 9, "h"), (41, 7, "m"))):
            t = STILL + 6 + 2 * n
            p = min(1, max(0, (f - t) / 8))
            y = y0 + (13 - y0) * p * p
            if f < t:
                bild.figur({"b": 6, "h": 22, "m": 34}[wer], 2, {"b": BAER, "h": HASE, "m": MAUSF}[wer], {"b": FB, "h": FH, "m": FM}[wer])
            elif wer == "b":
                baerchen(bild, x, y, f, staunt=f < t + 30, froh=f > t + 40)
            elif wer == "h":
                haeschen(bild, x, y, f, froh=f > t + 40)
            else:
                maus(bild, x, y, f, links=True, zu_=f > t + 40 and (f // 9) % 2 == 0)
            spritzer(bild, x, 13, f - t - 7, (255, 255, 255), 7, 2)
            if t + 14 <= f:
                benommen(bild, f + 9 * n, x, 3 if wer != "m" else 5, n=1, weit=4)
    if f < STILL:
        z = list(SCHNECK)
        if (f // 7) % 2:                                # sie zieht sich zusammen und streckt sich
            z[3] = "fffffff."
        mal(bild, sx, 13, z, {"s": (200, 110, 255), "t": (244, 200, 255), "f": (190, 240, 120)}, links=True)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 180)
