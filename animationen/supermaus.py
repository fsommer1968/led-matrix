"""Kurz vor Mitternacht fällt ein Stern vom Himmel, die Maus schlüpft in die rote Telefonzelle und kommt mit wehendem Umhang wieder heraus, saust hinauf, fängt den Stern und setzt ihn an seinen Platz zurück. Und am Himmel platzt ein Feuerwerk in Form einer Maus."""
import math

from szene import szene
from _beiwerk import ausruf, herz
from _buehne import draussen, huepft, weich
from _figurinen import stern
from _form import glanz, mal
from _gestalten import maus
from _pfad import pfad
from _raffen import gerafft
from _stell import zu

NAME = "supermaus"
TITEL = "Die Supermaus"
MODELL = "Opus 5.6"

NACHT = (20, 26, 98)
ROT, ROT_D, SCHEIBE, LICHT = (232, 40, 56), (150, 22, 44), (150, 200, 240), (255, 236, 150)
HELD = ["..aa....", ".bbbb...", ".bbkba..", ".bbbb...", "rrgyg...", "rrggg...", "r.b.b..."]
FLUG = ["rr...aa....", "rrrr.bbbb..", ".rrggbbkba.", "..bggbbbb..", ".b....b...."]
HF = {"a": (255, 130, 165), "b": (200, 204, 230), "k": (16, 12, 30), "r": (240, 40, 60), "g": (50, 130, 255), "y": (255, 225, 70)}
ZX = 12                                                 # die Telefonzelle
STERNE = ((43, 3), (52, 3), (61, 3))                    # der mittlere fällt
FAELLT, UNTEN, SIEHT, RENNT, DRIN, RAUS, HEBT, FAENGT, SETZT, FERTIG, FEUER, ENDE = 16, 44, 48, 60, 74, 100, 116, 136, 160, 168, 178, 254


