"""Der Maus ist es zu kalt, da pumpt sie mit der Luftpumpe die rote Säule im großen Thermometer hoch, der Schnee schmilzt, und Blumen blühen. Doch der Schneemann wird immer kleiner, erschrocken lässt sie die Luft wieder heraus, und zum Dank legt er ihr seinen warmen Schal um."""
import math

from basis import mischen
from szene import eff, szene
from _buehne import huepft, scheibe, weich
from _figurinen import bogen
from _form import oval
from _gestalten import maus
from _raffen import gerafft

NAME = "sommerpumpe"
TITEL = "Die Sommerpumpe"
MODELL = "Opus 5.6"

KALT, WARM = (34, 52, 140), (80, 170, 250)
SCHNEE, WIESE, SCHATTEN, ERDE = (230, 237, 255), (70, 200, 80), (130, 148, 210), (30, 130, 60)
GLAS, ROT, ROT_H = (235, 240, 255), (240, 30, 50), (255, 130, 140)
MANN, MANN_D, HUT, MOEHRE, AUGE = (252, 252, 255), (180, 196, 235), (160, 100, 240), (255, 140, 40), (24, 20, 44)
PUMPE, STAB, SCHAL = (250, 190, 50), (200, 206, 230), (240, 60, 170)
BLUMEN = ((29, (255, 90, 120)), (35, (255, 220, 70)), (59, (255, 130, 220)), (40, (255, 255, 255)))
START, TAKT, HUEBE, SCHRECK, VENTIL, WIEDER, SCHAL_T, ENDE = 34, 15, 6, 136, 150, 184, 200, 252
MX, SX = 23, 49                                         # Platz der Maus und des Schneemanns


def waerme(f):
    """0 = tiefster Winter, 1 = Hochsommer."""
    w = sum(weich(f, START + TAKT * k + 6, START + TAKT * k + 13) for k in range(HUEBE)) / HUEBE
    return w * (1 - weich(f, VENTIL, WIEDER))


def stufe(w, n=8):
    return round(w * n) / n


def hinten(bild, f, leer):
    for b, w in ((leer, 0), (bild, stufe(waerme(f)))):
        b.rechteck(0, 0, 64, 14, mischen(KALT, WARM, w))
        b.rechteck(0, 14, 64, 1, mischen(SCHNEE, WIESE, 1 if w > 0.55 else 0))
        b.rechteck(0, 15, 64, 1, mischen(SCHATTEN, ERDE, 1 if w > 0.55 else 0))
    w = waerme(f)
    if w > 0.15:                                        # die Sonne steigt
        scheibe(bild, 34, 11 - 8 * min(1, w * 1.25), 3, (255, 225, 70))
        bild.rechteck(0, 14, 64, 1, SCHNEE if stufe(w) <= 0.55 else WIESE)
    if w < 0.4:                                         # Schneeflocken
        for k in range(3):
            y = (f * 0.22 + k * 4.7) % 16
            if y < 14:
                bild.setze((k * 11 + 30 + round(1.5 * math.sin(f * 0.06 + k))) % 64, y, (205, 216, 252))
    for k, (x, c) in enumerate(BLUMEN):                 # Blumen kommen nacheinander heraus
        h = round(min(1, max(0, (w - 0.6 - 0.07 * k) * 6)) * 3)
        if h:
            bild.rechteck(x, 14 - h, 1, h, ERDE)
        if h == 3:
            bild.rechteck(x - 1, 10, 3, 1, c)
            bild.rechteck(x, 9, 1, 3, c)
            bild.setze(x, 10, (255, 240, 120))


def thermometer(bild, f):
    w = waerme(f)
    bild.rechteck(3, 0, 5, 11, GLAS)
    bild.rechteck(4, 1, 3, 10, (70, 80, 140))
    bild.rechteck(2, 9, 7, 5, GLAS)                     # die dicke Kugel unten
    bild.rechteck(3, 8, 5, 7, GLAS)
    bild.rechteck(3, 10, 5, 3, ROT)
    bild.rechteck(4, 9, 3, 5, ROT)
    bild.setze(4, 10, ROT_H)
    hoch = 3 + round(7 * w)
    bild.rechteck(4, 11 - hoch, 3, hoch, ROT)
    for y in (2, 4, 6, 8):                              # Striche
        bild.rechteck(8, y, 2 if y % 4 else 1, 1, GLAS)


