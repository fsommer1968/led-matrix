"""Die Maus rodelt den Hügel hinunter, und der Elefant hebt sie mit dem Rüssel immer wieder hinauf. Da will er auch einmal, er springt oben auf den Hügel und saust los, und beim großen Plumps fliegt die Maus hoch in die Luft und landet auf seinem Kopf."""
import math

from szene import eff, szene
from _buehne import huepft, weich
from _figurinen import bogen
from _form import mal, strich
from _gestalten import maus
from _stell import zu

NAME = "ruessellift"
TITEL = "Der Rüssellift"
MODELL = "Opus 5.6"

HIMMEL, SCHNEE, SCHATTEN = (30, 48, 140), (236, 242, 255), (166, 186, 238)
FF = {"b": (150, 166, 212), "e": (236, 160, 190), "k": (20, 16, 40), "d": (104, 118, 172), "z": (250, 250, 240)}
# der Elefant schaut nach rechts, der Rüssel wird eigens gezeichnet
STEHT = [".....bbbbbbb.....", "...bbbbbbbbbbbbb.", ".bbbbbbbbbbbbbbbb", "bbbbbbbbeeeebbkbb", "bbbbbbbbeeeebbbbb", "bbbbbbbbeeeebbbbb", "bbbbbbbbbeebbbbzz", "dbbbbbbbbbbbbbbz.", "dbbbbbbbbbbbbb...", ".bbbb..bbbb......", ".bbbb..bbbb......", ".dddd..dddd......"]
RUTSCHT = [".....bbbbbbb.....", "...bbbbbbbbbbbbb.", ".bbbbbbbbbbbbbbbb", "bbbbbbbbeeeebbkbb", "dbbbbbbbeeeebbbbb", ".bbbbbbbbeebbbbzz", "..dddbbbbbbbddd.."]
OBEN, KANTE, ENDEX = 7, 25, 57                          # Kuppe des Hügels, linke Wand, Auslauf
RUNDE, HEBT, SETZT, SAUST, UNTEN = 74, 8, 24, 30, 50    # Zeiten einer Rodelfahrt der Maus
WILL, SPRUNG, LOS, KRACH, ENDE = 134, 146, 172, 194, 252


def hang(x):
    """Schneezeile des Hügels in Spalte x."""
    if x < KANTE:
        return 14
    if x < KANTE + 8:
        return OBEN
    p = min(1, (x - KANTE - 8) / (ENDEX - KANTE - 8))
    return OBEN + (14 - OBEN) * p * p * (3 - 2 * p)


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, HIMMEL)
        for x in range(KANTE, 64):
            y = round(hang(x))
            b.rechteck(x, y, 1, 14 - y, SCHNEE)
        b.rechteck(KANTE, OBEN + 1, 1, 6, SCHATTEN)
        b.rechteck(0, 14, 64, 1, SCHNEE)
        b.rechteck(0, 15, 64, 1, SCHATTEN)
        for x, y in ((40, 2), (61, 4), (24, 1)):
            b.setze(x, y, (150, 165, 230))


def schlitten(bild, x, y):
    x, y = round(x), round(y)
    bild.rechteck(x - 4, y, 8, 1, (235, 50, 70))
    bild.setze(x + 4, y - 1, (235, 50, 70))


