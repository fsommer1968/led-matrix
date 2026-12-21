"""Das Pferd zieht Opa im Schlitten durchs verschneite Dorf, da löst sich unterwegs der Schlitten und bleibt stehen. Das Pferd trabt stolz allein weiter, merkt es erst am Dorfende, kehrt um und holt Opa wieder ab."""
from szene import eff, gestalt, szene
from _winterbild import winterhimmel
from _pfad import pfad

NAME = "abgehaengt"
TITEL = "Abgehängt"
MODELL = "Opus 5.5"

WAND, DACH, FENSTER, SCHNEE = (60, 25, 30), (240, 245, 255), (255, 190, 40), (240, 245, 255)
SEIL = (150, 150, 170)
PFERD, PF = gestalt("pferd", "steht")
TRAB = [gestalt("pferd", "geht", k)[0] for k in range(2)]
SCHLITTEN, SF = gestalt("schlitten")
OPA, OF = gestalt("opa", "steht")
OPA = OPA[:6]                                       # sitzt: nur der Oberkörper schaut heraus
# linke Kante des Pferdes und des Schlittens: (Bild, x, 0)
PWEG = [(0, 10, 0), (60, 26, 0), (120, 50, 0), (140, 50, 0), (180, 28, 0), (190, 28, 0), (240, 44, 0)]
SWEG = [(0, -3, 0), (60, 13, 0), (72, 15, 0), (190, 15, 0), (240, 31, 0)]


def haus(b, x, w):
    b.rechteck(x, 6, w, 7, WAND)
    for i in range(3):
        b.rechteck(x - 1 + 2 * i, 5 - i, w + 2 - 4 * i, 1, DACH)
    b.rechteck(x + 2, 8, 2, 2, FENSTER)
    b.rechteck(x + w - 4, 8, 2, 2, FENSTER)


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=True, boden=13)
        haus(b, 2, 12)


def extra(bild, f, leer):
    sx = round(pfad(f, SWEG)[0])
    px = round(pfad(f, PWEG)[0])
    bewegt = round(pfad(f + 1, PWEG)[0]) != px or pfad(f + 1, PWEG)[0] != pfad(f, PWEG)[0]
    zurueck = 140 <= f < 182                       # trabt nach links zurück
    bild.figur(sx + 3, 3, OPA, OF)
    bild.figur(sx, 7, SCHLITTEN, SF)
    if f < 60 or f >= 190:                          # angespannt: Seil vom Schlitten zum Pferd
        bild.linie(sx + 10, 10, px + 1, 10, SEIL)
    else:                                           # abgerissenes Seilende hängt am Pferd
        hinten_x = px + 12 if zurueck else px + 1
        bild.linie(hinten_x, 10, hinten_x + (2 if zurueck else -2), 11, SEIL)
    zeilen = TRAB[(f // 5) % 2] if bewegt else PFERD
    bild.figur(px, 5, zeilen, PF, spiegeln=zurueck)


bilder = szene("kammer", [],
    [eff("ausruf", 66, 18, 18, 0), eff("frage", 96, 24, 18, 0), eff("frage", 124, 16, 60, 0),
     eff("ausruf", 136, 10, 60, 0), eff("herz", 192, 22, 26, 0)],
    ende=240, hinten=hinten, extra=extra)
