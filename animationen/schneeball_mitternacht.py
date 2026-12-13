"""Um Mitternacht zünden die Kinder keine Raketen, sondern werfen Schneebälle hoch in den Nachthimmel. Oben zerplatzen sie wie Feuerwerk, und dann rieselt es überall leise Schnee."""
import math

from szene import P, R, L, eff, fig, szene
from _winterbild import winterhimmel

NAME = "schneeball_mitternacht"
TITEL = "Schneefeuerwerk"
MODELL = "Opus 5.5"

WEISS, BLAU = (240, 245, 255), (150, 190, 255)
WURF = ((60, 12, 30), (75, 50, 24), (120, 14, 20), (130, 48, 34))   # (Bild, x, Platzhöhe)
STEIG = 16


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=True, boden=13)


def extra(bild, f, leer):
    for t, x, _ in WURF:
        u = f - t
        if 0 <= u < STEIG:                              # Ball steigt
            bild.rechteck(x, round(8 - u * 6 / STEIG), 2, 2, WEISS)
        elif STEIG <= u < STEIG + 24:                   # platzt als weiße Blume
            v = u - STEIG
            r = min(5, 1 + v * 0.45)
            farbe = WEISS if v < 12 else BLAU if v < 18 else (60, 80, 120)
            for k in range(8):
                w = k * math.pi / 4
                bild.setze(x + 1 + r * math.cos(w), 2 + r * 0.7 * math.sin(w), farbe)
    if f >= 90:                                         # danach rieselt Schnee
        for k in range(14):
            s = 90 + k * 9
            if f < s:
                continue
            u = (f - s) % 60
            bild.setze((k * 23 + 5) % 64 + (u // 10) % 2, u * 13 // 60, WEISS if k % 3 else BLAU)


bilder = szene("kammer", [
    fig("knirps_rot", P(0, 12, **R), P(50, 12, **R), P(52, 12, haltung="ausholen", **R), P(58, 12, haltung="wurf", **R),
        P(66, 12, **R), P(115, 12, haltung="ausholen", **R), P(120, 12, haltung="wurf", **R), P(130, 12, **R), P(175, 12, haltung="jubelt", **R), P(240, 12, haltung="jubelt", **R)),
    fig("knirps_pink", P(0, 52, **L), P(70, 52, **L), P(72, 52, haltung="ausholen", **L), P(78, 52, haltung="wurf", **L),
        P(86, 52, **L), P(125, 52, haltung="ausholen", **L), P(130, 52, haltung="wurf", **L), P(140, 52, **L), P(175, 52, haltung="jubelt", **L), P(240, 52, haltung="jubelt", **L))],
    [eff("frage", 15, 25, 32, 2), eff("herz", 185, 40, 32, 6)],
    ende=240, hinten=hinten, extra=extra)
