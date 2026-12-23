"""Die Schnecke kriecht ganz langsam den Schneehang hinauf, und hinter ihr gefriert ihre Spur zu einer spiegelglatten Bahn, da saust die Maus darauf hinunter, dann der Hase und dann der Pinguin auf dem Bauch. Endlich ist die Schnecke oben, dreht sich um, holt tief Luft und rauscht selbst hinunter, schneller als alle anderen, dass ihr Haus sich dreht."""
import math

from szene import szene
from _beiwerk import ausruf
from _buehne import huepft, weich
from _figurinen import PINGUF, hase, pinguin
from _form import mal
from _gestalten import maus
from _manege import funkeln, herzen
from _raffen import gerafft
from _schelme import SCHNECKE, fahrtwind, schnecke
from _stell import stell
from _werkbank import gedreht

NAME = "schneckenbahn"
TITEL = "Die Schneckenbahn"
MODELL = "Opus 5.6"

HIMMEL, SCHNEE, SCHATTEN = (60, 96, 200), (236, 242, 255), (150, 170, 220)
EIS, EIS_H = (70, 220, 255), (200, 250, 255)
OBEN, DREHT, LUFT, SAUST, WEG, ENDE = 158, 164, 172, 190, 206, 254
HF = {"a": (255, 150, 180), "b": (246, 246, 255), "c": (20, 15, 40)}
GAESTE = ((28, "maus"), (72, "hase"), (112, "pinguin"))   # wann wer von oben kommt
RUTSCHT = [".kkkkkk...", "kkkkkkkwko", "kwwwwwwwwo", "owwwwwww.."]
SF = {"s": (255, 110, 60), "t": (255, 215, 120), "f": (250, 220, 160)}


def boden(x):
    """Oberste Schneezeile an der Spalte x: unten links flach, dann der Hang, oben rechts wieder flach."""
    return 14 - round(4 * min(1, max(0, (x - 12) / 26)))


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, HIMMEL)
        for x in range(64):
            y = boden(x)
            b.rechteck(x, y, 1, 1, SCHNEE)
            b.rechteck(x, y + 1, 1, 15 - y, SCHATTEN)


def kriecht(f):
    return 6 + 40 * min(1, f / OBEN)


def extra(bild, f, leer):
    sx = kriecht(f)
    # die gefrorene Spur
    for x in range(0, round(sx) - (5 if f < OBEN else 0)):
        bild.setze(x, boden(x), EIS_H if (x + f // 5) % 9 == 0 else EIS)
    # wer hinuntersaust: kommt von rechts oben, springt über die Schnecke, rutscht nach links hinaus
    for t, wer in GAESTE:
        u = f - t
        if not 0 <= u < 40:
            continue
        s0 = kriecht(t + 18)
        if u < 14:                                      # läuft oben heran
            x = 68 - (68 - s0 - 12) * u / 14
            y = boden(x) - 1 - (1 if (u // 2) % 2 else 0)
            rutscht = False
        elif u < 22:                                    # über die Schnecke hinweg
            p = (u - 14) / 8
            x = s0 + 12 - 22 * p
            y = boden(x) - 1 - (5 if wer != "maus" else 5) * math.sin(math.pi * p)
            y = min(y, boden(round(s0)) - 7) if 0.1 < p < 0.85 else y
            rutscht = p > 0.5
        else:                                           # und hinunter
            p = (u - 22) / 18
            x = s0 - 10 - (s0 + 4) * p ** 1.3
            y = boden(x) - 1
            rutscht = True
        if wer == "maus":
            maus(bild, x, y, f, links=True)
        elif wer == "hase":
            if u < 14:
                hase(bild, x, y, f, links=True)
            else:                                       # im Sprung gestreckt, dann auf dem Bauch
                stell(bild, "hase", x, y, "satz" if u < 22 else "liegt", links=True, farben=HF)
        elif u >= 14:
            mal(bild, x, y, RUTSCHT, PINGUF, True)
        else:
            pinguin(bild, x, y, f, links=True)
        if u >= 22:
            fahrtwind(bild, f, round(x) + 5, round(y) - 4, 3, 6, (230, 245, 255), rechts=False)
    # die Schnecke
    if f < SAUST:
        links = f >= DREHT
        y = boden(round(sx)) - 1
        if f < OBEN:
            y = min(boden(round(sx) - 2), boden(round(sx) + 3)) - 1
        holt = f >= LUFT
        schnecke(bild, sx, y - (1 if holt and (f // 4) % 2 else 0), f if f < OBEN else 0, links=links)
        if holt:
            ausruf(bild, 36, 1)
    elif f < WEG:
        p = (f - SAUST) / (WEG - SAUST)
        x = 46 - 58 * p ** 1.4
        y = boden(round(x)) - 1
        gedreht(bild, x, y - 2.5, SCHNECKE, SF, -(f - SAUST) * 0.75, links=True)
        fahrtwind(bild, f, round(x) + 7, y - 5, 3, 9, (255, 255, 255), rechts=False)
        for k in range(5):
            bild.setze(x + 6 + (f * 3 + 5 * k) % 14, y - (k * 2 + f) % 5, EIS_H)
    else:                                               # sie schaut stolz wieder herein
        x = -8 + 16 * weich(f, WEG + 6, WEG + 26)
        schnecke(bild, x, 13 - (huepft(f, 1, 7) if f > WEG + 26 else 0), f)
        herzen(bild, f, WEG + 26, ((18, 6),))
    if f >= OBEN - 6:                                   # die anderen schauen von oben zu
        froh = f >= SAUST
        for n, (wer, x1) in enumerate(((hase, 58),)):
            x = x1 + 12 * (1 - weich(f, OBEN - 6, DREHT + 6))
            wer(bild, x, 9, f, links=True, froh=froh)
        if f >= WEG:
            maus(bild, 49 + 18 * (1 - weich(f, WEG, WEG + 12)), 9 - (huepft(f, 2, 8) if f > WEG + 12 else 0), f, links=True)
            funkeln(bild, f, 34, 5, (255, 255, 255), 3) if f % 30 < 12 else None


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
