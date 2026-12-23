"""Der Maus fällt beim Backen die ganze Mehltüte auf den Kopf, und sie ist von oben bis unten weiß. Der Kater kommt herein, hält sie für ein Gespenst und versteckt sich vor Schreck hinter der Truhe, da muss sie niesen, und das Mehl fliegt davon, und jetzt ist der Kater weiß."""
import math

from szene import szene
from _beiwerk import ausruf, herz
from _buehne import scheibe, weich
from _figurinen import zittern
from _form import mal
from _gestalten import maus
from _raffen import gerafft
from _requisiten import KATER, KATERF
from _stell import zimmer, zu
from _truhe import Ausschnitt, kater

NAME = "mehlgespenst"
TITEL = "Das Mehlgespenst"
MODELL = "Opus 5.6"

WAND = (70, 62, 158)
MEHL, MEHL_D = (252, 252, 255), (206, 212, 240)
KIPPT, FAELLT, WEISS_, KOMMT, SIEHT, HINTER, NIEST, WOLKE, ENDE = 30, 42, 52, 74, 104, 120, 158, 172, 254
MX, TRUHE = 18, 50
GEIST = [".aa...", ".wwww.", "wwwwww", "wkwwkw", "wwwwww", "wwkkww", "wwwwww"]


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, (206, 128, 76), (134, 80, 60))
    for b in (bild, leer):
        b.rechteck(1, 6, 13, 1, (255, 190, 110))         # das Regal
        b.rechteck(2, 7, 1, 1, (206, 128, 76))
        b.rechteck(12, 7, 1, 1, (206, 128, 76))
        b.rechteck(2, 4, 3, 2, (90, 200, 230))           # ein Marmeladenglas
        b.rechteck(2, 3, 3, 1, (255, 90, 120))


def katerkopf(b, x, y, zu_=False, weit=False, farben=None):
    """Nur der Kopf des Katers schaut über die Truhe; unterste Zeile y."""
    z = list(KATER)
    if zu_:
        z[3] = "ooooooo"
    elif weit:
        z[2], z[3] = "oggoggo", "okgokgo"
    else:
        z[3] = "okgokgo"
    mal(b, x + 0.5, y, z, {**KATERF, **(farben or {})})


def tuete(b, x, y, kipp=0):
    """Mehltüte, 6 breit und 6 hoch, mit einer gelben Ähre."""
    z = ["wwwwww", "wddddw", "wwyyww", "wwyyww", "wwwyww", "wwwwww"]
    if kipp:
        z = ["dwwwwww", "wwwyywd", "wyyyywd", "wwwyywd", "dwwwwww"]
    mal(b, x, y, z, {"w": MEHL, "d": MEHL_D, "y": (255, 176, 50)})


def truhe(b):
    b.rechteck(TRUHE - 7, 9, 15, 5, (240, 120, 70))
    b.rechteck(TRUHE - 7, 8, 15, 1, (255, 170, 100))
    b.rechteck(TRUHE - 7, 10, 15, 1, (190, 80, 60))
    b.rechteck(TRUHE - 1, 9, 3, 3, (255, 226, 90))


