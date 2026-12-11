"""Der Koch wirft den Crêpe immer höher. Beim dritten Mal kommt er lange nicht herunter – und landet dann dem Hund auf dem Kopf."""
import math

from basis import WEISS
from szene import L, P, eff, fig, gestalt, szene

NAME = "crepes"
TITEL = "Der fliegende Crêpe"
MODELL = "Opus 5.5"

WURF = [(40, 26, 6), (78, 32, 11)]
LETZTER, LANDET = 124, 192
TEIG, RAND = (255, 205, 110), (225, 140, 40)


def crepe(bild, x, y, dreh):
    """Ein Fladen, der sich in der Luft überschlägt."""
    h = abs(math.sin(dreh)) * 2.4
    for dy in range(-3, 4):
        for dx in range(-5, 6):
            if (dx / 5) ** 2 + (dy / (h + 0.6)) ** 2 <= 1:
                bild.setze(x + dx, y + dy, RAND if abs(dx) == 5 or (dx + dy * 2) % 7 == 0 else TEIG)


def hinten(bild, f, leer):
    for b in (bild, leer):                      # die Bude
        b.rechteck(6, 11, 22, 3, (190, 30, 40))
        for x in range(6, 28, 4):
            b.rechteck(x, 11, 2, 3, WEISS)
        b.rechteck(5, 10, 24, 1, (200, 205, 225))


def extra(bild, f, leer):
    y, dreh, x = 8, 0, 20
    ruck = 0
    for t, d, h in WURF:
        if t <= f < t + d:
            p = (f - t) / d
            y, dreh = 8 - 4 * h * p * (1 - p), p * 2 * math.pi
            ruck = 1 if p < 0.15 else 0
    if f >= LETZTER:
        u = f - LETZTER
        ruck = 1 if u < 5 else 0
        y, dreh = 8 - u * 1.3, u / 4
        if f >= LANDET - 14:
            x, y, dreh = 47, min(5, 5 - (LANDET - f) * 1.0), (LANDET - f) / 4 if f < LANDET else 0
    z, farben = gestalt("opa")
    bild.rechteck(10, 0, 5, 2, WEISS)           # Kochmütze
    bild.rechteck(11, 2, 3, 1, WEISS)
    bild.figur(11, 2, z[:8], {**farben, "j": (235, 240, 250)})
    bild.rechteck(10, 0, 5, 2, WEISS)
    bild.linie(14, 7 - ruck, 16, 9 - ruck * 2, (214, 173, 143))
    bild.rechteck(15, 9 - ruck * 2, 11, 1, (70, 72, 90))  # Pfanne
    if f < LANDET:
        crepe(bild, round(x), round(y), dreh)
    else:                                       # liegt dem Hund auf dem Kopf
        y = 5 - (f // 5 % 2 if f >= 220 else 0)
        for dx in range(-5, 6):
            bild.setze(47 + dx, y, TEIG)
            bild.setze(47 + dx, y + 1, RAND if dx % 3 else TEIG)
        for dx in (-5, -4, 4, 5):
            bild.setze(47 + dx, y + 2, TEIG)


bilder = szene("schneefeld", [
    fig("welpe", P(0, 47, haltung="sitzt", **L), P(LETZTER + 10, 47, haltung="sitzt", **L), P(LANDET, 47, haltung="sitzt", **L), P(220, 47, haltung="hechelt", **L), P(250, 47))],
    [eff("frage", LETZTER + 22, 30, 12, -1), eff("frage", LETZTER + 30, 24, 47, 1), eff("funken", LANDET, 16, 47, 3), eff("ausruf", LANDET + 2, 16, 20, 2), eff("herz", 222, 24, 38, 2)], ende=250, hinten=hinten, extra=extra)
