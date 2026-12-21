"""Das Kind schippt den Weg frei und wirft jede Schaufel Schnee über die Schulter, und hinter ihm wächst unbemerkt ein Schneemann empor. Als es sich umdreht, steht er riesig da, und das Kind plumpst vor Schreck in den Schnee."""
import math

from szene import eff, gestalt, szene
from _winterbild import winterhimmel

NAME = "schulterwurf"
TITEL = "Der Schulterwurf"
MODELL = "Opus 5.5"

KX, MX = 15, 30                                     # linke Kante des Kindes und des Schneemanns
STIEL, BLATT, SCHNEE = (130, 130, 150), (0, 120, 230), (240, 245, 255)
TAKT, ERSTER, WUERFE = 24, 14, 6
FERTIG = ERSTER + TAKT * WUERFE + 4                 # der Schneemann ist vollständig
DREHT, PLUMPS = FERTIG + 14, FERTIG + 34
KIND, KF = gestalt("schneekind", "steht")
SCHRECK, _ = gestalt("schneekind", "schreck")
MANN = ["..hhhhhhh..",
        "...wwwww...",
        "...wawaw...",
        "...wwwnn...",
        "s...www...s",
        ".s.wwkww.s.",
        "..swwwwws..",
        "..wwwkwww..",
        "...wwwww...",
        ".wwwwwwwww.",
        "wwwwwkwwwww",
        "wwwwwwwwwww",
        ".wwwwwwwww."]
MANN_F = {"h": (40, 40, 60), "w": SCHNEE, "a": (0, 0, 0), "n": (255, 90, 0), "k": (0, 0, 0), "s": (49, 19, 0)}
OHNE_F = dict(MANN_F, a=SCHNEE, n=SCHNEE, k=SCHNEE)


def hinten(bild, f, leer):
    n = sum(1 for k in range(WUERFE) if f >= ERSTER + TAKT * k + 14)
    for b, breit in ((bild, 12 - 2 * n), (leer, 12)):
        winterhimmel(b, nacht=False, boden=13)
        b.rechteck(0, 12, breit, 1, (200, 215, 240))   # links liegt der Schnee, den es wegschippt


def wurf(f):
    """(Nummer des Wurfs, Bilder darin) während des Schippens, sonst (None, 0)."""
    if ERSTER <= f < ERSTER + TAKT * WUERFE:
        return divmod(f - ERSTER, TAKT)
    return None, 0


def schaufel(bild, u):
    """Erst sticht das Kind vorn in den Schnee, dann hebt es die Schaufel über die rechte Schulter."""
    if u < 12:
        for i in range(4):
            bild.setze(KX - i, 9 + i, STIEL)
        bild.rechteck(KX - 5, 12, 2, 1, BLATT)
    else:
        for i in range(4):
            bild.setze(KX + 5 + i // 2, 6 - i, STIEL)
        bild.rechteck(KX + 7, 1, 2, 2, BLATT)


def mann(bild, f):
    """Der Schneemann wächst mit jedem Wurf von unten herauf; erst ganz fertig bekommt er sein Gesicht."""
    if f >= FERTIG:
        bild.figur(MX, 0, MANN, MANN_F)
        return
    n = sum(1 for k in range(WUERFE) if f >= ERSTER + TAKT * k + 22)
    hoch = round(len(MANN) * n / WUERFE)
    if hoch:
        zeilen = [z.replace("s", ".").replace("h", ".") for z in MANN]
        bild.figur(MX, len(MANN) - hoch, zeilen[len(MANN) - hoch:], OHNE_F)


def extra(bild, f, leer):
    mann(bild, f)
    k, u = wurf(f)
    if f < DREHT:
        bild.figur(KX, 4, KIND, KF, spiegeln=True)
        if k is not None:
            schaufel(bild, u)
            if 15 <= u < 22:                        # der Schnee fliegt über die Schulter nach hinten
                p = (u - 15) / 7
                x = round(KX + 8 + (MX + 5 - KX - 8) * p)
                ziel = 13 - round(len(MANN) * (k + 1) / WUERFE)
                y = round(1 + (ziel - 1) * p - 3 * math.sin(math.pi * p))
                bild.rechteck(x, y, 2, 2, SCHNEE)
        else:
            schaufel(bild, 0)
        if 12 <= u < 15 and k is not None:           # Schnee auf der Schaufel
            bild.rechteck(KX + 7, 0, 2, 1, SCHNEE)
        return
    if f < PLUMPS:
        bild.figur(KX, 4, SCHRECK, KF)
        bild.rechteck(KX - 5, 12, 2, 1, BLATT)        # die Schaufel ist liegen geblieben
        return
    bild.figur(KX, 7, SCHRECK, KF)                    # sitzt im Schnee
    bild.rechteck(KX - 1, 13, 8, 3, (200, 215, 240))
    bild.rechteck(KX - 1, 13, 8, 1, SCHNEE)
    bild.rechteck(KX - 5, 12, 2, 1, BLATT)
    u = f - PLUMPS
    if u < 10:
        r = 2 + u // 2
        for s in (-1, 1):
            bild.setze(KX + 3 + s * (r + 2), 12 - u // 3, SCHNEE)


bilder = szene("kammer", [],
    [eff("ausruf", DREHT + 2, 20, KX + 3, 0), eff("frage", PLUMPS + 20, 30, KX + 3, 0)],
    ende=240, hinten=hinten, extra=extra)
