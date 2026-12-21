"""Das Kind lässt oben am Hang einen kleinen Schneeball losrollen, der unterwegs immer dicker wird und den Schneemann umwirft. Gemeinsam bauen sie ihn neu, und nun steht er doppelt so dick da."""
import math

from szene import eff, gestalt, szene
from _winterbild import winterhimmel

NAME = "lawinenball"
TITEL = "Der dicke Schneemann"
MODELL = "Opus 5.5"

SCHNEE, KANTE, SCHATTEN = (200, 215, 240), (240, 245, 255), (150, 165, 205)
WEISS, KNOPF = (255, 255, 255), (70, 70, 85)
KIND, KF = gestalt("schneekind", "steht")
GEHT = [gestalt("schneekind", "geht", k)[0] for k in range(2)]
SCHRECK, _ = gestalt("schneekind", "schreck")
MANN, MF = gestalt("schneemann")
KOPF = MANN[:5]                                     # Hut und Kopf
HANG = 30
SX = 46                                             # Schneemann
LOS, TRIFFT, BAUT, FERTIG = 30, 96, 150, 176


def hang_y(x):
    return 6 + max(0, min(HANG, x)) * 7 // HANG if x < HANG else 13


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=False, boden=13)
        for x in range(HANG):
            y = hang_y(x)
            b.rechteck(x, y, 1, 13 - y, SCHNEE)
            b.setze(x, y, KANTE)


def ball(bild, x, y_unten, r):
    cy = y_unten - r
    bild.kreis(x, cy, r, WEISS)
    if r >= 2:
        bild.setze(x + r - 1, cy + 1, SCHATTEN)


def dick(bild):
    """Der neue, doppelt so dicke Schneemann."""
    for i, w in enumerate((10, 14, 16, 16, 16, 14, 12)):
        bild.rechteck(SX + 5 - w // 2, 6 + i, w, 1, WEISS)
    for y in (8, 10):
        bild.setze(SX + 5, y, KNOPF)
    bild.figur(SX, 1, KOPF, MF)


def extra(bild, f, leer):
    # Schneeball: rollt hinab und wächst
    if LOS <= f < TRIFFT:
        p = (f - LOS) / (TRIFFT - LOS)
        x = 6 + (SX - 6) * p * p ** 0.3
        r = 1 + round(3 * p)
        ball(bild, round(x), hang_y(round(x)) if x < HANG else 13, r)
        w = (f // 2) % 4                            # Drehung: ein dunkler Punkt läuft mit
        bild.setze(round(x) + round(r * 0.6 * math.cos(w * 1.57)), hang_y(round(x)) - r + round(r * 0.6 * math.sin(w * 1.57)) if x < HANG else 13 - r, SCHATTEN)
    # der Schneemann
    if f < TRIFFT:
        bild.figur(SX, 1, MANN, MF)
    elif f < FERTIG:                                # umgeworfen: ein Schneehaufen, der Hut liegt daneben
        bild.rechteck(SX - 2, 10, 16, 3, WEISS)
        bild.rechteck(SX, 9, 12, 1, WEISS)
        bild.figur(SX + 12, 10, MANN[:2] + MANN[2:3], MF)
        if f >= BAUT:                               # wächst wieder in die Höhe
            h = (f - BAUT) * 7 // (FERTIG - BAUT)
            bild.rechteck(SX - 3, 12 - h, 16, h, WEISS)
    else:
        dick(bild)
    # das Kind
    if f < LOS:
        bild.figur(2, hang_y(4) - 9, KIND, KF)
    elif f < TRIFFT + 4:
        bild.figur(2, hang_y(4) - 9, KIND, KF)
    elif f < TRIFFT + 16:
        bild.figur(2, hang_y(4) - 9, SCHRECK, KF)
    elif f < BAUT:                                  # läuft hinunter zum Haufen
        p = (f - TRIFFT - 16) / (BAUT - TRIFFT - 16)
        x = round(2 + (SX - 10 - 2) * p)
        bild.figur(x, hang_y(x + 3) - 9 - (f // 4) % 2, GEHT[(f // 4) % 2], KF)
    else:
        bild.figur(SX - 10, 4, KIND, KF)


bilder = szene("kammer", [],
    [eff("ausruf", TRIFFT, 14, 4, 0), eff("stern", TRIFFT, 14, SX + 5, 6), eff("herz", FERTIG + 10, 40, SX - 4, 0)],
    ende=240, hinten=hinten, extra=extra)
