"""Unter dem Christbaum steht ein neuer Schlitten, und das Kind zieht ihn ganz aufgeregt hervor und setzt sich darauf. Der Hund schiebt kräftig an, und der Schlitten saust quer durch die Stube zur offenen Tür hinaus in den Schnee."""
from szene import eff, gestalt, szene
from _pfad import pfad

NAME = "stubenrodeln"
TITEL = "Stubenrodeln"
MODELL = "Opus 5.5"

BX = 40                                             # Mitte des Christbaums
GRUEN, STAMM, SPITZE = (0, 110, 40), (33, 11, 0), (255, 210, 0)
KUGELN = (((38, 6), (230, 30, 40)), ((42, 8), (255, 200, 0)), ((37, 10), (60, 120, 230)), ((43, 11), (230, 30, 40)))
WAND, NACHT, SCHNEE, KANTE = (90, 70, 85), (4, 6, 30), (200, 215, 240), (240, 245, 255)
TX = 48                                             # Hauswand mit Tür: x=48..50, draußen ab 51
SCHLITTEN = gestalt("schlitten")
KIND, JUBEL = gestalt("kind_rot"), gestalt("kind_rot", "jubelt")
BEINE = {"b": (0, 45, 127)}
ENTDECKT, ZIEHT, SITZT, SCHUB, LOS, DRAUSSEN = 44, 58, 104, 122, 136, 160
# Weg des Schlittens (Bild, linke Kante): unter dem Baum, hervorgezogen, angeschoben, hinaus
WEG = [(0, 35, 0), (ZIEHT, 35, 0), (96, 20, 0), (SCHUB, 20, 0), (LOS, 23, 0)]
HUND = [(0, -14, 0), (100, -14, 0), (SCHUB, 7, 0), (LOS, 10, 0), (LOS + 8, 14, 0), (240, 14, 0)]


def schlitten_x(f):
    if f < LOS:
        return round(pfad(f, WEG)[0])
    if f < DRAUSSEN:                                    # immer schneller
        return round(23 + 29 * ((f - LOS) / (DRAUSSEN - LOS)) ** 2)
    return 52


def hinten(bild, f, leer):
    for b in (bild, leer):
        for i, y in enumerate(range(2, 12)):            # schlanker Christbaum
            w = (i + 1) * 3 // 5
            b.rechteck(BX - w, y, 2 * w + 1, 1, GRUEN)
        b.rechteck(BX - 1, 12, 3, 2, STAMM)
        b.setze(BX, 1, SPITZE)
        for (x, y), farbe in KUGELN:
            b.setze(x, y, farbe)
        b.rechteck(TX, 0, 3, 4, WAND)                   # Hauswand über der Tür
        b.rechteck(TX + 3, 0, 13, 13, NACHT)            # draußen: Nacht und Schnee
        b.rechteck(TX, 4, 3, 9, NACHT)
        b.rechteck(TX, 13, 16, 3, SCHNEE)
        b.rechteck(TX, 13, 16, 1, KANTE)
        b.setze(57, 3, (150, 150, 190))
        b.setze(61, 6, (150, 150, 190))


def verwehung(bild):
    for x, h in zip(range(55, 64), (1, 2, 3, 3, 4, 4, 4, 4, 4)):   # Schneewehe, oben gerundet
        bild.rechteck(x, 13 - h, 1, h, SCHNEE)
        bild.setze(x, 13 - h, KANTE)


def kind(bild, f, sx):
    if f < ENTDECKT:                                    # kommt herein
        x = round(pfad(f, [(0, -6, 0), (ENTDECKT, 27, 0)])[0])
        bild.figur(x, 6, *gestalt("kind_rot", "geht", (f // 5) % 2))
    elif f < ZIEHT:
        bild.figur(27, 6, *(JUBEL if 48 <= f < 54 else KIND))
    elif f < 96:                                        # zieht rückwärts, die Hände am Schlitten
        bild.figur(sx - 6, 6, *gestalt("kind_rot", "geht", (f // 5) % 2))
    elif f < SITZT:                                     # steigt auf
        x = round(pfad(f, [(96, 14, 0), (SITZT, 20, 0)])[0])
        bild.figur(x, 6 - (1 if f >= 100 else 0), *gestalt("kind_rot", "geht", (f // 4) % 2))
    else:                                               # sitzt mit vorgestreckten Beinen
        jubelt = f >= LOS + 4 and (f < DRAUSSEN or (f // 7) % 2)
        zeilen, farben = JUBEL if jubelt else KIND
        bild.figur(sx, 4, zeilen[:6], farben)
        bild.rechteck(sx + 5, 10, 2, 1, BEINE["b"])


def extra(bild, f, leer):
    sx = schlitten_x(f)
    bild.figur(sx, 8, *SCHLITTEN)
    if f < SITZT:                                       # goldene Schleife am neuen Schlitten
        for dx, dy in ((4, 7), (6, 7), (5, 8)):
            bild.setze(sx + dx, dy, SPITZE)
    kind(bild, f, sx)
    hx = round(pfad(f, HUND)[0])
    if f < LOS + 14:
        laeuft = 100 <= f < LOS + 8
        bild.figur(hx, 8, *gestalt("hund", "geht", (f // 3) % 2 if laeuft else 0))
    else:
        bild.figur(hx + 3, 6, *gestalt("hund", "sitzt"))
    verwehung(bild)
    if DRAUSSEN <= f < DRAUSSEN + 16:                   # Schnee stiebt auf
        r = 1 + (f - DRAUSSEN) // 3
        for dx, dy in ((0, -1), (1, -1), (-1, -1), (2, 0), (-2, 0)):
            bild.setze(60 + dx * r, 9 + dy * r, KANTE)


bilder = szene("kammer", [],
    [eff("ausruf", ENTDECKT + 2, 14, 30, 0), eff("herz", SITZT + 2, 18, 27, 0), eff("ausruf", LOS + 2, 10, 20, 2),
     eff("herz", DRAUSSEN + 20, 40, 20, 3), eff("stern", DRAUSSEN + 2, 10, 55, 2)],
    ende=240, hinten=hinten, extra=extra)
