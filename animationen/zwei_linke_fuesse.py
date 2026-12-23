"""Der Bär hat zwei linke Füße, beide rote Schuhe zeigen nach links, und sooft er auch mit der Maus tanzen will, tanzt er immer weiter von ihr fort und links zum Bild hinaus. Da kommt er rechts wieder herein, genau hinter ihr, sie nimmt ihn an der Pfote, und nun tanzen sie zusammen immer im Kreis herum durch das Bild."""
from szene import szene
from _beiwerk import BAER, BAERF, ausruf, frage, herz
from _buehne import huepft, weich
from _form import mal
from _gestalten import maus
from _manege import note
from _raffen import gerafft
from _stell import zimmer, zu

NAME = "zwei_linke_fuesse"
TITEL = "Der Bär mit den zwei linken Füßen"
MODELL = "Opus 5.6"

WAND = (72, 44, 130)
SCHUH = ["..rr", "rrrr"]
LOS, FORT, WIEDER, DA, TANZ, ENDE = 34, 104, 112, 146, 160, 262
MX, TAKT = 47, 14
WEIT = 78                                               # nach so vielen Spalten kommen sie rechts wieder herein


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, (240, 170, 110), (160, 100, 80))
    for b in (bild, leer):
        for n, x in enumerate(range(2, 62, 6)):         # Wimpel
            c = ((255, 90, 110), (255, 220, 80), (110, 220, 255))[n % 3]
            b.rechteck(x, 0, 3, 1, c)
            b.setze(x + 1, 1, c)


def baer(b, x, f, hebt=0, froh=False, schaut=0, schreck=False):
    """Bär mit zwei linken Schuhen; hebt = 1 (linker) oder 2 (rechter Schuh in der Luft)."""
    z = list(BAER[:-1])
    if froh and (f // 9) % 2 or zu(f, 50, 16):
        z[2] = "bbnbbbbnbb"
    elif schaut > 0:
        z[2] = "bbbkbbbbkb"
    elif schaut < 0:
        z[2] = "bkbbbbkbbb"
    if froh or schreck:
        z[5] = ".bbbkkbbb."
    hoch = 1 if hebt else 0
    mal(b, x, 12 - hoch, z, {**BAERF, "r": (250, 60, 80)})
    x0 = round(x) - 6
    for n in (0, 1):
        y = 13 - (1 if hebt == n + 1 else 0)
        for dy, r in enumerate(SCHUH):
            for dx, c in enumerate(r):
                if c != ".":
                    b.setze(x0 + 6 * n + dx, y - 1 + dy, (255, 60, 80))


def schritt(f, t0):
    """Tanzschritte nach links: je Takt fünf Spalten; liefert (Weg, gehobener Schuh)."""
    u = max(0, f - t0)
    n, r = divmod(u, TAKT)
    weg = 5 * (n + weich(r, 1, TAKT - 4))
    return weg, (0 if u == 0 or r > TAKT - 4 else 1 if r < 5 else 2)


def extra(bild, f, leer):
    if f < TANZ:
        # die Maus wartet auf ihren Tänzer
        ueberrascht = DA - 6 <= f < TANZ - 4
        links = f < DA - 4
        y = 13 - (huepft(f, 1, 7) if LOS - 20 < f < LOS + 14 else 2 if DA - 6 <= f < DA else 0)
        maus(bild, MX, y, f, links=links)
        bild.rechteck(MX - (0 if links else 2), y - 5, 2, 1, (255, 90, 170))
        if f < FORT + 6:                                # er tanzt nach links davon
            weg, hebt = schritt(f, LOS)
            weg *= 1.9
            baer(bild, 33 - weg, f, hebt, schaut=1 if (f // 14) % 2 or f < LOS else -1, schreck=LOS + 10 < f)
        if LOS + 40 <= f < WIEDER + 10:
            frage(bild, 39, 3, (255, 230, 90))
        if f >= WIEDER:                                 # und rechts wieder herein
            weg, hebt = schritt(f, WIEDER)
            baer(bild, max(57, 72 - weg * 1.4), f, hebt if 72 - weg * 1.4 > 57 else 0, schaut=-1)
        if ueberrascht:
            ausruf(bild, 40, 3)
    else:                                               # jetzt tanzen sie zusammen
        weg, hebt = schritt(f, TANZ)
        weg *= 2.3
        for wo in (0, WEIT):
            bx, mx = 57 - weg + wo, MX - weg + wo
            if bx > -8 and mx < 76:
                baer(bild, bx, f, hebt, froh=True)
                y = 13 - (1 if hebt == 1 else 0)
                maus(bild, mx, y, f, links=True, zu_=(f // 9) % 2 == 0)
                bild.rechteck(round(mx), y - 5, 2, 1, (255, 90, 170))
                herz(bild, round(mx) - 8, 3 - (f // 7) % 2)
    # Musik
    if 8 < f < LOS + 50:
        note(bild, 55 + (f // TAKT) % 2 * 3, 4 - (f // 7) % 2, (255, 230, 120))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
