"""Drei Otter sausen hintereinander wie ein kleiner Zug den verschneiten Hang hinab, doch der letzte bleibt in einem Schneebuckel stecken. Die beiden anderen kommen zurück, springen über ihn hinweg, schieben ihn von hinten an, und als Zug rutschen alle drei davon."""
import math

from szene import P, R, L, eff, fig, gestalt, szene

NAME = "otterzug"
TITEL = "Otterzug"
MODELL = "Opus 5.5"

HIMMEL, SCHNEE, KANTE = (110, 160, 220), (200, 215, 240), (240, 245, 255)
OF = {"a": (74, 40, 11), "b": (0, 0, 0), "c": (235, 205, 160), "d": (30, 12, 2)}
RUTSCHT = [".........aa..", "...aaaaaabaa.", "ddaaaaaaaaccb", "..dcccccccc.."]
GEHT = ([".........aa..", "...aaaaaabaa.", "ddaaaaaaaaccb", "..d.d...d.d.."],
        [".........aa..", "...aaaaaabaa.", "ddaaaaaaaaccb", "...d.d...d.d."])
STECK, ZURUECK, SPRUNG_A, SPRUNG_B, SCHIEB, LOS = 40, 80, 120, 134, 152, 186
SX, AX, BX = 26, 13, 0                              # Stecken und Schieben: linke Kanten


def boden(x):
    """Oberste Schneezeile des Hangs: links oben, rechts unten."""
    return 6 + max(0, min(63, x)) // 8


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, HIMMEL)
        for x in range(64):
            b.rechteck(x, boden(x), 1, 16, SCHNEE)
            b.setze(x, boden(x), KANTE)


def otter(bild, x0, zeilen, links=False, hoch=0):
    """Zeichnet einen Otter, der sich an den Hang schmiegt (jede Spalte auf ihrem Boden)."""
    breit = len(zeilen[0])
    for dx in range(breit):
        x = x0 + dx
        unten = boden(x) - 1 - hoch
        for dy, z in enumerate(zeilen):
            c = z[breit - 1 - dx] if links else z[dx]
            if c != ".":
                bild.setze(x, unten - (len(zeilen) - 1 - dy), OF[c])


def buckel(bild, f):
    if f < LOS:
        for dx, h in ((0, 2), (1, 3), (2, 3), (3, 2), (4, 1)):
            x = SX + 12 + dx
            bild.rechteck(x, boden(x) - h, 1, h, SCHNEE)
            bild.setze(x, boden(x) - h, KANTE)
    elif f < LOS + 14:                              # der Buckel zerstiebt
        r = 1 + (f - LOS) // 2
        for k in range(6):
            bild.setze(SX + 14 + r * math.cos(k + 0.3), boden(SX + 14) - 3 - r * abs(math.sin(k + 0.3)), KANTE)


def extra(bild, f, leer):
    if f < STECK + 30:                              # die ersten beiden sausen weiter und hinaus
        vorne = -2 + 1.4 * f + (0.02 * (f - STECK) ** 2 if f > STECK else 0)
        for i in range(2):
            x = round(vorne - 13 * i)
            if x < 64:
                otter(bild, x, RUTSCHT)
    if f < STECK:
        otter(bild, round(-2 + 1.4 * f - 26), RUTSCHT)
    elif f < LOS:
        ruck = 1 if (STECK <= f < ZURUECK and (f // 4) % 2) or (SCHIEB <= f and (f - SCHIEB) % 12 < 5) else 0
        otter(bild, SX + ruck, RUTSCHT)
    for name, x_ziel, t_sprung in (("a", AX, SPRUNG_A), ("b", BX, SPRUNG_B)):
        if ZURUECK <= f < t_sprung:                 # kommen den Hang herauf zurück
            start = 46 if name == "a" else 59
            x = round(66 + (start - 66) * min(1, (f - ZURUECK) / 36))
            otter(bild, x, GEHT[(f // 5) % 2] if x != start else GEHT[0], links=True)
        elif t_sprung <= f < t_sprung + 14:         # Satz über den Steckengebliebenen hinweg
            start = 46 if name == "a" else 59
            p = (f - t_sprung) / 14
            otter(bild, round(start + (x_ziel - start) * p), GEHT[0], links=True, hoch=round(8 * math.sin(math.pi * p)))
        elif t_sprung + 14 <= f < LOS:              # schieben im Takt
            schub = 1 if f >= SCHIEB and (f - SCHIEB) % 12 < 5 else 0
            otter(bild, x_ziel + schub, GEHT[0])
    if f >= LOS:                                    # alle drei als Zug davon
        u = f - LOS
        for x0 in (SX, AX, BX):
            x = round(x0 + 1 + 0.035 * u * u + 0.3 * u)
            if x < 64:
                otter(bild, x, RUTSCHT)
    buckel(bild, f)


bilder = szene("kammer", [],
    [eff("frage", STECK + 12, 26, SX + 8, 0), eff("ausruf", ZURUECK + 20, 12, 50, 0), eff("herz", LOS + 10, 24, 30, 0)],
    ende=240, extra=extra, hinten=hinten)
