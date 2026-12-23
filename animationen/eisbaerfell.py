"""Dem Eisbären ist es viel zu warm, da macht er vorn den Reißverschluss auf, hängt sein dickes Fell an den Haken und steht in der geringelten Badehose da. Er hüpft ins Eisloch, und als er wiederkommt, ist sein Fell weg, denn drei kleine Pinguine schlafen darin, und er kuschelt sich einfach dazu."""
import math

from szene import szene
from _allerlei import sonne
from _beiwerk import BAER, ausruf, herz, tropfen
from _buehne import draussen, weich
from _figurinen import bogen, zittern
from _form import mal
from _raffen import gerafft
from _spielkiste import KPF, kleinpinguin
from _stell import weg, zu
from _truhe import Ausschnitt
from _wunderkiste import spritzer
from _zutaten import zett

NAME = "eisbaerfell"
TITEL = "Der Eisbär hängt sein Fell auf"
MODELL = "Opus 5.6"

HIMMEL = (62, 128, 220)
WEISS, GRAU, DUNKEL = (250, 252, 255), (204, 220, 250), (24, 20, 60)
PELZF = {"b": WEISS, "o": GRAU, "n": GRAU, "k": DUNKEL}
NACKT = [".c...c.", "ccccccc", "ckccckc", "cccnccc", ".ccmcc.", ".rrrrr.", ".wwwww.", ".rrrrr.", ".cc.cc."]
NF = {"c": (255, 214, 180), "n": DUNKEL, "m": (235, 120, 120), "k": DUNKEL, "r": (240, 60, 80), "w": (255, 255, 255)}
BX, HAKEN, LOCH = 33, 20, 53
ZIP, AUF, HAENGT, GEHT, SPRUNG, PINGU, FAELLT, LIEGEN, RAUS, SIEHT, DAZU, ENDE = 34, 52, 64, 72, 96, 84, 128, 142, 160, 184, 204, 254
SCHLAF = (9, 15, 21)


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL)
    for b in (bild, leer):
        b.rechteck(LOCH - 7, 14, 15, 2, (24, 70, 170))
        b.rechteck(LOCH - 8, 14, 1, 1, (255, 255, 255))
        b.rechteck(LOCH + 8, 14, 1, 1, (255, 255, 255))


def fell(b, x, y):
    """Das leere Fell: dieselbe Gestalt wie der Bär, mit Ohren an der Kapuze, aber ohne Gesicht und vorn offen."""
    z = list(BAER)
    z[2], z[3], z[4], z[5] = "bbbddddbbb", "bbddddddbb", ".bbddddbb.", ".bbbddbbb."
    z[6:10] = [r[:4] + "dd" + r[6:] for r in z[6:10]]
    mal(b, x, y, z, {**PELZF, "d": (96, 116, 184)})


def staender(b):
    b.rechteck(HAKEN, 3, 1, 11, (150, 84, 60))
    b.rechteck(HAKEN - 2, 13, 5, 1, (150, 84, 60))
    b.rechteck(HAKEN - 1, 3, 3, 1, (200, 120, 80))


