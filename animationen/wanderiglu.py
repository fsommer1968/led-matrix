"""Die Pinguine bauen auf einem runden Hügel ihr Iglu und schlafen ein, da wachsen dem Hügel ein Kopf und vier Beine. Die Schildkröte spaziert davon, und die Pinguine schauen am Morgen verdutzt aus dem fahrenden Iglu."""
import math

from basis import mischen
from szene import eff, schnarchen, szene
from _buehne import weich
from _form import anteil
from _stell import platzer, zu

NAME = "wanderiglu"
TITEL = "Das Wander-Iglu"
MODELL = "Opus 5.6"

NACHT, TAG, SCHNEE, SCHATTEN, SCHNEE_N = (12, 18, 78), (70, 125, 195), (225, 232, 250), (120, 136, 192), (150, 165, 215)
PANZER, PANZER_H, HAUT, HAUT_D = (30, 140, 80), (80, 200, 110), (150, 210, 90), (95, 150, 60)
P1 = [".bbb.", "bwwwb", "bkokb", "bwwwb", "bwwwb", ".o.o."]
PC = {"b": (20, 40, 130), "w": (255, 255, 255), "k": (10, 10, 20), "o": (255, 150, 30)}
CX = 30                                                 # Mitte des Hügels
BAUT, FERTIG, SCHLAF, MORGEN, WACHT, GEHT, SCHAUT, FREUT, ENDE = 10, 74, 80, 116, 124, 150, 164, 196, 250


def hell(f):
    return weich(f, MORGEN, MORGEN + 20)


def hinten(bild, f, leer):
    h = round(hell(f) * 6) / 6
    if f >= ENDE - 10:
        h = 1 - round(anteil(f, ENDE - 10, ENDE - 2) * 4) / 4       # es wird wieder Nacht, die Runde schließt
    for b, q in ((bild, h), (leer, h)):
        b.rechteck(0, 0, 64, 14, mischen(NACHT, TAG, q))
        b.rechteck(0, 14, 64, 1, mischen(SCHNEE_N, SCHNEE, q))
        b.rechteck(0, 15, 64, 1, SCHATTEN)


def weg(f):
    return 0.42 * max(0, f - GEHT)


def tanne(bild, x):
    x = round(x)
    for k in range(4):
        bild.rechteck(x - k, 5 + 2 * k, 2 * k + 1, 2, (0, 105, 50))
        bild.setze(x - k, 6 + 2 * k, SCHNEE)
    bild.setze(x, 13, (110, 60, 30))


