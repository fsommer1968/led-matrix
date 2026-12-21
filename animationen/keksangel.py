"""Die Maus sitzt oben auf dem Regal und angelt mit einer Zuckerstange Kekse vom Teller, direkt an der Nase der schlafenden Katze vorbei. Die schnuppert nur kurz im Traum, die Maus hält den Atem an, und schon ist auch der zweite Keks oben."""
from szene import gestalt, schnarchen, szene
from _pfad import pfad

NAME = "keksangel"
TITEL = "Die Keksangel"
MODELL = "Opus 5.6"

WAND, BODEN, DIELE = (30, 16, 60), (120, 60, 14), (70, 32, 6)
BRETT, STUETZE, TELLER = (150, 85, 25), (95, 50, 12), (225, 225, 240)
KEKS, SCHOKO, FADEN = (240, 165, 55), (150, 75, 10), (235, 235, 250)
ROT, WEISS, ROSA = (235, 0, 25), (255, 255, 255), (255, 110, 150)
MAUS, MF = gestalt("maeuschen", "sitzt")
MF = dict(MF, d=ROSA)
KAUT, _ = gestalt("maeuschen", "sitzt", 1)
KATZE, TF = gestalt("tiger", "ruht")
SCHLAEFT = [z.replace("c", "e") for z in KATZE]     # Augen zu
KATZE_X = 37
SCHRITT = [(0, 5, 0), (106, 5, 0), (113, 10, 0), (220, 10, 0)]    # die Maus rückt nach dem ersten Keks ein Stück vor
# Zeile des Hakens (unteres Ende des Fadens): zweimal hinunter und mit Beute wieder herauf
HAKEN = [(0, 2, 0), (18, 2, 0), (40, 7, 0), (50, 7, 0), (78, 2, 0), (114, 2, 0), (130, 7, 0), (140, 7, 0), (150, 5, 0), (176, 5, 0), (194, 2, 0), (220, 2, 0)]
AN = ((50, 78), (140, 194))                         # in diesen Bildern hängt ein Keks am Haken
SCHNUPPERT = (150, 176)


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 13, WAND)
        b.rechteck(0, 13, 64, 1, BODEN)
        b.rechteck(0, 14, 64, 2, DIELE)
        b.rechteck(0, 7, 22, 1, BRETT)              # Regal
        b.rechteck(3, 8, 1, 2, STUETZE)
        b.rechteck(16, 8, 1, 2, STUETZE)
        b.rechteck(18, 12, 16, 1, TELLER)           # Teller auf dem Boden


def keks(bild, x, y):
    """Runder Keks 4×4 mit zwei Schokostückchen."""
    bild.rechteck(x + 1, y, 2, 4, KEKS)
    bild.rechteck(x, y + 1, 4, 2, KEKS)
    bild.setze(x + 1, y + 1, SCHOKO)
    bild.setze(x + 2, y + 2, SCHOKO)


def extra(bild, f, leer):
    mx = round(pfad(f, SCHRITT)[0])
    spitze = mx + 20                                # Spalte, in der der Faden hängt
    # Kekse auf dem Teller
    keks(bild, 19, 8)
    if f < AN[0][0]:
        keks(bild, 24, 8)
    if f < AN[1][0]:
        keks(bild, 29, 8)
    # die schlafende Katze, die Nase zeigt zum Teller
    schnuppert = SCHNUPPERT[0] <= f < SCHNUPPERT[1]
    bild.figur(KATZE_X - (1 if schnuppert and (f // 4) % 2 else 0), 5 + (0 if schnuppert else (f // 14) % 2), SCHLAEFT if schnuppert or not (f // 14) % 2 else SCHLAEFT[:7], TF, spiegeln=True)
    if not schnuppert:
        schnarchen(bild, f, 48, 2)
    # Zuckerstange als Angelrute, Faden und Haken
    for k in range(11):
        bild.setze(mx + 7 + k, 4 - k // 3, ROT if (k // 3) % 2 else WEISS)
    for k, (dx, y) in enumerate(((18, 0), (19, 0), (20, 1))):
        bild.setze(mx + dx, y, ROT if k == 1 else WEISS)
    hy = round(pfad(f, HAKEN)[0])
    bild.rechteck(spitze, 2, 1, max(1, hy - 1), FADEN)
    haengt = any(a <= f < b for a, b in AN)
    if haengt:
        keks(bild, spitze - 1, hy + 1)
    else:
        bild.setze(spitze - 1, hy, FADEN)
    # die Maus auf dem Regal
    frisst = any(b <= f < b + 28 for _, b in AN)
    bild.figur(mx, 1, KAUT if frisst and (f // 3) % 2 else MAUS, MF)
    for _, b in AN:                                 # der Keks landet bei der Maus und wird verputzt
        if b <= f < b + 8:
            keks(bild, round(spitze - 1 - 10 * (f - b) / 8), 3)
        elif b + 8 <= f < b + 28:
            rest = 4 - (f - b - 8) // 5
            bild.rechteck(mx + 9, 4, max(1, rest), 3, KEKS)
            bild.setze(mx + 9 + f % 3, 8 + (f // 2) % 4, KEKS)
    if f >= 204:
        bild.figur(3, 0, ["x.x", "xxx", ".x."], {"x": (255, 0, 60)})
    if SCHNUPPERT[0] + 2 <= f < SCHNUPPERT[1] - 4:
        for dy in (0, 1, 2, 4):                     # die Maus hält den Atem an
            bild.setze(5, dy, (255, 210, 0))


bilder = szene("kammer", [], ende=220, hinten=hinten, extra=extra)
