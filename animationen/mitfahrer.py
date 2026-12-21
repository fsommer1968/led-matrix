"""Das Kind zieht den Schlitten durch den Garten, und jedes Mal, wenn es sich umdreht, sitzt jemand anderes darauf. Erst der Hund, dann die Katze, zuletzt sogar ein kleiner Schneemann."""
from szene import eff, gestalt, szene
from _winterbild import winterhimmel

NAME = "mitfahrer"
TITEL = "Die Mitfahrer"
MODELL = "Opus 5.5"

WAND, BRETT, TUER = (49, 19, 0), (33, 11, 0), (15, 5, 0)
SCHNEE, SEIL = (240, 245, 255), (130, 130, 150)
SL, SR = 24, 40                                     # Schuppen von Spalte SL bis vor SR
ABSTAND = 14                                        # vom linken Schlittenrand zum Kind
# Weg des Kindes (linke Kante): (Bild, Stelle); Stellen über 77 kommen von links wieder herein (–84)
WEG = [(0, 14), (44, 14), (100, 55), (132, 55), (190, 97), (240, 97)]
SCHAUT = [(14, 40, "hund"), (106, 130, "katze"), (196, 236, "schneemann")]
SCHLITTEN, SF = gestalt("schlitten")
KIND, KF = gestalt("schneekind", "steht")
GEHT = [gestalt("schneekind", "geht", k)[0] for k in range(2)]
HUND, HF = gestalt("husky", "sitzt")
KATER, KAF = gestalt("kater", "sitzt")
KATER = KATER[:4] + KATER[5:]                     # etwas kleiner, so groß wie der Hund
MANN = [".hhh.", "..w..", ".waw.", ".wwn.", "wwwww", "wwkww", "wwwww"]
MANN_F = {"h": (40, 40, 60), "w": SCHNEE, "a": (0, 0, 0), "n": (255, 90, 0), "k": (0, 0, 0)}


def stelle(f):
    for (t0, x0), (t1, x1) in zip(WEG, WEG[1:]):
        if f <= t1:
            return x0 + (x1 - x0) * (f - t0) / (t1 - t0), x1 != x0
    return WEG[-1][1], False


def schuppen(b):
    b.rechteck(SL, 4, SR - SL, 9, WAND)
    for x in range(SL + 1, SR, 3):                  # Bretterfugen
        b.rechteck(x, 5, 1, 8, BRETT)
    b.rechteck(SL + 6, 7, 4, 6, TUER)
    for i in range(4):                              # verschneites Dach
        b.rechteck(SL - 1 + 2 * i, 3 - i, SR - SL + 2 - 4 * i, 1, SCHNEE)
    b.rechteck(SL - 1, 4, SR - SL + 2, 1, SCHNEE)


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=False, boden=13)
    schuppen(leer)


def fahrgast(f, v):
    """Wer gerade auf dem Schlitten sitzt: hinter dem Schuppen und außerhalb des Bildes wird getauscht."""
    if v < 40:
        return "hund"
    return "katze" if v < 80 else "schneemann"


def extra(bild, f, leer):
    v, laeuft = stelle(f)
    x = round(v) if v <= 77 else round(v) - 84
    s = x - ABSTAND
    bild.figur(s, 7, SCHLITTEN, SF)
    gast = fahrgast(f, v)
    if gast == "hund":
        bild.figur(s + 1, 3, HUND, HF)
    elif gast == "katze":
        bild.figur(s + 1, 3, KATER, KAF)
    else:
        bild.figur(s + 3, 2, MANN, MANN_F)
    bild.linie(s + 10, 10, x + 1, 10, SEIL)
    dreht = any(a <= f < b for a, b, _ in SCHAUT)
    zeilen = GEHT[(f // 6) % 2] if laeuft else KIND
    bild.figur(x, 4, zeilen, KF, spiegeln=dreht)
    schuppen(bild)


bilder = szene("kammer", [],
    [eff("herz", 20, 18, 17, 0), eff("frage", 110, 20, 58, 0), eff("ausruf", 200, 14, 17, 0),
     eff("frage", 216, 18, 17, 0)],
    ende=240, hinten=hinten, extra=extra)
