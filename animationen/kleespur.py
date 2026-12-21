"""Wo das Glücksschwein durch den Schnee trabt, wächst in jedem Fußabdruck ein Kleeblatt, und der Hase hoppelt hinterher und knabbert eines nach dem anderen auf. Nur das letzte hebt er auf und bringt es dem Schwein, und darüber blüht das Feuerwerk."""
import math

from szene import eff, gestalt, szene
from _pfad import pfad
from _winterbild import winterhimmel
from basis import dimmen

NAME = "kleespur"
TITEL = "Die Kleeblattspur"
MODELL = "Opus 5.6"

SPUR, STIEL = (110, 130, 190), (0, 130, 40)
SCHWEIN = [gestalt("schwein", "geht", k)[0] for k in range(2)]
SCHWEIN_STEHT, SF = gestalt("schwein", "steht")
KLEE, KF = gestalt("kleeblatt")
FRISST = [gestalt("hase", "frisst", k)[0] for k in range(2)]
HOPPELT = [gestalt("hase", "geht", k)[0] for k in range(2)]
SITZT, HF = gestalt("hase", "steht")
PLAETZE = (13, 22, 31, 40)                          # Mitte der Kleeblätter
DA = 66                                             # das Schwein bleibt stehen
SX = 48                                             # linke Kante des Schweins, wenn es steht
# der Hase: Ankunft an jedem Kleeblatt; dort knabbert er (das letzte nicht)
ESSEN = ((84, 100), (108, 124), (132, 148))
ZOEGERT, HERZ, NIMMT, BRINGT, GIBT = 156, 164, 182, 188, 196
BLUMEN = ((14, 46, 4, (255, 60, 170)), (206, 12, 4, (255, 200, 0)), (216, 23, 4, (0, 200, 255)))


def bluete(bild, f, t, x, y, farbe):
    """Ein Kranz aus acht Strahlen, der aufgeht und verglüht."""
    u = f - t
    if -10 <= u < 0:
        bild.setze(x, y + (12 - y) * -u / 10, (255, 255, 255))      # die Rakete steigt auf
    elif 0 <= u < 26:
        c = dimmen(farbe, 1 if u < 16 else 0.5 if u < 21 else 0.25)
        rad = min(4, 1 + u * 0.6)
        for k in range(8):
            w = k * math.pi / 4
            bild.setze(x + rad * math.cos(w), y + rad * math.sin(w), c)
            if u > 4:
                bild.setze(x + (rad - 2) * math.cos(w), y + (rad - 2) * math.sin(w), c)
        if u < 10:
            bild.setze(x, y, (255, 255, 255))


def klee(bild, x, y, spalten=0):
    """Kleeblatt mit Mitte (x, y); die linken Spalten hat der Hase schon abgeknabbert."""
    for dy, z in enumerate(KLEE):
        for dx, c in enumerate(z):
            if c != "." and dx >= spalten:
                bild.setze(x - 2 + dx, y - 2 + dy, KF["x"])


def hinten(bild, f, leer):
    winterhimmel(bild)
    winterhimmel(leer)


def extra(bild, f, leer):
    for t, x, y, farbe in BLUMEN:
        bluete(bild, f, t, x, y, farbe)
    # das Schwein trabt voraus
    sx = round(-16 + (SX + 16) * min(1, f / DA))
    # Fußabdrücke und Klee
    for k, x in enumerate(PLAETZE):
        t = round((x + 6 + 16) * DA / (SX + 16))
        if f < t:
            continue
        bild.rechteck(x - 1, 13, 3, 1, SPUR)
        u = f - t
        biss = 0
        if k < 3:
            an, weg = ESSEN[k]
            biss = 0 if f < an + 2 else min(5, 1 + (f - an - 2) * 5 // (weg - an - 4))
        elif f >= NIMMT:
            biss = 5
        if biss < 5:
            if u < 5:                               # es sprießt
                bild.rechteck(x, 12 - u // 2, 1, 1 + u // 2, STIEL)
            elif u < 9:
                bild.setze(x, 12, STIEL)
                bild.rechteck(x - 1, 9, 3, 3, KF["x"])
            else:
                bild.setze(x, 12, STIEL)
                klee(bild, x, 9, biss)
        elif f < NIMMT:
            bild.setze(x, 12, STIEL)                # nur der Stiel bleibt stehen
    # das Schwein
    froh = f >= GIBT + 4
    if f < DA:
        bild.figur(sx, 4, SCHWEIN[(f // 4) % 2], SF)
    else:
        links = f >= HERZ + 8
        hopst = 1 if froh and (f // 5) % 2 else 0
        bild.figur(SX if not links else SX + 1, 4 - hopst, SCHWEIN_STEHT, SF, spiegeln=links)
    # der Hase
    halt = [(64, -10, 12)]
    for x, (an, weg) in zip(PLAETZE, ESSEN):
        halt += [(an, x - 11, 12), (weg, x - 9, 12)]
    halt += [(ZOEGERT, PLAETZE[3] - 11, 12), (BRINGT, PLAETZE[3] - 11, 12), (GIBT, PLAETZE[3] - 9, 12), (240, PLAETZE[3] - 9, 12)]
    if f >= 64:
        hx = round(pfad(f, halt)[0])
        isst = any(an <= f < weg for an, weg in ESSEN)
        laeuft = pfad(f, halt)[0] != pfad(f + 1, halt)[0]
        if isst:                                    # beim Knabbern rückt er nach
            bild.figur(hx, 5, FRISST[(f // 3) % 2], HF)
        elif laeuft and f < ZOEGERT:
            form = HOPPELT[(f // 4) % 2]
            bild.figur(hx - 1, 13 - len(form) - (1 if (f // 4) % 2 else 0), form, HF)
        else:
            hopst = 1 if froh and (f // 5) % 2 == 0 else 0
            bild.figur(hx, 5 - hopst, SITZT, HF)
    # das letzte Kleeblatt wandert zum Schwein
    if f >= NIMMT:
        x, y = pfad(f, [(NIMMT, 40, 9), (NIMMT + 5, 39, 8), (BRINGT, 39, 8), (GIBT, 45, 8)])
        klee(bild, round(x), round(y) - (1 if froh and (f // 5) % 2 else 0))


bilder = szene("kammer", [],
    [eff("herz", HERZ, 20, 38, 3), eff("herz", GIBT + 6, 34, 41, 3)],
    ende=240, hinten=hinten, extra=extra)
