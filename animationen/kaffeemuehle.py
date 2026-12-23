"""Drei alte Sterne sind vom Himmel gefallen und leuchten kaum noch, da wirft die Maus sie in die Kaffeemühle, und der Bär dreht die Kurbel, dass es nur so rattert. In der kleinen Schublade liegt lauter bunter Glitzerstaub, die Maus pustet kräftig hinein, und er steigt als Feuerwerk in den Himmel."""
import math

from szene import szene
from _beiwerk import baer
from _buehne import NACHT, draussen, weich
from _figurinen import bogen, stern
from _form import strich
from _gestalten import huepft, maus
from _raffen import gerafft
from _strahlen import strahlen

NAME = "kaffeemuehle"
TITEL = "Aus alten Sternen gemahlen"
MODELL = "Opus 5.6"

BX, MX, KX = 9, 58, 25                                  # Bär, Maus, Mitte der Mühle
HOLZ, HOLZ_H, METALL, METALL_D = (190, 36, 62), (255, 110, 120), (214, 222, 248), (140, 150, 196)
FELL = (222, 142, 74)
LIEGT = (39, 45, 51)
FARBEN = ((255, 70, 100), (255, 220, 70), (90, 200, 255), (120, 240, 120), (255, 130, 230))
FAELLT, WIRFT, TAKT, MAHLT, FERTIG, AUF, PUSTET, ENDE = 12, 44, 16, 98, 150, 158, 176, 254
BLUMEN = ((186, 40, 4, 4.0, 0), (196, 50, 4, 4.0, 1), (206, 59, 4, 4.0, 2), (218, 39, 4, 3.4, 3), (228, 48, 4, 3.4, 4))


def hinten(bild, f, leer):
    draussen(bild, leer)
    for b in (bild, leer):
        for x, y in ((5, 1), (20, 0), (61, 1)):
            b.setze(x, y, (130, 140, 190))


def extra(bild, f, leer):
    mahlt = MAHLT <= f < FERTIG
    froh = f >= PUSTET + 14
    ruck = (f // 2) % 2 if mahlt else 0
    # drei alte Sterne fallen herunter, die Maus wirft sie in den Trichter
    for k, x in enumerate(LIEGT):
        t, w = FAELLT + 5 * k, WIRFT + TAKT * k
        matt = (226, 176, 80)
        if t <= f < t + 12:
            p = (f - t) / 12
            stern(bild, x + 8 * (1 - p), -2 + 14 * p, farbe=matt, gross=False)
            for n in (1, 2):
                bild.setze(x + 8 * (1 - p) + 2 * n, -4 + 14 * p - 2 * n, (120, 100, 90))
        elif t + 12 <= f < w:
            stern(bild, x, 12, farbe=matt if (f // 8 + k) % 3 else (160, 120, 80), gross=False)
        elif w <= f < w + 14:
            sx, sy = bogen((f - w) / 13, x, 12, KX, 4, 1.4)
            stern(bild, sx, max(1, sy), farbe=matt, gross=False)
    # die Kurbel: von der Seite gesehen läuft der Griff im flachen Kreis
    w = 0.5 * (f - MAHLT) if mahlt else 0.5 * (FERTIG - MAHLT) if f >= FERTIG else 0
    gx, gy = KX - 4.5 * math.cos(w), 2 - 1.2 * math.sin(w)
    # der Trichter und der Kasten
    for dy, halb in ((4, 4), (5, 4), (6, 3)):
        bild.rechteck(KX - halb + ruck, dy, 2 * halb + 1, 1, METALL if dy < 6 else METALL_D)
    bild.rechteck(KX - 6, 7, 13, 1, HOLZ_H)
    bild.rechteck(KX - 5, 8, 11, 6, HOLZ)
    bild.rechteck(KX - 6, 13, 13, 1, HOLZ_H)
    bild.rechteck(KX, 2, 1, 3, METALL_D)
    strich(bild, [(KX, 2), (gx, gy)], METALL, 1)
    bild.rechteck(round(gx) - 1, round(gy) - 1, 2, 2, (255, 214, 80))
    # die Schublade geht nach rechts auf
    auf = round(8 * weich(f, AUF, AUF + 10))
    bild.rechteck(KX + 2 + auf, 10, 5, 3, HOLZ_H)
    if auf:
        bild.rechteck(KX + 6, 10, auf, 3, (110, 60, 40))
        bild.rechteck(KX + 6, 12, auf, 1, HOLZ_H)
        rest = 1 - weich(f, PUSTET + 4, PUSTET + 50)
        for x in range(KX + 6, KX + 6 + auf):
            for dy in range(3 if rest > 0.6 else 2 if rest > 0.2 else 1 if rest > 0 else 0):
                bild.setze(x, 11 - dy, FARBEN[(x * 2 + dy + f // 6) % 5])
    bild.rechteck(KX + 6 + auf, 11, 2, 1, (255, 220, 120))
    if mahlt:                                           # es rattert
        for k in range(3):
            u = (f + 4 * k) % 10
            bild.setze(KX + 8 + u // 3, 7 - u // 3 + 2 * k, (255, 236, 170))
            bild.setze(KX - 8 - u // 3, 9 - u // 3 + 2 * (k % 2), (255, 236, 170))
    # der Bär dreht
    baer(bild, BX, 13 - (huepft(f, 2, 9) if froh else 0), f, froh=froh, zu_=mahlt and (f // 12) % 3 == 0)
    if MAHLT - 8 <= f < FERTIG + 4:
        q = weich(f, MAHLT - 8, MAHLT)
        hx, hy = (gx - 1, gy + 1) if mahlt else (KX - 6, 3)
        strich(bild, [(BX + 4, 8), (BX + 4 + (hx - BX - 5) * q, 8 + (hy - 8) * q)], FELL, 2)
    # die Maus
    links, mx = True, MX
    pustet = PUSTET <= f < PUSTET + 46
    if f >= AUF + 4:
        mx = MX - 10 * weich(f, AUF + 4, PUSTET - 2) + 8 * weich(f, PUSTET + 48, PUSTET + 58)
    hops = huepft(f, 2, 8) if f >= PUSTET + 58 else 1 if any(WIRFT + TAKT * k - 3 <= f < WIRFT + TAKT * k + 3 for k in range(3)) else 0
    maus(bild, mx, 13 - hops, f, links=links, zu_=f >= PUSTET + 58 and (f // 9) % 2)
    if pustet:
        for k in range(2):
            u = (f + 4 * k) % 8
            bild.setze(round(mx) - 5 - u // 2, 10 + k, (170, 200, 255))
        for k in range(10):                             # der Glitzer steigt auf
            u = (f - PUSTET) * 0.5 + 2.1 * k
            v = u % 11
            if (f - PUSTET) * 0.5 > v:
                bild.setze(36 + (k * 7) % 9 + 1.5 * math.sin(u), 9 - v, FARBEN[k % 5])
    for t, x, y, r, c in BLUMEN:
        strahlen(bild, f, t, x, y, ((255, 255, 236), FARBEN[c]), r=r, grund=NACHT, dauer=30)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)