def pumpe(bild, unten):
    """Standpumpe mit Schlauch zum Thermometer; unten = Griff ist gedrückt."""
    g = 9 if unten else 6
    bild.rechteck(8, 13, 9, 1, (70, 60, 90))            # Schlauch
    bild.rechteck(16, 10, 3, 4, PUMPE)
    bild.rechteck(17, g, 1, 10 - g, STAB)
    bild.rechteck(15, g, 5, 1, STAB)


def schneemann(bild, f, w):
    """Schmilzt bis auf Hut und Möhre, wenn es warm wird."""
    g = 1 - 0.9 * min(1, max(0, (w - 0.2) / 0.75))
    froh = f >= WIEDER
    y0 = 13 - (huepft(f, 1, 9) if froh else 0)
    r1, r2 = 4.1 * g, 2.6 * g
    zittert = (f // 2) % 2 if 0.35 < w and f < VENTIL else 0
    x = SX + zittert
    cy = y0 - r1 * 0.9
    ky = cy - r1 * 0.8 - r2 * 0.8
    if g > 0.25:
        oval(bild, x, cy, r1, r1 * 0.9, MANN)
        oval(bild, x, ky, r2, r2, MANN)
        if g > 0.6:
            bild.setze(x - 1, round(ky) - 1, AUGE)
            bild.setze(x + 1, round(ky) - 1, AUGE)
            for k in (0, 2):
                bild.setze(x, round(cy) - 1 + k, AUGE)
        if f < SCHAL_T:
            bild.rechteck(round(x - r2), round(ky + r2), 2 * round(r2) + 1, 1, SCHAL)
            bild.rechteck(round(x + r2) - 1, round(ky + r2) + 1, 1, 2 if g > 0.6 else 1, SCHAL)
        bild.rechteck(round(x) - 3, round(ky), 3, 1, MOEHRE)
    else:                                               # nur noch eine Pfütze
        bild.rechteck(x - 5, 13, 11, 1, (150, 210, 255))
        bild.rechteck(x - 5, 12, 3, 1, MOEHRE)
    h = round(ky - r2)
    if g <= 0.25:
        h = 11
    bild.rechteck(x - 3, h + 1, 7, 1, HUT)
    bild.rechteck(x - 2, h - 1, 5, 2, HUT)


def extra(bild, f, leer):
    w = waerme(f)
    thermometer(bild, f)
    u = f - START
    pumpt = 0 <= u < TAKT * HUEBE
    unten = pumpt and 6 <= u % TAKT < 12
    pumpe(bild, unten)
    schneemann(bild, f, w)
    if VENTIL <= f < WIEDER:                            # die Luft zischt heraus
        for k in range(5):
            q = ((f - VENTIL) * 1.4 + k * 5) % 24
            bild.rechteck(round(13 + q * 0.5), round(11 - q * 0.45), 2, 1, (225, 235, 255))
    # die Maus
    hat = f >= SCHAL_T + 16
    if f < START - 6:                                   # friert
        p = weich(f, 2, 18)
        maus(bild, 40 - 17 * p if p < 1 else MX + (f // 2) % 2, 13 - ((f // 3) % 2 if 0 < p < 1 else 0), f, True)
    elif f < SCHRECK:
        y = 13 if not pumpt else 13 - (0 if unten else 2)
        maus(bild, MX - 1, y, f, True)
    elif f < VENTIL + 6:
        maus(bild, MX, 13 - (1 if f < SCHRECK + 6 else 0), f, f >= VENTIL - 4)
    else:
        froh = f >= SCHAL_T + 16
        maus(bild, MX + 3, 13 - (huepft(f, 2, 8) if froh else 0), f, False, SCHAL if hat else None)
    if SCHAL_T <= f < SCHAL_T + 16:                     # der Schal fliegt hinüber
        x, y = bogen((f - SCHAL_T) / 16, SX - 3, 7, MX + 3, 10, 4)
        bild.rechteck(round(x) - 2, round(max(1, y)), 5, 1, SCHAL)
        bild.setze(round(x) - 2, round(max(1, y)) + 1, SCHAL)


bilder = gerafft(szene("kammer", [], [eff("ausruf", SCHRECK, 14, MX, 2), eff("herz", SCHAL_T + 20, 24, 37, 4)], ende=ENDE, hinten=hinten, extra=extra), 242)
