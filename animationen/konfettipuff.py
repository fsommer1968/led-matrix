"""Der Welpe zieht an der Schnur der Konfettikanone, doch nichts passiert. Er schaut neugierig in die Öffnung, puff, und schon ist er über und über bunt."""
from szene import eff, gestalt, szene
from _winterbild import winterhimmel
from _pfad import pfad

NAME = "konfettipuff"
TITEL = "Der Konfettipuff"
MODELL = "Opus 5.5"

ROHR, RING, SCHNUR = (200, 0, 60), (255, 200, 0), (220, 220, 230)
BUNT = ((255, 0, 0), (255, 140, 0), (255, 220, 0), (0, 220, 60), (0, 150, 255), (170, 70, 255), (255, 0, 160))
WELPE, WF = gestalt("welpe", "steht")
HECHELT = [gestalt("welpe", "hechelt", k)[0] for k in range(2)]
KX = 34                                             # Kanone: Öffnung links bei KX, liegt auf dem Boden
ZIEHT, SCHAUT, PUFF = 40, 100, 134
WEG = [(0, 6, 0), (ZIEHT, 6, 0), (ZIEHT + 8, 4, 0), (90, 4, 0), (SCHAUT, 26, 0), (PUFF + 6, 26, 0), (PUFF + 12, 18, 0), (240, 18, 0)]


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=True, boden=13)


def kanone(bild):
    bild.rechteck(KX, 9, 14, 4, ROHR)
    bild.rechteck(KX, 9, 1, 4, RING)
    bild.rechteck(KX + 13, 9, 1, 4, RING)
    bild.rechteck(KX + 4, 9, 1, 4, RING)


def extra(bild, f, leer):
    kanone(bild)
    x = round(pfad(f, WEG)[0])
    if f < SCHAUT - 10:                             # die Schnur hängt hinten aus dem Rohr
        bild.linie(KX + 13, 12, x + 4 if f >= 20 else KX + 18, 12 if f >= 20 else 12, SCHNUR)
    bunt = f >= PUFF
    if bunt:
        farben = dict(WF, a=BUNT[(f // 6) % len(BUNT)])
        farben["b"] = BUNT[(f // 6 + 3) % len(BUNT)]
    else:
        farben = WF
    zeilen = HECHELT[(f // 6) % 2] if bunt else WELPE
    bild.figur(x, 5, zeilen, farben)
    if PUFF <= f < PUFF + 18:                       # der Konfettistoß aus der Öffnung
        u = f - PUFF
        for k in range(10):
            bild.setze(KX - 1 - (u * (k % 4 + 2)) // 3, 10 - (k * 3) % 7 + u // 4, BUNT[k % len(BUNT)])


bilder = szene("kammer", [],
    [eff("frage", ZIEHT + 30, 20, 6, 0), eff("frage", SCHAUT + 4, 20, 28, 0), eff("stern", PUFF, 10, 32, 5),
     eff("konfetti", PUFF + 2, 40, 30, 0), eff("herz", PUFF + 40, 40, 22, 1)],
    ende=240, hinten=hinten, extra=extra)
