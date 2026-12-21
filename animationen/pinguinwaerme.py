"""Im Schneesturm drängen sich drei Pinguine eng aneinander, und immer wieder watschelt der äußerste hinter den anderen herum auf die windstille Seite. So wandert die ganze Gruppe ganz langsam quer übers Bild davon."""
from szene import gestalt, szene

NAME = "pinguinwaerme"
TITEL = "Die wandernde Wärmestube"
MODELL = "Opus 5.5"

HIMMEL, BODEN, KANTE, FLOCKE = (45, 55, 95), (190, 200, 230), (235, 240, 255), (225, 230, 255)
STEHT, PF = gestalt("pinguin", "steht")
GEHT = [gestalt("pinguin", "geht", k)[0] for k in range(2)]
MUETZEN = [(255, 0, 0), (0, 200, 60), (255, 200, 0)]
FARBEN = [dict(PF, m=m) for m in MUETZEN]
ABSTAND, START, TAKT, WEG = 6, 3, 40, 30               # Gruppe; je Runde wandert einer TAKT Bilder lang
FLOCKEN = [(k * 23 % 64, 1 + k * 5 % 11, 2 + k % 3) for k in range(9)]


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 13, HIMMEL)
        b.rechteck(0, 13, 64, 3, BODEN)
        b.rechteck(0, 13, 64, 1, KANTE)


def sturm(bild, f):
    """Der Wind treibt die Flocken schräg von links nach rechts."""
    for x0, y, v in FLOCKEN:
        x = (x0 + f * v) % 72 - 4
        bild.rechteck(x, y + (f // 6 + x0) % 2, 2, 1, FLOCKE)


def extra(bild, f, leer):
    runde = min(5, max(0, (f - 20) // TAKT))        # so oft ist schon einer herumgelaufen
    u = f - 20 - runde * TAKT
    laeuft = 0 <= f - 20 < 5 * TAKT and u < WEG
    links = START + runde * ABSTAND                 # linke Kante der Gruppe
    reihe = [(runde + k) % 3 for k in range(3)]     # welche Mütze wo steht (links nach rechts)
    if laeuft:
        p = u / WEG
        wx = links + 3 * ABSTAND * p
        hub = 2 if 0.15 < p < 0.85 else round(2 * min(p, 1 - p) / 0.15)   # hinten etwas höher (weiter weg)
        bild.figur(round(wx), 3 - hub - (u // 4) % 2, GEHT[(u // 4) % 2], FARBEN[reihe[0]])
        for k in (1, 2):
            bild.figur(links + k * ABSTAND, 3, STEHT, FARBEN[reihe[k]])
    else:
        for k in range(3):
            bild.figur(links + k * ABSTAND, 3, STEHT, FARBEN[reihe[k]])
    sturm(bild, f)


bilder = szene("kammer", [], [], ende=240, hinten=hinten, extra=extra)
