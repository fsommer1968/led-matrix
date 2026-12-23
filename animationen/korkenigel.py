"""Der Igel wünscht sich zu Silvester einen Luftballon, doch jedes Mal, wenn er ihn umarmt, macht es peng, und traurig sitzt er da. Da sammelt die Maus alle Korken vom Fest und steckt ihm auf jeden Stachel einen, und nun drückt er seinen Ballon fest an sich und schwebt mit ihm in das Feuerwerk hinauf."""
import math

from szene import szene
from _buehne import huepft, scheibe, weich
from _figurinen import bogen
from _form import mal
from _gestalten import maus
from _manege import herzen
from _raffen import gerafft
from _stell import platzer, zu
from _strahlen import strahlen

NAME = "korkenigel"
TITEL = "Der Igel und der Luftballon"
MODELL = "Opus 5.6"

NACHT, SCHNEE, SCHATTEN = (20, 28, 104), (225, 232, 250), (120, 136, 192)
IGEL = ["...S..S..S....", "..sSs.sS.sS...", ".Ssssssssssg..", "Sssssssssggkg.", ".sssssssssgggn", "Ssssssssssggg.", ".sssssssssgg..", "...gg...gg...."]
IF = {"s": (150, 88, 66), "S": (236, 188, 140), "g": (252, 214, 172), "k": (24, 14, 34), "n": (40, 20, 40)}
KORK, KORK_D = (240, 200, 140), (190, 130, 80)
STACHEL = ((-7, -5), (-6, -7), (-4, -9), (-1, -9), (2, -9), (-7, -3))       # Orte der Korken, von der Mitte unten aus
IX = 22
BALLONS = ((255, 60, 80), (90, 190, 255), (255, 215, 60))
KNALL1, KNALL2, TRAURIG, KORKEN, FERTIG, DRUECKT, STEIGT, ENDE = 38, 78, 84, 104, 168, 182, 194, 254


def boden(f):
    return 14 + round(8 * weich(f, STEIGT, STEIGT + 26))


def hinten(bild, f, leer):
    for b, y in ((bild, boden(f)), (leer, 14)):
        b.rechteck(0, 0, 64, 16, NACHT)
        b.rechteck(0, y, 64, 1, SCHNEE)
        b.rechteck(0, y + 1, 64, 16, SCHATTEN)
    for n in range(4):                                  # Feuerwerk, sobald er schwebt
        t = STEIGT + 6 + 13 * n
        strahlen(bild, f, t, (58, 8, 57, 7)[n], (4, 5, 11, 11)[n], ((255, 250, 210), ((255, 90, 130), (255, 220, 80), (110, 230, 160), (130, 200, 255))[n]), 5, NACHT, 32)


def ballon(b, x, y, farbe, schnur=4):
    """Luftballon, Mitte bei (x, y), Halbmesser drei."""
    x, y = round(x), round(y)
    scheibe(b, x, y, 3, farbe)
    b.rechteck(x - 1, y - 2, 1, 2, (255, 255, 255))
    b.setze(x, y + 4, farbe)
    for k in range(schnur):
        b.setze(x + (1 if k % 4 > 1 else 0), y + 5 + k, (230, 235, 255))


def igel(b, x, y, f, zu_=False, froh=False, traurig=False, korken=0):
    z = list(IGEL)
    if zu_ or zu(f, 46, 9) or froh and (f // 9) % 2:
        z[3] = z[3].replace("k", "s")
    mal(b, x, y, z, IF)
    x, y = round(x), round(y)
    if traurig:                                         # eine Träne
        u = f % 16
        if u < 10:
            b.setze(x + 5, y - 3 + u // 4, (150, 225, 255))
    for k in range(korken):
        kork(b, x + STACHEL[k][0], y + STACHEL[k][1])


def kork(b, x, y):
    x, y = round(x), round(y)
    b.rechteck(x, y, 2, 2, KORK)
    b.setze(x + 1, y + 1, KORK_D)


def extra(bild, f, leer):
    hoch = 8 * weich(f, STEIGT, STEIGT + 26)
    # der Igel
    ix, iy = IX, 13
    if f >= STEIGT:
        ix = IX + 8 * weich(f, STEIGT, STEIGT + 30) + 2 * math.sin((f - STEIGT) * 0.09)
        iy = 13 - 1 * weich(f, STEIGT, STEIGT + 10) + (f // 14) % 2
    stupst = KNALL1 - 8 <= f < KNALL1 or KNALL2 - 8 <= f < KNALL2 or f >= DRUECKT
    vor = 3 * weich(f, KNALL1 - 10, KNALL1) - 3 * weich(f, KNALL1 + 8, KNALL1 + 16) + 3 * weich(f, KNALL2 - 10, KNALL2) - 3 * weich(f, KNALL2 + 6, KNALL2 + 14) if f < KORKEN else 0
    korken = sum(f >= KORKEN + 12 + 9 * k for k in range(6))
    igel(bild, ix + vor, iy, f, zu_=stupst, froh=f >= DRUECKT, traurig=TRAURIG <= f < KORKEN + 20, korken=korken)
    # die Ballons
    for n, (t0, t1) in enumerate(((0, KNALL1), (KNALL1 + 12, KNALL2))):
        if t0 <= f < t1:
            x = 35 + 34 * (1 - weich(f, t0, t0 + 14)) * (n > 0)
            ballon(bild, x, 5 + (f // 12) % 2, BALLONS[n])
        elif t1 <= f < t1 + 12:                         # peng!
            platzer(bild, f, t1, 35, 6, BALLONS[n], 7, 12)
            platzer(bild, f, t1, 35, 6, (255, 255, 255), 4, 8)
    if f >= FERTIG:
        if f < DRUECKT:
            ballon(bild, 35 + 20 * (1 - weich(f, FERTIG, DRUECKT - 4)), 5, BALLONS[0])
        else:                                           # fest umarmt
            ballon(bild, ix + 12, iy - 6, BALLONS[0], 2)
            bild.rechteck(round(ix) + 7, round(iy) - 3, 4, 1, IF["g"])
    # die Maus bringt die Korken
    if f < KORKEN - 14:
        mx = 54
        maus(bild, mx, 13, f, links=True)
        if KNALL1 <= f < KNALL1 + 8 or KNALL2 <= f < KNALL2 + 8:
            bild.rechteck(50, 3, 1, 4, (255, 230, 90))
            bild.setze(50, 8, (255, 230, 90))
    elif f < STEIGT + 30:
        mx = 54 + 14 * weich(f, KORKEN - 14, KORKEN - 6) - 26 * weich(f, KORKEN - 6, KORKEN + 6) + 14 * weich(f, FERTIG - 10, FERTIG)
        my = 13 + round(hoch) - (huepft(f, 2, 8) if f >= FERTIG else 0)
        links = not KORKEN - 14 <= f < KORKEN - 6
        maus(bild, mx, my, f, links=links)
        rest = 6 - korken
        if KORKEN - 6 <= f < FERTIG - 8:                # ein Häufchen Korken neben ihr
            for k in range(rest):
                kork(bild, mx + 4 + 2 * (k % 3), 12 - 2 * (k // 3))
        for k in range(6):                              # jeder fliegt auf einen Stachel
            t = KORKEN + 4 + 9 * k
            if t <= f < t + 8:
                kork(bild, *bogen((f - t) / 7, mx - 4, 9, IX + STACHEL[k][0], 13 + STACHEL[k][1], 4))
    if DRUECKT + 4 <= f < STEIGT + 12:
        herzen(bild, f, DRUECKT + 4, ((44, 2),), farbe=(255, 80, 140))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 204)
