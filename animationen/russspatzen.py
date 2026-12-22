"""Drei Spatzen wärmen sich auf dem Schornstein im Rauch, da pufft eine dicke schwarze Wolke heraus. Als sie sich verzieht, sind alle drei rabenschwarz, und der Rabe setzt sich erfreut dazu."""
import math

from szene import eff, szene
from _buehne import scheibe, weich

NAME = "russspatzen"
TITEL = "Die Rußspatzen"
MODELL = "Opus 5.6"

HIMMEL, DACH, KANTE = (120, 180, 240), (150, 36, 24), (240, 244, 255)
ZIEGEL, FUGE, RAND, RAUCH, RUSS = (190, 60, 30), (120, 30, 14), (110, 40, 24), (200, 208, 224), (24, 22, 34)
SPATZ = [".bbbb..", "bbbkboo", "bwwbb..", "fbbccc.", "fffccc.", ".fcccc.", "..o.o.."]
KUGEL = [".bbbb..", "bbkkboo", "bwwbbb.", "fbbcccc", "fffcccc", "ffccccc", "..o.o.."]
SF = {"b": (150, 82, 34), "k": (10, 8, 12), "o": (255, 150, 0), "w": (245, 240, 230), "f": (104, 54, 22), "c": (222, 196, 160)}
SCHWARZ = {"b": RUSS, "k": (255, 255, 255), "o": (255, 150, 0), "w": RUSS, "f": (44, 42, 60), "c": RUSS}
RABE = ["..rrrr....", ".rrrwrgg..", ".rrrrrrggg", "rrrrrr....", "rrrrrrr...", "rrrrrrr...", "dd.rrr....", "...g.g...."]
OFFEN = ["..rrrrgg..", ".rrrwrrgg.", ".rrrrrr...", "rrrrrrgg..", "rrrrrrr...", "rrrrrrr...", "dd.rrr....", "...g.g...."]
FLIEGT = (["...rr......", "...rrr.....", "drrrrrrrwr.", "dd.rrrrrrgg"], ["drrrrrrrwr.", "dd.rrrrrrgg", "...rrr.....", "...rr......"])
RF = {"r": (20, 20, 36), "w": (255, 255, 255), "g": (120, 126, 150), "d": (44, 44, 70)}
PLATZ, OBEN = (12, 21, 30), 9                           # linke Kanten der Spatzen, Oberkante des Schornsteins
WARM, GRUMMELT, PUFF, LICHTET, STAUNT, RABE_T, SITZT, KRAH, FROH, ENDE = 40, 84, 98, 126, 140, 160, 186, 194, 208, 248


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, HIMMEL)
        b.rechteck(0, 14, 64, 2, DACH)
        b.rechteck(0, 13, 64, 1, KANTE)
        b.rechteck(12, OBEN + 1, 39, 6, ZIEGEL)         # der breite Schornstein
        b.rechteck(12, OBEN + 3, 39, 1, FUGE)
        for x in range(18, 50, 8):                      # gemauert
            b.rechteck(x, OBEN + 1, 1, 2, FUGE)
            b.rechteck(x - 4, OBEN + 4, 1, 3, FUGE)
        b.rechteck(10, OBEN, 43, 1, RAND)


def rauch(bild, f):
    """Dünner warmer Rauch steigt zwischen den Spatzen auf."""
    if f >= PUFF:
        return
    for k in range(5):
        u = (f * 0.35 + k * 3.4) % 17
        x = (19.5, 28.5, 40, 46, 37)[k] + 1.2 * math.sin(u * 0.6 + k)
        y = OBEN - 1 - u * 0.6
        if y >= 0:
            bild.rechteck(round(x), round(y), 2, 1, RAUCH)


def spatzen(bild, f):
    for k, x in enumerate(PLATZ):
        warm = f >= WARM + 6 * k
        schwarz = f >= PUFF + 8
        bebt = GRUMMELT <= f < PUFF and (f // 2) % 2
        zittert = (f // 2 + k) % 2 if f < WARM else 0
        z = KUGEL if not schwarz and f < WARM else SPATZ
        hopp = 0
        if f >= FROH:
            hopp = round(1.6 * abs(math.sin((f - FROH) * 0.28 + k)))
        elif bebt:
            hopp = 1
        elif LICHTET + 6 <= f < STAUNT and (f // 3 + k) % 3 == 0:
            hopp = 1                                    # hust!
        farben = SCHWARZ if schwarz else SF
        links = False
        if STAUNT <= f < RABE_T:                        # sie sehen einander an
            links = ((f - STAUNT) // 8 + k) % 2 == 0
        bild.figur(x + zittert, OBEN - 7 - hopp, z, farben, spiegeln=links)
        if warm and f < GRUMMELT and f % 50 > 6:        # wohlig, mit geschlossenen Augen
            bild.setze(x + 3, OBEN - 6, SF["b"])
            bild.rechteck(x + 2, OBEN - 5, 2, 1, SF["k"])
        if schwarz and (f + 7 * k) % 31 < 3 and not links:
            bild.setze(x + 3, OBEN - 6 - hopp, RUSS)


def wolke(bild, f):
    if f < PUFF or f >= LICHTET + 16:
        return
    p = weich(f, PUFF, PUFF + 9)
    q = weich(f, LICHTET - 6, LICHTET + 16)
    for k, (x, y, r) in enumerate(((16, 5, 5), (24, 3, 6), (33, 4, 6), (41, 5, 5), (28, 7, 5), (37, 7, 4), (11, 7, 4), (45, 8, 3))):
        rr = r * p * (1 - q)
        cx = 30 + (x - 30) * p + (x - 30) * 0.5 * q
        cy = OBEN - (OBEN - y) * p - 4 * q + 0.5 * math.sin(f * 0.3 + k)
        if rr > 0.6:
            scheibe(bild, cx, min(cy, OBEN - 0.5 * rr), rr, RUSS if k % 2 else (52, 50, 68))


def rabe(bild, f):
    if f < RABE_T:
        return
    if f < SITZT:
        p = (f - RABE_T) / (SITZT - RABE_T)
        x, y = 66 - 26 * p, 1 + 3 * math.sin(p * math.pi * 1.5) * (1 - p) + 1 * p
        k = (f // 4) % 2                                # Flügel hoch, Flügel runter
        bild.figur(round(x), round(y) + 2 * k, FLIEGT[k], RF, spiegeln=True)
        return
    ruft = KRAH <= f < KRAH + 5 or KRAH + 8 <= f < KRAH + 13
    hopp = round(1.6 * abs(math.sin((f - FROH) * 0.28 + 3))) if f >= FROH else 0
    bild.figur(40, OBEN - 8 - hopp, OFFEN if ruft else RABE, RF, spiegeln=True)


def extra(bild, f, leer):
    rauch(bild, f)
    spatzen(bild, f)
    rabe(bild, f)
    wolke(bild, f)


bilder = szene("kammer", [], [eff("frage", STAUNT + 2, 16, 6, 1), eff("herz", FROH + 2, 26, 57, 5)], ende=ENDE, hinten=hinten, extra=extra)
