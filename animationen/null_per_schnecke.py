"""Die 3 springt herein, dann die 2 und die 1, und alle warten auf die Null. Da kommt sie endlich, ganz langsam, denn sie ist das Haus einer Schnecke. Maus und Bär schauen ihr zu, wie sie kriecht und kriecht, und ihnen fallen die Augen zu, bis sie an ihrem Platz ist, und da kracht das Feuerwerk."""
from szene import szene
from _gestalten import huepft, maus
from _krimskrams import schneestaub
from _raffen import gerafft
from _sammelsurium import baerchen
from _setzkasten import feuerblume, nacht
from _fundstuecke import DREI, ZWEI
from _stoeberkiste import EINS, NULL
from _wunderkammer import schaubaer
from _zutaten import zett

NAME = "null_per_schnecke"
TITEL = "Die Null kommt mit der Schnecke"
MODELL = "Opus 5.6"

GELB, LEIB, LEIB_D = (255, 214, 60), (176, 232, 130), (110, 180, 96)
PLATZ = (20, 30, 40, 54)                                # Mitte der Ziffern 3, 2, 1 und der Null
FALLEN = (16, 34, 52)
KOMMT, SCHLAF, DA, KNALL, ENDE = 74, 128, 196, 208, 270
FEUER = ((14, 23, 5, 4, (255, 90, 150)), (18, 34, 6, 4, (110, 220, 255)), (22, 45, 5, 4, (140, 240, 130)), (26, 57, 6, 4, (255, 214, 60)), (40, 29, 7, 4, (255, 150, 60)), (45, 51, 5, 4, (230, 120, 255)), (50, 40, 7, 4, (110, 220, 255)))


def hinten(bild, f, leer):
    nacht(bild, leer, ((3, 2), (13, 1), (46, 2), (62, 5)))


def luecke(b, f):
    """Gestrichelter Umriss, wo die Null hingehört; er blinkt."""
    if (f // 10) % 3:
        c = (120, 130, 200)
        x = PLATZ[3] - 3
        for k, (dx, dy) in enumerate([(i, 0) for i in range(1, 6)] + [(6, i) for i in range(1, 9)] + [(5 - i, 9) for i in range(5)] + [(0, 8 - i) for i in range(8)]):
            if k % 3 != 2:
                b.setze(x + dx, 4 + dy, c)


def steigt(f, n):
    """Bei Null sausen die Ziffern eine nach der anderen in den Himmel, um so viele Zeilen."""
    u = f - KNALL - 4 * n
    return 0 if u < 0 else round(0.16 * u * u)


def schnecke(b, x, f, weit=1.0):
    """Schnecke nach links, ihr Haus ist eine große aufrechte Null; x = Mitte des Hauses, weit = so weit schaut sie heraus."""
    x = round(x)
    lang = (f // 7) % 2 if weit == 1 else -round(7 * (1 - weit))      # der Leib zieht sich beim Kriechen zusammen
    if weit < 0.3:
        return
    b.rechteck(x - 6 - lang, 12, 11 + lang, 2, LEIB)
    b.rechteck(x - 6 - lang, 13, 11 + lang, 1, LEIB_D)
    x0 = x - 9 - lang                                   # runder Kopf mit Auge und Mund, zwei dünne Fühler
    b.rechteck(x0, 9, 4, 4, LEIB)
    b.rechteck(x0 + 1, 8, 2, 1, LEIB)
    b.setze(x0 + 3, 7, LEIB_D)
    b.setze(x0 + 4, 6, (255, 120, 170))
    b.setze(x0, 7, LEIB_D)
    b.setze(x0 - 1, 6, (255, 120, 170))
    b.rechteck(x0 + 1, 9, 1, 1 if f % 40 < 3 else 2, (30, 16, 40))
    b.setze(x0, 12, (220, 60, 100))
    b.figur(x - 3, 2, NULL, {"y": GELB})


def extra(bild, f, leer):
    laut = f >= KNALL
    if laut:
        for t, x, y, r, c in FEUER:
            feuerblume(bild, f - KNALL - t, x, y, c, r, 30)
    # die Ziffern plumpsen in den Schnee
    for z, x, t in zip((DREI, ZWEI, EINS), PLATZ, FALLEN):
        if f >= t:
            u = (f - t) / 9
            y = 4 if u >= 1 else round(-10 + 14 * u * u)
            bild.figur(x - 3, y - steigt(f, PLATZ.index(x)), z, {"y": GELB})
            schneestaub(bild, x, 13, f - t - 9, 4)
    if FALLEN[2] + 14 <= f < SCHLAF:                    # bis die Schnecke dort ist
        luecke(bild, f)
    # die Schnecke mit der Null
    if KOMMT <= f < DA + 10:
        x = 74 - (74 - PLATZ[3]) * min(1, (f - KOMMT) / (DA - KOMMT))
        if f < DA:
            schnecke(bild, x, f)
        else:                                           # sie zieht sich zurück, und die Null sinkt an ihren Platz
            u = (f - DA) / 10
            schnecke(bild, PLATZ[3], f, 1 - u)
            bild.rechteck(PLATZ[3] - 3, 12, 7, 2, (14, 22, 84)) if u > 0.6 else None
            bild.figur(PLATZ[3] - 3, 2 + round(2 * u), NULL, {"y": GELB})
    elif f >= DA + 10:
        bild.figur(PLATZ[3] - 3, 4 - steigt(f, 3), NULL, {"y": GELB})
    # Maus und Bär warten und schlafen ein
    schlaeft = SCHLAF <= f < KNALL
    if laut and f >= KNALL + 6:
        baerchen(bild, 11, 13 - huepft(f, 2, 9), f, froh=True)
    else:
        schaubaer(bild, 11, 13, f, blick=1, zu_=schlaeft or SCHLAF - 26 <= f < SCHLAF - 14, staunt=KNALL <= f < KNALL + 6)
    maus(bild, 3, 13 - (huepft(f + 4, 2, 9) if f >= KNALL + 6 else 0), f, schal=(90, 210, 255), zu_=schlaeft or SCHLAF - 20 <= f < SCHLAF - 10)
    if schlaeft and f < DA + 6:
        zett(bild, f, 3, 4)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
