"""Oben auf der Kommode stehen die Kekse, und die Maus zieht eine Schublade nach der anderen heraus und steigt darauf hinauf wie auf einer Treppe. Als sie mit einem Keks zurückwill, schaut aus der untersten der Kater heraus, der darin geschlafen hat, da wirft sie ihm den Keks zu, und er sinkt zufrieden wieder hinein."""
import math

from szene import szene
from _beiwerk import ausruf, herz
from _buehne import weich
from _figurinen import bogen
from _fundgrube import kleinkeks
from _gestalten import maus
from _raffen import gerafft
from _requisiten import katerkopf
from _stell import zimmer

NAME = "schubladenkater"
TITEL = "Der Kater in der Schublade"
MODELL = "Opus 5.6"

WAND = (40, 78, 112)
HOLZ, HOLZ_H, KNAUF = (196, 96, 120), (244, 160, 170), (255, 225, 110)
KX = 38                                                 # vordere Kante der Kommode
# Schubladen: oberste Zeile, Höhe, wie weit heraus, zieht von, bis
FAECHER = ((11, 3, 18, 18, 38), (8, 3, 11, 50, 66), (6, 2, 5, 76, 88))
OBEN, NIMMT, DREHT, KATER, WIRFT, SCHNAPP, SINKT, WEG, ZU, ENDE = 98, 112, 124, 130, 158, 170, 196, 210, 226, 256


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, (226, 170, 120), (150, 96, 90))


def offen(k, f):
    _, _, weit, a, b = FAECHER[k]
    return weit * (weich(f, a, b) - weich(f, WEG + 4 + 6 * (2 - k), ZU + 6 * (2 - k)))


def mausort(f):
    """Der Weg der Maus: zieht, steigt, zieht, steigt."""
    if f < 16:
        return -4 + 38 * weich(f, 0, 16), 13 - (f // 3) % 2
    if f < 40:
        return 34 - offen(0, f), 13
    if f < 50:
        return bogen((f - 40) / 10, 16, 13, 34, 10, 1)
    if f < 68:
        return 34 - offen(1, f) + 0.5, 10
    if f < 76:
        return bogen((f - 68) / 8, 23, 10, 34, 7, 1)
    if f < 90:
        return 34 - offen(2, f) + 1, 7
    if f < OBEN:
        return bogen((f - 90) / 8, 30, 7, 42, 4, 0.5)
    return 42, 4


def extra(bild, f, leer):
    # der Kater hebt den Kopf aus der untersten Schublade
    raus = weich(f, KATER, KATER + 12) - weich(f, SINKT, WEG)
    vorn = KX - round(offen(0, f))
    if raus > 0.05:
        schaut = f < SCHNAPP
        kaut = SCHNAPP <= f < SINKT + 4
        maul_auf = WIRFT + 5 <= f < SCHNAPP
        kx = vorn + 3 + (1 if maul_auf else 0)
        katerkopf(bild, kx + 0.5, 17 - round(7 * raus) + (round(0.5 + 0.5 * math.sin(f * 0.7)) if kaut else 0), blick=1, zu_=not schaut or f % 50 in (4, 5, 6))
        if maul_auf:
            bild.rechteck(kx, 9, 3, 1, (120, 20, 50))
    bild.rechteck(0, 14, 64, 1, (226, 170, 120))
    bild.rechteck(0, 15, 64, 1, (150, 96, 90))
    # Kommode
    bild.rechteck(KX, 5, 22, 9, HOLZ)
    bild.rechteck(KX - 1, 5, 24, 1, HOLZ_H)
    for k in (2, 1, 0):
        y, h, *_ = FAECHER[k]
        x = KX - round(offen(k, f))
        if x < KX:
            bild.rechteck(x, y, KX - x, h, HOLZ_H)
            bild.rechteck(x + 1, y + 1, KX - x - 1, h - 1, HOLZ)
            bild.rechteck(x, y, 1, h, KNAUF)
        else:
            bild.rechteck(KX, y, 1, h, KNAUF)
        bild.rechteck(KX + 1, y, 20, 1, (156, 66, 96))
    # Teller mit Keksen
    bild.rechteck(48, 4, 11, 1, (240, 248, 255))
    for k, (x, y) in enumerate(((49, 2), (53, 2), (57, 2))):
        if not (k == 0 and f >= NIMMT) and not (k == 1 and f >= SINKT + 2):
            kleinkeks(bild, x, y)
    # die Maus
    x, y = mausort(f)
    links = DREHT <= f < SINKT
    zieht = any(a <= f < b for *_, a, b in FAECHER)
    kaut = f >= SINKT + 8
    maus(bild, x, y, f, links=links, zu_=kaut and (f // 5) % 2 == 0)
    if zieht:
        bild.setze(round(x) + 3, round(y) - 1, (185, 188, 210))
    if NIMMT <= f < WIRFT:
        q = weich(f, NIMMT, NIMMT + 5)
        kx = 49 - 3 * q if f < DREHT else 38
        kleinkeks(bild, kx, 2 if f < DREHT else 3)
    elif WIRFT <= f < SCHNAPP:
        kleinkeks(bild, *bogen((f - WIRFT) / (SCHNAPP - 1 - WIRFT), 38, 3, vorn + 9, 9, 0.6))
    elif SINKT + 2 <= f < ENDE:
        rest = 53 - 7 * weich(f, SINKT + 2, SINKT + 8)
        if f < SINKT + 30:
            kleinkeks(bild, rest, 2)
    if KATER + 4 <= f < WIRFT - 4:
        ausruf(bild, 33, 0)
    if SCHNAPP + 4 <= f < SINKT + 2:
        herz(bild, 14, 4 - (f - SCHNAPP) // 14)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 255)
