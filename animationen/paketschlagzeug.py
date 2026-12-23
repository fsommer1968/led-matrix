"""Die Maus hat sich aus Päckchen ein Schlagzeug gebaut und trommelt darauf, dass die Noten fliegen. Da trommelt das größte Paket von innen zurück, sie probiert es noch einmal, und wieder kommt die Antwort, dann springt der Deckel auf, und heraus schaut der Bär mit zwei Topfdeckeln für den letzten großen Schlag."""
import math

from szene import szene
from _beiwerk import ausruf, frage
from _buehne import weich
from _form import mal
from _gestalten import maus
from _manege import note
from _raffen import gerafft
from _sammelsurium import BAERCHEN, BCF
from _stell import zimmer, zu

NAME = "paketschlagzeug"
TITEL = "Das Schlagzeug aus Päckchen"
MODELL = "Opus 5.6"

WAND = (62, 42, 128)
ROT, BLAU, GRUEN, GELB = (240, 60, 80), (60, 160, 255), (70, 200, 110), (255, 215, 70)
BAND = (110, 240, 220)
SOLO = ((16, 46), (92, 122))                            # die Maus trommelt
ANTWORT = ((56, 86), (128, 154))                        # das große Paket trommelt zurück
AUF, SCHLAG, ENDE = 160, 186, 254
MX, BX = 22, 51


def drin(f, wann):
    return next((f - a for a, b in wann if a <= f < b), None)


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, (232, 160, 116), (156, 90, 96))


def paket(b, x, w, h, farbe, band, y=13):
    b.rechteck(x, y - h + 1, w, h, farbe)
    b.rechteck(x + w // 2 - (w % 2 == 0), y - h + 1, 1 + (w % 2 == 0), h, band)
    b.rechteck(x, y - h + 1, w, 1, tuple(min(255, c + 60) for c in farbe))


def extra(bild, f, leer):
    solo, antwort = drin(f, SOLO), drin(f, ANTWORT)
    finale = f >= SCHLAG
    takt = (f - SCHLAG) % 22 if finale else None
    if finale:
        solo = f - SCHLAG
    hau = None if solo is None else (solo // 4) % 2     # abwechselnd links und rechts
    # die kleinen Päckchen als Trommeln, sie federn beim Schlag
    for n, (x, w, farbe, band) in enumerate(((8, 9, ROT, GELB), (28, 9, GRUEN, (255, 255, 255)))):
        treff = hau == n and solo % 4 < 2
        paket(bild, x, w, 4 - treff, farbe, band)
    paket(bild, MX - 3, 7, 3, BLAU, (255, 255, 255))    # der Hocker
    # die Maus mit zwei Stöcken
    my = 10 - (1 if finale and takt < 4 else 0)
    lacht = solo is not None and solo > 8
    maus(bild, MX, my, f, zu_=lacht and (f // 8) % 2 == 0)
    for n, s in enumerate((-1, 1)):
        x0, y0 = MX + s * 3, my - 1
        unten = hau == n and solo % 4 < 2
        x1, y1 = MX + s * 7, 8 if unten else 4
        bild.linie(x0, y0, x1, y1, (255, 236, 190))
        bild.setze(x1, y1, (255, 255, 255))
    # das große Paket: der Deckel hüpft, wenn es von innen klopft
    klopft = antwort is not None and antwort % 8 < 3 and antwort < 24
    deckel = 2 if klopft else 0
    offen = weich(f, AUF, AUF + 6)
    dx = (1 if (f // 2) % 2 else -1) if klopft or AUF - 6 <= f < AUF else 0
    if offen > 0:                                       # der kleine Bär taucht auf
        hoch = round(6 * weich(f, AUF + 2, AUF + 12))
        z = list(BAERCHEN)
        if zu(f, 50, 14) or finale and takt < 6:
            z[2] = "bobbbob"
        if finale:
            z[4] = ".bkkkb."
        kopf = 7 - hoch
        mal(bild, BX + 0.5, kopf + 6, z, BCF)
        bild.rechteck(BX - 7, 14, 15, 2, (232, 160, 116))
        bild.rechteck(BX - 7, 15, 15, 1, (156, 90, 96))
    bild.rechteck(BX - 7 + dx, 7, 15, 7, (150, 70, 220))
    bild.rechteck(BX - 1 + dx, 7, 3, 7, BAND)
    if klopft:                                          # im Spalt blitzen zwei Augen
        bild.rechteck(BX - 6 + dx, 5, 13, 2, (40, 20, 70))
        if f > ANTWORT[1][0]:
            for s in (-2, 2):
                bild.rechteck(BX + s + dx, 5, 1, 2, (255, 255, 255))
    if offen < 1:
        y = 6 - deckel - round(9 * offen)
        bild.rechteck(BX - 8 + dx, y, 17, 2 if y > -2 else 0, (190, 110, 250))
        bild.rechteck(BX - 1 + dx, y, 3, 2, BAND)
        if y > 0:
            bild.setze(BX - 2 + dx, y - 1, BAND)
            bild.setze(BX + 2 + dx, y - 1, BAND)
    if klopft:
        for s in (-1, 1):                               # Klangstriche neben dem Paket
            for k in range(2):
                bild.rechteck(BX + s * (10 + k) + (0 if s > 0 else 0), 8 + 3 * k, 1, 2, (255, 240, 170))
    # die Topfdeckel
    if f >= AUF + 12:
        p = weich(f, AUF + 12, AUF + 18)
        if finale:
            weit = 1 if takt < 4 else 1 + 6 * weich(takt, 4, 12) - (5 * weich(takt, 17, 22))
        else:
            weit = 7
        yy = 11 - round((weit - 1) * 4 / 6 * p)
        for s in (-1, 1):
            x = BX + s * round(weit)
            bild.rechteck(x - (s < 0), yy - 2, 2, 5, (255, 200, 60))
            bild.rechteck(x if s > 0 else x, yy, 1, 1, (255, 250, 200))
            bild.setze(x + s, yy, (200, 120, 30))
        if finale and takt < 5:
            for k in range(8):
                w = k * math.pi / 4 + 0.4
                bild.setze(BX + (4 + takt) * math.cos(w), min(13, 11 + (3 + takt * 0.4) * math.sin(w)), (255, 250, 190))
    # Noten steigen links auf
    if solo is not None:
        for k, (x, c) in enumerate(((3, GELB), (9, (255, 140, 200)), (34, (130, 230, 255)))):
            u = (solo + 7 * k) % 21
            if solo > 7 * k % 14:
                note(bild, x + round(math.sin(u * 0.5)), 5 - u // 5, c)
    if ANTWORT[0][0] + 6 <= f < ANTWORT[0][0] + 24:
        frage(bild, MX + 1, 0)
    if AUF + 4 <= f < SCHLAG - 4:
        ausruf(bild, MX + 1, 0)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 255)
