"""Beim Versteckspiel macht der Eisbär im weißen Schnee die Augen zu, hält sich die schwarze Nase zu und ist verschwunden. Der Pinguin sucht ihn überall und setzt sich ratlos genau an seinen Bauch, da kitzelt der Bommel den Bären, und er muss niesen."""
import math

from szene import eff, szene
from _pfad import pfad
from basis import mischen

NAME = "nase_zu"
TITEL = "Nase zu und weg"
MODELL = "Opus 5.6"

HIMMEL, STERN, SCHNEE, BODEN, WEHE, TANNE = (5, 8, 44), (170, 175, 215), (150, 158, 186), (104, 114, 158), (184, 191, 212), (0, 78, 48)
WEISS, FALTE = (255, 255, 255), (128, 142, 192)
SCHWARZ, ROSA, MUND = (10, 8, 18), (255, 130, 160), (170, 0, 40)
PF = {"p": (255, 255, 255), "m": (235, 0, 25), "s": (12, 18, 74), "w": (255, 255, 255), "k": (8, 8, 30), "o": (255, 150, 0), "f": (255, 110, 0)}
STEHT = ["...p....", "..mmm...", ".mmmmm..", ".sswksoo", ".swwws..", "sswwwss.", ".swwws..", ".ff.ff.."]
GEHT = STEHT[:-1] + ["..ff.ff."]
ZAEHLT = ["...p....", "..mmm...", ".mmmmm..", ".sssssoo", ".swsss..", "sswwws..", ".swwws..", ".ff.ff.."]      # die Flosse vor den Augen
SITZT = ["...p....", "..mmm...", ".mmmmm..", ".sswksoo", ".swwws..", "sswwwss.", "..wwfff."]
JUBELT = ["...p....", "..mmm...", ".mmmmm..", "ssswksoo", "sswwwss.", ".swwws.s", ".swwws..", ".ff.ff.."]
FLIEGT = [".......pmm..", "..ssssssmmm.", "ffssssssskoo", ".fwwwwwwww.."]
# der Eisbär von vorn, 17 breit, 13 hoch: w Fell, f Falten, r Ohren und Pfotenballen
BAER = ["..www.......www..", ".wrrwwwwwwwwwrrw.", ".wwwwwwwwwwwwwww.", "..wwwwwwwwwwwww..", "..wwwwwwwwwwwww..", "..wwwwwwwwwwwww..", "..wwwwwwwwwwwww..", "...wwwwwwwwwww...", "..wfffwwwwwfffw..",
        ".wwwwwfffffwwwww.", "wwwwwwwwwwwwwwwww", "wrrwfwwwwwwwfwrrw", ".wwwwwwwwwwwwwww."]
BX, BY = 38, 2                                          # linke obere Ecke des Bären
NX = BX + 8                                             # Mitte der Nase
IDEE, HAELT_ZU, WEG, SUCHT, SETZT, KITZELT, HATSCHI, LANDET, LACHT, ENDE = 22, 36, 46, 62, 132, 150, 178, 196, 206, 250
# linke Kante des Pinguins
PWEG = [(SUCHT, 6, 0), (SUCHT + 16, 24, 0), (SUCHT + 28, 24, 0), (SUCHT + 48, 55, 0), (SUCHT + 58, 55, 0), (SETZT, 44, 0)]


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 2, HIMMEL)
        for x in (5, 36, 60):
            b.setze(x, 0, STERN)
        b.rechteck(0, 2, 64, 13, SCHNEE)
        b.rechteck(0, 15, 64, 1, BODEN)
        for x, y, breit in ((2, 4, 9), (24, 6, 8), (14, 12, 10), (57, 9, 7)):       # Schneewehen
            b.rechteck(x, y, breit, 1, WEHE)
        for x in (17, 28):                              # zwei Tännchen am Horizont
            for k in range(3):
                b.rechteck(x - k, k, 2 * k + 1, 1, TANNE)


def sichtbar(f):
    """Wie deutlich der Umriss zu sehen ist (0 bis 1)."""
    if f < WEG:
        return 1
    if f < WEG + 12:
        return 1 - (f - WEG) / 12
    return 1 if f >= HATSCHI else 0


