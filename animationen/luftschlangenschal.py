"""In der Silvesternacht steht der Schneemann ohne Schal da und bibbert, während über ihm das Feuerwerk knallt. Der Wichtel wirft ihm eine bunte Luftschlange zu, die sich ihm Runde um Runde um den Hals wickelt, und nun trägt er sie stolz als Schal."""
import math

from szene import eff, gestalt, blume, szene
from _winterbild import winterhimmel
from _pfad import pfad

NAME = "luftschlangenschal"
TITEL = "Der Luftschlangenschal"
MODELL = "Opus 5.5"

FARBEN = ((255, 0, 160), (255, 220, 0), (0, 200, 255))
SX, SY = 42, 2                                      # linke obere Ecke des Schneemanns
HX, HY = SX + 4.5, SY + 5                           # Mitte seines Halses
WURF, DA, FERTIG = 70, 90, 122
WICHTEL = [(0, -6, 0), (36, 12, 0), (240, 12, 0)]
SCHNEEMANN = gestalt("schneemann")
OHNE = (SCHNEEMANN[0][:5] + ["...wwww...", "..wwwwww.."] + SCHNEEMANN[0][7:], SCHNEEMANN[1])


def kopf(u):
    """Wo das vordere Ende der Luftschlange u Bilder nach dem Wurf ist."""
    if u < DA - WURF:                                   # Flug im Bogen zum Hals
        p = u / (DA - WURF)
        return 16 + (HX - 4 - 16) * p, 9 + (HY - 9) * p - 8 * math.sin(math.pi * p)
    w = (u - (DA - WURF)) / 5                           # danach Runde um Runde um den Hals
    return HX - 4 * math.cos(w), HY + 0.6 * math.sin(w)


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=True, boden=13)
    for k, t in enumerate(range(10, 230, 34)):         # Feuerwerk über der Wiese
        blume(bild, f, t, 22 + (k * 9) % 14, 3 + k % 2, FARBEN[k % 3] if k % 2 else (255, 60, 40), 3)


def extra(bild, f, leer):
    bibbert = f < DA and (f // 2) % 2 and any(t <= f < t + 10 for t in (24, 46))
    zeilen, farben = OHNE if f < FERTIG else SCHNEEMANN
    bild.figur(SX + (1 if bibbert else 0), SY, zeilen, farben)
    for i in range(min(6, max(0, (f - DA) // 4))):      # Runde für Runde wächst der bunte Schal
        bild.setze(SX + 2 + i, SY + 5, FARBEN[i // 2 % 3])
    if f >= FERTIG:                                     # fertig: das Ende hängt herab
        bild.setze(SX + 6, SY + 6, FARBEN[1])
        bild.setze(SX + 7, SY + 6, FARBEN[2])
        bild.setze(SX + 8, SY + 6 + (f // 10) % 2, FARBEN[0])   # das Ende flattert
    x = round(pfad(f, WICHTEL)[0])
    jubel = (WURF - 6 <= f < WURF + 4) or (f >= FERTIG + 10 and (f // 8) % 2)
    bild.figur(x - 2, 6, *gestalt("wichtel", "jubelt" if jubel else "steht"))
    if f < WURF - 6:                                    # die aufgerollte Luftschlange in der Hand
        bild.setze(x + 3, 10, FARBEN[0])
        bild.setze(x + 3, 9, FARBEN[1])
    elif WURF <= f < FERTIG:
        u = f - WURF
        n = 16 if f < DA + 8 else max(0, 16 - (f - DA - 8) // 2)   # wird beim Wickeln kürzer
        for k in range(n):
            if u - k < 0:
                break
            px, py = kopf(u - k)
            hinter = u - k >= DA - WURF and math.sin((u - k - (DA - WURF)) / 5) < 0
            if not hinter:                              # hinter dem Hals unsichtbar
                bild.setze(round(px), round(py), FARBEN[(k // 2) % 3])


bilder = szene("kammer", [],
    [eff("ausruf", WURF - 18, 12, 14, 1), eff("frage", 30, 20, SX - 3, 2), eff("herz", FERTIG + 6, 30, SX + 11, 2),
     eff("herz", FERTIG + 50, 30, SX - 2, 2)],
    ende=240, hinten=hinten, extra=extra)
