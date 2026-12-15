"""Der Nikolaus legt in der Nacht ein Geschenk in den Stiefel vor der Haustür, und kaum ist er fort, schnappt sich der Hund den Stiefel und trägt ihn davon. Das Kind kommt heraus und findet nur den leeren Platz, doch da bringt der Hund den Stiefel stolz zurück und legt ihn ihm vor die Füße."""
from szene import P, R, L, eff, fig, gestalt, szene
from _winterbild import winterhimmel
from _pfad import pfad

NAME = "stiefelbote"
TITEL = "Der Stiefelbote"
MODELL = "Opus 5.5"

TUER, RAHMEN, KNAUF = (45, 18, 4), (110, 110, 120), (255, 200, 0)
STIEFEL = ["ww..", "rr..", "rr..", "rrrr", "rrrr"]
SF = {"w": (255, 255, 255), "r": (210, 0, 20), "y": (255, 210, 0)}
FUELLT, GEPACKT, KIND, ZURUECK, AB = 76, 150, 166, 210, 216
# Weg des Hundes: (Bild, linke Kante, Blick links?)
HUND = [(0, 80), (128, 80), (GEPACKT, 13), (154, 13), (170, 70), (194, 70), (ZURUECK, 22), (240, 22)]


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=True, boden=13)
        b.rechteck(0, 1, 11, 12, (40, 40, 70))           # Hauswand
        b.rechteck(3, 4, 6, 9, RAHMEN)
        b.rechteck(4, 5, 4, 8, TUER)
        b.setze(7, 9, KNAUF)
        b.rechteck(0, 0, 12, 1, (150, 20, 20))           # Dachkante


def stiefel(bild, x, y, voll):
    bild.figur(x, y, STIEFEL, SF)
    if voll:
        bild.setze(x + 2, y - 1, SF["y"])
        bild.setze(x + 3, y, SF["y"])


def extra(bild, f, leer):
    voll = f >= FUELLT + 6
    if FUELLT <= f < FUELLT + 6:                        # Geschenk fällt in den Stiefel
        bild.rechteck(15, 6 + (f - FUELLT), 2, 2, SF["y"])
    hx = round(pfad(f, [(t, x, 0) for t, x in HUND])[0])
    links = f < 154 or 194 <= f < AB
    if f >= AB:
        zeilen, farben = gestalt("hund", "sitzt")
        bild.figur(hx + 1, 6, zeilen, farben, spiegeln=True)
    else:
        laeuft = (128 <= f < GEPACKT) or (154 <= f < 170) or (194 <= f < ZURUECK)
        zeilen, farben = gestalt("hund", "geht", (f // 4) % 2 if laeuft else 0)
        bild.figur(hx, 8, zeilen, farben, spiegeln=links)
    if f < GEPACKT:
        stiefel(bild, 12, 9, voll)
    elif f < AB:                                        # im Maul
        mx = hx - 3 if links else hx + 12
        stiefel(bild, mx, 8, voll)
    else:
        stiefel(bild, 17, 9, voll)


bilder = szene("kammer", [
    fig("nikolaus", P(0, 72, **L), P(56, 22, **L), P(96, 22, **L), P(98, 22, **R), P(126, 72, **R), P(240, 72, **R)),
    fig("kind_rot", P(0, 6, y=24, **R), P(KIND - 1, 6, y=24, **R), P(KIND, 6, **R), P(KIND + 8, 12, **R),
        P(AB + 4, 12, **R), P(AB + 6, 12, haltung="jubelt", **R), P(240, 12, haltung="jubelt", **R))],
    [eff("frage", KIND + 14, 24, 12, 0), eff("herz", AB + 10, 40, 14, 0), eff("ausruf", GEPACKT - 2, 12, 20, 0)],
    ende=240, hinten=hinten, extra=extra)
