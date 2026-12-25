"""Am Himmel steht eine 3 und dann eine 2 und dann eine 1, und jedes Mal wackelt das große Ei im Nest ein bisschen mehr. Die Null fehlt noch, doch das Ei sieht ja genauso aus. Da springt es auf, und ein Küken mit einem Hütchen schaut heraus, und das Feuerwerk platzt, und das neue Jahr ist geschlüpft."""
import math

from szene import szene
from _brotdose import himmelsfeuer
from _form import anteil, mal
from _fundstuecke import DREI, ZWEI
from _gestalten import huepft
from _kramkiste import winternacht
from _raffen import gerafft
from _sammelsurium import hut
from _stell import zu
from _stoeberkiste import EINS, NULL

NAME = "null_ist_ein_ei"
TITEL = "Die Null ist ein Ei"
MODELL = "Opus 5.6"

NACHT = (14, 22, 84)
GOLD, MATT = (255, 214, 60), (54, 58, 120)
EI = ["...eee...", "..eeeee..", ".eeeeeee.", ".eeseeee.", "eeeeeseee", "eeeeeeeee", "eseeeeeee", "eeeeeesee", "eeeeeeeee", ".eeeeeee.", "..eeeee.."]
RISS = (0, 1, 0, 1, 0, 1, 0, 1, 0)                      # Zacken der Bruchkante
KUEKEN = [".yyyyy.", "yyyyyyy", "ykyyyky", "yyyoyyy", "yyoooyy", "yyyyyyy", "yyyyyyy", ".yyyyy."]
EF = {"e": (255, 246, 226), "s": (255, 176, 120), "y": (255, 222, 64), "k": (30, 16, 36), "o": (255, 130, 40), "w": (255, 180, 60)}
EX = 50
AN3, AN2, AN1, LEUCHTET, KNACKT, OFFEN, FEUER, ENDE = 16, 52, 88, 124, 150, 164, 172, 284


def ei(b, x, y, neigt=0, von=0, bis=11, drauf=None):
    """Ei, 9 breit und 11 hoch; neigt = um so viele Spalten kippt die Spitze zur Seite."""
    for k in range(von, bis):
        dx = round(neigt * (10 - k) / 10)
        for c, z in enumerate(EI[k]):
            if z != ".":
                b.setze(x - 4 + c + dx, y - 10 + k, EF[z] if not drauf else drauf)


def extra(bild, f, leer):
    winternacht(bild, leer, ((40, 1), (62, 2)))
    fertig = f >= OFFEN
    himmelsfeuer(bild, f, ((FEUER, 8, 5, 5, (255, 90, 120)), (FEUER + 9, 22, 6, 4, (90, 220, 255)), (FEUER + 18, 34, 4, 4, (130, 240, 130)),
                           (FEUER + 38, 12, 6, 5, (255, 214, 60)), (FEUER + 48, 28, 5, 4, (255, 130, 220)), (FEUER + 70, 9, 5, 4, (90, 220, 255))), NACHT)
    # die Zahlen leuchten nacheinander auf
    if f < FEUER - 2:
        for t, z, x in ((AN3, DREI, 7), (AN2, ZWEI, 19), (AN1, EINS, 31)):
            c = GOLD if f >= t and (f >= t + 6 or (f // 2) % 2) else MATT
            mal(bild, x + 0.5, 12, z, {"y": c})
    # das Ei wackelt nach jeder Zahl mehr
    neigt = 0
    for t, n, hoch in ((AN3 + 8, 18, 1.2), (AN2 + 8, 20, 1.8), (AN1 + 8, 24, 2.4)):
        if t <= f < t + n:
            neigt = hoch * math.sin((f - t) * math.pi / 5)
    if KNACKT - 4 <= f < OFFEN:
        neigt = 1.2 if (f // 2) % 2 else -1.2
    if not fertig:
        ei(bild, EX, 12, neigt)
        if LEUCHTET <= f < KNACKT - 4 and (f // 5) % 2:  # hier fehlt die Null: auf dem Ei blinkt sie golden
            mal(bild, EX + 0.5, 12, NULL, {"y": GOLD})
        for t, stellen in ((AN2 + 16, ((0, 7), (1, 6))), (AN1 + 16, ((2, 7), (3, 6), (-1, 6))), (KNACKT, ((-2, 7), (-3, 6), (4, 7), (-4, 7)))):
            if f >= t:                                  # Risse
                for dx, y in stellen:
                    bild.setze(EX + dx + round(neigt * 0.6), y, (120, 80, 110))
    else:
        u = f - OFFEN
        steigt = round(4 * anteil(f, OFFEN, OFFEN + 12))
        hop = -huepft(f, 1, 9) if u > 20 else 0   # es duckt sich und reckt sich wieder
        z = list(KUEKEN)
        if zu(f, 46, 10) or u > 30 and (f // 9) % 2:
            z[2] = "yoyyyoy"
        zeilen = [list(r) for r in bild.px]
        mal(bild, EX + 0.5, 15 - steigt - hop, z, EF)
        for y in range(12, 16):                         # was noch in der Schale steckt, sieht man nicht
            bild.px[y] = zeilen[y]
        hut(bild, EX, 7 - steigt - hop, "party")
        if u < 26:                                      # der Deckel fliegt weg
            p = u / 26
            ei(bild, round(EX + 13 * p), round(12 - 7 * math.sin(math.pi * min(1, p * 1.1)) + 8 * p * p), 2 * p, 0, 5)
        for k in range(7, 11):
            ei(bild, EX, 12, 0, k, k + 1)
        for c in range(9):                              # gezackter Rand
            if RISS[c]:
                bild.setze(EX - 4 + c, 8, EF["e"])
    # das Nest
    bild.rechteck(EX - 7, 12, 15, 1, (214, 140, 80))
    bild.rechteck(EX - 6, 13, 13, 1, (160, 92, 66))
    for k in range(5):
        bild.setze(EX - 6 + 3 * k, 12, (250, 190, 110))
    bild.setze(EX - 8, 11, (214, 140, 80))
    bild.setze(EX + 8, 11, (214, 140, 80))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 208)