def huegel(bild, f):
    """Erst Schnee, dann rutscht er ab, und der Panzer kommt zum Vorschein."""
    auf = -1 if f >= GEHT - 8 else 0
    schmilzt = weich(f, WACHT, WACHT + 16)
    for k, halb in enumerate((8, 11, 13, 14, 15)):
        y = 9 + k + auf
        farbe = PANZER_H if k == 0 else PANZER
        bild.rechteck(CX - halb, y, 2 * halb + 1, 1, farbe if schmilzt > (4 - k) / 5 or schmilzt >= 1 else SCHNEE if f >= MORGEN + 10 else SCHNEE_N)
    if schmilzt >= 1:
        for dx in (-10, 0, 10):                         # das Muster des Panzers
            bild.rechteck(CX + dx - 1, 11 + auf, 3, 2, PANZER_H)
    if f >= WACHT + 6:
        aus = weich(f, WACHT + 6, WACHT + 18)
        kx = CX + 9 + round(7 * aus)
        nick = 1 if f >= GEHT and (f // 9) % 2 else 0
        bild.rechteck(CX + 13, 9 + nick, max(0, kx - CX - 12), 3, HAUT)
        bild.rechteck(kx, 7 + nick, 6, 5, HAUT)
        bild.rechteck(kx + 1, 6 + nick, 4, 1, HAUT)
        if WACHT + 18 <= f < GEHT - 4:                  # sie gähnt herzhaft
            bild.rechteck(kx + 3, 9, 3, 3, (190, 50, 70))
            bild.rechteck(kx + 2, 8, 2, 1, HAUT_D)
        else:
            if zu(f, 44):
                bild.rechteck(kx + 3, 8 + nick, 2, 1, HAUT_D)
            else:
                bild.rechteck(kx + 3, 8 + nick, 1, 2, (10, 20, 10))
            bild.rechteck(kx + 4, 10 + nick, 2, 1, HAUT_D)
        if aus >= 1:
            for k, bx in enumerate((-12, -7, 6, 11)):
                s = (f // 6 + k) % 2 if f >= GEHT else 0
                bild.rechteck(CX + bx - s, 13 - s, 3, 1 + s if s == 0 else 1, HAUT)
            bild.rechteck(CX - 17, 12, 2, 1, HAUT)      # Schwänzchen


def iglu(bild, f):
    """Block für Block; oben acht Zeilen hoch."""
    auf = -1 if f >= GEHT - 8 else 0
    wackel = 0
    if GEHT <= f:
        wackel = 1 if (f // 9) % 2 else 0
    bloecke = [(-6, 8), (2, 8), (-6, 6), (3, 6), (-5, 4), (1, 4), (-3, 2), (0, 2)]
    weiss, fuge = (245, 250, 255), (150, 185, 235)
    for n, (dx, y) in enumerate(bloecke):
        t = BAUT + 7 * n
        if f < t:
            continue
        fall = max(0, 5 - (f - t))
        breit = {8: 5, 6: 4, 4: 6 if dx < 0 else 5, 2: 4}[y]
        yy = y - 1 - fall + auf + wackel
        bild.rechteck(CX + dx, yy, breit, 2, weiss)
        bild.setze(CX + dx, yy + 1, fuge)
        bild.rechteck(CX + dx, yy, 1, 1, fuge)
    if f >= FERTIG:                                     # die Tür und dahinter die Pinguine
        licht = f < SCHLAF + 6
        bild.rechteck(CX - 2, 5 + auf + wackel, 5, 4, (255, 205, 90) if licht else (20, 30, 90))
        if f >= SCHLAF - 2:
            schaut = f >= SCHAUT
            if not schaut:                              # nur geschlossene Augen im Dunkeln
                for dx in (-1, 1):
                    bild.setze(CX + dx, 7 + auf + wackel, (170, 190, 240))
            else:
                bild.figur(CX - 2, 4 + auf + wackel, P1[:5], PC)
                if zu(f, 40):
                    bild.rechteck(CX - 1, 6 + auf + wackel, 1, 1, PC["b"])


def pinguine(bild, f):
    """Drei Winzlinge: Sie hüpfen beim Bauen und schlüpfen dann hinein; später schauen zwei oben heraus."""
    if f < FERTIG + 6:
        for n, x in enumerate((7, 50, 57)):
            p = weich(f, FERTIG - 4 + 2 * n, FERTIG + 6)
            hub = round(2 * abs(math.sin((f + 5 * n) * 0.35)))
            zx = x + (CX - x) * p
            y = 13 - hub - round(5 * p)
            if p < 1:
                bild.figur(round(zx) - 2, y - 5, P1, PC)
    elif f >= SCHAUT + 14:
        p = weich(f, SCHAUT + 14, SCHAUT + 24)
        hub = (f // 6) % 2 if f >= FREUT else 0
        wackel = 1 if (f // 9) % 2 else 0
        for n, dx in enumerate((-9, 9)):                # zwei sitzen links und rechts auf dem Panzer
            bild.figur(CX + dx - 2, round(8 - 4 * p) + 1 + wackel - hub * ((n + f // 12) % 2) - 1, P1[:max(1, round(5 * p))], PC)


def extra(bild, f, leer):
    if f >= GEHT:                                       # die Landschaft zieht vorbei
        for x0 in (72, 100):
            x = x0 - weg(f) * 1.7
            if -6 < x < 70:
                tanne(bild, x)
    huegel(bild, f)
    iglu(bild, f)
    pinguine(bild, f)
    if SCHLAF + 6 <= f < WACHT:
        schnarchen(bild, f, CX + 9, 5, (150, 170, 240))
    platzer(bild, f, WACHT + 10, CX, 9, SCHNEE, 14, 10)


bilder = szene("kammer", [], [eff("ausruf", SCHAUT + 2, 14, CX + 9, 1), eff("herz", FREUT, 30, 52, 2)], ende=ENDE, hinten=hinten, extra=extra)
