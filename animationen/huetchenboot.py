"""Drüben auf der Insel feiern alle, und die Maus steht allein am anderen Ufer und hat nur ihren großen Hut aus Papier. Da dreht sie ihn um, und er ist ein Boot, und sie segelt hinüber unter den Sternen. Dort setzt sie ihn wieder auf, und genau in diesem Augenblick platzt das Feuerwerk."""
import math

from szene import szene
from _figurinen import bogen
from _fundstuecke import see
from _gestalten import huepft, maus
from _krimskrams import dreh, wegpunkt
from _raffen import gerafft
from _sammelsurium import baerchen, hut
from _setzkasten import SCHATTEN, SCHNEE, STERNE, feuerblume
from _spielkiste import haeschen

NAME = "huetchenboot"
TITEL = "Der Hut ist ein Boot"
MODELL = "Opus 5.6"

HIMMEL, PAPIER, FALTE = (14, 22, 84), (255, 250, 230), (190, 196, 236)
HUT = [".....w.....", "....www....", "...wwfww...", "..wwwfwww..", "wwwwwwwwwww", "wfffffffffw"]
HF = {"w": PAPIER, "f": FALTE}
UFER, INSEL = 11, 39                                    # letzte Spalte links, erste Spalte der Insel
TRAURIG, NIMMT, DREHT, WASSER, STEIGT, FAEHRT, DA, LAND, WIEDER, KNALL, ENDE = 16, 52, 60, 78, 92, 104, 172, 184, 200, 208, 270
MX = 6
FEUER = ((0, 12, 5, 4, (255, 90, 150)), (6, 27, 5, 4, (255, 214, 60)), (22, 19, 6, 4, (110, 220, 255)), (28, 5, 4, 3, (140, 240, 130)), (40, 29, 6, 4, (230, 120, 255)), (46, 12, 5, 4, (255, 150, 60)))


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, HIMMEL)
        for x, y in STERNE:
            b.setze(x, y, (190, 200, 250))
        see(b, UFER + 1, INSEL - 1, f if b is bild else 0, y=14)
        for x0, breit in ((0, UFER + 1), (INSEL, 64 - INSEL)):
            b.rechteck(x0, 14, breit, 1, SCHNEE)
            b.rechteck(x0, 15, breit, 1, SCHATTEN)


def papier(b, x, y, winkel):
    """Der Papierhut um seine Mitte (x, y) gedreht; auf dem Kopf stehend ist er ein Boot."""
    if winkel == 0:
        b.figur(round(x) - 5, round(y) - 2, HUT, HF)
    elif winkel == math.pi:
        b.figur(round(x) - 5, round(y) - 2, [z[::-1] for z in reversed(HUT)], HF)
    else:
        dreh(b, round(x), round(y) + 0.5, HUT, HF, winkel)


def extra(bild, f, leer):
    knall = f >= KNALL
    if knall:
        for t, x, y, r, c in FEUER:
            feuerblume(bild, f - KNALL - t, x, y, c, r, 28)
    # die Gäste auf der Insel tanzen mit Hütchen
    for n, (x, art) in enumerate(((59, "baer"), (51, "hase"))):
        if art == "hase" and f >= DA - 14:              # der Hase rückt zur Seite und macht Platz
            x = wegpunkt(f, ((DA - 14, 51), (DA - 4, 51)))
        h = huepft(f + 5 * n, 2, 9)
        (baerchen if art == "baer" else haeschen)(bild, x, 13 - h, f, froh=True)
        if art == "baer":
            hut(bild, x, 6 - h, "party")
    if f % 40 < 26 and f < DA - 8:                       # Musik weht herüber
        nx = 46 - (f % 40) // 6
        bild.rechteck(nx, 2 + (f // 8) % 2, 1, 4, (255, 226, 110))
        bild.setze(nx + 1, 2 + (f // 8) % 2, (255, 226, 110))
        bild.setze(nx - 1, 5 + (f // 8) % 2, (255, 226, 110))
    # Maus und Papierhut
    schaukel = round(0.6 * math.sin(f / 5))
    if f < NIMMT:
        hx, hy, w = MX, 6, 0
        mx, my = MX, 13
    elif f < WASSER:                                    # hochheben, umdrehen, ins Wasser setzen
        mx, my = MX, 13
        q = min(1, max(0, (f - DREHT) / (WASSER - DREHT)))
        hx, hy = bogen(q, MX, 5, UFER + 8, 12, 0.8)
        hy = max(3, hy)
        w = math.pi * min(1, q * 1.3)
    elif f < STEIGT:
        mx, my, hx, hy, w = MX, 13, UFER + 8, 12 + schaukel, math.pi
    elif f < FAEHRT:                                    # sie springt hinein
        q = (f - STEIGT) / (FAEHRT - STEIGT)
        mx, my = bogen(q, MX, 13, UFER + 8, 10, 1.2)
        hx, hy, w = UFER + 8, 12, math.pi
    elif f < DA:
        hx, hy, w = wegpunkt(f, ((FAEHRT, UFER + 8), (DA, INSEL - 7))), 12 + schaukel, math.pi
        mx, my = hx, hy - 2
    elif f < LAND:                                      # und auf der anderen Seite wieder heraus
        q = (f - DA) / (LAND - DA)
        hx, hy, w = INSEL - 7, 12, math.pi
        mx, my = bogen(q, INSEL - 7, 10, INSEL + 2, 13, 1.0)
    elif f < WIEDER:
        q = (f - LAND) / (WIEDER - LAND)
        mx, my = INSEL + 2, 13
        hx, hy = bogen(q, INSEL - 7, 12, INSEL + 1, 5, 0.8)
        hy, w = max(3, hy), math.pi * (1 - min(1, q * 1.2))
    else:
        h = huepft(f, 2, 9) if f >= KNALL + 6 else 0
        mx, my, hx, hy, w = INSEL + 2, 13 - h, INSEL + 1, 6 - h, 0
    imboot = STEIGT + 6 <= f < DA + 3
    vorn = f < WIEDER and f >= DREHT + 8
    maus(bild, mx, my, f, schal=(255, 90, 150), zu_=TRAURIG + 8 <= f < TRAURIG + 24)
    papier(bild, hx, hy, w)
    if vorn:                                            # das Boot taucht ein wenig ins Wasser ein
        for y in (14, 15):
            for x in range(UFER + 1, INSEL):
                bild.setze(x, y, (120, 180, 240) if y == 14 and 4 < abs(x - hx) < 8 else (30, 92, 190))
    if imboot and FAEHRT <= f < DA:                     # und zieht kleine Wellen hinter sich her
        bild.rechteck(round(hx) - 10 - (f // 4) % 2, 14, 2, 1, (170, 206, 250))
    if TRAURIG + 8 <= f < NIMMT - 4:
        u = (f - TRAURIG) % 12
        if u < 9:
            bild.setze(MX + 2, 12 + u // 5, (140, 210, 255))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
