"""Der Luchs schleicht mit der Nase am Boden einer feinen Mausspur durch den Schnee nach, doch die Spur endet mitten im Nichts, und er schaut sich ratlos um. Die Maus sitzt die ganze Zeit vergnügt auf seinem Rücken, hüpft schließlich vor ihm herunter und flitzt davon, und der Luchs schleicht ihr verdutzt hinterher."""
from szene import eff, gestalt, szene
from _winterbild import winterhimmel
from _pfad import pfad

NAME = "luchs_schwanzmaus"
TITEL = "Die Maus auf dem Rücken"
MODELL = "Opus 5.5"

LUCHS = gestalt("luchs", "geht")
MAUS = ["...a.", ".bbcb", "tbbb."]
MFARBEN = {"a": (255, 110, 150), "b": (160, 160, 175), "c": (10, 10, 20), "t": (255, 110, 150)}
SPUR = (110, 120, 170)
TIEF = [z[:11] + (LUCHS[0][y - 1][11:] if y else "......") for y, z in enumerate(LUCHS[0][:6])] + LUCHS[0][6:]
LY = 5                                              # oberste Zeile des Luchses, Füße auf Zeile 13
HALT, HUEPFT, RENNT = 132, 186, 194
WEG = [(0, -18, 0), (HALT, 38, 0), (204, 38, 0), (236, 64, 0)]
ENDE_SPUR = 55
SCHAUT = ((142, 156), (168, 180))                   # Zeiten, in denen er sich nach hinten umdreht


def spur(bild, von, bis):
    for x in range(von, bis, 4):
        bild.setze(x, 14, SPUR)
        bild.setze(x + 2, 15, SPUR)


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=True, boden=13)
        spur(b, 1, ENDE_SPUR)


def extra(bild, f, leer):
    if f >= RENNT:                                  # neue Spur der flüchtenden Maus
        spur(bild, ENDE_SPUR + 2, min(64, ENDE_SPUR + 2 + (f - RENNT)))
    x = round(pfad(f, WEG)[0])
    zurueck = any(a <= f < b for a, b in SCHAUT)
    nase = 1 if f < HALT and (f // 6) % 2 else 0    # schnuppert am Boden
    bild.figur(x, LY, TIEF if nase else LUCHS[0], LUCHS[1], spiegeln=zurueck)
    # die Maus: erst auf dem Rücken, dann ein Satz nach vorn und davon
    if f < HUEPFT:
        mx, my, links = x + (7 if zurueck else 5), LY, zurueck
        if f >= HALT and (f // 10) % 3 == 0:        # kichert und wippt
            my -= 1
    elif f < RENNT:
        p = (f - HUEPFT) / (RENNT - HUEPFT)
        mx, my, links = round(x + 5 + (ENDE_SPUR - x - 5) * p), round(LY + (13 - 2 - LY) * p - 4 * p * (1 - p) * 4), False
    else:
        mx, my, links = ENDE_SPUR + (f - RENNT), 11, False
    bild.figur(mx, my, MAUS, MFARBEN, spiegeln=links)


bilder = szene("kammer", [],
    [eff("frage", HALT + 2, 10, 51, 0), eff("frage", 144, 12, 40, 0), eff("frage", 157, 11, 51, 0), eff("frage", 169, 11, 40, 0),
     eff("ausruf", RENNT, 14, 51, 0)],
    ende=240, hinten=hinten, extra=extra)
