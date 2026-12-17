"""Das Kind stellt sich neben den Schneemann und bleibt so lange still stehen, bis es im Schneefall ganz weiß eingeschneit ist. Der Opa hält es für einen zweiten Schneemann und legt ihm liebevoll seinen Schal um, doch da läuft der falsche Schneemann auf einmal davon."""
import random

from szene import eff, gestalt, szene
from _winterbild import winterhimmel
from _pfad import pfad

NAME = "falscher_schneemann"
TITEL = "Der falsche Schneemann"
MODELL = "Opus 5.5"

SM = 40                                             # linke Kante des echten Schneemanns
KX = 31                                             # linke Kante des Kindes (eingeschneit)
FLOCKE, WEISS, SCHAL = (230, 235, 255), (255, 255, 255), (0, 200, 60)
EIN, DICHT = 18, 112                                # das Kind schneit nach und nach ein
OPA_KOMMT, OPA_DA, SCHAL_UM, WACH, RENNT = 124, 168, 178, 194, 200
KIND = gestalt("schneekind")
VOLL = gestalt("schneekind", "verschneit")
FARBEN = dict(KIND[1], d=WEISS)                     # eingeschneit: auch der eigene Schal ist weiß
OPA = (["kkk"] + gestalt("opa")[0], dict(gestalt("opa")[1], k=(0, 100, 50)))
# Reihenfolge, in der Schnee auf dem Kind liegen bleibt: oben zuerst, etwas durcheinander
_r = random.Random(4)
ZELLEN = sorted(((x, y) for y, z in enumerate(VOLL[0]) for x, c in enumerate(z) if c != "."),
                key=lambda p: p[1] + _r.random() * 4)


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=True, boden=13)


def flocken(bild, f):
    if not 0 <= f < DICHT + 20:
        return
    for k in range(9):
        if f >= DICHT and k >= 9 - (f - DICHT) // 2:   # der Schneefall hört auf
            continue
        x = (k * 23 + 5 + (f // 12 + k) % 3) % 64
        y = (f // 3 + k * 7) % 13
        bild.setze(x, y, FLOCKE)


def eingeschneit(bild, f):
    """Kind, auf dem immer mehr Schnee liegen bleibt."""
    q = min(1, max(0, (f - EIN) / (DICHT - EIN)))
    bild.figur(KX + 1, 5, *KIND)
    zeilen, farben = VOLL[0], dict(VOLL[1], d=WEISS)
    for x, y in ZELLEN[:round(q * len(ZELLEN))]:
        bild.setze(KX + x, 5 + y, farben[zeilen[y][x]])


def extra(bild, f, leer):
    flocken(bild, f)
    mit_schal = dict(VOLL[1], d=SCHAL)
    if f < RENNT:
        if f < DICHT:
            eingeschneit(bild, f)
        else:
            wach = WACH <= f and (f // 4) % 2 == 0
            zeilen = gestalt("schneekind", "verschneit", 1 if wach else 0)[0]
            bild.figur(KX, 5, zeilen, mit_schal if f >= SCHAL_UM + 6 else dict(VOLL[1], d=WEISS))
    elif f < RENNT + 34:                                # läuft hinter dem Opa vorbei davon
        x = round(KX - (f - RENNT) * 1.2)
        zeilen = gestalt("schneekind", "verschneit_geht", (f // 3) % 2)[0]
        bild.figur(x, 5 - (f // 3) % 2, zeilen, mit_schal, spiegeln=True)
        for k in range(3):                              # Schnee fällt von ihm ab
            u = f - RENNT - 4 * k
            if 0 <= u < 10:
                bild.setze(KX + 3 - 5 * k, 9 + u // 2, WEISS)
    bild.figur(SM, 2, *gestalt("schneemann"), spiegeln=True)
    if OPA_KOMMT <= f:
        ox = round(pfad(f, [(OPA_KOMMT, -4, 0), (OPA_DA, 26, 0), (SCHAL_UM + 8, 26, 0), (SCHAL_UM + 14, 23, 0),
                            (240, 23, 0)])[0])
        geht = OPA_KOMMT <= f < OPA_DA or SCHAL_UM + 8 <= f < SCHAL_UM + 14
        zeilen, farben = OPA
        if geht and (f // 5) % 2:
            zeilen = zeilen[:8] + ["b.b", ".b.", ".b."]
        bild.figur(ox, 3, zeilen, farben, spiegeln=RENNT + 4 <= f < RENNT + 26)   # schaut ihm nach
        if f < SCHAL_UM:                                # Schal hängt über dem Arm
            bild.rechteck(ox + 3, 8, 1, 3, SCHAL)
        elif f < SCHAL_UM + 6:                          # und wandert um den Hals des Schneemanns
            p = (f - SCHAL_UM) / 6
            bild.rechteck(round(ox + 3 + (KX + 1 - ox - 3) * p), round(8 + p), 5 if p > 0.5 else 1,
                          1 if p > 0.5 else 3, SCHAL)


bilder = szene("kammer", [],
    [eff("frage", OPA_DA + 2, 10, 30, 0), eff("herz", SCHAL_UM + 8, 16, 20, 3),
     eff("ausruf", RENNT + 4, 18, 27, 0), eff("frage", RENNT + 28, 18, 28, 0)],
    ende=240, hinten=hinten, extra=extra)
