"""Die Wichtel machen in leeren Geschenksäcken ein Sackhüpfrennen, und der Weihnachtsmann hüpft im großen Sack hinterher. Mit riesigen Sätzen überholt er alle, springt über die Ziellinie und plumpst kopfüber in den Schneehaufen."""
import math

from szene import eff, gestalt, szene
from _winterbild import winterhimmel

NAME = "sackhuepfen"
TITEL = "Das Sackhüpfrennen"
MODELL = "Opus 5.5"

SCHNEE, KANTE = (200, 215, 240), (240, 245, 255)
FAHNE, MAST = ((255, 255, 255), (20, 20, 30)), (90, 60, 20)
ZIEL = 52                                           # Spalte des Zielmasts
SPURT, SPRINGT, LANDET = 84, 150, 166
W, F = gestalt("weihnachtsmann")
MANN = W[:7] + ["hSSSSSSh", ".SSSSSS.", ".SSSSSS.", "..SSSS.."]   # im großen blauen Sack
MANN_F = dict(F, S=(0, 70, 230))
MUETZE = ["..rw", "rrrr"]
# Wichtel: Startspalte, Endspalte, Zielzeit, Sackfarbe, Takt
WICHTEL = [(18, 46, 214, (255, 160, 0), 0), (10, 38, 214, (190, 0, 255), 5)]


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=False, boden=14)
        b.rechteck(ZIEL, 0, 1, 14, MAST)              # Zielmast mit karierter Fahne
        for y in range(0, 3):
            for x in range(ZIEL - 5, ZIEL):
                b.setze(x, y, FAHNE[(x + y) % 2])
        for x in range(56, 64):                         # Schneehaufen hinter dem Ziel
            h = min(5, (x - 55) + 1)
            b.rechteck(x, 14 - h, 1, h + 2, SCHNEE)
            b.setze(x, 14 - h, KANTE)


def huepfer(f, x0, x1, t0, t1, takt, hoch):
    """Kleine Sprünge von x0 nach x1 zwischen t0 und t1: (x, Höhe)."""
    p = min(1, max(0, (f - t0) / (t1 - t0)))
    u = (f + takt) % 12
    h = round(hoch * math.sin(math.pi * u / 8)) if u < 8 and t0 <= f < t1 else 0
    return round(x0 + (x1 - x0) * p), h


def wichtel(bild, f, x, h, farbe, jubel):
    zeilen, farben = gestalt("wichtel", "jubelt" if jubel else "steht")
    bild.figur(x, 5 - h, zeilen[:5], farben)
    y = 10 - h
    bild.rechteck(x, y, 5, 3, farbe)
    bild.rechteck(x + 1, y + 3, 3, 1, farbe)
    bild.rechteck(x, y, 5, 1, tuple(c // 2 for c in farbe))    # Saum unter dem Kragen


def mann(bild, f):
    """Der Weihnachtsmann: erst mühsam, dann mit riesigen Sätzen, zuletzt kopfüber im Schnee."""
    if f < SPURT:
        x, h = huepfer(f, 0, 5, 20, SPURT, 3, 1)
    elif f < SPRINGT:
        n, u = divmod(f - SPURT, 16)
        x = round(5 + 9 * n + 9 * u / 16)
        h = round(3 * math.sin(math.pi * u / 16))
    if f < SPRINGT:
        bild.figur(x, 3 - h, MANN, MANN_F)
        return
    if f < LANDET:                                      # Hechtsprung über die Ziellinie
        p = (f - SPRINGT) / (LANDET - SPRINGT)
        x = round(41 + 16 * p)
        y = round(3 - 4 * math.sin(math.pi * p) + 3 * p)
        zeilen = MANN if p < 0.5 else MANN[::-1]        # kippt vornüber
        bild.figur(x, y, zeilen, MANN_F)
        return
    zap = 1 if f < 220 and (f // 5) % 3 == 0 else 0     # zappelt im Haufen
    bild.figur(56 + zap, 4, MANN[::-1][:7], MANN_F)


def extra(bild, f, leer):
    for i, (x0, x1, tz, farbe, takt) in enumerate(WICHTEL):
        x, h = huepfer(f, x0, x1, 20, tz, takt, 2)
        wichtel(bild, f, x, h, farbe, f >= LANDET + 20 and (f // 8 + i) % 2)
    mann(bild, f)
    for x in range(56, 64):                             # Schnee deckt den Kopf zu
        if f >= LANDET:
            hh = min(5, (x - 55) + 1)
            bild.rechteck(x, 14 - hh, 1, hh + 2, SCHNEE)
            bild.setze(x, 14 - hh, KANTE)
    if f >= LANDET:                                     # die Mütze ist davongeflogen und liegt im Schnee
        u = f - LANDET
        y = min(12, 2 + u // 2)
        bild.figur(57 - min(4, u // 4), y, MUETZE, MANN_F)
    if LANDET <= f < LANDET + 12:                       # Schnee stiebt auf
        r = 1 + (f - LANDET) // 2
        for k in range(7):
            bild.setze(round(60 + r * math.cos(k + 3.5)), round(8 - r * abs(math.sin(k + 3.5))), KANTE)


bilder = szene("kammer", [],
    [eff("ausruf", SPURT - 10, 14, 8, 0), eff("herz", 200, 34, 30, 0)],
    ende=240, hinten=hinten, extra=extra)
