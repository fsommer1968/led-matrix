"""Der Kater entdeckt am Christbaum ein goldenes Glöckchen und stupst es mit der Pfote an, sodass es hell klingelt. Draußen am Fenster antwortet ein Rotkehlchen mit seinem Lied, und bald spielen die beiden ein Frage-und-Antwort-Konzert."""
from szene import P, R, L, eff, fig, gestalt, szene
from _baum_klein import baum, kugeln, GRUEN
from _pfad import pfad

NAME = "baumglocke_katze"
TITEL = "Glöckchenkonzert"
MODELL = "Opus 5.5"

GOLD, KLOEPPEL = (255, 190, 0), (200, 40, 0)
GLAS, RAHMEN, SCHNEE = (8, 16, 60), (150, 150, 170), (220, 230, 250)
KX, BX = 20, 18                                     # linke Kante des Katers, Mitte der Glocke
TIPPT = (60, 120, 172)                         # Bilder, an denen die Pfote die Glocke trifft


def hinten(bild, f, leer):
    for b in (bild, leer):
        baum(b, 8, 2, 11)
        kugeln(b, 8, 2, 11)
        b.rechteck(12, 6, 6, 1, GRUEN)                  # Zweig mit Faden
        b.setze(BX, 7, (200, 200, 200))
        b.rechteck(47, 1, 14, 11, RAHMEN)               # Fenster mit Schnee auf dem Sims draußen
        b.rechteck(48, 2, 12, 9, GLAS)
        b.rechteck(48, 10, 12, 1, SCHNEE)


def glocke(bild, f):
    schwingt = any(0 <= f - t < 12 for t in TIPPT)
    dx = ((f // 2) % 3 - 1) if schwingt else 0
    bild.setze(BX + dx, 8, GOLD)
    bild.rechteck(BX - 1 + dx, 9, 3, 2, GOLD)
    bild.setze(BX + dx, 11, KLOEPPEL)


def extra(bild, f, leer):
    glocke(bild, f)
    # Rotkehlchen draußen auf dem Sims, schaut herein
    zeilen, farben = gestalt("rotkehlchen")
    if f >= 66:                                         # fliegt von rechts herein
        x = round(pfad(f, [(66, 60, 0), (76, 50, 0)])[0])
        if f < 76:
            zeilen = gestalt("rotkehlchen", "fliegt")[0]
        bild.figur(x, 3, zeilen, farben, spiegeln=True)
        if x > 51:                                      # außerhalb des Fensters verdeckt der Rahmen
            bild.rechteck(60, 1, 4, 11, (42, 14, 34))
            bild.rechteck(60, 1, 1, 11, RAHMEN)
    # Kater: kommt herein, sitzt, richtet sich zum Tippen auf
    if f < 40:
        x = round(pfad(f, [(0, 66, 0), (40, KX, 0)])[0])
        zeilen, farben = gestalt("kater", "geht", (f // 4) % 2)
        bild.figur(x, 7, zeilen, farben, spiegeln=True)
        return
    tipp = [t for t in TIPPT if -8 <= f - t < 8]
    if tipp:
        zeilen, farben = gestalt("kater", "aufgerichtet", 1 if f - tipp[0] >= 0 else 0)
        bild.figur(KX, 5, zeilen, farben, spiegeln=True)
    else:
        zeilen, farben = gestalt("kater", "sitzt", 1 if (f // 20) % 4 == 0 else 0)
        bild.figur(KX, 7, zeilen, farben, spiegeln=True)


bilder = szene("kammer", [],
    [eff("note", 62, 18, 15, 3), eff("note", 122, 18, 15, 3), eff("note", 174, 18, 15, 3),
     eff("note", 94, 18, 47, 1), eff("note", 142, 18, 47, 1), eff("note", 198, 18, 47, 1),
     eff("ausruf", 78, 12, 27, 0), eff("herz", 206, 24, 34, 3)],
    ende=230, extra=extra, hinten=hinten)
