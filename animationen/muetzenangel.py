"""Unter dem Eis klappern die Fische vor Kälte, da hängt der Pinguin statt eines Köders eine Mütze an die Angel, dann noch eine, bis alle Fische Mützen tragen. Zuletzt wartet noch der dicke Wal, und für den lässt er eine riesige hinunter."""
import math

from szene import eff, szene
from _buehne import huepft, weich
from _figurinen import pinguin
from _form import mal
from _raffen import gerafft
from _stell import zu

NAME = "muetzenangel"
TITEL = "Die Mützenangel"
MODELL = "Opus 5.6"

NACHT, EIS, EIS_D, WASSER, TIEF = (16, 22, 84), (232, 242, 255), (160, 190, 240), (26, 96, 190), (20, 70, 150)
SCHNUR, AUGE, WAL_, WAL_H = (245, 245, 255), (18, 16, 40), (70, 90, 170), (190, 205, 245)
FISCH = [".ffff..f", "ffkfffff", "ffffffff", ".ffff..f"]
FARBEN = ((255, 160, 50), (90, 225, 140), (255, 120, 190))
MUETZEN = ((240, 40, 60), (255, 225, 70), (170, 90, 255))
LX = 21                                                 # hier hängt die Schnur im Eisloch
# je Fisch: (Haken geht hinunter, Fisch ist da, schwimmt fort), Ruheplatz
RUNDEN = ((22, 40, 48), (66, 84, 92), (110, 128, 136))
PLATZ = ((35, 8), (47, 8), (58, 8))                     # hier warten sie, oben unter dem Eis
FORT = ((59, 15), (47, 15), (35, 15))                   # und hier unten schwimmen sie mit ihrer Mütze
WEG, WAL_K, WAL_M, WAL_H_T, ENDE = 158, 170, 194, 212, 254


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 4, NACHT)
        b.rechteck(0, 4, 64, 12, WASSER)
        b.rechteck(0, 13, 64, 3, TIEF)
        b.rechteck(0, 2, 64, 2, EIS)
        b.rechteck(0, 4, 64, 1, EIS_D)
        b.rechteck(0, 8, 14, 8, EIS)                    # das Ufer, auf dem der Pinguin steht
        b.rechteck(0, 0, 18, 8, NACHT)
        b.rechteck(13, 8, 2, 8, EIS_D)
        b.rechteck(15, 0, 14, 4, NACHT)                 # Eisloch
        b.rechteck(15, 4, 14, 1, WASSER)
        b.rechteck(14, 4, 1, 4, NACHT)
        b.rechteck(15, 4, 3, 4, WASSER)


def muetze(bild, x, y, farbe, gross=False):
    """Bommelmütze, unterste Zeile y, Mitte x."""
    x, y = round(x), round(y)
    if gross:
        bild.rechteck(x - 5, y - 1, 11, 2, (255, 255, 255))
        bild.rechteck(x - 4, y - 3, 9, 2, farbe)
        bild.rechteck(x - 2, y - 4, 5, 1, farbe)
        bild.rechteck(x - 1, y - 6, 3, 2, (255, 255, 255))
    else:
        bild.rechteck(x - 2, y, 5, 1, (255, 255, 255))
        bild.rechteck(x - 1, y - 1, 3, 1, farbe)
        bild.setze(x, y - 2, (255, 255, 255))


