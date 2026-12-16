"""Die Robbe schiebt mit der Nase einen Schneeball über das Eis auf drei Pinguine zu, die brav in einer Reihe stehen. Der Ball trifft den ersten, der kippt in den zweiten und der in den dritten, alle purzeln wie Kegel um, stehen wieder auf und jubeln."""
from szene import P, R, L, eff, fig, gestalt, szene
from _winterbild import winterhimmel
from _pfad import pfad

NAME = "pinguinkegeln"
TITEL = "Pinguinkegeln"
MODELL = "Opus 5.5"

KEGEL = (28, 38, 48)                                # linke Kanten der stehenden Pinguine
STOSS, TRIFFT, AUF, JUBEL = 40, 64, 150, 164
SCHNEE, SCHATTEN = (245, 248, 255), (160, 175, 215)
BALL = [(0, 1), (STOSS, 15), (TRIFFT, 24), (240, 24)]
ROBBE = [(0, -16), (STOSS, -2), (STOSS + 4, 0), (STOSS + 10, -2), (240, -2)]


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=False, boden=13)


def extra(bild, f, leer):
    rx = round(pfad(f, [(t, x, 0) for t, x in ROBBE])[0])
    zeilen, farben = gestalt("robbe", "geht" if f < STOSS else "steht")
    hops = 1 if f >= JUBEL and (f // 6) % 2 else 0      # die Robbe hüpft vor Freude
    bild.figur(rx, 14 - len(zeilen) - hops, zeilen, farben)
    bx = round(pfad(f, [(t, x, 0) for t, x in BALL])[0])
    g = 3 if f < STOSS else 4                           # der Ball wird beim Rollen dicker
    if f < AUF:
        bild.rechteck(bx, 14 - g, g, g, SCHNEE)
        bild.setze(bx + g - 1, 13, SCHATTEN)
        if (f // 3) % 2 and STOSS <= f < TRIFFT:
            bild.setze(bx + 1, 14 - g, SCHATTEN)         # rollt
    for i, x in enumerate(KEGEL):
        faellt = TRIFFT + i * 6
        if f < faellt:
            bild.figur(x, 4, *gestalt("pinguin"))
        elif f < faellt + 4:                            # kippt schräg
            zeilen, farben = gestalt("pinguin")
            for dy, z in enumerate(zeilen):
                bild.figur(x + (9 - dy) // 3, 6 + dy, [z], farben)
        elif f < AUF:
            bild.figur(x, 10, *gestalt("pinguin", "rutscht"))
        else:
            haltung = "jubelt" if f >= JUBEL and (f // 8 + i) % 2 else "steht"
            bild.figur(x, 4, *gestalt("pinguin", haltung))


bilder = szene("kammer", [],
    [eff("ausruf", TRIFFT - 10, 10, 32, 0), eff("stern", TRIFFT + 2, 10, 30, 8), eff("stern", TRIFFT + 8, 10, 41, 7),
     eff("stern", TRIFFT + 14, 10, 52, 8), eff("herz", JUBEL + 10, 40, 8, 4)],
    ende=240, extra=extra, hinten=hinten)
