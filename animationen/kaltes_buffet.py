"""Auf dem langen Tisch steht das kalte Buffet, und Käse, Törtchen, Würstchen und Pudding bibbern mit blauen Gesichtern. Die Maus setzt jedem eine warme Mütze auf, da bekommen sie wieder Farbe, tanzen auf dem Tisch, und der Bär, der gerade mit der Gabel kommt, steckt sie weg und tanzt mit."""
import math

from szene import szene
from _buehne import huepft, weich
from _figurinen import bogen
from _beiwerk import BAER, BAERF
from _form import mal
from _gestalten import maus
from _kabinett import wenig_farben
from _raffen import gerafft
from _stell import mischen, zimmer, zu

NAME = "kaltes_buffet"
TITEL = "Das kalte Buffet"
MODELL = "Opus 5.6"

WAND, EIS = (80, 60, 140), (100, 170, 255)
KAESE = ["....yy.", "..yyyyy", "yyyyyyy", "ykyykyo", "yyyyyyy", "yoykkyy"]
TORTE = ["..rr..", ".wwww.", "wwwwww", "pkppkp", "pppppp", ".pkkp."]
WURST = [".bb.", "bbbb", "bkbk", "bbbb", "bkkb", "bbbb", ".bb."]
PUDDING = [".ccccc.", ".hgggg.", "ggggggg", "gkgggkg", "ggggggg", "ggkkkgg"]
FARBEN = {"y": (255, 215, 50), "o": (220, 140, 30), "k": (40, 16, 40), "r": (255, 40, 70), "w": (255, 255, 250), "p": (255, 130, 180), "b": (230, 96, 70), "c": (130, 60, 50), "g": (90, 225, 130), "h": (210, 255, 220)}
SPEISEN = (KAESE, TORTE, WURST, PUDDING)
ORTE = (17, 26, 34, 43)
MUETZEN = ((255, 60, 80), (80, 160, 255), (255, 210, 60), (190, 100, 255))
WUERFE = (96, 76, 56, 36)                              # erst der Hinterste, so fliegt keine Mütze gegen eine andere
TANZT, BAER_DA, SIEHT, STECKT, MIT, ENDE = 122, 150, 158, 168, 182, 254


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, (200, 120, 80), (120, 80, 60))


def tisch(b):
    b.rechteck(11, 11, 40, 1, (255, 255, 255))
    b.rechteck(12, 12, 38, 1, (206, 214, 244))
    for x in (14, 47):
        b.rechteck(x, 13, 1, 1, (230, 160, 110))


def muetze(b, x, y, farbe):
    """Pudelmütze, 5 breit und 3 hoch, unterste Zeile y."""
    x, y = round(x), round(y)
    b.rechteck(x - 2, y, 5, 1, (255, 255, 255))
    b.rechteck(x - 1, y - 1, 3, 1, farbe)
    b.setze(x, y - 2, (255, 255, 255))


def extra(bild, f, leer):
    tisch(bild)
    takt = f - TANZT
    for k, (z, x, t, c) in enumerate(zip(SPEISEN, ORTE, WUERFE, MUETZEN)):
        an = t + 12
        kalt = round(4 * (1 - weich(f, an, an + 12))) / 4 * 0.75
        fb = {n: v if n == "k" else mischen(v, EIS, kalt) for n, v in FARBEN.items()}
        r = list(z)
        if zu(f, 44, 9 * k) or f > TANZT and (f // 10 + k) % 3 == 0:
            r = [q.replace("k", {0: "y", 1: "p", 2: "b", 3: "g"}[k]) if n == (3, 3, 2, 3)[k] else q for n, q in enumerate(r)]
        y, dx = 10, 0
        if kalt > 0.3:
            dx = (f // 3 + k) % 2
        if f >= TANZT:
            y -= huepft(f - TANZT + 6 * (k % 2), 1, 9)
            dx = round(0.9 * math.sin(takt * 0.12 + k))
        mal(bild, x + dx + (0.5 if len(z[0]) % 2 else 0), y, r, fb)
        if kalt > 0.3 and (f // 8 + k) % 3 == 0:        # es glitzert vor Kälte
            bild.setze(x + 4, 2 + k % 2, (190, 230, 255))
        if t <= f < an:                                 # die Mütze kommt geflogen
            mx, my = bogen((f - t) / 12, 5, 6, x, 10 - len(z), 3 if k else 1)
            muetze(bild, mx, max(2, my), c)
        elif f >= an:
            muetze(bild, x + dx, y - len(z) + (1 if k in (1, 3) else 0), c)
    # die Maus wirft eine Mütze nach der anderen
    if f >= 6:
        x = -8 + 13 * weich(f, 6, 28)
        wirft = any(t - 4 <= f < t + 4 for t in WUERFE)
        froh = f >= TANZT
        maus(bild, x, 13 - (1 if wirft else huepft(f, 2, 8) if froh else (f // 4) % 2 if f < 28 else 0), f, zu_=froh and (f // 9) % 2 == 0)
        for k, t in enumerate(WUERFE):                  # die nächste hält sie schon bereit
            if max(6, t - 14) <= f < t:
                muetze(bild, x, 8, MUETZEN[k])
    # der Bär kommt mit der Gabel
    if f >= BAER_DA - 22:
        x = 72 - 14 * weich(f, BAER_DA - 22, BAER_DA)
        z = list(BAER)
        if SIEHT <= f < STECKT + 4:
            z[1], z[2], z[5] = "bbwbbbbwbb", "bbkbbbbkbb", ".bbbkkbbb."
        elif f > MIT and (f // 9) % 2 or zu(f, 50, 12):
            z[2] = "bbnbbbbnbb"
        tanzt = f >= MIT
        y = 13 - (huepft(f - TANZT, 2, 9) if tanzt else (f // 4) % 2 if f < BAER_DA else 0)
        mal(bild, x, y, z, {**BAERF, "w": (255, 255, 255)})
        if f < STECKT + 8:
            gy = 2 + round(9 * weich(f, STECKT, STECKT + 8))
            gx = round(x) - 7
            for yy in range(gy, 13):
                if yy < gy + 3:
                    bild.setze(gx - 1, yy, (236, 240, 255))
                    bild.setze(gx + 1, yy, (236, 240, 255))
                if yy >= gy + 2:
                    bild.setze(gx, yy, (236, 240, 255))


bilder = wenig_farben(gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 184))