def fisch(bild, f, n, x, y, links, traegt):
    z = list(FISCH)
    if traegt and (f // 14 + n) % 3 == 0 or zu(f, 47, 12 * n):
        z[1] = z[1].replace("k", "f")
    if (f // 5 + n) % 2:                                # Schwanzflosse schlägt
        z[0], z[3] = ".ffff.f.", ".ffff.f."
    mal(bild, x, y, z, {"f": FARBEN[n], "k": AUGE}, not links)
    if traegt:
        muetze(bild, x + (-1 if links else 0) - (1 if links else -1), y - 4, MUETZEN[n])


def wal(bild, f, x, traegt):
    """Dicker Wal von rechts, 27 breit; x = Maulspitze."""
    x = round(x)
    y = 7
    for k, (a, b) in enumerate(((5, 14), (2, 20), (1, 22), (0, 24), (0, 24), (0, 23), (1, 20), (4, 14))):
        bild.rechteck(x + a, y + k, b, 1, WAL_ if k < 5 else WAL_H)
    hoch = (f // 7) % 2
    bild.rechteck(x + 23, y + 2 - hoch, 3, 2, WAL_)
    bild.rechteck(x + 25, y - hoch, 2, 3, WAL_)
    bild.rechteck(x + 27, y - 1 - hoch, 3, 2, WAL_)
    if traegt and (f // 12) % 3 != 2 or zu(f, 50):
        bild.rechteck(x + 6, y + 3, 3, 1, AUGE)
    else:
        bild.rechteck(x + 6, y + 2, 2, 2, (255, 255, 255))
        bild.setze(x + 6, y + 3, AUGE)
    if not traegt:                                      # die Zähne klappern
        bild.rechteck(x + 1, y + 5, 6, 1, (255, 255, 255) if (f // 2) % 2 else AUGE)
    else:
        bild.rechteck(x + 2, y + 5, 5, 1, (240, 90, 120))


def extra(bild, f, leer):
    # die Angel
    jubel = f >= WAL_H_T + 6
    pinguin(bild, 6, 7 - (huepft(f, 1, 7) if jubel else 0), f, froh=jubel)
    bild.linie(9, 5, LX, 0, (226, 160, 86))
    tief, traegt = 2, None
    for n, (t, da, los) in enumerate(RUNDEN):
        if t - 8 <= f < los:
            tief = 2 + 7 * weich(f, t, t + 14)
            traegt = n if f < da else None
        elif los <= f < los + 10:
            tief = 9 - 7 * weich(f, los, los + 10)
    if WAL_M - 6 <= f:
        tief = 3 + 3 * weich(f, WAL_M, WAL_H_T - 2) - 4 * weich(f, WAL_H_T, WAL_H_T + 10)
        traegt = "wal" if f < WAL_H_T else None
    if f < WAL_H_T + 10:
        bild.rechteck(LX, 0, 1, max(0, round(tief)), SCHNUR)
    # die Fische: zittern am Platz, kommen zur Schnur, schwimmen mit Mütze davon
    for n, (t, da, los) in enumerate(RUNDEN):
        px, py = PLATZ[n]
        zx, zy = FORT[n]
        if f < t + 4:
            x, y, links = px + (f // 2 + n) % 2, py, True
        elif f < los:
            p = weich(f, t + 4, da)
            x, y, links = px + (LX + 2 - px) * p, py + (12 - py) * p, True
        else:
            p = weich(f, los, los + 26)
            x, y, links = LX + 2 + (zx - LX - 2) * p, 12 + (zy - 12) * min(1, 2 * p), False
        x += 45 * weich(f, WEG, WEG + 24)               # sie machen dem Wal Platz
        if x < 70:
            fisch(bild, f, n, x, y, links, f >= da)
    if f >= WAL_H_T:                                    # und einer kommt zurück und staunt
        fisch(bild, f, 0, 68 - 10 * weich(f, WAL_H_T, WAL_H_T + 14), 15, True, True)
    if traegt is not None and traegt != "wal":
        muetze(bild, LX, tief + 1, MUETZEN[traegt])
    if f >= WAL_K:
        x = 66 - 44 * weich(f, WAL_K, WAL_M)
        x += (f // 2) % 2 if WAL_M <= f < WAL_H_T else 0
        x -= 7 * weich(f, WAL_M, WAL_H_T)
        wal(bild, f, x, f >= WAL_H_T)
        if f >= WAL_H_T:
            muetze(bild, LX, 6, MUETZEN[0], True)
            if (f // 4) % 5 < 4:
                for k in range(3):                      # zufriedene Blasen
                    u = (f + 9 * k) % 27
                    bild.setze(31 + 3 * k, 6 - u // 9, (170, 220, 255))
    if traegt == "wal":
        muetze(bild, LX, tief, MUETZEN[0], True)


bilder = gerafft(szene("kammer", [], [eff("herz", WAL_H_T + 14, 24, 48, 9)], ende=ENDE, hinten=hinten, extra=extra), 240)
