"""Der Schnee schmilzt, und das Schneeglöckchen läutet den Frühling ein. Nur der Schneemann fragt sich, warum er immer kleiner wird."""
import math

from basis import GELB, ROT, WEISS
from szene import L, P, R, eff, fig, gestalt, szene, zwischen

NAME = "schneegloeckchen"
TITEL = "Das Schneeglöckchen"
MODELL = "Opus 5.5"

LAEUTET = 112
GRUEN = (0, 160, 60)


def hinten(bild, f, leer):
    for b in (bild, leer):                      # die Wiese darunter
        b.rechteck(0, 14, 64, 2, (20, 70, 25))
        b.rechteck(0, 14, 64, 1, (40, 120, 40))
    weg = zwischen(f, 60, 220, 0, 1)            # der Schnee zieht sich zurück
    for x in range(64):
        if abs(x - 24) > weg * 44 - (x * 7 % 5):
            bild.rechteck(x, 14, 1, 2, (200, 210, 240))
            bild.setze(x, 14, WEISS)
    sx = 57
    hoch = round(zwischen(f, 60, 120, -5, 2))
    bild.kreis(sx, hoch, 3, (255, 210, 0))


def extra(bild, f, leer):
    lang = round(zwischen(f, 24, 100, 0, 11))   # der Stängel
    for k in range(lang):
        bild.setze(24, 13 - k, GRUEN)
        if 2 <= k < 7:
            bild.setze(24 - (k - 1) // 2 - 1, 14 - k, (0, 125, 50))
            if lang > 5:
                bild.setze(24 + (k - 1) // 2 + 1, 14 - k, (0, 125, 50))
    if f >= 96:
        oben = 13 - lang
        bild.rechteck(25, oben, 3, 1, GRUEN)
        bild.setze(28, oben + 1, GRUEN)
        dx = round(1.4 * math.sin(f / 4)) if f >= LAEUTET else 0
        # die Glocke
        bild.rechteck(27 + dx // 2, oben + 2, 3, 1, (120, 220, 120))
        bild.rechteck(27 + dx, oben + 3, 3, 1, WEISS)
        bild.rechteck(26 + dx, oben + 4, 5, 2, WEISS)
        bild.setze(26 + dx, oben + 6, WEISS)
        bild.setze(28 + dx, oben + 6, GELB)
        bild.setze(30 + dx, oben + 6, WEISS)
    # der Schneemann schmilzt
    z, farben = gestalt("schneemann")
    weg = round(zwischen(f, 120, 232, 0, len(z) - 5))
    kopf, rumpf = z[:5], z[5:]
    rumpf = rumpf[:len(rumpf) - weg] if len(rumpf) > weg else []
    teile = kopf + rumpf
    bild.figur(43, 14 - len(teile), teile, farben)
    if weg:
        bild.rechteck(43 - weg // 2, 14, 7 + weg, 1, (90, 160, 240))


bilder = szene("himmel", [
    fig("rotkehlchen", P(130, -8, y=3, haltung="fliegt", **R), P(152, 12, y=13, haltung="fliegt", **R), P(154, 12, y=13, **R), P(178, 12, y=13, bewegung="huepfen", **R), P(250, 12, y=13))],
    [eff("note", LAEUTET + 4, 26, 34, 3), eff("note", LAEUTET + 36, 26, 18, 2), eff("note", LAEUTET + 64, 26, 34, 3), eff("frage", 180, 24, 50, 0), eff("frage", 214, 22, 50, 2)], ende=250, hinten=hinten, extra=extra)
