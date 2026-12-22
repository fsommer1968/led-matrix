"""Zwischen zwei Mäusen reißt das Eis, und die beiden Schollen treiben auseinander. Der Dackel steht mit den Hinterpfoten auf der einen und mit den Vorderpfoten auf der anderen, wird länger und länger, und die Maus läuft über ihn zu ihrer Freundin wie über eine Brücke."""
import math

from szene import eff, szene
from _buehne import huepft, weich
from _form import mal
from _gestalten import maus

NAME = "dackelbruecke"
TITEL = "Die Dackelbrücke"
MODELL = "Opus 5.6"

HIMMEL, MEER, MEER_H = (22, 34, 116), (14, 80, 170), (70, 150, 230)
EIS, EIS_D = (236, 244, 255), (150, 180, 232)
FELL, FELL_D, BAUCH = (206, 112, 52), (140, 68, 36), (250, 190, 120)
KOPF = [".ffff..", "ddfkff.", "ddffffn", "ddbbbb.", "dd....."]
RISS, AUF, HALT, LOS, SCHNAPPT, DA, ENDE = 34, 44, 104, 110, 166, 176, 240


def spalt(f):
    """Breite des Wassers zwischen den Schollen."""
    return round(28 * weich(f, AUF, HALT)) + (round(0.6 * math.sin(f * 0.12)) if f > HALT else 0)


def kanten(f):
    s = spalt(f)
    return 28 - s // 2, 29 + (s + 1) // 2               # letzte Spalte links, erste Spalte rechts


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 13, HIMMEL)
        b.rechteck(0, 13, 64, 1, MEER_H)
        b.rechteck(0, 14, 64, 2, MEER)
        for x, y in ((6, 2), (20, 1), (43, 3), (58, 1)):
            b.setze(x, y, (190, 200, 240))
    leer.rechteck(0, 12, 64, 2, EIS)
    leer.rechteck(0, 14, 64, 1, EIS_D)
    a, z = kanten(f)
    for x0, x1 in ((0, a), (z, 63)):
        bild.rechteck(x0, 12, x1 - x0 + 1, 2, EIS)
        bild.rechteck(x0 + (1 if x0 else 0), 14, x1 - x0 - (0 if x0 else 0), 1, EIS_D)
    if RISS <= f < AUF + 6:                             # der Riss läuft im Zickzack
        for k in range(min(4, (f - RISS) // 2)):
            bild.setze(28 + k % 2, 12 + k, (40, 80, 170))


def dackel(bild, hinten_x, vorn_x, f, froh):
    """Hinterpfoten bei hinten_x, Vorderpfoten bei vorn_x; dazwischen so viel Dackel wie nötig."""
    h, v = round(hinten_x), round(vorn_x)
    durch = 1 if v - h > 24 else 0                      # ganz lang hängt er ein wenig durch
    for x in range(h - 1, v + 2):
        p = (x - h) / max(1, v - h)
        d = round(durch * math.sin(math.pi * p)) if 0 < p < 1 else 0
        bild.rechteck(x, 7 + d, 1, 2, FELL)
        bild.setze(x, 9 + d, BAUCH)
    for x in (h - 1, v):                                # kurze Beine
        bild.rechteck(x, 9, 2, 3, FELL)
        bild.setze(x + 1, 11, FELL_D)
    wedelt = (f // 4) % 2 if froh else 0                # der Schwanz
    for k in range(3):
        bild.setze(h - 2 - k // 2, 6 - k + (wedelt if k == 2 else 0) * 1, FELL)
    z = list(KOPF)
    if f % 48 < 3 or froh and (f // 10) % 2:
        z[1] = "ddfdff."
    mal(bild, v + 4.5, 8, z, {"f": FELL, "d": FELL_D, "k": (20, 10, 30), "n": (30, 16, 40), "b": BAUCH})


def extra(bild, f, leer):
    a, z = kanten(f)
    froh = f >= DA + 8
    hx, vx = a - 5, z + 4
    if f >= SCHNAPPT:                                   # wie ein Gummiband auf die rechte Scholle
        p = weich(f, SCHNAPPT, DA)
        hx = (a - 5) + (z + 1 - (a - 5)) * p
        vx = z + 4 + 3 * p
    dackel(bild, hx, vx, f, froh)
    if AUF + 8 <= f < HALT + 4 and (f // 4) % 2:        # Schweißtropfen
        bild.setze(vx + 3, 2, (150, 220, 255))
        bild.setze(vx + 8, 3, (150, 220, 255))
    # die Freundin wartet rechts
    maus(bild, 61, 11 - (huepft(f, 2) if f > RISS else 0), f, True, schal=(255, 200, 60), versatz=20)
    # die andere läuft über den langen Rücken
    x, y = min(13, a - 9), 11
    if RISS <= f < AUF + 12:
        y -= huepft(f, 2, 6)
    if f >= LOS:
        p = min(1, (f - LOS) / 50)
        x = x + (z + 3 - x) * p
        y = 11 - 5 * weich(f, LOS, LOS + 7) - (2 if LOS < f < LOS + 7 else 0)
        if p < 1:
            y -= (f // 3) % 2
        else:                                           # jubelt oben auf dem Dackel
            y -= huepft(f, 1, 6)
    maus(bild, x, y, f, False, schal=(240, 60, 90))


bilder = szene("kammer", [], [eff("ausruf", RISS + 2, 14, 21, 1), eff("herz", DA + 14, 26, 33, 3), eff("herz", DA + 34, 26, 27, 4)], ende=ENDE, hinten=hinten, extra=extra)
