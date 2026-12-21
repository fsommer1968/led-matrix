"""Die Maus fährt mit der Spielzeugeisenbahn um den Christbaum, da springt der lauernde Kater mit einem großen Satz in den letzten Wagen. Doch als der Zug wieder hinter dem Baum hervorkommt, sitzt er ganz friedlich darin und lässt sich fahren."""
from szene import eff, gestalt, szene
from _baum_klein import baum

NAME = "mausezug"
TITEL = "Der Mäusezug"
MODELL = "Opus 5.6"

WAND, BODEN, DIELE = (42, 14, 34), (120, 60, 14), (70, 32, 6)
ROT, BLAU, GOLD, GRUEN, RAD, DAMPF = (230, 0, 20), (0, 90, 230), (255, 200, 0), (0, 170, 60), (150, 150, 170), (200, 200, 215)
HELLES_FENSTER = (255, 240, 150)
MAUS, MF = gestalt("maeuschen", "sitzt")
MF = dict(MF, d=(255, 110, 150))
SITZT = [gestalt("kater", "sitzt", k)[0] for k in range(2)]
LAUERT = [gestalt("kater", "lauert", k)[0] for k in range(2)]
SPRINGT, KF = gestalt("kater", "springt")
BAUM = 13                                           # Mitte des Christbaums
KATER_X = 50
# erste Fahrt: der Zug kommt hinter dem Baum hervor und fährt rechts hinaus; zweite Fahrt: er hält in der Mitte
START1, SPRUNG, DRIN, START2, HALT = 12, 59, 73, 116, 176
LANG = 32                                           # Länge des Zuges


def lok(bild, x, f, faehrt):
    """Kleine Lok, 10 breit; x = linke Kante, fährt nach rechts, Räder auf Zeile 12."""
    bild.rechteck(x, 5, 4, 6, ROT)
    bild.rechteck(x + 1, 6, 2, 2, HELLES_FENSTER)
    bild.rechteck(x + 4, 8, 6, 3, GRUEN)
    bild.rechteck(x + 7, 6, 2, 2, RAD)
    bild.rechteck(x, 11, 10, 1, GOLD)
    for k in (1, 4, 7):
        bild.rechteck(x + k, 12, 2, 1, RAD)
    if faehrt:
        for k in range(2):
            u = (f + k * 8) % 16
            bild.rechteck(x + 7 - u // 3, 4 - u // 4, 2, 1, DAMPF)


def wagen(bild, x, farbe):
    bild.rechteck(x, 9, 9, 2, farbe)
    bild.rechteck(x, 11, 9, 1, GOLD)
    bild.rechteck(x - 1, 11, 1, 1, RAD)
    bild.rechteck(x + 9, 11, 1, 1, RAD)
    for k in (1, 6):
        bild.rechteck(x + k, 12, 2, 1, RAD)


def zug(bild, x, f, faehrt, mit_kater):
    """x = linke Kante des letzten Wagens."""
    ruckelt = (f // 4) % 2 if faehrt else 0
    if mit_kater:
        bild.figur(x, 3 + ruckelt, SITZT[(f // 8) % 2], KF)
    bild.figur(x + 12, 4 + ruckelt, MAUS, MF)
    wagen(bild, x, BLAU)
    wagen(bild, x + 11, ROT)
    lok(bild, x + 22, f, faehrt)


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 13, WAND)
        b.rechteck(0, 13, 64, 1, BODEN)
        b.rechteck(0, 14, 64, 2, DIELE)
    if f < SPRUNG:                                  # der Kater sitzt, duckt sich dann und wackelt mit dem Hinterteil
        if f < 30:
            bild.figur(KATER_X + 2, 6, SITZT[(f // 8) % 2], KF, spiegeln=True)
        else:
            bild.figur(KATER_X + (f // 4) % 2, 8, LAUERT[(f // 6) % 2], KF, spiegeln=True)
    zx = -LANG + (f - START1)
    if START1 <= f < START2:
        zug(bild, zx, f, True, f >= DRIN)
    elif f >= START2:
        x = min(24, round(-LANG + (f - START2) * (LANG + 24) / (HALT - START2)))
        zug(bild, x, f, x < 24, True)
        if x >= 24 and (f // 8) % 3:
            bild.figur(35, 0, ["x.x", "xxx", ".x."], {"x": (255, 0, 60)})
    for b in (bild, leer):
        baum(b, BAUM, 2, 11)
        for x, y, c in ((-2, 6, ROT), (3, 8, GOLD), (-4, 10, BLAU)):
            b.setze(BAUM + x, y, c)
        b.rechteck(BAUM - 1, 1, 3, 1, GOLD)
        b.rechteck(BAUM, 0, 1, 3, GOLD)


def extra(bild, f, leer):
    if SPRUNG <= f < DRIN:                          # im hohen Bogen über Lok und Maus in den letzten Wagen
        p = (f - SPRUNG) / (DRIN - SPRUNG)
        x = KATER_X + (DRIN - START1 - LANG - KATER_X) * p
        y = 8 - 5 * p - 5.5 * 4 * p * (1 - p) * 0.75
        bild.figur(round(x), max(0, round(y)), SPRINGT, KF, spiegeln=True)
    if DRIN <= f < DRIN + 14:                       # die Maus erschrickt
        for dy in (0, 1, 3):
            bild.setze(f - START1 - LANG + 20, dy, (255, 210, 0))


bilder = szene("kammer", [], [eff("note", HALT + 6, 30, 60, 6)], ende=236, hinten=hinten, extra=extra)
