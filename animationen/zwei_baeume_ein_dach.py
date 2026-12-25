"""Es schneit und schneit, und die kleine Maus sitzt zwischen zwei Christbäumen im Schnee und friert. Da schauen sich die beiden Bäume an und beugen sich zueinander, bis sich ihre Spitzen berühren. Nun haben sie ein Dach über der Maus gemacht, und oben, wo sie sich treffen, geht ein Stern an."""
from szene import szene
from _form import mal
from _gestalten import huepft, maus
from _krimskrams import wegpunkt
from _kramkiste import winternacht
from _raffen import gerafft
from _rumpelkammer import maus_verschneit, spitzenstern
from _setzkasten import herzchen
from _stell import platzer, zu

NAME = "zwei_baeume_ein_dach"
TITEL = "Ein Dach aus zwei Bäumen"
MODELL = "Opus 5.6"

SCHAUEN, BEUGEN, DACH, TROCKEN, ENDE = 66, 92, 134, 146, 256
L, RE = 21, 43
#        von der Spitze bis zum Stamm, 9 breit
BAUM = ["....g....", "....g....", "...ggg...", "...ggg...", "..ggggg..", "..gRggg..", "..ggggg..", ".ggggggg.", ".ggggggg.", ".ggggggg.", ".ggggggg.", "gBgggggYg", "ggggggggg", "...sss..."]
FARBEN = {"g": (0, 150, 70), "s": (190, 116, 76), "R": (255, 80, 90), "B": (90, 190, 255), "Y": (255, 214, 60)}
FLOCKEN = ((4, 0), (13, 31), (30, 12), (35, 47), (50, 22), (58, 40), (26, 55), (39, 28))


def hinten(bild, f, leer):
    winternacht(bild, leer, ())


def extra(bild, f, leer):
    w = 10 * wegpunkt(f, ((BEUGEN, 0), (DACH, 1)))      # so weit neigen sich die Spitzen
    froh = f >= TROCKEN
    # Schnee: über der Maus bleibt er liegen, später auf dem Dach
    for x, versatz in FLOCKEN:
        y = ((f + versatz) * 0.28) % 18 - 2
        if f >= DACH - 20 and 14 < x < 50 and y > 2 or froh and (x < 12 or x > 52):
            continue
        bild.rechteck(x, round(y), 2, 1, (226, 234, 255))
    for x, s in ((L, 1), (RE, -1)):
        for r, zeile in enumerate(BAUM):                # jede Zeile rückt zur Mitte, oben am weitesten
            mal(bild, x + 0.5 + s * round(w * ((13 - r) / 13) ** 1.5), r, [zeile], FARBEN)
        gx, gy = x + s * round(w * (6 / 13) ** 1.5), 7
        schlaeft = f < SCHAUEN or zu(f, 50, 10)
        blick = s if f < BEUGEN + 14 else 0
        for d in (-1, 1):
            ex = round(gx) + (1 if d > 0 else -2)
            if schlaeft:
                bild.rechteck(ex, round(gy), 2, 1, (0, 100, 56))
            else:
                bild.rechteck(ex, round(gy) - 1, 2, 2, (255, 255, 255))
                bild.rechteck(ex + (blick > 0 or not blick and d < 0), round(gy) - 1 + (blick == 0), 1, 1 if not blick else 2, (30, 14, 36))
        bild.rechteck(round(gx) - 1, round(gy) + 2, 2 if schlaeft else 3, 1, (255, 120, 130))
    if f >= DACH - 2:                                   # der Stern, wo sie sich treffen
        spitzenstern(bild, 32, 0)
        platzer(bild, f, DACH, 32, 2, (255, 250, 200), 7, 12)
    # die Maus ist erst voller Schnee, dann schüttelt sie ihn ab
    if f < TROCKEN:
        zitt = (f // 2) % 2 if f < BEUGEN + 20 else 0
        if f < 26:                                      # erst ist sie grau, dann schneit sie langsam ein
            maus(bild, 32 + zitt, 13, f, schal=(255, 90, 110))
        elif f < 52:
            maus(bild, 32 + zitt, 13, f, schal=(255, 90, 110))
            bild.rechteck(30 + zitt, 9, 3 if f < 38 else 4, 1, (250, 252, 255))
            if f >= 38:
                bild.rechteck(30 + zitt, 10, 2, 2, (250, 252, 255))
        else:
            maus_verschneit(bild, 32 + zitt, 13, f)
    else:
        maus(bild, 32, 13 - huepft(f, 1, 10), f, schal=(255, 90, 110))
    if TROCKEN <= f < TROCKEN + 14:
        u = f - TROCKEN
        for s in (-1, 1):
            bild.setze(32 + s * (3 + u // 4), 11 + u // 7, (246, 249, 255))
    if f >= TROCKEN + 12:
        herzchen(bild, 7, 4 + (f // 10) % 2)
        herzchen(bild, 57, 4 + (f // 10 + 1) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 206)
