"""Unter dem Christbaum steht ein großes Paket, das plötzlich wackelt und sogar ein Stück hüpft. Das Kind hebt neugierig den Deckel ab, ein Welpe streckt den Kopf heraus, springt ihm entgegen und hechelt vor Freude."""
import math

from szene import P, R, L, eff, fig, gestalt, szene
from _baum_klein import baum, kugeln

NAME = "paketwelpe"
TITEL = "Das lebendige Paket"
MODELL = "Opus 5.5"

PX, PY = 22, 7                                      # linke obere Ecke des Pakets
AUF, KOPF, SPRUNG, UNTEN = 110, 116, 150, 164
PAKET = (["..y..y..", "...yy...", "BBByyBBB", "BBByyBBB", "yyyyyyyy", "BBByyBBB", "BBByyBBB"],
         {"B": (0, 110, 255), "y": (255, 210, 0)})
WF = {"a": (215, 215, 228), "b": (100, 48, 8), "c": (20, 10, 5), "d": (0, 110, 255), "f": (255, 0, 160)}
WELPE = (["baaab", "bcacb", ".aca.", ".ddd.", ".aaa.", "aa.aa"], WF)        # kleiner Welpe von vorn
ZWINKERT = (["baaab", "baaab", ".aca.", ".ddd.", ".aaa.", "aa.aa"], WF)
HECHELT = (["baaab", "bcacb", ".aca.", ".dfd.", ".aaa.", "aa.aa"], WF)


def hinten(bild, f, leer):
    for b in (bild, leer):
        baum(b, 11, 2, 12)
        kugeln(b, 11, 2, 12)


def extra(bild, f, leer):
    zeilen, farben = PAKET
    dx = dy = 0
    if f < AUF and (18 <= f < 30 or 46 <= f < 58):      # wackelt
        dx = (f // 2) % 2
    if 70 <= f < 82 or 88 <= f < 100:                   # hüpft
        dy = -round(2 * math.sin(math.pi * ((f - 70) % 18) / 12)) if (f - 70) % 18 < 12 else 0
    wz, wf = WELPE
    if KOPF <= f < SPRUNG:                              # Welpe schaut aus dem Paket
        wy = max(PY, PY + 3 - (f - KOPF) // 3)
        if (f // 10) % 3 == 0 and f > KOPF + 16:
            wz, wf = ZWINKERT
        bild.figur(PX + 2, wy, wz[:13 - wy], wf)          # nur was über dem Boden ist
    if f < AUF:
        bild.figur(PX + dx, PY + dy, zeilen, farben)
    else:                                               # offenes Paket, Deckel fliegt davon
        bild.figur(PX, PY + 3, zeilen[3:], farben)
        u = f - AUF
        if u < 16:
            bild.figur(PX + u, PY - u, zeilen[:3], farben)
        bild.rechteck(PX, PY + 3, 8, 1, (0, 70, 170))    # dunkler Rand der Öffnung
    if SPRUNG <= f < UNTEN:                             # Satz aus dem Paket
        p = (f - SPRUNG) / (UNTEN - SPRUNG)
        bild.figur(round(PX + 2 + 9 * p), round(PY + p - 6 * math.sin(math.pi * p)), wz, wf)
    elif f >= UNTEN:
        bild.figur(PX + 11, PY + 1, *(HECHELT if (f // 6) % 2 else WELPE))


bilder = szene("kammer", [
    fig("kind_gelb", P(0, 72, **L), P(40, 72, **L), P(84, 44, **L), P(UNTEN + 4, 44, **L), P(UNTEN + 6, 44, haltung="jubelt", **L),
        P(240, 44, haltung="jubelt", **L))],
    [eff("ausruf", 86, 14, 44, 0), eff("frage", 120, 24, 30, 0), eff("herz", UNTEN + 10, 50, 40, 0)],
    ende=240, hinten=hinten, extra=extra)
