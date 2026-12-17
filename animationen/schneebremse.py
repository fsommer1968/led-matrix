"""Das Kind saust mit dem Schlitten den Hang hinunter und bremst unten mit beiden Stiefeln, bis sich vor ihm eine Schneewelle auftürmt und es ganz zudeckt. Übrig bleibt ein stiller Schneehaufen, doch dann springt das Kind jubelnd heraus."""
import math

from szene import eff, gestalt, szene
from _pfad import pfad

NAME = "schneebremse"
TITEL = "Vollbremsung"
MODELL = "Opus 5.5"

HIMMEL, SCHNEE, KANTE, SCHATTEN = (110, 160, 220), (205, 220, 245), (250, 252, 255), (150, 170, 215)
RODEL = (["..mmm....", "..mmm....", "..hha....", "..hhh....", "..jjjg...", ".rjjbbss.", "rrrrrrrr.", ".k....k..",
          "kkkkkkkkk"],
         {"m": (255, 0, 0), "h": (214, 173, 143), "a": (50, 25, 10), "j": (0, 90, 255), "g": (255, 0, 0),
          "b": (0, 45, 127), "k": (255, 170, 0), "r": (200, 0, 10), "s": (255, 0, 0)})
STIEFEL = (255, 0, 0)
BREMST, ZU, RUHE, RAUS, DA = 64, 92, 100, 140, 154
HX, HR = 38, 10                                     # Mitte und Halbbreite des Schneehaufens
# Schlitten: (Bild, linke Kante)
FAHRT = [(0, -12), (30, 6), (BREMST, 28), (ZU, 34), (240, 34)]


def hang(x):
    """Oberkante des Hangs in Spalte x."""
    return 13 if x >= 30 else round(8 + 5 * max(0, x) / 30)


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, HIMMEL)
        for x in range(64):
            y = hang(x)
            b.rechteck(x, y, 1, 16 - y, SCHNEE)
            b.setze(x, y, KANTE)


def haufen(bild, rx, ry, delle=0):
    """Schneehaufen um (HX, 13) mit Halbachsen rx, ry; delle: Mulde oben."""
    for x in range(HX - rx, HX + rx + 1):
        h = ry * math.sqrt(max(0, 1 - ((x - HX) / (rx + 0.5)) ** 2))
        if abs(x - HX) <= 1:
            h -= delle
        y = round(13 - h)
        bild.rechteck(x, y, 1, 14 - y, SCHNEE)
        bild.setze(x, y, KANTE)
        if x > HX + rx // 2:
            bild.setze(x, y + 1, SCHATTEN)


def extra(bild, f, leer):
    if f < RAUS:
        x = round(pfad(f, [(t, x, 0) for t, x in FAHRT])[0])
        y = min(hang(x + 4), 13) - 8                    # untere Zeile auf dem Hang
        bild.figur(x, y, *RODEL)
        if BREMST <= f < ZU:                            # Stiefel stemmen sich in den Schnee, Schnee stiebt
            bild.rechteck(x + 7, 12, 2, 2, STIEFEL)
            u = f - BREMST
            h = min(9, u * 9 // 22)                     # die Welle wächst vor dem Schlitten
            for dx in range(4):
                hh = max(0, h - dx * 2)
                if hh:
                    bild.rechteck(x + 9 + dx, 14 - hh, 1, hh, SCHNEE)
                    bild.setze(x + 9 + dx, 14 - hh, KANTE)
                    if dx == 3 or h - (dx + 1) * 2 <= 0:   # Vorderseite der Welle schattig
                        bild.rechteck(x + 9 + dx, 15 - hh, 1, hh - 1, SCHATTEN)
            if h >= 6:                                  # und kippt nach hinten über
                bild.rechteck(x + 4, 13 - h, 6, 1, SCHNEE)
                bild.rechteck(x + 6, 14 - h, 4, 1, SCHNEE)
            for k in range(4):
                if (f + k) % 3:
                    bild.setze(x + 11 + (u + 3 * k) % 6, 12 - h - (u + 5 * k) % 4, KANTE)
    if ZU <= f < RUHE:                                  # die Welle fällt über dem Kind zusammen
        p = (f - ZU) / (RUHE - ZU)
        haufen(bild, round(5 + 5 * p), 9)
    elif f >= RUHE:
        haufen(bild, HR, 9, 2 if f >= RAUS else 0)
        if RUHE + 18 <= f < RAUS and (f // 3) % 2:     # der Haufen zittert
            bild.setze(HX - 3, 4, KANTE)
            bild.setze(HX + 3, 4, KANTE)
        bild.rechteck(HX + HR - 1, 12, 2, 1, (255, 170, 0))    # Kufenspitze schaut heraus
    if RAUS <= f < DA:                                  # springt im Bogen heraus
        p = (f - RAUS) / (DA - RAUS)
        bild.figur(round(HX - 3 + 15 * p), round(5 - 6 * math.sin(math.pi * p) + 1 * p), *gestalt("kind_rot", "jubelt"))
        for k in range(6):
            r = 2 + (f - RAUS) // 2
            bild.setze(round(HX + r * math.cos(k * 1.05)), round(5 - r * abs(math.sin(k * 1.05))), KANTE)
    elif f >= DA:
        haltung = "jubelt" if (f // 8) % 2 else "steht"
        bild.figur(HX + 12, 6, *gestalt("kind_rot", haltung))


bilder = szene("kammer", [],
    [eff("ausruf", BREMST + 6, 12, 33, 0), eff("herz", DA + 8, 40, 57, 4)],
    ende=240, extra=extra, hinten=hinten)