def baer(bild, f):
    s = round(sichtbar(f) * 4) / 4
    dy = 1 if HATSCHI <= f < HATSCHI + 6 else -((f // 5) % 2) if f >= LACHT else 0
    farben = {c: mischen(SCHNEE, farbe, s) for c, farbe in (("w", WEISS), ("f", FALTE), ("r", ROSA))}
    if s:
        bild.figur(BX, BY + dy, BAER, farben)
    y = BY + dy
    if f < HAELT_ZU + 6:                                # Augen, Nase, Mund
        blick = -1 if (f // 10) % 2 and f < HAELT_ZU else 0
        for ax in (NX - 4, NX + 4):
            bild.rechteck(ax + blick, y + 3, 1, 2, SCHWARZ)
    if f < HAELT_ZU + 8:
        bild.rechteck(NX - 1, y + 5, 3, 1, SCHWARZ)
        bild.setze(NX, y + 6, SCHWARZ)
    if HAELT_ZU <= f < WEG + 12:                        # die Tatze wandert vor die Nase
        p = min(1, (f - HAELT_ZU) / 8)
        ty = round(BY + 10 - 6 * p)
        bild.rechteck(NX - 3, ty + 1, 7, 3, farben["f"])
        bild.rechteck(NX - 2, ty, 5, 5, farben["f"])
        bild.rechteck(NX - 2, ty + 1, 5, 3, farben["w"])
        bild.rechteck(NX - 1, ty + 1, 3, 4, farben["w"])
        for k in (-1, 1):                               # die Zehen
            bild.setze(NX + k, ty + 1, farben["f"])
        if f >= HAELT_ZU + 6:                           # die Augen fest zugekniffen
            for ax in (NX - 5, NX + 4):
                bild.rechteck(ax, BY + 3, 2, 1, mischen(SCHNEE, (60, 70, 120), s))
    if KITZELT <= f < HATSCHI:                          # erst die Nase, dann die Augen: es kitzelt
        u = f - KITZELT
        wackelt = (0, 1, 0, -1)[(f // 2) % 4] if u > 6 else 0
        bild.rechteck(NX - 1 + wackelt, y + 5, 3, 1, SCHWARZ)
        bild.setze(NX + wackelt, y + 6, SCHWARZ)
        if u >= 8:
            for ax in (NX - 4, NX + 4):
                if u >= 18:                             # die Augen kneifen sich zusammen
                    bild.rechteck(ax - 1, y + 3, 3, 1, SCHWARZ)
                else:
                    bild.rechteck(ax, y + 3, 1, 2, SCHWARZ)
    if f >= HATSCHI:
        nieszeit = f < HATSCHI + 10
        for ax in (NX - 4, NX + 4):
            if nieszeit or f >= LACHT:
                bild.rechteck(ax - 1, y + 3, 3, 1, SCHWARZ)
            else:
                bild.rechteck(ax, y + 3, 1, 2, SCHWARZ)
        bild.rechteck(NX - 1, y + 5, 3, 1, SCHWARZ)
        if nieszeit:
            bild.rechteck(NX - 1, y + 6, 3, 2, MUND)
        elif f >= LACHT:
            bild.rechteck(NX - 2, y + 6, 5, 1, MUND)
            bild.rechteck(NX - 1, y + 7, 3, 1, MUND)
        else:
            bild.setze(NX, y + 6, SCHWARZ)


def pinguin(bild, f):
    if f < SUCHT - 8:                                   # er zählt mit dem Rücken zum Bären
        bild.figur(6, 7 - (1 if f < WEG and (f // 7) % 2 else 0), ZAEHLT, PF, spiegeln=True)
        return
    if f < SETZT:
        x = pfad(f, PWEG)[0]
        laeuft = abs(pfad(f + 1, PWEG)[0] - pfad(f - 1, PWEG)[0]) > 0.2
        links = SUCHT + 20 <= f < SUCHT + 26 or SUCHT + 52 <= f
        bild.figur(round(x), 7, GEHT if laeuft and (f // 3) % 2 else STEHT, PF, spiegeln=links)
    elif f < HATSCHI:
        bild.figur(NX - 2, 8, SITZT, PF)
    elif f < LANDET:                                    # hui, in hohem Bogen davon
        p = (f - HATSCHI) / (LANDET - HATSCHI)
        x, y = 33 + (6 - 33) * p, 9 + 2 * p - 26 * p * (1 - p)
        bild.figur(round(x), max(0, round(y)), FLIEGT, PF, spiegeln=True)
    elif f < LACHT:
        bild.figur(round(6 - 3 * min(1, (f - LANDET) / 6)), 11, FLIEGT, PF, spiegeln=True)
    else:
        hopp = round(2.2 * abs(math.sin((f - LACHT) * 0.3)))
        bild.figur(8, 7 - hopp, JUBELT if (f // 5) % 2 else STEHT, PF)


def extra(bild, f, leer):
    baer(bild, f)
    pinguin(bild, f)
    u = f - HATSCHI
    if 0 <= u < 16:                                     # Schnee stiebt aus der Bärennase
        for k in range(16):
            w = 2.2 + 1.9 * ((k * 7) % 16) / 16
            r = 2 + u * (0.8 + 0.12 * (k % 5))
            bild.setze(NX + r * 1.5 * math.cos(w), BY + 7 + r * 0.6 * math.sin(w), (255, 255, 255))


bilder = szene("kammer", [], [eff("ausruf", IDEE, 13, 34, 3), eff("frage", SUCHT + 16, 13, 33, 3), eff("frage", SUCHT + 48, 12, 53, 3), eff("herz", LACHT + 6, 32, 27, 6)], ende=ENDE, hinten=hinten, extra=extra)
