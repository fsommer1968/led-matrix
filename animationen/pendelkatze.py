"""Die Katze sitzt vor der alten Standuhr und tatzt immer wieder nach dem goldenen Pendel, das hinter dem Glas hin und her schwingt. Um Mitternacht schlägt die Uhr plötzlich laut los, und die Katze macht vor Schreck einen Buckelsprung quer durchs Zimmer bis hinauf aufs Sofa."""
import math

from szene import eff, gestalt, szene
from _silvesterbild import rakete

NAME = "pendelkatze"
TITEL = "Schreck um Mitternacht"
MODELL = "Opus 5.5"

HOLZ, LEISTE, ZIFFER, ZEIGER = (90, 42, 10), (200, 150, 40), (235, 225, 190), (30, 20, 10)
GLAS, GOLD = (12, 8, 24), (255, 190, 0)
FENSTER = (25, 2, 13, 7)                            # x, y, Breite, Höhe des Fensters
SOFA, POLSTER, LEHNE = (20, 80, 170), (50, 120, 210), (10, 55, 130)
PX, PY = 8, 7                                       # Aufhängung des Pendels
SCHLAEGT, SPRUNG, LANDET, SITZT = 112, 116, 136, 158
SITZEN, TATZE = gestalt("kater", "sitzt"), gestalt("kater", "tatze")
BUCKEL = gestalt("kater", "buckel")


def uhr(b):
    """Standuhr, x 3–13: Krone, Zifferblatt, Kasten mit Pendelfenster und Sockel."""
    b.rechteck(5, 0, 7, 1, LEISTE)
    b.rechteck(4, 1, 9, 6, HOLZ)
    b.rechteck(7, 1, 3, 5, ZIFFER)
    b.rechteck(6, 2, 5, 3, ZIFFER)
    b.rechteck(4, 6, 9, 1, LEISTE)
    b.rechteck(4, 7, 9, 5, HOLZ)
    b.rechteck(6, 7, 5, 5, GLAS)
    b.rechteck(3, 12, 11, 2, HOLZ)
    b.rechteck(3, 12, 11, 1, LEISTE)


def sofa(b):
    b.rechteck(44, 4, 16, 5, LEHNE)                 # Rückenlehne
    b.rechteck(42, 9, 20, 2, POLSTER)               # Sitzpolster
    b.rechteck(42, 11, 20, 2, SOFA)
    b.rechteck(41, 7, 3, 6, SOFA)                   # Armlehnen
    b.rechteck(60, 7, 3, 6, SOFA)
    b.rechteck(42, 13, 1, 1, (60, 30, 6))
    b.rechteck(60, 13, 1, 1, (60, 30, 6))


def hinten(bild, f, leer):
    for b in (bild, leer):
        uhr(b)
        sofa(b)
        x, y, w, h = FENSTER
        b.rechteck(x - 1, y - 1, w + 2, h + 2, (110, 72, 40))
        b.rechteck(x, y, w, h, (4, 6, 30))
        b.rechteck(x + w // 2, y, 1, h, (110, 72, 40))


def zeiger(bild, f):
    """Der große Zeiger rückt auf die Zwölf; der kleine steht schon fast oben."""
    bild.setze(8, 3, ZEIGER)
    bild.setze(8, 2, ZEIGER)
    if f < 50:
        bild.rechteck(6, 3, 2, 1, ZEIGER)
    elif f < 96:
        bild.setze(7, 2, ZEIGER)
        bild.setze(7, 1, ZEIGER)
    else:
        bild.setze(8, 1, ZEIGER)


def pendel(f):
    """Linke Spalte des Pendelgewichts (6 bis 9)."""
    return round(7.5 + 1.5 * math.sin(2 * math.pi * f / 32))


def extra(bild, f, leer):
    zeiger(bild, f)
    xp = pendel(f)
    for k in range(1, 4):                           # Pendelstange
        bild.setze(round(PX + (xp + 0.5 - PX) * k / 4), PY + k - 1, GOLD)
    bild.rechteck(xp, 10, 2, 2, GOLD)
    u = f - SCHLAEGT
    if 0 <= u < 64 and u % 10 < 5:                  # die Uhr schlägt: Klang zu beiden Seiten
        for dy in (1, 2, 3):
            bild.setze(15 if dy == 2 else 14, dy + 1, (255, 230, 120))
            bild.setze(1 if dy == 2 else 2, dy + 1, (255, 230, 120))
        if u % 10 < 2:
            bild.rechteck(7, 1, 3, 1, (255, 255, 230))
    for k, t in enumerate(range(SCHLAEGT + 6, 232, 16)):  # draußen geht das Feuerwerk los
        rakete(bild, f, t, 27 + (k * 5) % 9, ((255, 0, 160), (0, 200, 255), (255, 220, 0), (120, 255, 80))[k % 4],
               2 + k % 2, FENSTER)
    if f < SPRUNG:                                  # vor der Uhr: schaut zu und tatzt nach dem Pendel
        tatzt = 26 <= f < SCHLAEGT - 6 and xp == 9
        if f >= SCHLAEGT:
            bild.figur(12, 5, *BUCKEL, spiegeln=True)
        elif tatzt:
            bild.figur(11, 7, *TATZE, spiegeln=True)
        else:
            bild.figur(13, 7, *SITZEN, spiegeln=True)
    elif f < LANDET:                                # Buckelsprung quer durchs Zimmer
        p = (f - SPRUNG) / (LANDET - SPRUNG)
        bild.figur(round(13 + 35 * p), round(6 - 2 * p - 5 * math.sin(math.pi * p)), *BUCKEL)
    elif f < SITZT:                                 # oben auf dem Sofa, noch mit gesträubtem Buckel
        zittert = (f // 2) % 2 if f < LANDET + 10 else 0
        bild.figur(48 + zittert, 2, *BUCKEL, spiegeln=f >= LANDET + 12)
    else:
        bild.figur(50, 2, *SITZEN, spiegeln=True)


bilder = szene("kammer", [],
    [eff("ausruf", SCHLAEGT + 1, 6, 18, 0)],
    ende=240, hinten=hinten, extra=extra)
