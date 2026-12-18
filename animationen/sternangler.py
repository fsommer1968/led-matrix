"""Der kleine Engel sitzt auf dem Mond und wirft seine Angel nach den Sternen aus, bis einer anbeißt. Der Stern zieht ihn wie auf Wasserskiern quer über den Himmel, bis beide außer Atem auf einer Wolke landen."""
import math

from szene import eff, gestalt, sternchen, szene
from _pfad import pfad

NAME = "sternangler"
TITEL = "Der Sternangler"
MODELL = "Opus 5.5"

HIMMEL, ROTE = (4, 6, 30), (150, 110, 40)
SCHNUR, STERN, FUNKE = (120, 120, 160), (255, 220, 0), (255, 240, 170)
WOLKE, WOLKE_HELL = (80, 85, 125), (150, 155, 195)
WIRFT, BEISST, ZIEHT, BREMST, LANDET = 30, 96, 112, 160, 178
ENGEL = gestalt("engel")
# (Bild, linke Kante, obere Zeile) des Engels
ENGELWEG = [(0, 3, 1), (ZIEHT, 3, 1), (ZIEHT + 10, 8, 3), (BREMST, 34, 4), (LANDET, 41, 4), (240, 41, 4)]
# (Bild, x, y) des angebissenen Sterns
STERNWEG = [(BEISST, 34, 5), (ZIEHT, 33, 5), (ZIEHT + 10, 42, 4), (BREMST, 58, 3), (LANDET, 55, 6), (240, 55, 6)]
STERNE = ((22, 2), (46, 2), (61, 4), (27, 10), (34, 14))


def wolke(b):
    """Runde Wolke aus vier Bauschen, unten flach; oben ein heller Rand."""
    bausche = ((43, 11, 2.6), (48, 9.8, 3.2), (54, 10.5, 2.8), (58, 11.5, 2.2))
    for y in range(6, 14):
        for x in range(39, 62):
            drin = [math.hypot(x - bx, y - by) <= r for bx, by, r in bausche]
            if any(drin) or (y >= 11 and 42 <= x <= 58):
                oben = not any(math.hypot(x - bx, y - 1 - by) <= r for bx, by, r in bausche)
                b.setze(x, y, WOLKE_HELL if oben and y < 12 else WOLKE)


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, HIMMEL)
        b.figur(0, 4, *gestalt("mond"))
        for i, (x, y) in enumerate(STERNE):
            sternchen(b, x, y, gross=False, farbe=(150, 150, 190))
    for i, (x, y) in enumerate(STERNE):                 # sanftes Funkeln
        if (f // 9 + i * 3) % 7 == 0:
            sternchen(bild, x, y, gross=True, farbe=(150, 150, 190))


def extra(bild, f, leer):
    ex, ey = (round(v) for v in pfad(f, ENGELWEG))
    if ZIEHT <= f < BREMST:                             # ruckelt wie auf Wasserskiern
        ey += (f // 4) % 2
    spitze = (ex + 9, ey)
    # angebissener Stern oder Haken
    if f < WIRFT:
        haken = (ex + 9, ey + 6)
    elif f < WIRFT + 16:
        p = (f - WIRFT) / 16
        haken = (round(ex + 9 + 25 * p), round(ey - 6 * math.sin(math.pi * p) + 5 * p))
    elif f < BEISST:
        haken = (34, 6 + (1 if (f // 10) % 2 else 0))
    else:
        sx, sy = pfad(f, STERNWEG)
        if BEISST <= f < ZIEHT:                         # zappelt am Haken
            sx += (f // 2) % 2
        haken = (round(sx), round(sy))
    if f < LANDET:
        bild.linie(*spitze, *haken, SCHNUR)
    if f >= BEISST:
        sternchen(bild, *haken, gross=True, farbe=STERN)
        if f >= LANDET and (f // 20) % 2:               # außer Atem: blinkt matt
            sternchen(bild, *haken, gross=True, farbe=(150, 120, 0))
    elif f >= WIRFT + 16 and (f // 6) % 5 == 0:
        bild.setze(*haken, FUNKE)
    else:
        bild.setze(*haken, SCHNUR)
    if f >= BEISST - 12 and f < BEISST:                 # ein Stern schwebt zum Haken
        p = (f - BEISST + 12) / 12
        sternchen(bild, round(44 - 10 * p), round(2 + 4 * p), gross=True, farbe=STERN)
    if ZIEHT <= f < BREMST and f % 3:                   # Funkenspur hinter den Füßen
        for k in range(1, 4):
            bild.setze(ex - 2 * k + (f % 2), ey + 6 + (k % 2), FUNKE)
    zeilen, farben = ENGEL
    bild.figur(ex, ey, zeilen, farben)
    if f < LANDET:                                      # Angelrute in den Händen
        bild.linie(ex + 6, ey + 3, ex + 8, ey + 1, ROTE)
        bild.setze(*spitze, ROTE)
    if f >= LANDET - 4:                                 # die Wolke umhüllt Füße und Stern
        wolke(bild)
    if f >= LANDET + 6 and f < 228 and f % 24 < 12:     # verschnaufen
        for k in range(2):
            bild.setze(ex + 7 + k, ey - 1 - k, (150, 160, 200))


def _vorn(bild, f, leer):
    wolke(bild)
    wolke(leer)


bilder = szene("kammer", [],
    [eff("ausruf", BEISST, 14, 12, 0), eff("herz", LANDET + 20, 40, 49, 0)],
    ende=240, hinten=lambda b, f, l: (hinten(b, f, l), _vorn(b, f, l)), extra=extra)
