"""Zwei Hasen winken mit den Ohren und ducken sich hinter den Schneehügel, und nur noch drei Ohren schauen heraus, und daneben leuchtet eine 3. Da rutscht ein Ohr weg, und es sind nur noch zwei und dann nur noch eines, und die Zahl zählt mit. Als keines mehr da ist, platzt das Feuerwerk, und die beiden Hasen springen wieder hoch."""

from szene import szene
from _form import mal
from _fundstuecke import DREI, ZWEI
from _gestalten import huepft
from _krimskrams import wegpunkt
from _kramkiste import winternacht
from _raffen import gerafft
from _stell import zu
from _stoeberkiste import EINS, NULL
from _strahlen import strahlen

NAME = "ohren_zaehlen_herunter"
TITEL = "Mit den Ohren gezählt"
MODELL = "Opus 5.6"

HIMMEL, HUEGEL, RAND = (14, 22, 84), (112, 124, 204), (240, 244, 255)
WEISS, ROSA, DUNKEL = (250, 250, 255), (255, 140, 180), (24, 16, 44)
HASEN = (12, 34)                                        # Mitte der beiden Köpfe
OHREN = (9, 15, 31, 37)                                # linke Spalte jedes Ohrs; das zweite ist von Anfang an umgeklappt
FALLEN = (116, 40, 146, 86)                              # wann welches Ohr wegklappt
ZAHL = 55
DUCKT, ZAEHLT, KNALL, FROH, ENDE = 34, 50, 166, 174, 250
RAKETEN = ((KNALL, 23, 3, (255, 90, 120)), (KNALL + 14, 46, 3, (110, 220, 255)), (KNALL + 28, 23, 3, (255, 214, 60)), (KNALL + 42, 46, 3, (130, 236, 130)), (KNALL + 54, 23, 3, (255, 130, 220)))


def hoehe(x):
    """Zeile der Hügelkante in Spalte x."""
    if x > 46:
        return 14
    return 9 if 4 <= x <= 42 else 10 if x in (2, 3, 43) else 11 if x in (0, 1, 44) else 12


def ohr(b, x, tief):
    """Hasenohr, 3 breit und 6 hoch, Fuß auf der Hügelkante; tief = um so viele Zeilen ist es schon dahinter verschwunden."""
    for r in range(6):
        y = 3 + r + round(tief)
        if y < 10:
            b.rechteck(x, y, 3, 1, WEISS)
            if r:
                b.setze(x + 1, y, ROSA)


def hasenkopf(b, x, y, f, froh):
    """Kopf und Bauch eines Hasen von vorn, 11 breit; y = Zeile der Augen."""
    for dy, h in ((-2, 4), (-1, 5), (0, 5), (1, 5), (2, 4), (3, 3), (4, 4), (5, 5), (6, 5)):
        b.rechteck(x - h, y + dy, 2 * h + 1, 1, WEISS)
    if zu(f, 50, 10) or froh and (f // 9) % 2:
        for s in (-1, 1):
            b.rechteck(x + 3 * s - (s > 0), y, 2, 1, (130, 110, 160))
    else:
        for s in (-1, 1):
            b.rechteck(x + 3 * s, y - 1, 1, 2, DUNKEL)
    b.rechteck(x - 1, y + 1, 3, 1, ROSA)
    b.setze(x, y + 2, (220, 60, 110))


def extra(bild, f, leer):
    winternacht(bild, leer, ((62, 1),))
    froh = f >= FROH
    for t, x, y, c in RAKETEN:
        strahlen(bild, f, t, x, y, ((255, 250, 210), c), 3, HIMMEL, 24)
    # die Ohren und zum Schluss die beiden Hasen
    kopfzeit = f < DUCKT + 10 or f >= KNALL + 4
    if kopfzeit:
        hoch = wegpunkt(f, ((DUCKT, 0), (DUCKT + 9, 8))) if f < KNALL else wegpunkt(f, ((KNALL + 4, 8), (KNALL + 12, 0)))
        for k, x in enumerate(HASEN):
            hop = huepft(f + 5 * k, 1, 9) if f < DUCKT - 4 or f > KNALL + 12 else 0
            for s in (-3, 3):
                for r in range(4):
                    y = round(2 + r + hoch - hop)
                    if y < 10:
                        bild.rechteck(x + s - 1, y, 3, 1, WEISS)
                        if r:
                            bild.setze(x + s, y, ROSA)
            hasenkopf(bild, x, round(7 + hoch - hop), f, froh)
    if DUCKT + 5 <= f < KNALL + 4:                      # nur die Ohren schauen noch heraus
        for k, x in enumerate(OHREN):
            tief = wegpunkt(f, ((FALLEN[k], 0), (FALLEN[k] + 9, 7)))
            zuckt = (f // 3) % 2 if FALLEN[k] - 14 <= f < FALLEN[k] else 0
            ohr(bild, x, tief + zuckt)
    for b in (bild, leer):
        for x in range(47):
            y = hoehe(x)
            if y < 14:
                b.rechteck(x, y, 1, 14 - y, HUEGEL)
                b.setze(x, y, RAND)
    for r in (14, 15):                                  # vom Bauch der Hasen ist unter dem Hügel nichts zu sehen
        bild.px[r] = list(leer.px[r])
    # die Zahl zählt mit
    n = 4 - sum(f >= t + 5 for t in FALLEN)
    muster = (NULL, EINS, ZWEI, DREI, DREI)[n]
    letzte = max([t + 5 for t in FALLEN if f >= t + 5] or [0])
    if f >= ZAEHLT:
        hell = 0 <= f - max(letzte, ZAEHLT) < 7
        mal(bild, ZAHL + 0.5, 12 - (huepft(f, 1, 9) if froh else 0), muster, {"y": (255, 248, 200) if hell else (255, 214, 60)})


bilder = gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 208)
