"""Maus und Kater schauen in der Silvesternacht zu, wie in der großen Sanduhr die letzten Körner des Jahres hinunterrinnen. Nach dem allerletzten stemmen sie sich gemeinsam dagegen und drehen sie um, und nun rieseln bunte Funken statt Sand."""
import math

from szene import blume, eff, gestalt, szene
from _pfad import pfad

NAME = "sanduhrwende"
TITEL = "Die Sanduhrwende"
MODELL = "Opus 5.6"

HIMMEL, SCHNEE, SCHATTEN = (6, 10, 46), (225, 232, 250), (120, 136, 192)
GLAS, SOCKEL, SAND, KORN = (130, 180, 235), (190, 100, 20), (255, 190, 50), (255, 235, 150)
BUNT = ((255, 40, 70), (60, 180, 255), (255, 210, 0), (70, 240, 110), (230, 60, 255))
CX, CY = 32, 7                                          # Mitte der Sanduhr
HALB = (4, 4, 3, 2, 1, 1, 1, 2, 3, 4, 4)                # halbe Breite des Glases, Zeile −5 bis 5
OBEN = [(x, y) for y in range(-1, -6, -1) for x in sorted(range(-HALB[y + 5] + 1, HALB[y + 5]), key=abs)]       # vom Hals an aufwärts
UNTEN = [(x, y) for y in range(5, 0, -1) for x in sorted(range(-HALB[y + 5] + 1, HALB[y + 5]), key=abs)]        # vom Sockel an aufwärts
MENGE = 19                                              # so viele Körner sind im Glas
LEER, MERKT, GEHT, STEMMT, DREHT, STEHT, ENDE = 74, 82, 90, 104, 122, 146, 238
KATER = {h: [gestalt("tiger", h, k)[0] for k in range(2)] for h in ("sitzt", "geht")}
MAUS = {h: [gestalt("maeuschen", h, k)[0] for k in range(2)] for h in ("sitzt", "geht")}
KF, MF = gestalt("tiger")[1], gestalt("maeuschen")[1]
FEUERWERK = ((STEHT + 8, 21, 4), (STEHT + 22, 42, 4), (STEHT + 38, 4, 4), (STEHT + 46, 59, 4), (STEHT + 60, 21, 4))
GLASRAND = ((4, -5), (4, -4), (1, -1), (1, 1), (4, 4), (4, 5))


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, HIMMEL)
        b.rechteck(0, 14, 64, 1, SCHNEE)
        b.rechteck(0, 15, 64, 1, SCHATTEN)
    for k, (t, x, y) in enumerate(FEUERWERK):
        blume(bild, f, t, x, y, BUNT[k % 5], 4)


def winkel(f):
    """Drehung der Sanduhr in Grad."""
    if f < STEMMT:
        return 0
    if f < DREHT:                                       # hauruck: sie wackelt erst nur
        return 9 * abs(math.sin((f - STEMMT) * math.pi / 9))
    p = min(1, (f - DREHT) / (STEHT - DREHT))
    return 180 * p * p * (3 - 2 * p)


def sanduhr(bild, f):
    w = winkel(f)
    bunt = f >= STEHT
    if not bunt:
        n = max(0, round(8 * (1 - f / LEER)))
        oben, unten = set(OBEN[:n]), set(UNTEN[:MENGE - n])
    else:
        n = round(MENGE - 9 * min(1, (f - STEHT) / (ENDE - STEHT)))
        oben, unten = set(OBEN[:n]), set(UNTEN[:MENGE - n])
    c, s = (1, 0) if bunt or w == 0 else (math.cos(math.radians(w)), math.sin(math.radians(w)))

    def punkt(x, y):
        return CX + x * c - y * s, min(13, CY + x * s + y * c)

    for y in range(-8, 9):                              # der Sand dreht sich mit
        for x in range(-8, 9):
            u, v = round(x * c + y * s), round(-x * s + y * c)
            if (u, v) in oben or (u, v) in unten:
                bild.setze(CX + x, CY + y, BUNT[(u * 2 + v * 3 + (f // 12 if (u + v) % 3 == 0 else 0)) % 5] if bunt else SAND)
    for seite in (-1, 1):
        rand = [punkt(seite * x, y) for x, y in GLASRAND]
        for (x0, y0), (x1, y1) in zip(rand, rand[1:]):
            bild.linie(round(x0), round(y0), round(x1), round(y1), (255, 255, 255) if STEHT <= f < STEHT + 6 else GLAS)        # ein Blitz: das neue Jahr
        (x0, y0), (x1, y1) = punkt(-5, 6 * seite), punkt(5, 6 * seite)
        bild.linie(round(x0), round(y0), round(x1), round(y1), SOCKEL)
    if f < LEER + 6 or bunt:                            # die Körner rinnen durch den Hals
        for k in range(2 if not bunt else 3):
            u = (f + k * (6 if not bunt else 3)) % (12 if not bunt else 9)
            if not bunt and f >= LEER:                  # das allerletzte Korn
                u = f - LEER if k == 0 else 99
            y = u // 2
            if y < 4 and (0, y) not in unten:
                bild.setze(CX, CY + y, KORN if not bunt else BUNT[(f // 3 + k) % 5])


def tiere(bild, f):
    kx = round(pfad(f, [(GEHT, 2, 0), (STEMMT - 2, 10, 0), (DREHT, 10, 0), (DREHT + 6, 5, 0), (STEHT, 5, 0), (STEHT + 8, 2, 0)])[0])
    mx = round(pfad(f, [(GEHT, 47, 0), (STEMMT - 2, 38, 0), (DREHT, 38, 0), (DREHT + 6, 42, 0), (STEHT, 43, 0), (STEHT + 8, 47, 0)])[0])
    froh = f >= STEHT + 8
    sitzt = f < GEHT or froh
    hopp_k = round(2 * abs(math.sin(f * 0.24))) if froh else 0
    hopp_m = round(2.4 * abs(math.sin(f * 0.24 + 1.3))) if froh else 0
    schiebt = STEMMT - 2 <= f < DREHT                   # der Kater stemmt den Kopf dagegen, die Maus ihre Nase
    ruckt = 1 if schiebt and (f - STEMMT) % 9 < 5 else 0
    laeuft = GEHT <= f < STEMMT - 2 or DREHT <= f < DREHT + 6 or STEHT <= f < STEHT + 8
    schritt = (f // 3) % 2 if laeuft or ruckt else 0
    k = KATER["sitzt"][(f // 12) % 2] if sitzt else KATER["geht"][schritt]
    bild.figur(kx + ruckt + (6 if sitzt else 0), 14 - len(k) - hopp_k, k, KF)
    m = MAUS["sitzt"][(f // 9) % 2] if sitzt else MAUS["geht"][schritt]
    bild.figur(mx - ruckt, 14 - len(m) - hopp_m, m, MF, spiegeln=True)


def extra(bild, f, leer):
    sanduhr(bild, f)
    tiere(bild, f)


bilder = szene("kammer", [], [eff("ausruf", MERKT, 14, 20, 2), eff("ausruf", MERKT + 3, 14, 51, 1)], ende=ENDE, hinten=hinten, extra=extra)
