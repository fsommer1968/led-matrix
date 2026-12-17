"""Das Glücksschwein steht am zugefrorenen Teich und wartet, bis die Uhr am anderen Ufer auf Mitternacht springt. Dann nimmt es Anlauf, rutscht auf dem Bauch quer über das Eis ins neue Jahr, und kaum ist es drüben, zischt dort das Feuerwerk los."""
from szene import blume, eff, gestalt, szene
from _pfad import pfad

NAME = "guten_rutsch"
TITEL = "Guten Rutsch!"
MODELL = "Opus 5.5"

HIMMEL, SCHNEE, KANTE = (4, 6, 30), (200, 215, 240), (240, 245, 255)
EIS, GLANZ = (90, 150, 210), (225, 240, 255)
UFER_L, UFER_R = 20, 48                             # das Eis reicht von UFER_L bis UFER_R − 1
ZIFFER, ZEIGER, MAST = (235, 225, 190), (30, 20, 10), (110, 110, 130)
ZWOELF, ZURUECK, LAUF, BAUCH, DRUEBEN, AUF = 56, 64, 76, 90, 150, 158
STEHT = gestalt("schwein")
Z, F = STEHT
LAEUFT = (Z[:7] + [".pp.pp...pp.pp.", "hh.hh.....hh.hh"], F)
RUTSCHT = (["............e.e..", ".....pppppppeepp.", "..t.pppppppppkppn", "...tpppppppppppnn", "....ppppppppppnon",
            "hhpppppppppppppphh"], F)
# linke Kante des Schweins: steht, weicht für den Anlauf zurück, rennt, rutscht und bremst drüben ab
WEG = [(0, 3, 0), (ZURUECK, 3, 0), (LAUF, 0, 0), (BAUCH, 9, 0), (120, 34, 0), (DRUEBEN, 43, 0), (240, 43, 0)]


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 13, HIMMEL)
        for sx, sy in ((6, 2), (19, 5), (33, 1), (44, 4)):
            b.setze(sx, sy, (150, 150, 190))
        b.rechteck(0, 13, 64, 3, SCHNEE)
        b.rechteck(0, 13, 64, 1, KANTE)
        b.rechteck(UFER_L, 13, UFER_R - UFER_L, 3, EIS)
        for gx in (24, 33, 41):
            b.rechteck(gx, 14, 2, 1, GLANZ)
        b.rechteck(60, 6, 1, 7, MAST)                # Uhr am anderen Ufer
        b.rechteck(59, 1, 3, 5, ZIFFER)
        b.rechteck(58, 2, 5, 3, ZIFFER)


def uhr(bild, f):
    bild.setze(60, 3, ZEIGER)
    bild.setze(60, 2, ZEIGER)                       # kleiner Zeiger, steht schon oben
    if f < 24:
        bild.rechteck(58, 3, 2, 1, ZEIGER)
    elif f < 44:
        bild.setze(59, 2, ZEIGER)
    else:
        bild.setze(60, 1, ZEIGER)                   # beide Zeiger oben: Mitternacht
    u = f - ZWOELF
    if 0 <= u < 40 and u % 10 < 5:                  # die Uhr schlägt
        for dy in (2, 3, 4):
            bild.setze(56 if dy == 3 else 57, dy, (255, 230, 120))
        bild.setze(63, 3, (255, 230, 120))


def extra(bild, f, leer):
    uhr(bild, f)
    for k, t in enumerate(range(DRUEBEN + 2, 230, 9)):   # drüben zischt das Feuerwerk los
        x = (10, 24, 16, 30, 6, 20, 27, 12, 33)[k % 9]          # über dem Teich, nicht über dem Schwein
        y = (2, 1, 2, 1, 2, 1, 2, 1, 2)[k % 9]
        u = f - t
        if 0 <= u < 8:
            bild.setze(x, 12 - u * (12 - y) // 8, (255, 230, 150))
            bild.setze(x, 13 - u * (12 - y) // 8, (255, 90, 0))
        blume(bild, f, t + 8, x, y, ((255, 0, 160), (0, 200, 255), (255, 220, 0), (120, 255, 80), (255, 60, 40))[k % 5], 3)
    x = round(pfad(f, WEG)[0])
    if f < ZURUECK:                                 # wartet und schaut zur Uhr hinüber
        bild.figur(x, 5, *STEHT)
    elif f < LAUF:                                  # weicht ein Stück zurück
        bild.figur(x, 5, *(LAEUFT if (f // 4) % 2 else STEHT))
    elif f < BAUCH:                                 # Anlauf
        bild.figur(x, 5 - (f // 2) % 2, *(LAEUFT if (f // 2) % 2 else STEHT))
    elif f < DRUEBEN + 2:                           # Bauchrutscher übers Eis
        bild.figur(x, 8, *RUTSCHT)
        if f < 140 and f % 4 < 2:                   # Eisspäne hinter dem Schwein
            bild.setze(x - 1, 12, GLANZ)
            bild.setze(x - 3, 11, GLANZ)
    else:                                           # drüben: steht auf und hüpft vor Freude
        hops = 1 if f >= AUF and (f // 5) % 2 and f < 220 else 0
        bild.figur(x, 5 - hops, *STEHT)


bilder = szene("kammer", [],
    [eff("ausruf", ZWOELF + 2, 12, 10, 0), eff("herz", AUF + 4, 36, 34, 5)],
    ende=240, hinten=hinten, extra=extra)
