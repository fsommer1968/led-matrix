"""Auf der Silvesterbühne stehen Bär, Kater und Maus nebeneinander, da hüllt sie die Nebelmaschine ein, und als sich der Nebel verzieht, tragen sie die Hüte der anderen. Noch einmal Nebel, und nun sitzen ihre Köpfe auf fremden Körpern, und beim dritten Mal ist die Bühne leer, denn sie sitzen alle drei vorn im Publikum und klatschen."""
import math

from szene import szene
from _beiwerk import BAER, BAERF, ausruf
from _buehne import huepft, scheibe, weich
from _form import mal
from _manege import herzen
from _raffen import gerafft
from _requisiten import KATER, KATERF
from _schelme import buehne
from _stell import zu
from _truhe import MAUSVORN, MVF, SITZT

NAME = "nebelmaschine"
TITEL = "Die Nebelmaschine"
MODELL = "Opus 5.6"

WAND, NEBEL, NEBEL_D = (36, 50, 150), (236, 238, 250), (196, 204, 236)
KASTEN, KASTEN_H, LAMPE = (90, 100, 130), (170, 180, 214), (255, 80, 90)
XS = (17, 33, 48)
PUFF1, PUFF2, PUFF3, SAAL, ENDE = 34, 92, 150, 196, 254
DAUER = 30                                              # so lange hüllt der Nebel ein
KOPF = {"baer": (BAER[:7], BAERF, 10), "kater": (KATER, KATERF, 7), "maus": (MAUSVORN[:4], MVF, 5)}
LEIB = {"baer": (["bboooobb", "bboooobb", "bboooobb", "bb....bb"], BAERF, 4), "kater": (SITZT, KATERF, 4), "maus": (["bbb"], MVF, 1)}


def hinten(bild, f, leer):
    buehne(bild, leer, WAND, boden=13)


def hut(b, x, y, art):
    """Hut mit der untersten Zeile y: zylinder, krone oder spitz."""
    x, y = round(x), round(y)
    if art == "zylinder":
        b.rechteck(x - 3, y, 7, 1, (30, 20, 60))
        b.rechteck(x - 2, y - 2, 5, 2, (30, 20, 60))
        b.rechteck(x - 2, y - 1, 5, 1, (240, 60, 90))
    elif art == "krone":
        b.rechteck(x - 2, y - 1, 5, 2, (255, 210, 60))
        for dx in (-2, 0, 2):
            b.setze(x + dx, y - 2, (255, 210, 60))
        b.setze(x, y, (255, 80, 110))
    else:
        for k, h in enumerate((2, 1, 1)):
            b.rechteck(x - h, y - k, 2 * h + 1, 1, (90, 220, 255) if k % 2 == 0 else (255, 90, 180))


