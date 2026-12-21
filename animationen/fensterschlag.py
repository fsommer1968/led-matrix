"""Um Mitternacht schlägt die Glocke auf dem Dach, und nach jedem dritten Schlag geht im Haus ein Fenster auf und ein Tier schaut heraus. Beim zwölften Schlag jubeln alle, und das Feuerwerk beginnt."""
from szene import blume, eff, gestalt, szene

NAME = "fensterschlag"
TITEL = "Zwölf Schläge, vier Fenster"
MODELL = "Opus 5.5"

HIMMEL, WAND, DACH, FENSTER_ZU, FENSTER_AUF, RAHMEN = (4, 6, 30), (70, 35, 40), (240, 245, 255), (25, 20, 40), (255, 190, 60), (120, 60, 50)
GLOCKE, SCHNEE = (255, 200, 0), (220, 230, 250)
FENSTER_X = (8, 22, 36, 50)                         # linke Kanten, je 8 breit
KOEPFE = (gestalt("katze", "sitzt")[0][:4], gestalt("welpe")[0][:4], gestalt("hase", "maennchen")[0][:5],
          gestalt("maeuschen")[0][:4])
FARBEN = (gestalt("katze")[1], gestalt("welpe")[1], gestalt("hase")[1], gestalt("maeuschen")[1])
ERSTER, TAKT = 16, 10                               # zwölf Schläge
FEUER = ((150, 6, 2, (255, 0, 160)), (166, 58, 2, (0, 200, 255)), (182, 10, 2, (255, 200, 0)),
         (198, 54, 2, (0, 230, 80)), (214, 32, 2, (190, 90, 255)))


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, HIMMEL)
        b.rechteck(4, 5, 56, 8, WAND)
        b.rechteck(3, 4, 58, 1, DACH)
        b.rechteck(0, 13, 64, 3, SCHNEE)
        b.rechteck(31, 2, 2, 2, RAHMEN)             # Glockenstuhl
        for x in FENSTER_X:
            b.rechteck(x - 1, 6, 10, 6, RAHMEN)
            b.rechteck(x, 7, 8, 4, FENSTER_ZU)


def extra(bild, f, leer):
    schlag = (f - ERSTER) // TAKT + 1 if f >= ERSTER else 0
    schlag = min(12, schlag)
    schwingt = ERSTER <= f < ERSTER + 12 * TAKT and (f - ERSTER) % TAKT < 5
    bild.rechteck(31 + (1 if schwingt and (f // 2) % 2 else 0), 1, 2, 2, GLOCKE)
    if schwingt:                                    # Klang
        bild.setze(28, 1, GLOCKE)
        bild.setze(35, 1, GLOCKE)
    jubel = schlag == 12
    for i, x in enumerate(FENSTER_X):
        if schlag >= 3 * (i + 1):
            bild.rechteck(x, 7, 8, 4, FENSTER_AUF)
            kopf = KOEPFE[i]
            hoch = 1 if jubel and (f // 5 + i) % 2 else 0
            bild.figur(x + (8 - len(kopf[0])) // 2, 11 - len(kopf) - hoch, kopf, FARBEN[i])
            bild.rechteck(x, 11, 8, 1, RAHMEN)
    for t, x, y, c in FEUER:
        blume(bild, f, t, x, y, c, 3)


bilder = szene("kammer", [],
    [eff("herz", 150, 40, 32, 9)],
    ende=240, hinten=hinten, extra=extra)