def nackt(b, x, y, f, links=False, geht=False, nass=False, zu_=False):
    z = list(NACKT)
    if zu_ or zu(f, 50, 16):
        z[2] = "ccccccc"
    if geht and (f // 4) % 2:
        z[-1] = "..ccc.."
    mal(b, x + 0.5, y, z, NF, links)


def extra(bild, f, leer):
    sonne(bild, 59, 4, f, r=3)
    staender(bild)
    wach = f < LIEGEN
    # das Fell am Haken, dann rutscht es herunter und wird zur Decke
    if HAENGT <= f < FAELLT:
        fell(bild, HAKEN, 12 + (1 if (f // 8) % 2 and f > FAELLT - 24 else 0))
    # die drei kleinen Pinguine
    for k in range(3):
        t = PINGU + 9 * k
        ziel, platz = SCHLAF[2 - k], 12 - 5 * k         # der erste geht am weitesten
        if t <= f < LIEGEN:
            x, laeuft, _ = weg(f, ((t, -5), (t + 16 - 4 * k, platz), (FAELLT + 4, platz), (LIEGEN, ziel)))
            kleinpinguin(bild, x, 13 - (1 if laeuft and (f // 3 + k) % 2 else 0), f, versatz=5 * k)
        elif f >= LIEGEN:                               # nur die Köpfe schauen aus der Decke
            for r, z in enumerate((".kkk.", "kwwwk", ".wow.")):
                for c, q in enumerate(z):
                    if q != ".":
                        bild.setze(ziel - 2 + c, 7 + r, KPF[q])
            bild.setze(ziel - 1, 8, (120, 130, 180))
            bild.setze(ziel + 1, 8, (120, 130, 180))
    if FAELLT <= f < LIEGEN:
        p = weich(f, FAELLT, LIEGEN - 4)
        b_ = round(9 + 14 * p)
        h = round(9 - 5 * p)
        x = HAKEN - 4 * p
        bild.rechteck(round(x - b_ / 2) + 2, 14 - h, b_ - 4, 1, WEISS)
        bild.rechteck(round(x - b_ / 2) + 1, 15 - h, b_ - 2, 1, WEISS)
        bild.rechteck(round(x - b_ / 2), 16 - h, b_, h - 2, WEISS)
        bild.rechteck(round(x - b_ / 2), 13, b_, 1, GRAU)
    elif f >= LIEGEN:
        lang = 23 + round(13 * weich(f, DAZU, DAZU + 12))
        bild.rechteck(5, 11, lang, 3, WEISS)
        bild.rechteck(6, 10, lang - 2, 1, WEISS)
        bild.rechteck(5, 13, lang, 1, GRAU)
        kx = 5 + lang - 4                               # die Kapuze mit den Ohren liegt am rechten Ende
        if f < DAZU:
            bild.rechteck(kx - 2, 9, 6, 3, WEISS)
            bild.rechteck(kx - 2, 8, 2, 1, WEISS)
            bild.rechteck(kx + 2, 8, 2, 1, WEISS)
            bild.rechteck(kx - 1, 10, 4, 2, (96, 116, 184))
        for k in range(4):
            bild.setze(8 + 6 * k, 11 + k % 2, GRAU)
        if f < DAZU or (f // 40) % 2 == 0:
            zett(bild, f, 10, 2)
    # der Eisbär
    if f < AUF:
        mal(bild, BX, 13, list(BAER) if not zu(f, 50, 16) else BAER[:2] + ["bbnbbbbnbb"] + BAER[3:], PELZF)
        if f < ZIP:
            tropfen(bild, f, BX + 6, 2)
            tropfen(bild, f + 4, BX - 7, 2, weit=-1)
        else:                                           # der Reißverschluss geht auf
            y = 8 + 4 * weich(f, ZIP, AUF - 6)
            for yy in range(8, round(y) + 1):           # darunter kommt die geringelte Badehose zum Vorschein
                breit = 1 if yy > y - 1.5 else 2
                bild.rechteck(BX - breit, yy, 2 * breit, 1, NF["r"] if yy % 2 else NF["w"])
            bild.rechteck(BX - 1, round(y) + 1, 2, 1, (255, 190, 40))
    elif f < SPRUNG:
        if f < HAENGT:                                  # er steigt heraus und wirft das Fell auf den Haken
            p = (f - AUF) / (HAENGT - AUF)
            fell(bild, *bogen(p, BX - 4, 12, HAKEN, 12, 1))
        x, laeuft, _ = weg(f, ((GEHT, BX), (SPRUNG - 10, 39), (SPRUNG - 6, 39), (400, 39)))
        if f >= SPRUNG - 6:
            x, y = bogen((f - SPRUNG + 6) / 12, 39, 13, LOCH, 14, 4)
        else:
            y = 13
        nackt(bild, x, y, f, geht=laeuft)
    elif f < SPRUNG + 6:
        x, y = bogen((f - SPRUNG + 6) / 12, 39, 13, LOCH, 18, 5)
        nackt(Ausschnitt(bild, 0, 0, 63, 14), x, y, f)
    elif f < RAUS:                                      # er planscht im Wasser
        x = LOCH + 2.6 * math.sin((f - SPRUNG) / 7)
        nackt(Ausschnitt(bild, 0, 0, 63, 13), x, 17 + (f // 7) % 2, f)
        for s in (-1, 1):
            if (f // 5) % 2:
                bild.setze(round(x) + 5 * s, 12, (200, 230, 255))
    elif f < DAZU:
        x, laeuft, _ = weg(f, ((RAUS + 8, 43), (SIEHT, 39), (400, 39)))
        if f < RAUS + 8:
            x, y = bogen((f - RAUS) / 8, LOCH, 15, 43, 13, 3)
        else:
            y = 13
        kalt = f > RAUS + 10
        nackt(bild, x + (zittern(f) if kalt else 0), y, f, links=True, geht=laeuft)
        if kalt:
            tropfen(bild, f, round(x) + 5, 6)
    else:                                               # er kuschelt sich dazu
        p = weich(f, DAZU, DAZU + 12)
        x, y = 39 - 4 * p, 13
        if p < 1:
            nackt(bild, x, y - 3 * math.sin(math.pi * p), f, links=True)
        else:
            mal(bild, 35.5, 10, NACKT[:2] + ["cmcccmc"] + NACKT[3:5], NF)
            bild.rechteck(28, 11, 14, 3, WEISS)
            bild.rechteck(28, 13, 14, 1, GRAU)
            herz(bild, 30, 3 + (f // 10) % 2)
    for t in (SPRUNG + 3, RAUS):
        spritzer(bild, LOCH, 12, f - t, (220, 240, 255), 8, 1.5)
    if SIEHT <= f < DAZU:
        ausruf(bild, 46, 1)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 210)
