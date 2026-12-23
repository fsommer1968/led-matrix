"""Kein Flöckchen Schnee liegt zum Fest auf der Wiese, da holt die Maus die große Küchenreibe, nimmt eine Wolke und reibt und reibt, bis der ganze Boden weiß ist. Doch die Wolke ist dabei winzig klein geworden und weint, da stellt der Bär ihr einen Topf mit dampfender Suppe hin, und sie wird wieder kugelrund."""
import math

from szene import szene
from _allerlei import wolke
from _beiwerk import herz, tropfen
from _buehne import weich
from _form import mal
from _fundgrube import reibe
from _gestalten import huepft, maus
from _raffen import gerafft
from _sammelsurium import baerchen
from _stell import mischen
from _wundertuete import verkleinert

NAME = "wolkenreibe"
TITEL = "Die geriebene Wolke"
MODELL = "Opus 5.6"

HIMMEL, WIESE, WIESE_D = (46, 86, 176), (70, 176, 84), (40, 116, 66)
SCHNEE, SCHATTEN = (246, 250, 255), (170, 190, 240)
MINI = ["..ww...", ".wwwww.", "wwkwkww", "wwwwwww", ".wwmww."]
REIBT, FERTIG, FREUT, TOPF, STEHT, WAECHST, GROSS, ENDE = 28, 116, 124, 134, 158, 166, 204, 254
WX, RX = 26, 42


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, HIMMEL)
        b.rechteck(0, 14, 64, 1, WIESE)
        b.rechteck(0, 15, 64, 1, WIESE_D)
    for x in (3, 13, 57, 62):
        for b in (bild, leer):
            b.setze(x, 13, WIESE)


def groesse(f):
    p = 1 - 0.68 * weich(f, REIBT, FERTIG)
    return p + 0.68 * weich(f, WAECHST, GROSS)


def extra(bild, f, leer):
    # der Schnee breitet sich von der Reibe her aus
    weit = 44 * weich(f, REIBT + 6, FERTIG)
    taut = round(6 * weich(f, ENDE - 26, ENDE - 7)) / 6  # zum Schluss sacht zurück zur Wiese, damit die Runde schließt
    if weit > 1:
        for x in range(64):
            if abs(x - RX) < weit:
                bild.rechteck(x, 14, 1, 1, mischen(SCHNEE, WIESE, taut))
                bild.rechteck(x, 15, 1, 1, mischen(SCHATTEN, WIESE_D, taut))
                h = round(2.4 * max(0, 1 - abs(x - RX - 2) / 9) * weich(f, REIBT + 20, FERTIG) * (1 - taut))
                bild.rechteck(x, 14 - h, 1, h, SCHNEE)
                if abs(x - 3) < 1 or abs(x - 13) < 1 or abs(x - 57) < 1 or abs(x - 62) < 1:
                    bild.setze(x, 13, mischen(SCHNEE, WIESE, taut))
    p = groesse(f)
    reibt = REIBT <= f < FERTIG
    # die Reibe und die Flocken, die herausfallen
    reibe(bild, RX, 13)
    if REIBT + 4 <= f < FERTIG + 4:
        for k in range(7):
            u = (f + 5 * k) % 16
            x = RX + 4 + u * (0.3 + 0.16 * (k % 5))
            y = 5 + k % 3 * 2 + 0.05 * u * u
            if y < 14:
                bild.setze(x, y, (255, 255, 255))
    # die Wolke
    hub = 2.4 * math.sin((f - REIBT) * 0.55) if reibt else 0
    halb = 7.5 * p
    wx = RX - 4.5 - halb if f < FERTIG else (RX - 4.5 - halb) + (WX - (RX - 4.5 - halb)) * weich(f, FERTIG, FREUT + 4)
    unten = 9 + hub if f < FERTIG else 9 - 2 * weich(f, FERTIG, FREUT)
    if p > 0.62:
        laune = "zu" if reibt else "froh" if f < REIBT or f > GROSS - 10 else "traurig" if f < WAECHST else "froh"
        verkleinert(bild, lambda e, x, y: wolke(e, x, y - 3, f, laune=laune), wx, unten, p)
    else:
        mal(bild, wx + 0.5, unten, MINI, {"w": (240, 245, 255), "k": (40, 44, 96), "m": (90, 110, 180)})
        if FREUT <= f < WAECHST + 6:
            tropfen(bild, f, round(wx) + 2, round(unten) - 1, (90, 190, 255))
    # die Maus reibt und hüpft danach im Schnee
    if f < FERTIG:
        mx = wx - halb - 2.5
        maus(bild, mx, 13 - (round(hub) if reibt and hub > 0 else 0), f, zu_=reibt and (f // 9) % 3 == 0)
        my = 13 - (round(hub) if reibt and hub > 0 else 0)
        bild.setze(round(mx) + 3, my - 2, (185, 188, 210))
    else:
        start = RX - 4.5 - 15 * 0.32 - 2.5
        x = start + (57 - start) * weich(f, FERTIG + 2, FERTIG + 22)
        maus(bild, x, 13 - (huepft(f, 2, 6)), f, links=f > FERTIG + 24, zu_=(f // 10) % 2 == 0)
    # der Bär bringt die Suppe
    bx = 6 if f < TOPF else 6 + 9 * weich(f, TOPF + 2, STEHT - 4) - 4 * weich(f, STEHT + 2, STEHT + 12)
    baerchen(bild, bx, 13, f, geht=TOPF + 2 <= f < STEHT - 4, froh=f > GROSS)
    if f >= TOPF:
        tx = bx + 8 if f < STEHT else 24
        ty = 12 if f < STEHT - 4 else 13
        bild.rechteck(round(tx) - 4, ty - 3, 9, 1, (255, 150, 150))
        bild.rechteck(round(tx) - 3, ty - 2, 7, 3, (235, 60, 80))
        for k in range(3):                              # Dampf
            u = (f + 6 * k) % 18
            y = ty - 4 - u * 0.35
            if y > (unten if f > WAECHST else 2):
                bild.setze(tx - 2 + 2 * k + round(0.8 * math.sin(u * 0.6)), y, (226, 234, 255))
    if f >= GROSS - 2:
        herz(bild, 12, 1 + (f // 12) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 224)
