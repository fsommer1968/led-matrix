"""Zwei Mäuse stehen mit ihrem Schlitten im Schnee, doch weit und breit ist alles flach, nur der dicke Kater liegt da und schläft. Sie kitzeln ihn mit einer Feder an der Nase, da wacht er auf, streckt sich und macht einen riesigen runden Katzenbuckel, der ist ganz verschneit, und schon sausen die Mäuse über seinen Rücken hinunter, immer wieder, und der Kater schnurrt."""
import math

from szene import szene
from _beiwerk import ausruf, frage
from _buehne import SCHNEE, draussen, weich
from _gestalten import maus
from _manege import herzen
from _pfad import pfad
from _raffen import gerafft
from _requisiten import katerkopf
from _zutaten import zett

NAME = "katzenbuckel"
TITEL = "Der Katzenbuckel"
MODELL = "Opus 5.6"

HIMMEL = (84, 156, 244)
FELL, STREIF = (255, 140, 40), (206, 84, 24)
KOMMT, SIEHT, KITZELT, WACH, BUCKEL, OBEN, ERSTE, ENDE = 4, 28, 48, 74, 88, 108, 114, 254
M, HALB = 37, 14                                        # Mitte und halbe Länge des Rückens
KOPF = 26


def ruecken(x, p):
    """Oberkante des Rückens in Spalte x; p = 0 (liegt) bis 1 (Buckel)."""
    u = (x - M) / HALB
    if abs(u) > 1:
        return 14
    hoch = 4.6 + 3.6 * p
    return 14 - hoch * math.cos(u * math.pi / 2) ** (0.42 + 0.35 * p)


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL)


def katze(b, f, p):
    for x in range(M - HALB, M + HALB + 1):
        y = round(ruecken(x, p))
        c = STREIF if (x - M) % 7 in (0, 1) else FELL
        b.rechteck(x, y, 1, 14 - y, FELL)
        b.rechteck(x, y, 1, min(4, 14 - y), c)
        if y < 13:
            b.setze(x, y, SCHNEE)                       # verschneit
    if p > 0.3:                                         # unter dem Bauch wird es frei
        h = round(4 * p)
        for x in range(M - 5, M + 6):
            k = h - (1 if abs(x - M) > 3 else 0)
            b.rechteck(x, 14 - k, 1, k, HIMMEL)
    # der Schwanz
    s = (f // 10) % 2 if p > 0.5 else 0
    for k in range(5):
        b.setze(M + HALB + (k if k < 2 else 2) + (s if k == 4 else 0), 13 - k, STREIF if k % 2 else FELL)


BAHN = ((0, -6, 13), (16, KOPF - 8, 13), (22, KOPF - 3, 6), (26, KOPF + 2, 6), (38, M, 5), (50, M + 9, 8), (57, M + 15, 13), (68, 70, 13))


def schlittenmaus(b, u, f, n):
    """Maus auf ihrem Schlitten, u Bilder nach dem Start: über den Kopf hinauf und den Rücken hinunter."""
    if not 0 <= u < 68:
        return
    x, y = pfad(u, BAHN)
    if u < 38:                                          # hinauf geht es zu Fuß
        if KOPF + 2 < x:
            y = min(y, ruecken(x, 1) - 1)
        maus(b, x, y - (f // 3) % 2, f + 9 * n)
        oben = max(0, round(y - (f // 3) % 2) - 5)      # über dem Kopf trägt sie den Schlitten
        b.rechteck(round(x) - 4, oben, 7, 1, (235, 40, 60))
    else:
        if x < M + HALB:
            y = ruecken(x, 1) - 1
        steil = 1 if 46 < u < 58 else 0
        maus(b, x, round(y) - 1, f + 9 * n)
        b.rechteck(round(x) - 3, round(y) - steil, 4, 1, (235, 40, 60))
        b.rechteck(round(x) + 1, round(y), 3, 1, (235, 40, 60))
        if u > 56:
            for k in range(3):
                b.setze(x - 5 - 2 * k, 12 - (f + k) % 3, (255, 255, 255))


STARTS = ((ERSTE, 0), (ERSTE + 30, 1), (ERSTE + 68, 0), (ERSTE + 98, 1))


def extra(bild, f, leer):
    p = weich(f, BUCKEL, OBEN)
    katze(bild, f, p)
    # der Kopf
    wach = f >= WACH
    schreck = WACH <= f < WACH + 14
    kitzelt = KITZELT <= f < WACH
    ky = 13 - (1 if kitzelt and (f // 4) % 3 == 0 else 0)
    zu_ = not wach or f >= OBEN and (f // 24) % 2 == 0
    katerkopf(bild, KOPF, ky, blick=-1, zu_=zu_)
    if WACH + 14 <= f < BUCKEL + 8:                     # er gähnt
        bild.rechteck(KOPF - 1, ky - 1, 3, 2, (150, 30, 70))
    if not wach:
        zett(bild, f, KOPF + 6, 4, (255, 255, 255))
    elif schreck:
        ausruf(bild, KOPF + 6, 2)
    # die Mäuse stehen ratlos da
    if f < WACH + 30:
        weg = -16 * weich(f, WACH + 12, WACH + 28)
        x = -10 + (KOPF + 1) * weich(f, KOMMT, SIEHT) + weg * 1.7
        maus(bild, x, 13, f, links=weg < 0)
        if kitzelt:                                     # die Feder
            s = (f // 3) % 2
            bild.linie(round(x) + 3, 11, round(x) + 5, 9 + s, (255, 255, 255))
            bild.setze(round(x) + 5, 9 + s, (255, 90, 140))
        x2 = 74 - 15 * weich(f, KOMMT, SIEHT) + 20 * weich(f, WACH + 12, WACH + 28)
        maus(bild, x2, 13, f + 9, links=weg == 0)
        bild.rechteck(round(x2) + 3, 13, 5, 1, (235, 40, 60))
        if SIEHT <= f < KITZELT:
            frage(bild, KOPF - 11, 3)
            frage(bild, 59, 3)
    for t, n in STARTS:
        schlittenmaus(bild, f - t, f, n)
    if f >= OBEN + 20:
        herzen(bild, f, OBEN + 20, ((57, 4),), farbe=(255, 60, 120))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
