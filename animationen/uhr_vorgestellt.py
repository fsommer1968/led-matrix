"""Die Kinder wollen bis Mitternacht aufbleiben, doch schon um zehn fallen ihnen vor der Standuhr fast die Augen zu. Während sie einer frühen Rakete am Fenster nachschauen, dreht der Opa heimlich die Zeiger auf zwölf, die Kinder jubeln und gehen glücklich ins Bett, und der Opa stellt die Uhr schmunzelnd zurück."""
import math

from szene import P, R, L, eff, fig, schnarchen, szene, zwischen
from _silvesterbild import nachtstube, rakete

NAME = "uhr_vorgestellt"
TITEL = "Die vorgestellte Uhr"
MODELL = "Opus 5.5"

FENSTER = (3, 2, 14, 8)
HOLZ, DUNKEL, BLATT = (90, 38, 4), (40, 14, 0), (235, 225, 195)
MINUTE, STUNDE, PENDEL = (20, 10, 0), (200, 0, 30), (200, 160, 0)
UX, UY = 49, 4                                      # Mitte des Zifferblatts
RAKETE, DREH, SCHLAG, BETT, ZURUECK = 50, 80, 132, 172, 206


def minuten(f):
    """Minuten nach zehn Uhr, die die Uhr gerade zeigt."""
    m = f / 10
    m += zwischen(f, DREH, DREH + 36, 0, 120 - DREH / 10 - 3.6)
    m -= zwischen(f, ZURUECK, ZURUECK + 24, 0, 120 - DREH / 10 - 3.6)
    return m


def zeiger(bild, winkel, laenge, farbe):
    for r in range(1, laenge + 1):
        bild.setze(UX + round(r * math.sin(winkel)), UY - round(r * math.cos(winkel)), farbe)


def hinten(bild, f, leer):
    for b in (bild, leer):
        nachtstube(b, fenster=FENSTER)
        b.rechteck(45, 0, 9, 14, HOLZ)                  # Standuhr: Gehäuse, Zifferblatt, Pendelkasten
        b.rechteck(46, 1, 7, 7, BLATT)
        b.rechteck(46, 1, 1, 1, HOLZ)
        b.rechteck(52, 1, 1, 1, HOLZ)
        b.rechteck(46, 7, 1, 1, HOLZ)
        b.rechteck(52, 7, 1, 1, HOLZ)
        b.rechteck(47, 9, 5, 4, DUNKEL)
    m = minuten(f)
    zeiger(bild, 2 * math.pi * m / 60, 3, MINUTE)
    zeiger(bild, 2 * math.pi * (10 + m / 60) / 12, 2, STUNDE)
    bild.setze(UX, UY, MINUTE)
    p = round(1.5 * math.sin(f * math.pi / 16))         # Pendel, nach dem Schlag schwingt es weit
    bild.rechteck(UX, 9, 1, 2, PENDEL)
    bild.rechteck(UX + p, 11, 1, 2, PENDEL)
    rakete(bild, f, RAKETE, 9, (0, 200, 255), fenster=FENSTER)
    rakete(bild, f, RAKETE + 18, 13, (255, 0, 160), fenster=FENSTER)


def extra(bild, f, leer):
    if 6 <= f < RAKETE:                                 # die Kinder nicken im Stehen fast ein
        schnarchen(bild, f, 31, 1)


bilder = szene("kammer", [
    fig("kind_rot", P(0, 24, **R), P(RAKETE + 6, 24, **R), P(RAKETE + 8, 24, **L), P(SCHLAG + 4, 24, **L), P(SCHLAG + 6, 24, haltung="jubelt", bewegung="huepfen", **R),
        P(BETT, 24, haltung="jubelt", **R), P(BETT + 2, 24, **L), P(BETT + 34, -6, **L), P(240, -6, **L)),
    fig("kind_pink", P(0, 33, **R), P(RAKETE + 10, 33, **R), P(RAKETE + 12, 33, **L), P(SCHLAG + 6, 33, **L), P(SCHLAG + 8, 33, haltung="jubelt", bewegung="huepfen", **R),
        P(BETT + 4, 33, haltung="jubelt", **R), P(BETT + 6, 33, **L), P(BETT + 42, -6, **L), P(240, -6, **L)),
    fig("opa", P(0, 70, **L), P(RAKETE + 10, 70, **L), P(DREH - 4, 56, **L), P(DREH + 40, 56, **L), P(SCHLAG - 4, 60, **L),
        P(ZURUECK - 8, 60, **L), P(ZURUECK - 2, 56, **L), P(240, 56, **L))],
    [eff("ausruf", RAKETE + 6, 14, 24, 2), eff("note", SCHLAG, 16, 42, 1), eff("note", SCHLAG + 10, 16, 56, 1),
     eff("konfetti", SCHLAG + 8, 34, 28, 3), eff("herz", BETT + 8, 20, 29, 2), eff("stern", ZURUECK + 26, 30, 60, 2)],
    ende=240, hinten=hinten, extra=extra)
