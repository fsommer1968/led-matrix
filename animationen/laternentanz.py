"""Um Mitternacht verneigen sich zwei Straßenlaternen voreinander und wiegen sich im Tanz, bis der Hund aufwacht und sich die Augen reibt. Da stehen sie wieder ganz still, nur ihre Mützen haben sie vertauscht."""
import math

from szene import eff, gestalt, schnarchen, szene
from _buehne import draussen, rakete, weich

NAME = "laternentanz"
TITEL = "Der Laternentanz"
MODELL = "Opus 5.6"

HIMMEL = (14, 20, 78)
PFAHL = (120, 135, 190)
LICHT, LICHT_H, RAHMEN = (255, 215, 80), (255, 245, 170), (165, 180, 230)
MUETZE = [((240, 35, 55), (255, 255, 255)), ((40, 200, 90), (255, 215, 40))]
LX = (29, 51)
WACHT, REIBT, SCHAUT, ENDE = 146, 160, 186, 246
VERNEIGT, WIEGT, TAUSCH1, TAUSCH2 = 22, 48, 84, 116


def hinten(bild, f, leer):
    draussen(bild, leer, himmel=HIMMEL)


def laterne(bild, n, f):
    x, neigt, hoch, tief = LX[n], 0, 0, 0
    zu = 1 if n == 0 else -1                            # Richtung zur anderen Laterne
    if VERNEIGT <= f < WIEGT:                           # eine tiefe Verbeugung
        p = math.sin(math.pi * weich(f, VERNEIGT, WIEGT))
        neigt, tief = 6 * p * zu, 3 * p
    elif WIEGT <= f < REIBT + 6:                        # im Takt wiegen und die Plätze tauschen
        neigt = 3 * math.sin((f - WIEGT) * math.pi / 18)
        hoch = 1 if (f // 9) % 2 else 0
        weite = LX[1] - LX[0]
        p = weich(f, TAUSCH1, TAUSCH1 + 26) - weich(f, TAUSCH2, TAUSCH2 + 26)
        x += zu * weite * p
        if f >= REIBT:
            neigt *= 1 - (f - REIBT) / 6
            hoch = 0
    kx, ky = round(x + neigt), 4 - hoch + round(tief)
    for k in range(25):                                 # der Pfahl biegt sich nach oben hin
        q = k / 24
        bild.setze(x + (kx - x) * q * q, 13 - hoch - (8 - ky) * q, PFAHL)
    bild.rechteck(round(x) - 1, 13 - hoch, 3, 1, PFAHL)
    bild.rechteck(kx - 2, ky, 5, 1, RAHMEN)
    bild.rechteck(kx - 2, ky + 1, 5, 3, LICHT)
    bild.rechteck(kx - 1, ky + 1, 3, 2, LICHT_H)
    bild.rechteck(kx - 1, ky + 4, 3, 1, RAHMEN)
    m = MUETZE[n if f < TAUSCH2 + 13 else 1 - n]        # mitten im Vorübertanzen wechseln die Mützen
    bild.rechteck(kx - 2, ky - 1, 5, 1, m[1])
    bild.rechteck(kx - 2, ky - 2, 5, 1, m[0])
    bild.rechteck(kx - 1, ky - 3, 3, 1, m[0])


def hund(bild, f):
    if f < WACHT:
        z, c = gestalt("hund", "liegt")
        bild.figur(3, 9, z, c)
        bild.rechteck(12, 11, 2, 1, (120, 100, 90))
        schnarchen(bild, f, 15, 6, (170, 180, 255))
        return
    z, c = gestalt("hund", "sitzt")
    y = 6
    bild.figur(5, y, z, c)
    if f < REIBT:                                       # was ist denn da los?
        bild.rechteck(10, y + 1, 2, 2, (255, 255, 255))
        bild.setze(11, y + 1, (0, 0, 0))
    elif f < SCHAUT:                                    # er reibt sich die Augen
        dx = (f // 3) % 2
        bild.rechteck(10 + dx, y + 1, 2, 2, (205, 190, 165))
        bild.rechteck(11 + dx, y + 3, 1, 3, (205, 190, 165))
    elif f % 30 < 25:
        bild.rechteck(10, y + 1, 2, 2, (255, 255, 255))
        bild.setze(11, y + (1 if (f // 20) % 2 else 2), (0, 0, 0))


def extra(bild, f, leer):
    for t, x, y, farbe in ((2, 40, 5, (255, 90, 100)), (200, 40, 5, (110, 220, 255))):
        rakete(bild, f, t, x, y, farbe, 4, 11)
    hund(bild, f)
    hinten_n = 1 if f < TAUSCH2 else 0
    laterne(bild, hinten_n, f)
    laterne(bild, 1 - hinten_n, f)


bilder = szene("kammer", [], [eff("note", WIEGT, 30, 38, 4), eff("note", TAUSCH1 + 12, 30, 58, 4), eff("ausruf", WACHT + 2, 14, 17, 1), eff("frage", SCHAUT + 4, 34, 17, 1)], ende=ENDE, hinten=hinten, extra=extra)