def extra(bild, f, leer):
    # die Tüte auf dem Regal wackelt, kippt und fällt
    if f < KIPPT:
        tuete(bild, 10 + (zittern(f) if f > 16 else 0), 5)
        if f > 16:                                      # ein wenig Mehl rieselt schon
            for k in range(3):
                bild.setze(14 + k % 2, 5 + (f // 2 + 3 * k) % 9, MEHL)
    elif f < FAELLT:
        p = (f - KIPPT) / (FAELLT - KIPPT)
        tuete(bild, 10 + 8 * min(1, p * 1.5), 5 + 3 * p * p, kipp=p > 0.35)
    # Kater; was hinter der Truhe unter dem Boden wäre, bleibt verborgen
    buehne = Ausschnitt(bild, 0, 0, 63, 13)
    verstaubt = f >= WOLKE + 14
    if f >= KOMMT:
        if f < SIEHT:
            kx = 72 - 30 * weich(f, KOMMT, SIEHT - 6)
            kater(bild, kx, 13, f, links=True, geht=f < SIEHT - 6)
        elif f < HINTER:                                # er macht einen Satz zurück hinter die Truhe
            p = (f - SIEHT) / (HINTER - SIEHT)
            if p < 0.4:
                kater(bild, 42 + zittern(f), 13 - (1 if f < SIEHT + 4 else 0), f, links=True, augen="weit", maul="auf")
            else:
                q = (p - 0.4) / 0.6
                kater(bild, 42 + 11 * q, 13 - round(3 * math.sin(q * math.pi)), f, links=True, augen="weit", maul="auf")
        elif f < NIEST + 10:                            # nur Ohren und Augen schauen hervor
            hoch = 3 * weich(f, HINTER + 8, HINTER + 16)
            katerkopf(buehne, 50 + (zittern(f) if hoch > 2 else 0), 14 - hoch, weit=True)
        else:
            weiss = {"o": MEHL, "w": (226, 230, 250), "g": (90, 220, 110), "n": (255, 120, 150)} if verstaubt else None
            katerkopf(buehne, 50, 11 - 3 * weich(f, WOLKE + 30, WOLKE + 40), zu_=WOLKE + 4 <= f < WOLKE + 34 or zu(f, 50, 8), farben=weiss)
        truhe(bild)
    else:
        truhe(bild)
    if SIEHT <= f < HINTER:
        ausruf(bild, 35, 1)
    # die Maus
    if f < FAELLT + 4:
        maus(bild, MX, 13, f)
        if f < KIPPT:                                   # sie rührt in der Schüssel
            r = (f // 4) % 3 - 1
            bild.rechteck(MX + 5 + r, 8, 1, 3, (255, 214, 150))
        bild.rechteck(MX + 3, 11, 7, 1, (120, 200, 255))
        bild.rechteck(MX + 4, 12, 5, 2, (90, 160, 250))
    elif f < WOLKE:
        bild.rechteck(MX + 4, 12, 5, 2, (90, 160, 250))
        bild.rechteck(MX + 3, 11, 7, 1, (120, 200, 255))
        z = list(GEIST)
        if zu(f, 44, 8) or NIEST <= f < WOLKE:
            z[3] = "wwwwww"
        if NIEST <= f < WOLKE:                          # ha … ha …
            z[5] = "wkkkkw" if (f // 5) % 2 else "wwkkww"
        mal(bild, MX, 13 - (1 if NIEST <= f and (f // 5) % 2 else 0), z, {"w": MEHL, "k": (30, 20, 50), "a": (255, 120, 160)})
    else:
        bild.rechteck(MX + 4, 12, 5, 2, (90, 160, 250))
        bild.rechteck(MX + 3, 11, 7, 1, (120, 200, 255))
        froh = f >= WOLKE + 34
        maus(bild, MX, 13, f, zu_=f < WOLKE + 8 or froh and (f // 9) % 2 == 0)
    # Wolken aus Mehl
    if FAELLT <= f < WEISS_ + 12:
        u = (f - FAELLT) / (WEISS_ + 12 - FAELLT)
        for k in range(6):
            w = k * math.pi / 3 + 0.4
            scheibe(bild, MX - 1 + (3 + 6 * u) * math.cos(w), 9 + (2 + 3 * u) * math.sin(w), 2.8 * (1 - u) + 0.3, MEHL if k % 2 else MEHL_D)
    if WOLKE <= f < WOLKE + 30:                          # der Nieser fliegt zum Kater
        u = (f - WOLKE) / 30
        x = MX + 34 * min(1, u * 1.7)                     # die Wolke löst sich von der Maus
        r = 3.6 + 1.8 * min(1, u * 1.7)
        if u > 0.62:
            r *= max(0, 1 - (u - 0.62) / 0.38)
        for dx, dy, q in ((0, 0, 1), (-3, 1.5, 0.7), (-2.5, -2, 0.7), (3, -1, 0.75), (2, 2, 0.7)):
            scheibe(bild, x + dx * r / 3, 10 - 2.5 * min(1, u * 3) + dy * r / 3, r * q * 0.75, MEHL if q != 0.7 else MEHL_D)
    if f >= WOLKE + 40:
        herz(bild, 32, 3 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 190)
