"""Eine frierende Maus huscht zitternd in die Weihnachtsstube und setzt sich unter dem Christbaum dicht an den großen Teddy. Der Teddy zwinkert, legt ihr heimlich den Arm um und zieht eine Decke über sie, und beide schlafen warm ein."""
from szene import P, R, L, eff, fig, gestalt, schnarchen, szene
from _baum_klein import baum, kugeln
from _pfad import pfad

NAME = "teddy_waermt"
TITEL = "Warm beim Teddy"
MODELL = "Opus 5.5"

TX, MX = 20, 32                                     # linke Kanten von Teddy und Maus
DA, ZWINKERT, ARM, DECKE, SCHLAEFT = 64, 100, 116, 132, 160
DECKFARBE = (0, 140, 60)


def hinten(bild, f, leer):
    for b in (bild, leer):
        baum(b, 9, 2, 11)
        kugeln(b, 9, 2, 11)


def extra(bild, f, leer):
    zeilen, farben = gestalt("teddy")
    if ZWINKERT <= f < ZWINKERT + 8:                    # zwinkert mit einem Auge
        zeilen = zeilen[:3] + [".bbbbbbkbb."] + zeilen[4:]
    elif f >= SCHLAEFT:                                 # schläft mit geschlossenen Augen
        zeilen = zeilen[:3] + [".bbbbbbbbb."] + zeilen[4:]
    bild.figur(TX, 2, zeilen, farben)
    # Maus: huscht herein, dreht sich um, zittert bis zur Decke
    if f < DA:
        x = round(pfad(f, [(0, 66, 0), (DA, MX, 0)])[0])
        mz, mf = gestalt("maeuschen", "geht", (f // 3) % 2)
        bild.figur(x, 8, mz, mf, spiegeln=True)
    else:
        mz, mf = gestalt("maeuschen", "sitzt", 1 if f >= SCHLAEFT and (f // 20) % 2 else 0)
        zittert = (f // 4) % 2 if f < DECKE else 0
        bild.figur(MX + zittert, 8, mz, mf)
        if f >= SCHLAEFT:                               # Maus schließt die Augen
            bild.setze(MX + 5, 10, mf["b"])
    if f >= ARM:                                        # Teddyarm legt sich um die Maus
        n = min(4, (f - ARM) // 3 + 1)
        bild.rechteck(TX + 11, 10, n, 1, farben["b"])
        bild.setze(TX + 11 + n, 10, farben["h"])
    if f >= DECKE:                                      # Decke wird über die Maus gezogen
        n = min(7, (f - DECKE) // 2 + 1)
        bild.rechteck(TX + 11, 11, n, 3, DECKFARBE)
    if f >= SCHLAEFT:
        schnarchen(bild, f, 41, 3)


bilder = szene("kammer", [],
    [eff("frage", DA + 4, 20, 36, 1), eff("herz", ZWINKERT + 2, 20, 30, 0), eff("herz", DECKE + 16, 30, 38, 2)],
    ende=230, extra=extra, hinten=hinten)
