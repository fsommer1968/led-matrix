"""Zwei Kinder rollen eine Schneekugel durch den Schnee, und der Hund springt hinauf und trippelt obenauf mit wie ein Zirkushund. Die Kugel wird dabei immer größer, bis er nicht mehr mitkommt und kopfüber hinten in den Schnee purzelt."""
import math

from szene import eff, gestalt, szene
from _winterbild import winterhimmel
from _pfad import pfad

NAME = "zirkuskugel"
TITEL = "Der Zirkushund"
MODELL = "Opus 5.5"

RENNT, OBEN, WACKELT, FAELLT, LANDET, SITZT = 30, 54, 138, 160, 172, 196
WEISS, SCHATTEN, SPUR = (245, 248, 255), (150, 170, 220), (150, 170, 215)
HF = gestalt("hund")[1]
# Hund mit eng zusammengestellten Pfoten, wie er auf der Kugel balanciert (zwei Trippelschritte)
BALANCE = [([".........aa..", "a.......baca.", ".aaaaaaaaaaad", "..aaaaaaaaa..", "...aa..aa....", "....a..a....."], HF),
           ([".........aa..", "a.......baca.", ".aaaaaaaaaaad", "..aaaaaaaaa..", "....aa..aa...", ".....a..a...."], HF)]


def kugel(f):
    """Mitte und Halbmesser der Kugel: sie rollt nach rechts und wächst, ab FAELLT bleibt sie liegen."""
    p = min(f, FAELLT) / FAELLT
    return 10 + 32 * p, 2 + 2 * p


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=False, boden=13)


def extra(bild, f, leer):
    cx, r = kugel(f)
    cy = 14 - r
    bild.rechteck(4, 13, max(0, round(cx) - 4), 1, SPUR)          # Spur, wo die Kugel den Schnee aufgesammelt hat
    winkel = (cx - 10) / r                                          # Drehung beim Rollen
    oben = 13                                                       # oberste Zeile der Kugel
    for y in range(round(cy - r) - 1, 14):
        for x in range(round(cx - r) - 1, round(cx + r) + 1):
            dx, dy = x + 0.5 - cx, y + 0.5 - cy
            if dx * dx + dy * dy <= r * r + 0.5:
                bild.setze(x, y, SCHATTEN if dx + dy > r * 0.9 else WEISS)
                oben = min(oben, y)
    bild.setze(cx - 0.5 + (r - 1) * math.sin(winkel), cy - 0.5 - (r - 1) * math.cos(winkel), SCHATTEN)
    # Kinder schieben von links
    links = round(cx - r) - 6
    for i, name in enumerate(("kind_rot", "kind_gelb")):
        x = links - 4 * i
        if f < FAELLT:
            bild.figur(x, 6, *gestalt(name, "geht", (f // 6 + i) % 2))
        else:
            haltung = "jubelt" if f >= LANDET + 4 and (f // 8 + i) % 2 else "steht"
            bild.figur(x, 6, *gestalt(name, haltung))
    # Hund
    if f < RENNT:
        bild.figur(44, 6, *gestalt("hund", "sitzt"), spiegeln=True)
    elif f < OBEN:
        p = (f - RENNT) / (OBEN - RENNT)
        ziel = cx - 6
        if p < 0.6:                                                 # läuft heran
            x, y = 42 + (ziel + 9 - 42) * p / 0.6, 8
        else:                                                       # Satz auf die Kugel
            q = (p - 0.6) / 0.4
            x, y = ziel + 9 - 9 * q, 8 + (oben - 6 - 8) * q - 5 * math.sin(math.pi * q)
        bild.figur(round(x), round(y), *gestalt("hund", "geht", (f // 4) % 2), spiegeln=True)
    elif f < FAELLT:                                                # trippelt immer schneller
        takt = 6 if f < 90 else 4 if f < 120 else 2
        wackeln = 0
        if f >= WACKELT:
            wackeln = round(math.sin((f - WACKELT) * 0.7) * (1 + (f - WACKELT) / 12))
        zeilen, farben = BALANCE[(f // takt) % 2]
        bild.figur(round(cx) - 6 + wackeln, oben - 6, zeilen, farben, spiegeln=True)
    elif f < LANDET:                                                # purzelt kopfüber hinten hinunter
        p = (f - FAELLT) / (LANDET - FAELLT)
        x, y = pfad(f, [(FAELLT, cx - 6, oben - 6), (FAELLT + 4, cx - 1, oben - 7), (LANDET, cx + 7, 9)])
        zeilen, farben = gestalt("hund", liegend=True)
        if p > 0.45:
            zeilen = [z[::-1] for z in reversed(gestalt("hund")[0])]   # auf dem Rücken
        bild.figur(round(x), round(y) if p <= 0.45 else 8, zeilen, farben)
    elif f < SITZT:                                                 # liegt platt im Schnee
        bild.figur(round(cx) + 7, 9, *gestalt("hund", "liegt"), spiegeln=True)
    else:                                                           # sitzt verschneit da
        x = round(cx) + 8
        bild.figur(x, 6, *gestalt("hund", "sitzt"), spiegeln=True)
        for dx, dy in ((1, 0), (2, 0), (3, 0), (5, 3), (6, 3)):
            bild.setze(x + dx, 6 + dy - 1, WEISS)
        if f < SITZT + 16 and f % 4 < 2:                            # schüttelt sich
            for dx, dy in ((-1, 1), (9, 2), (-2, 4), (10, 5)):
                bild.setze(x + dx, 6 + dy, WEISS)


bilder = szene("kammer", [],
    [eff("ausruf", 36, 12, 46, 0), eff("ausruf", WACKELT + 8, 14, 40, 0), eff("stern", LANDET - 2, 14, 54, 7),
     eff("herz", SITZT + 10, 40, 26, 1)],
    ende=240, extra=extra, hinten=hinten)
