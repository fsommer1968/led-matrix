"""Die letzte Rakete der Nacht platzt, und statt Funken regnen lauter grüne Kleeblätter herab. Der Hase fängt eines und hüpft vor Freude im Kreis."""
from szene import blume, eff, gestalt, szene
from _winterbild import winterhimmel

NAME = "kleeregen"
TITEL = "Der Kleeregen"
MODELL = "Opus 5.5"

KLEE = (0, 200, 40)
HASE, HF = gestalt("hase", "steht")
MAENNCHEN, _ = gestalt("hase", "maennchen")
SATZ = [gestalt("hase", "satz", k)[0] for k in range(2)]
FEUER = ((16, 14, 3, (255, 0, 160)), (46, 50, 3, (0, 200, 255)), (76, 28, 3, (255, 200, 0)))
LETZTE, X, Y = 104, 34, 3                           # die Kleeblatt-Rakete
FAELLT = ((26, 0), (34, 6), (42, 3), (30, 12), (38, 9), (22, 15), (46, 18))   # (x, Verzögerung)
FAENGT = 150                                        # der Hase fängt das mittlere Blatt
HX = 30


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=True, boden=13)


def blatt(bild, x, y):
    """Kleines Kleeblatt (3×3 mit Stiel)."""
    for dx, dy in ((0, 0), (-1, 0), (1, 0), (0, -1)):
        bild.setze(x + dx, y + dy, KLEE)
    bild.setze(x + 1, y + 1, (0, 120, 30))


def extra(bild, f, leer):
    for t, x, y, c in FEUER:
        blume(bild, f, t, x, y, c, 3)
    u = f - LETZTE
    if 0 <= u < 10:                                 # die letzte platzt grün
        for k in range(8):
            bild.setze(X + (u // 2) * (k % 3 - 1), Y + (u // 2) * ((k // 3) % 3 - 1), KLEE)
    for i, (x, warte) in enumerate(FAELLT):         # die Blätter segeln schaukelnd herab
        v = f - LETZTE - 8 - warte
        if v < 0:
            continue
        y = Y + v // 4
        sx = x + (1 if (v // 8) % 2 else -1)
        if i == 1:                                  # dieses fängt der Hase
            if f < FAENGT:
                blatt(bild, sx, min(y, 6))
            continue
        if y < 13:
            blatt(bild, sx, y)
        else:
            blatt(bild, x, 12)                      # bleibt im Schnee liegen
    # der Hase: schaut, fängt, hüpft im Kreis
    if f < FAENGT - 6:
        bild.figur(HX, 5, HASE, HF)
    elif f < FAENGT + 6:
        bild.figur(HX, 3, MAENNCHEN, HF)
        blatt(bild, HX + 3, 2)
    else:
        v = f - FAENGT - 6
        w = (v // 18) % 4                           # Runde: rechts, zurück, …
        dx = (0, 6, 12, 6)[w] + (v % 18) * ((6, 6, -6, -6)[w]) // 18
        hoch = 2 if (v % 9) < 5 else 0
        bild.figur(HX - 6 + dx, 7 - hoch, SATZ[(v // 4) % 2], HF, spiegeln=w >= 2)
        blatt(bild, HX - 6 + dx + (1 if w >= 2 else 8), 7 - hoch)


bilder = szene("kammer", [],
    [eff("ausruf", LETZTE + 4, 14, HX + 3, 0), eff("herz", FAENGT + 10, 40, HX + 14, 0)],
    ende=240, hinten=hinten, extra=extra)
