"""Fünf Spatzen sitzen auf dem Draht, und auf der Tafel steht eine 5. Bei jedem Glockenschlag fliegt einer davon, und die Zahl wird kleiner, bis nur noch der allerkleinste dasitzt und traurig wartet. Bei der Null kommen sie alle mit Hütchen zurück und bringen ihm auch eines, und das Feuerwerk platzt."""
import math

from szene import szene
from _form import mal
from _raffen import gerafft
from _setzkasten import NACHT, feuerblume
from _schwenk import flaeche
from _stell import zu
from _truhe import Ausschnitt
from _stoeberkiste import EINS, NULL
from _fundstuecke import DREI, ZWEI

NAME = "fuenf_spatzen"
TITEL = "Fünf, vier, drei, zwei, eins"
MODELL = "Opus 5.6"

FUENF = ["yyyyyyy", "yyyyyyy", "yy.....", "yyyyyy.", "yyyyyyy", ".....yy", ".....yy", "yy...yy", "yyyyyyy", ".yyyyy."]
VIER = ["....yy.", "...yyy.", "..yyyy.", ".yy.yy.", "yy..yy.", "yyyyyyy", "yyyyyyy", "....yy.", "....yy.", "....yy."]
ZIFFERN = (NULL, [z.center(7, ".") for z in EINS], ZWEI, DREI, VIER, FUENF)
# Spatz von der Seite, 8 breit und 7 hoch, schaut nach rechts, und im Flug mit Flügeln oben oder unten
SPATZ = ["...bbb..", "..bbkbb.", "..bbwwoo", "d.ddbww.", "ddddwww.", "..wwww..", "...o.o.."]
AUF = ["..d.....", "..dd.bb.", "..dddbkb", "bbbbbbwoo", ".bbwwww.", "........"]
AB = [".....bb.", ".....bkb", "bbbbbbwoo", ".bdddww.", "..dd....", "..d....."]
KLEIN = [".bbb..", "bbkbo.", "ddwww.", "dwwww.", ".o.o.."]
SF = {"b": (206, 124, 68), "d": (138, 74, 58), "w": (255, 236, 208), "k": (24, 14, 40), "o": (255, 190, 60)}
ORTE = (5, 14, 23, 32)                                  # Plätze der vier großen Spatzen, der kleine sitzt bei KX
KX, DRAHT = 42, 13
STERNE = ((3, 2), (20, 1), (39, 3))
ERST, TAKT, NULLT, KOMMT, HUT, FROH, ENDE = 32, 25, 150, 156, 212, 224, 284
FARBEN = ((255, 90, 170), (90, 210, 255), (120, 240, 120), (255, 170, 50), (255, 214, 60))


def hinten(bild, f, leer):
    flaeche(leer, NACHT)
    flaeche(bild, NACHT)
    for b in (bild, leer):
        for x, y in STERNE:
            b.setze(x, y, (190, 200, 250))


def huetchen(b, x, y, farbe):
    """Spitzes Hütchen, 3 breit und 3 hoch, unterste Zeile y."""
    x, y = round(x), round(y)
    b.rechteck(x - 1, y, 3, 1, farbe)
    b.setze(x, y - 1, farbe)
    b.setze(x, y - 2, (255, 255, 255))


def tafel(b, zahl, blinkt):
    b.rechteck(49, 0, 14, 14, (255, 190, 80))
    b.rechteck(50, 1, 12, 12, (30, 26, 70))
    b.rechteck(55, 14, 2, 2, (206, 128, 76))
    c = (255, 255, 255) if blinkt else (255, 214, 60) if zahl else (255, 90, 110)
    mal(b, 56.5, 11, ZIFFERN[zahl], {"y": c})


def extra(bild, f, leer):
    froh = f >= FROH
    bild.rechteck(0, 14, 49, 1, (150, 150, 200))        # der Draht
    # beim Schlag blitzt die Zahl auf und zählt herunter
    schlaege = [ERST + TAKT * k for k in range(5)]
    zahl = 5 - sum(1 for t in schlaege if f >= t)
    blinkt = any(t <= f < t + 6 for t in schlaege) and (f // 2) % 2 == 0
    tafel(bild, zahl, blinkt)
    # die vier großen: jeder fliegt bei seinem Schlag weg und kommt mit Hütchen wieder
    for n, x in enumerate(ORTE):
        t = schlaege[n]
        zurueck = KOMMT + 11 * (3 - n)
        if f < t + 2:
            z = list(SPATZ)
            if zu(f, 50, 7 + 9 * n):
                z[1] = z[1].replace("k", "b")
            mal(bild, x, DRAHT, z, SF)
        elif f < t + 34:                                # auf und davon, nach links oben hinaus
            u = (f - t - 2) / 32
            px, py = x - (x + 10) * u ** 1.3, DRAHT - 5 * math.sin(u * math.pi / 2) - 2 * u
            mal(bild, px, py, AUF if (f // 3) % 2 else AB, SF, links=True)
        elif zurueck <= f:
            u = min(1, (f - zurueck) / 26)
            px, py = -8 + (x + 8) * u, DRAHT - 5 * (1 - u) ** 1.2
            if u < 1:
                mal(bild, px, py, AUF if (f // 3) % 2 else AB, SF)
                huetchen(bild, px + 2, py - (5 if (f // 3) % 2 else 6), FARBEN[n])
            else:
                hop = 1 if froh and (f // 6 + n) % 2 else 0
                z = list(SPATZ)
                if froh and (f // 9 + n) % 2:
                    z[1] = z[1].replace("k", "b")
                mal(bild, x, DRAHT - hop, z, SF)
                huetchen(bild, x, DRAHT - 7 - hop, FARBEN[n])
    # der allerkleinste bleibt sitzen
    allein = ERST + 4 * TAKT - 20 <= f < KOMMT + 10
    z = list(KLEIN)
    if zu(f, 50, 30) or froh and (f // 9) % 2 or allein and (f // 12) % 4 == 0:
        z[1] = "bbbbo."
    hop = 1 if froh and (f // 6) % 2 else 0
    mal(bild, KX, DRAHT - hop, z, SF, links=allein or f >= KOMMT)
    if allein and f < NULLT and (f // 4) % 5 < 4:       # eine Träne
        bild.setze(KX - 2, 11 + (f // 4) % 5 // 2, (120, 200, 255))
    if f >= HUT:                                        # der Nachbar setzt ihm sein Hütchen auf
        p = min(1, (f - HUT) / 10)
        huetchen(bild, 35 + 6 * p, 5 - 1.6 * math.sin(math.pi * p) + 3 * p - hop, FARBEN[4])
    if f >= FROH:                                       # und aus der Null wird ein Feuerwerk
        bild.rechteck(50, 1, 12, 12, (30, 26, 70))
        innen = Ausschnitt(bild, 50, 1, 61, 12)
        for k in range(4):
            feuerblume(innen, f - FROH - 15 * k, 56 - (k % 2), 7 - (k % 2), FARBEN[k], 6, 26)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 205)
