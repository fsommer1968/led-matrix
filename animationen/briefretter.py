"""Der Wichtel bringt den Wunschzettel zum Weihnachtsmann, da reißt ihn ein Windstoß fort. Das Rotkehlchen fängt ihn im Flug und legt ihn dem Weihnachtsmann direkt in die Hand."""
from szene import eff, gestalt, szene
from _winterbild import winterhimmel
from _pfad import pfad

NAME = "briefretter"
TITEL = "Der gerettete Wunschzettel"
MODELL = "Opus 5.5"

PAPIER, WIND = (255, 255, 255), (170, 190, 230)
WICHTEL, WF = gestalt("wichtel", "steht")
GEHT = [gestalt("wichtel", "geht", k)[0] for k in range(2)]
JUBEL = [gestalt("wichtel", "jubelt", k)[0] for k in range(2)]
MANN, MF = gestalt("weihnachtsmann", "steht")
FREUT = [gestalt("weihnachtsmann", "jubelt", k)[0] for k in range(2)]
VOGEL, VF = gestalt("rotkehlchen", "steht")
FLUG = [gestalt("rotkehlchen", "fliegt", k)[0] for k in range(3)]
MX = 52                                             # Weihnachtsmann
WICHTEL_WEG = [(0, -6, 0), (50, 22, 0), (240, 22, 0)]
BOE, FAENGT, BRINGT = 56, 100, 140
# Zettel: vom Wichtel hoch und nach links weggeweht, dann vom Vogel getragen
ZETTEL = [(BOE, 27, 9), (70, 24, 3), (86, 10, 1), (FAENGT, 4, 3)]
VOGEL_WEG = [(0, 70, -1), (84, 70, -1), (FAENGT, 3, 0), (BRINGT, MX - 9, 5), (BRINGT + 10, MX - 9, 5), (BRINGT + 40, 14, -5), (240, 14, -5)]


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=False, boden=13)


def extra(bild, f, leer):
    bild_mann = FREUT[(f // 6) % 2] if BRINGT + 6 <= f < BRINGT + 40 else MANN
    bild.figur(MX, 0, bild_mann, MF, spiegeln=True)
    # Wichtel
    wx = round(pfad(f, WICHTEL_WEG)[0])
    if f < 50:
        bild.figur(wx, 5, GEHT[(f // 5) % 2], WF)
    elif f >= BRINGT + 4:
        bild.figur(wx, 5, JUBEL[(f // 5) % 2], WF)
    else:
        bild.figur(wx, 5, WICHTEL, WF, spiegeln=BOE <= f < BRINGT)
    # der Zettel
    if f < BOE:
        bild.rechteck(wx + 4, 9, 2, 2, PAPIER)
    elif f < FAENGT:
        zx, zy = pfad(f, ZETTEL)
        bild.rechteck(round(zx), round(zy), 2, 2 - (f // 4) % 2, PAPIER)
    # Windstoß
    if BOE - 6 <= f < BOE + 24:
        for k, y in enumerate((3, 6, 9)):
            x = 50 - (f - BOE + 6) * 2 + k * 4
            bild.rechteck(x, y, 4, 1, WIND)
    # Rotkehlchen
    vx, vy = pfad(f, VOGEL_WEG)
    links = f < FAENGT or f >= BRINGT + 10
    bild.figur(round(vx), round(vy), FLUG[(f // 3) % 3], VF, spiegeln=links)
    if FAENGT <= f < BRINGT:
        bild.rechteck(round(vx) + 9, round(vy) + 2, 2, 2, PAPIER)
    elif f >= BRINGT:                               # in der Hand des Weihnachtsmanns
        bild.rechteck(MX - 1, 8, 2, 2, PAPIER)


bilder = szene("kammer", [],
    [eff("ausruf", BOE + 4, 14, 24, 0), eff("herz", BRINGT + 8, 30, MX + 3, 0)],
    ende=240, hinten=hinten, extra=extra)
