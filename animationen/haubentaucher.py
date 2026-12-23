"""Der Haubentaucher mit der roten Mütze taucht ins Eisloch und kommt mit einer rosa Haube wieder hoch, er taucht noch einmal, und nun trägt er einen Zylinder und dann eine Krone, und die Maus am Ufer staunt. Da taucht er mit leerem Kopf auf und schaut verdutzt, und unter dem Eis schwimmen lauter vergnügte Fische vorbei, und jeder von ihnen hat eine seiner Hauben auf."""
import math

from szene import szene
from _beiwerk import ausruf, frage
from _buehne import huepft, weich
from _form import mal
from _gestalten import maus
from _raffen import gerafft
from _sammelsurium import hut
from _schwenk import Blick, flaeche
from _stell import zu

NAME = "haubentaucher"
TITEL = "Der Haubentaucher"
MODELL = "Opus 5.6"

HIMMEL, EIS, EIS_D, WASSER, TIEF = (96, 164, 244), (240, 248, 255), (176, 206, 248), (24, 86, 196), (16, 56, 150)
VOGEL = ["..bbb......", ".bbkbb.....", "ooowwb.....", "...wwb....b", "...bwwbbbbb", "..bbwwwbbbb", "...bbbbbbb."]
VF = {"b": (140, 70, 170), "w": (255, 255, 255), "k": (255, 60, 60), "o": (255, 190, 50)}
FISCH = ["..ffff...f", ".ffffff.ff", "fwkfffffff", "ffffffffff", ".fffff..ff", "..fff....f"]
HX = 34                                                 # Mitte des Eislochs
EISZEILE = 11
ARTEN = ("pudel", "haube", "zylinder", "krone", None)
TAUCHT = (30, 64, 98, 132)                              # wann er abtaucht
WEG = 18                                                # so lange ist er unter dem Eis
DUMM, HINAB, UNTEN, ENDE = 156, 180, 202, 254
FISCHE = ((9, 24, "pudel", (255, 210, 60)), (24, 26, "haube", (90, 200, 250)), (39, 24, "zylinder", (120, 230, 130)), (54, 26, "krone", (255, 130, 100)))


def hinten(bild, f, leer):
    flaeche(leer, WASSER)
    b = Blick(bild, 0, 14 * weich(f, HINAB, UNTEN))
    b.rechteck(0, 0, 64, EISZEILE, HIMMEL)
    b.rechteck(0, EISZEILE, 64, 3, EIS)
    b.rechteck(0, EISZEILE + 3, 64, 2, EIS_D)
    b.rechteck(0, EISZEILE + 5, 64, 9, WASSER)
    b.rechteck(0, 25, 64, 6, TIEF)
    b.rechteck(HX - 9, EISZEILE, 19, 5, WASSER)         # das Eisloch
    b.rechteck(HX - 9, EISZEILE, 19, 1, (70, 140, 240))
    # der Vogel
    n = sum(f >= t + WEG // 2 for t in TAUCHT)
    tief = 0
    for t in TAUCHT:
        tief = max(tief, weich(f, t, t + 6) - weich(f, t + WEG - 6, t + WEG))
    y = EISZEILE + 1 + round(14 * tief) + (1 if (f // 14) % 2 and tief == 0 else 0)
    z = list(VOGEL)
    if zu(f, 44, 8):
        z[1] = ".bbbbb....."
    oben = Blick(bild, b.dx, b.dy)
    if y < 26 and tief < 0.98:
        maske = [list(r) for r in bild.px]
        mal(oben, HX, y, z, VF)
        if ARTEN[n]:
            hut(oben, HX - 3, y - 7, ARTEN[n])
        # was unter dem Rand des Lochs liegt, bleibt verdeckt
        grenze = EISZEILE + 2
        for yy in range(16):
            if yy + b.dy >= grenze:
                bild.px[yy] = maske[yy]
    for t in TAUCHT:
        for t0 in (t + 3, t + WEG - 4):                 # es spritzt
            u = f - t0
            if 0 <= u < 11:
                for k in range(6):
                    w = math.pi * (0.12 + 0.76 * k / 5)
                    r = 5 + u * 0.7
                    b.setze(HX + 1.3 * r * math.cos(w), EISZEILE - r * math.sin(w) * 0.7 + 0.06 * u * u, (240, 250, 255))
    # die Maus am Ufer
    staunt = any(t + WEG <= f < t + WEG + 14 for t in TAUCHT[:3])
    maus(b, 12, EISZEILE - 1 - (huepft(f, 2, 7) if staunt else 0), f)
    if staunt:
        ausruf(b, 18, 1)
    elif DUMM <= f < HINAB + 8:
        frage(b, 18, 1)
        frage(b, 45, 1)
    # die Fische mit den Hauben
    if f >= HINAB - 4:
        for k, (x, y, art, farbe) in enumerate(FISCHE):
            x += round(1.5 * math.sin((f + 13 * k) * 0.09))
            y += round(0.8 * math.sin((f + 17 * k) * 0.13))
            zz = list(FISCH)
            if zu(f, 40, 5 + 9 * k):
                zz[2] = "ffffffffff"
            if (f // 5 + k) % 2:
                zz[0], zz[1], zz[4], zz[5] = "..ffff....", ".ffffff.f.", ".fffff..f.", "..fff....."
            mal(b, x, y + 2, zz, {"f": farbe, "w": (255, 255, 255), "k": (20, 16, 50)})
            hut(b, x - 1, y - 4, art)
        for k in range(4):
            u = (f + 11 * k) % 44
            if u < 34:
                b.setze((17, 32, 47, 62)[k] + (u // 6) % 2, 29 - u * 0.35, (150, 210, 255))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten), 208)
