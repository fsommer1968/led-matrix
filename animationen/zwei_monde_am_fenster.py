"""Die Maus sitzt in der dunklen Stube, und durch das große Fenster scheint der runde gelbe Mond herein. Da geht er auf einmal aus und wieder an, und gleich daneben geht noch ein zweiter Mond auf. Beide blinzeln, und draußen platzt ein Feuerwerk und macht es hell, denn es sind die Augen der riesigen Eule, die hereinschaut."""
from szene import szene
from _beiwerk import ausruf, frage
from _gestalten import huepft, maus
from _krabbelkiste import uhuaugen, uhukopf
from _krimskrams import wegpunkt
from _raffen import gerafft
from _setzkasten import herzchen
from _strahlen import strahlen

NAME = "zwei_monde_am_fenster"
TITEL = "Zwei Monde am Fenster"
MODELL = "Opus 5.6"

AUS1, ZWEI, BLINZ1, BLINZ2, KNALL, ENDE = 46, 84, 112, 130, 152, 262
EX, EY = 38, 7                                          # Mitte der Eule
HIMMEL, WAND, RAHMEN = (12, 18, 74), (44, 34, 92), (150, 100, 120)
X0, X1 = 13, 62


def lid(f, t, dauer=12):
    """Wie weit das Auge offen ist: 1, beim Blinzeln bei t kurz 0."""
    u = abs(f - t - dauer / 2) / (dauer / 2)
    return min(1, max(0, u * 1.3 - 0.3))


def hinten(bild, f, leer):
    hell = f >= KNALL
    for b, h in ((bild, HIMMEL if not hell else (24, 40, 120)), (leer, HIMMEL)):
        b.rechteck(0, 0, 64, 14, WAND)
        b.rechteck(0, 14, 64, 1, (110, 64, 84))
        b.rechteck(0, 15, 64, 1, (70, 40, 66))
        b.rechteck(X0 - 1, 0, X1 - X0 + 3, 14, RAHMEN)
        b.rechteck(X0, 0, X1 - X0 + 1, 13, h)
    if not hell:
        rechts = lid(f, AUS1) * lid(f, BLINZ1) * lid(f, BLINZ2)
        links = wegpunkt(f, ((ZWEI, 0), (ZWEI + 10, 1))) * lid(f, BLINZ1) * lid(f, BLINZ2)
        if rechts > 0.1:
            uhuaugen(bild, EX, EY, "rund", nur=1, lid=rechts)
        if links > 0.1:
            uhuaugen(bild, EX, EY, "rund", nur=-1, lid=links)
    else:
        froh = f >= KNALL + 50
        uhukopf(bild, EX, EY, augen="zu" if froh and f % 40 < 14 else "auf", blick=-1)
        strahlen(bild, f, KNALL, 18, 4, ((255, 250, 210), (255, 90, 120)), 3, (24, 40, 120), 30)
        strahlen(bild, f, KNALL + 12, 58, 4, ((255, 250, 210), (255, 214, 60)), 3, (24, 40, 120), 30)
        strahlen(bild, f, KNALL + 40, 18, 4, ((255, 250, 210), (110, 236, 130)), 3, (24, 40, 120), 30)
        strahlen(bild, f, KNALL + 56, 58, 4, ((255, 250, 210), (110, 200, 255)), 3, (24, 40, 120), 30)
        strahlen(bild, f, KNALL + 78, 18, 4, ((255, 250, 210), (255, 214, 60)), 3, (24, 40, 120), 30)
        bild.rechteck(X0, 13, X1 - X0 + 1, 1, RAHMEN)   # das Fensterbrett liegt davor
        bild.rechteck(0, 14, 64, 1, (110, 64, 84))
        bild.rechteck(0, 15, 64, 1, (70, 40, 66))
        bild.rechteck(X0 - 1, 0, 1, 14, RAHMEN)
        bild.rechteck(X1 + 1, 0, 1, 14, RAHMEN)


def extra(bild, f, leer):
    froh = f >= KNALL + 40
    schreck = KNALL <= f < KNALL + 8
    maus(bild, 6, 13 - (2 if schreck else huepft(f, 2, 9) if froh else 0), f, schal=(255, 90, 110))
    if AUS1 + 4 <= f < AUS1 + 28 or ZWEI + 8 <= f < BLINZ2:
        frage(bild, 5, 2)
    if KNALL + 4 <= f < KNALL + 34:
        ausruf(bild, 6, 1)
    if froh and f > KNALL + 50:
        herzchen(bild, 6, 1 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 206)