def hinten(bild, f, leer):
    draussen(bild, leer, NACHT)
    for n, (x, y) in enumerate(STERNE):
        stern(leer, x, y, gross=False)
        if n != 1 or f < FAELLT or f >= SETZT:
            stern(bild, x, y, gross=False, farbe=(255, 250, 190) if n == 1 and f >= SETZT and (f // 5) % 2 else (255, 220, 70))


def zelle(b, f):
    """Rote Telefonzelle, 9 breit und 13 hoch."""
    b.rechteck(ZX - 4, 1, 9, 13, ROT)
    b.rechteck(ZX - 3, 1, 7, 1, (255, 250, 230))
    blitzt = DRIN + 2 <= f < RAUS and (f // 2) % 2
    b.rechteck(ZX - 3, 3, 7, 10, LICHT if blitzt else SCHEIBE)
    if not blitzt:
        b.rechteck(ZX, 3, 1, 10, ROT_D)
        b.rechteck(ZX - 3, 7, 7, 1, ROT_D)
    b.rechteck(ZX - 4, 13, 9, 1, ROT_D)


def extra(bild, f, leer):
    # der Stern trudelt herunter und liegt matt im Schnee
    if FAELLT <= f < FAENGT:
        p = min(1, (f - FAELLT) / (UNTEN - FAELLT))
        x = 52 + 2 * p + (1.6 * math.sin(p * 14) if p < 1 else 0)
        y = 3 + 9 * p * p
        farbe = (255, 220, 70) if p < 1 else ((226, 170, 60) if (f // 8) % 2 else (180, 130, 60))
        if p < 1:
            for k in (1, 2, 3):
                bild.setze(x - k * 0.6, y - 1 - k, (200, 170, 90))
        stern(bild, x, y, farbe=farbe, gross=False, kern=farbe)
        if p == 1 and (f // 5) % 3 == 0 and f < RAUS:   # eine kleine Träne
            bild.setze(x + 2, 10, (150, 210, 255))
    zelle(bild, f)
    # die Maus, noch ganz gewöhnlich
    if f < DRIN:
        if f < RENNT:
            mx = 34
            y = 13 - (huepft(f - SIEHT, 2, 6) if SIEHT <= f < SIEHT + 12 else 0)
            maus(bild, mx, y, f, links=False)
        else:
            mx = 34 - 22 * weich(f, RENNT, DRIN)
            maus(bild, mx, 13 - (f // 2) % 2, f, links=True)
        if SIEHT <= f < SIEHT + 12:
            ausruf(bild, 35, 2)
    elif f < RAUS:                                      # drinnen poltert es
        for k in range(4):
            if (f // 3 + k) % 2:
                bild.setze(ZX + (-6, 6, -6, 6)[k], (4, 6, 9, 11)[k], (255, 240, 150))
    # der Held
    if f >= RAUS:
        if f < HEBT:                                    # stolz vor der Zelle
            x = ZX + 10 * weich(f, RAUS, RAUS + 6)
            z = list(HELD)
            if (f // 4) % 2:
                z[5], z[6] = "rrggg...", ".rb.b..."
            mal(bild, x + 0.5, 13, z, HF)
            glanz(bild, 0 if (f // 4) % 2 else 9, ZX + 16, 4)
        elif f < FERTIG:
            x, y = pfad(f, [(HEBT, ZX + 11, 12), (HEBT + 8, 32, 7), (FAENGT, 46, 13), (FAENGT + 6, 47, 11), (SETZT, 45, 5), (FERTIG, 40, 9)])
            z = list(FLUG)
            if (f // 3) % 2:
                z[0], z[1] = ".rr..aa....", "rrrr.bbbb.."
            mal(bild, x + 0.5, y, z, HF)
            if FAENGT <= f < SETZT:
                stern(bild, x + 7, y - 2, gross=False)
            if f < FAENGT:
                for k in range(3):
                    bild.rechteck(round(x) - 9 - 3 * k, round(y) - 1 - k % 2, 2, 1, (170, 190, 250))
        else:                                           # sie landet und verneigt sich
            q = weich(f, FERTIG, FERTIG + 10)
            y = 9 + 4 * q
            z = list(HELD)
            if q == 1 and (f // 9) % 2 or zu(f, 40, 5):
                z[2] = z[2].replace("k", "b")
            if (f // 5) % 2:
                z[6] = ".rb.b..."
            x = 40 + 9 * weich(f, FERTIG + 8, FEUER + 10)
            mal(bild, x + 0.5, y - (huepft(f, 2, 9) if f > FEUER + 12 else 0), z, HF)
    # das Feuerwerk in Form einer Maus
    u = f - FEUER - 8
    if 0 <= f - FEUER < 8:
        p = (f - FEUER) / 8
        bild.rechteck(29, round(13 - 6 * p), 1, 2, (255, 240, 170))
    if 0 <= u < 62:
        wachs = min(1, u / 9)
        aus = u > 48
        for cx, cy, r, c in ((-5, -3, 2.4, (255, 110, 170)), (5, -3, 2.4, (255, 110, 170)), (0, 2, 4.4, (150, 220, 255))):
            n = 32 if r > 3 else 18
            for k in range(n):
                w = 2 * math.pi * k / n
                if aus and (k + u) % 3:
                    continue
                bild.setze(29 + (cx + r * math.cos(w)) * wachs, 7 + (cy + r * math.sin(w)) * wachs, c)
        if wachs == 1 and not (aus and u % 3):
            for s in (-1, 1):                           # Augen, Nase, Schnurrhaare
                bild.setze(29 + 2 * s, 8, (255, 240, 120))
                bild.rechteck(29 + 6 * s - (1 if s < 0 else 0), 10, 2, 1, (255, 255, 255))
            bild.setze(29, 10, (255, 110, 170))
    if f >= FEUER + 26:
        herz(bild, 61, 7 - (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 226)
