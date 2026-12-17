"""Um Mitternacht will der Zauberer einen Hasen aus seinem Zylinder zaubern, doch stattdessen zischt eine Rakete heraus und platzt hoch oben am Himmel. Erst danach hüpft der Hase aus dem Hut, setzt sich neben ihn und schaut mit ihm zusammen dem Feuerwerk zu."""
import math

from basis import WEISS
from szene import blume, eff, gestalt, szene
from _winterbild import winterhimmel

NAME = "zylinderzauber"
TITEL = "Der falsche Trick"
MODELL = "Opus 5.5"

ZAUBERER = gestalt("zauberer")
ZX = 7                                              # linke Kante des Zauberers
TUCH, BEIN = (150, 0, 20), (110, 110, 125)
KREMPE, HUT, BAND = (120, 120, 140), (55, 55, 75), (200, 0, 30)
STAB, SPITZE = (170, 170, 185), WEISS
HF = {"a": (110, 110, 125), "b": (255, 255, 255), "c": (0, 0, 0), "r": (255, 120, 170)}
HASE = ["a.a.", "b.b.", "bbb.", "bcbr", "bbbb", "bb.b"]           # kleiner Schneehase, sitzt aufrecht
ZAUBERT, WACKELT, ZISCH, KNALL, OHREN, SPRUNG, SITZT = 24, 50, 66, 82, 118, 140, 156
RAKETEN = [(176, 50, 3, (0, 220, 90), 4), (196, 38, 2, (255, 210, 0), 4), (216, 55, 4, (0, 200, 255), 4)]


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=True, boden=13)
        b.rechteck(21, 10, 11, 1, TUCH)            # Tischchen mit rotem Tuch
        b.rechteck(21, 11, 11, 1, TUCH)
        b.rechteck(23, 12, 1, 2, BEIN)
        b.rechteck(29, 12, 1, 2, BEIN)


def zylinder(bild, f):
    """Umgedrehter Zylinder auf dem Tisch, Öffnung oben."""
    dx = (f // 2) % 2 if WACKELT <= f < ZISCH else 0
    bild.rechteck(24 + dx, 6, 5, 4, HUT)
    bild.rechteck(24 + dx, 7, 5, 1, BAND)
    bild.rechteck(23 + dx, 5, 7, 1, KREMPE)


def extra(bild, f, leer):
    zurueck = 1 if ZISCH + 2 <= f < ZISCH + 14 else 0
    bild.figur(ZX - zurueck, 3, *ZAUBERER)
    # Zauberstab: schwingt beim Zaubern, zeigt danach auf den Hut
    if ZAUBERT <= f < ZISCH:
        tip = (21, 4) if (f // 5) % 2 else (21, 6)
    else:
        tip = (20, 6)
    bild.linie(ZX + 9 - zurueck, 8, tip[0] - zurueck, tip[1], STAB)
    bild.setze(tip[0] - zurueck, tip[1], SPITZE)
    if ZAUBERT + 10 <= f < ZISCH:                   # Zauberfunken über dem Hut
        for k in range(4):
            if (f // 3 + k) % 2:
                bild.setze(24 + (k * 3 + f // 6) % 6, 2 + (k * 5) % 3, (255, 230, 120) if k % 2 else WEISS)
    # Hase: erst die Ohren, dann der Sprung aus dem Hut
    if OHREN <= f < SPRUNG:
        hoch = min(3, 1 + (f - OHREN) // 5)
        if f >= OHREN + 14 and (f // 6) % 2:      # schaut sich um
            hoch = 4
        bild.figur(25, 5 - hoch, HASE[:hoch], HF)
    elif SPRUNG <= f < SITZT:
        p = (f - SPRUNG) / (SITZT - SPRUNG)
        bild.figur(round(25 + 10 * p), round(3 + 5 * p - 6 * math.sin(math.pi * p)), HASE, HF)
    elif f >= SITZT:
        bild.figur(35, 8 - (1 if f >= 200 and (f // 8) % 2 else 0), HASE, HF)
    zylinder(bild, f)
    u = f - ZISCH
    if 0 <= u < KNALL - ZISCH:                      # Rakete zischt heraus und steigt schräg auf
        p = u / (KNALL - ZISCH)
        x, y = round(26 + 18 * p), round(4 - 4 * p)
        bild.rechteck(x, y, 1, 2, (255, 40, 40))
        for k in range(1, 4):
            if (f + k) % 3:
                bild.setze(x - k, y + 2 + k // 2, (255, 200 - 40 * k, 0))
    if f >= KNALL:
        blume(bild, f, KNALL - 2, 46, 3, (255, 0, 160), 5)
        blume(bild, f, KNALL + 4, 56, 4, (255, 210, 0), 3)
    for t, x, y, farbe, r in RAKETEN:               # danach geht das Feuerwerk weiter
        v = f - t + 10
        if 0 <= v < 10:
            bild.setze(x, round(12 - (12 - y) * v / 10), (255, 220, 140))
        if f >= t:
            blume(bild, f, t - 2, x, y, farbe, r)


bilder = szene("kammer", [],
    [eff("ausruf", ZISCH + 2, 14, ZX + 4, 0), eff("frage", 100, 16, ZX + 4, 0), eff("ausruf", OHREN + 6, 12, ZX + 4, 0),
     eff("herz", 206, 30, 29, 1)],
    ende=240, hinten=hinten, extra=extra)