def maus_ort(f):
    """(x, y, links, auf dem Schlitten?, wird gehoben?) der Maus in ihren zwei Runden."""
    n, u = min(1, f // RUNDE), f - min(1, f // RUNDE) * RUNDE
    if u < HEBT:
        return 21, 13, False, True, False
    if u < SETZT:
        p = weich(u, HEBT, SETZT)
        return 21 + 8 * weich(u, HEBT + 6, SETZT), 13 - 9 * weich(u, HEBT, SETZT - 5) + 2 * weich(u, SETZT - 4, SETZT), False, True, True
    if u < SAUST:
        return 29, 6, False, True, False
    if u < UNTEN:
        p = ((u - SAUST) / (UNTEN - SAUST)) ** 1.5
        x = 29 + 29 * p
        return x, hang(x) - 1, False, True, False
    if n == 0 and u < RUNDE:                            # vorn herum zurück zum Lift
        p = weich(u, UNTEN + 4, RUNDE - 2)
        return 58 - 37 * p, 13 + 2 * math.sin(math.pi * min(1, p * 1.0)) * (0 < p < 1), 0 < p < 1, True, False
    return 58, 13 - huepft(u, 2, 7), True, False, False


def ruessel(bild, punkte):
    strich(bild, punkte, FF["b"], 2)
    x, y = punkte[-1]
    bild.rechteck(round(x), round(y), 2, 2, FF["d"])


def extra(bild, f, leer):
    # der Elefant
    ex, ey, z = 9, 13, STEHT
    if WILL <= f < SPRUNG:
        ey -= huepft(f - WILL, 1, 6)
    elif SPRUNG <= f < SPRUNG + 16:
        p = (f - SPRUNG) / 16
        ex, ey = bogen(p, 9, 13, KANTE + 7, OBEN - 1, 0.5)
        z = RUTSCHT
    elif SPRUNG + 16 <= f < LOS:
        ex, ey, z = KANTE + 7 + ((f // 3) % 2 if f > LOS - 10 else 0), OBEN - 1, RUTSCHT
    elif LOS <= f < KRACH:
        p = ((f - LOS) / (KRACH - LOS)) ** 1.6
        ex = KANTE + 7 + 18 * p
        ey, z = min(13, hang(ex + 2)), RUTSCHT
    elif f >= KRACH:
        ex, ey, z = KANTE + 25, 13, RUTSCHT
    z = list(z)
    froh = f >= SPRUNG + 16 and f < LOS or f >= KRACH + 14
    if zu(f, 58, 20) or froh and (f // 9) % 3 == 0:
        z[3] = z[3].replace("k", "d")
    x, y, links, schlaeft, gehoben = maus_ort(f)
    mal(bild, ex, ey, z, FF)
    rx, ry = round(ex) + 7, round(ey) - len(z) + 6      # Ansatz des Rüssels
    if f < WILL:
        if gehoben:
            ruessel(bild, [(rx, ry - 1), (rx + 2, (ry + y - 3) / 2 + 1), (x - 4, y - 1)])
        elif HEBT - 6 < f % RUNDE < HEBT and f < 2 * RUNDE:
            ruessel(bild, [(rx, ry), (rx + 1, 11), (17, 12)])
        else:
            wippt = (f // 9) % 2
            ruessel(bild, [(rx, ry), (rx + 1, ry + 3), (rx + 2 + wippt, 12)])
    elif f < SPRUNG:                                    # zeigt auf den Hügel
        ruessel(bild, [(rx, ry), (rx + 3, ry - 1), (rx + 6, ry - 3 - (f // 4) % 2)])
    elif f < KRACH or f >= KRACH + 14:                  # hoch erhobener Rüssel
        ruessel(bild, [(rx, ry - 1), (rx + 2, ry - 2), (rx + 2 + (f // 6) % 2, ry - 4)])
    # die Maus
    if f < WILL + 4:
        if schlaeft:
            schlitten(bild, x, y)
        maus(bild, x, y - (1 if schlaeft else 0), f, links)
        if SAUST < f % RUNDE < UNTEN and f < 2 * RUNDE:
            for k in range(3):
                bild.setze(x - 5 - 2 * k, y - (f + k) % 3, (250, 252, 255))
    elif f < KRACH:
        maus(bild, 60, 13 - (huepft(f, 2, 7) if f > SPRUNG else 0), f, True)
    else:                                               # sie fliegt hoch und landet auf seinem Kopf
        p = min(1, (f - KRACH) / 24)
        x, y = bogen(p, 60, 13, ex - 2, 6, 3.5)
        maus(bild, x, max(4, y) - (huepft(f, 1, 8) if p >= 1 else 0), f, p < 1)
    if KRACH <= f < KRACH + 16:                         # es stiebt
        u = f - KRACH
        for k in range(10):
            s = (k - 4.5) * 0.55
            yy = 12 - (3 + k % 3 * 2) * 4 * (u / 16) * (1 - u / 16)
            bild.rechteck(round(ex + 4 + s * u), round(yy), 2, 1, (250, 252, 255))
    if LOS + 2 <= f < KRACH:
        for k in range(4):
            bild.setze(ex - 9 - 2 * k, ey - (f + 2 * k) % 4, (250, 252, 255))


bilder = szene("kammer", [], [eff("herz", UNTEN - 2, 18, 50, 3), eff("ausruf", WILL, 12, 25, 1), eff("herz", KRACH + 28, 24, 34, 2)], ende=ENDE, hinten=hinten, extra=extra)
