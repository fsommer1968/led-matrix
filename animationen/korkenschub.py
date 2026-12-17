"""Um Mitternacht schüttelt der Eisbär die Sektflasche, bis der Korken mit einem Knall nach oben schießt. Der Rückstoß wirft ihn auf den Bauch, und er saust rückwärts quer über das Eis und dreht sich dabei wie ein Kreisel, bis ihm am Ende auch noch der Korken auf den Kopf fällt."""
import math

from szene import P, R, L, blume, eff, fig, gestalt, sternchen, szene
from _winterbild import winterhimmel
from _pfad import pfad

NAME = "korkenschub"
TITEL = "Rückstoß"
MODELL = "Opus 5.5"

EIS, EISKANTE, GLANZ = (120, 165, 220), (190, 220, 255), (230, 240, 255)
SITZ = ["...ww......",                                 # sitzender Eisbär, schaut nach rechts
        "...wwww....",
        "..wwwawwwk.",
        "..wwwwwww..",
        "..wwwww....",
        ".wwwww.....",
        ".wwwwwddw..",
        "wwwwww.....",
        "wwwwwwwwww."]
FARBEN = {"w": (255, 250, 232), "e": (255, 250, 232), "d": (205, 185, 140), "a": (0, 0, 0), "k": (45, 45, 58), "b": (0, 130, 40), "g": (255, 190, 0),
          "c": (230, 190, 130), "s": (255, 255, 255)}
FLASCHE = ["....c", "...g.", "..gg.", ".bb..", "bb..."]           # schräg nach oben gehalten, Hals oben rechts
LIEGT = gestalt("eisbaer", "liegt")[0]
START, ZIEL, Y = 44, 3, 4                           # linke Kante sitzend: vorher, nachher; obere Zeile
KNALL, RUTSCHT, HALT, SITZT, FAELLT = 62, 66, 140, 150, 198
DREHUNGEN = 26
KORKEN = [(FAELLT - 14, ZIEL + 4, -12), (FAELLT, ZIEL + 4, 2), (FAELLT + 4, ZIEL + 8, -1), (FAELLT + 8, ZIEL + 12, 3),
          (FAELLT + 14, ZIEL + 15, 11)]                                       # Viertel-Drehungen während der Fahrt


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=True, boden=13)
        b.rechteck(0, 13, 64, 3, EIS)
        b.rechteck(0, 13, 64, 1, EISKANTE)
        for x in (8, 29, 50):
            b.rechteck(x, 14, 3, 1, GLANZ)


def sitzt(bild, x, wackel=0, korken=False):
    bild.figur(x, Y, SITZ, FARBEN)
    bild.figur(x + 8 + wackel, Y + 2 - abs(wackel) + (0 if korken else 1), FLASCHE if korken else FLASCHE[1:], FARBEN)


def rutschen(f):
    """(linke Kante, Viertel-Drehungen) während der Fahrt; wird immer langsamer."""
    p = min(1, (f - RUTSCHT) / (HALT - RUTSCHT))
    weg = 1 - (1 - p) ** 2
    return round(START - 1 + (ZIEL - START) * weg), int(DREHUNGEN * weg)


def extra(bild, f, leer):
    for t, x, y, farbe in ((150, 40, 4, (255, 0, 160)), (166, 54, 3, (255, 210, 0)), (178, 30, 3, (0, 200, 255)),
                           (214, 48, 4, (0, 220, 90))):
        blume(bild, f, t, x, y, farbe, 4)
    if f < KNALL:                                       # schüttelt die Flasche immer heftiger
        heftig = f > 24 and (f // (4 if f < 46 else 2)) % 2
        sitzt(bild, START, 1 if heftig else 0, True)
    elif f < RUTSCHT:                                   # Knall: der Korken fliegt, der Bär kippt nach hinten
        bild.figur(START - 1, Y + 1, SITZ, FARBEN)
        bild.figur(START + 7, Y + 4, FLASCHE[1:], FARBEN)
    elif f < SITZT:                                     # auf dem Bauch quer übers Eis, dreht sich dabei
        x, viertel = rutschen(f)
        lage = viertel % 4
        if lage % 2:                                    # von vorn oder hinten gesehen: schmal
            bild.figur(x + 4, 9, [z[::2] for z in LIEGT], FARBEN)
        else:
            bild.figur(x, 9, LIEGT, FARBEN, spiegeln=lage == 2)
        if f < RUTSCHT + 24:                            # Sekt schäumt aus der Flasche
            for k in range(3):
                d = (f + k * 3) % 9
                bild.setze(x + (17 + d if lage == 0 else -2 - d if lage == 2 else 8), 10 - d // 3 - k % 2 * (lage % 2) * 2,
                           FARBEN["s"])
    else:                                               # sitzt wieder auf, ganz drehwurmig
        sitzt(bild, ZIEL)
        if f < FAELLT:
            w = f / 3
            for k in range(2):
                bild.setze(ZIEL + 6 + round(3 * math.cos(w + k * math.pi)), Y - 1 + round(math.sin(w + k * math.pi)),
                           (255, 220, 0))
    if KNALL <= f < KNALL + 14:                         # der Korken schießt nach oben aus dem Bild
        bild.setze(START + 12, Y + 2 - (f - KNALL) * 2, FARBEN["c"])
        bild.setze(START + 12, Y + 3 - (f - KNALL) * 2, FARBEN["c"])
    if FAELLT - 14 <= f < FAELLT + 14:                  # … kommt viel später wieder herunter, prallt ab und hüpft aufs Eis
        kx, ky = pfad(f, KORKEN)
        bild.rechteck(round(kx), round(ky), 1, 2, FARBEN["c"])
    elif f >= FAELLT + 14:
        bild.rechteck(ZIEL + 15, 12, 2, 1, FARBEN["c"])

bilder = szene("kammer", [],
    [eff("ausruf", KNALL, 12, START + 2, -1), eff("stern", KNALL, 6, START + 13, 4), eff("stern", FAELLT, 8, ZIEL + 4, 1),
     eff("frage", HALT + 2, 16, ZIEL + 12, 0), eff("herz", 214, 26, ZIEL + 12, 2)],
    ende=240, hinten=hinten, extra=extra)