def figur(b, x, y, f, kopf, leib, hutart, froh=False, versatz=0, verdutzt=False):
    lz, lf, lh = LEIB[leib]
    kz, kf, kb = KOPF[kopf]
    mal(b, x + (0.5 if leib != "baer" else 0), y, lz, lf)
    z = list(kz)
    if zu(f, 46, 8 + versatz) or froh and (f // 9 + versatz) % 2:
        z = [r.replace("k", {"baer": "b", "kater": "o", "maus": "b"}[kopf]) if n in (2, 3) else r for n, r in enumerate(z)]
        if kopf == "kater":
            z[3] = "ooooooo"
    ky = y - lh
    mal(b, x + (0.5 if kopf != "baer" else 0), ky, z, kf)
    if hutart:
        hut(b, x, ky - len(kz) + 1, hutart)


ALLE = ("baer", "kater", "maus")
# je Abschnitt: (Kopf, Leib, Hut) für die drei Plätze
AKTE = ((("baer", "baer", "zylinder"), ("kater", "kater", "spitz"), ("maus", "maus", "krone")),
        (("baer", "baer", "krone"), ("kater", "kater", "zylinder"), ("maus", "maus", "spitz")),
        (("maus", "baer", "krone"), ("baer", "kater", "zylinder"), ("kater", "maus", "spitz")))


def nebel(b, f, t):
    """Der Nebel quillt von links heran, deckt alles zu und verzieht sich nach oben."""
    u = f - t
    if not 0 <= u < DAUER + 14:
        return
    auf = weich(u, 0, 12)
    ab = weich(u, DAUER - 10, DAUER + 12)
    for n in range(11):
        x = 7 + 5 * n
        an = min(1, max(0, auf * 2.2 - n * 0.11))
        r = 7.4 * an * (1 - ab)
        if r > 2.6:
            wy = 8 - 5 * ab + 1.2 * math.sin(f * 0.2 + n * 1.7)
            scheibe(b, x, wy + 1, r, NEBEL_D)
            scheibe(b, x, wy - 1.5, r, NEBEL)


def extra(bild, f, leer):
    akt = 0 if f < PUFF1 + 15 else 1 if f < PUFF2 + 15 else 2 if f < PUFF3 + 15 else 3
    if akt < 3:
        for n, (k, l, h) in enumerate(AKTE[akt]):
            seit = f - (0, PUFF1, PUFF2)[akt] - DAUER
            huepf = huepft(f + 4 * n, 1, 6) if akt and 0 <= seit < 24 else 0
            figur(bild, XS[n], 12 - huepf, f, k, l, h, versatz=5 * n)
    # die Nebelmaschine
    bild.rechteck(5, 9, 6, 4, KASTEN)
    bild.rechteck(5, 9, 6, 1, KASTEN_H)
    bild.rechteck(11, 10, 1, 2, KASTEN_H)
    blinkt = any(t - 10 <= f < t + 8 for t in (PUFF1, PUFF2, PUFF3))
    bild.setze(7, 11, LAMPE if blinkt and (f // 3) % 2 else (110, 40, 60))
    for t in (PUFF1, PUFF2, PUFF3):
        nebel(bild, f, t)
    for t in (PUFF1, PUFF2):                            # nanu?
        if t + DAUER + 6 <= f < t + DAUER + 24:
            ausruf(bild, 25, 0)
            ausruf(bild, 56, 1)
    if PUFF3 + DAUER + 4 <= f < SAAL + 6:               # die leere Bühne im Licht
        for x in range(24, 43):
            for y in range(0, 13):
                if abs(x - 33) <= 3 + y * 0.5:
                    bild.setze(x, y, (76, 92, 190))
        bild.rechteck(5, 9, 6, 4, KASTEN)
    # sie tauchen unten im Publikum auf
    if f >= SAAL:
        p = weich(f, SAAL, SAAL + 12)
        for n, (k, h) in enumerate((("baer", "zylinder"), ("kater", "spitz"), ("maus", "krone"))):
            x = (16, 34, 50)[n]
            y = 15 + 13 * (1 - p) - (huepft(f + 4 * n, 1, 7) if p == 1 else 0)
            kz, kf, _ = KOPF[k]
            klatscht = (f // 4) % 2
            c = {"baer": BAERF["b"], "kater": KATERF["o"], "maus": MVF["b"]}[k]
            hoch = len(kz)
            z = list(kz)
            if (f // 10 + n) % 3 == 0:
                if k == "kater":
                    z[3] = "ooooooo"
                else:
                    z[2] = z[2].replace("k", "b")
            mal(bild, x + (0.5 if k != "baer" else 0), y, z, kf)
            hut(bild, x, y - hoch + 1, h)
            for s in (-1, 1):                           # Pfoten klatschen neben dem Kopf
                w = {"baer": 7, "kater": 6, "maus": 5}[k] - klatscht
                bild.rechteck(round(x + s * w) - (s < 0), round(y) - 2, 2, 2, c)
        if p == 1:
            herzen(bild, f, SAAL + 12, ((25, 3), (43, 4)))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)
