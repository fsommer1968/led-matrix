"""Links am Fenster sitzt der kleine Bär allein und rechts am Fenster gegenüber die Maus. Da wirft er ihr eine lange Lichterkette hinüber, und sie fängt das andere Ende. Ein buntes Licht nach dem anderen geht an, sie ziehen die Kette bis unter die Dächer hinauf, und darunter treffen sich die beiden im Schnee."""
from szene import szene
from _form import strich
from _gestalten import huepft, maus
from _kramkiste import LAMPEN, winternacht
from _krimskrams import wegpunkt
from _raffen import gerafft
from _setzkasten import herzchen
from _wunderkammer import schaubaer

NAME = "licht_von_haus_zu_haus"
TITEL = "Eine Lichterkette von Haus zu Haus"
MODELL = "Opus 5.6"

ROT, BLAU, DACH, WEISS, LICHT, RAHMEN = (206, 74, 70), (64, 120, 206), (110, 66, 150), (246, 249, 255), (255, 224, 130), (255, 246, 214)
WIRFT, FAENGT, LAMPE1, ALLE, RAUS, DA, ENDE = 44, 66, 78, 132, 150, 184, 258


def hinten(bild, f, leer):
    winternacht(bild, leer, ())


def haus(b, x0, farbe, spiegel, offen):
    """Haus am Bildrand, 18 breit, mit Schneedach, großem Fenster und einer Tür zur Straße hin; x0 = linke Spalte."""
    b.rechteck(x0, 3, 18, 11, farbe)
    b.rechteck(x0, 2, 18, 1, DACH)
    b.rechteck(x0 - (1 if spiegel else 0), 0, 19, 2, WEISS)
    fx = x0 + (1 if not spiegel else 6)
    b.rechteck(fx, 4, 11, 9, RAHMEN)
    b.rechteck(fx + 1, 5, 9, 7, LICHT)
    tx = x0 + (13 if not spiegel else 1)
    b.rechteck(tx, 6, 4, 8, LICHT if offen else (120, 60, 70))
    if not offen:
        b.setze(tx + (3 if not spiegel else 0), 10, (255, 214, 60))


def kette(f):
    """Zeile und Enden der Kette: erst hängt sie von Fenster zu Fenster, dann heben die beiden sie bis unter die Dächer."""
    q = wegpunkt(f, ((ALLE - 4, 0), (RAUS, 1)))
    return 10 + 8 * q, 53 - 8 * q, 7 - 5 * q


def extra(bild, f, leer):
    offen = f >= RAUS
    haus(bild, 0, ROT, False, offen)
    haus(bild, 46, BLAU, True, offen)
    froh = f >= DA
    # der Bär und die Maus: erst jeder in seinem Fenster
    if f < RAUS:
        wirft = WIRFT - 6 <= f < WIRFT + 6
        schaubaer(bild, 6, 12 - (1 if wirft else huepft(f, 1, 9) if f >= ALLE else 0), f, blick=1, froh=f >= ALLE)
        maus(bild, 57, 12 - (huepft(f + 4, 1, 9) if f >= FAENGT + 4 or WIRFT <= f < FAENGT else 0), f, links=True, schal=(60, 170, 90))
    # die Kette fliegt hinüber
    if f >= WIRFT:
        l, r, y0 = kette(f)
        p = min(1, (f - WIRFT) / (FAENGT - WIRFT))
        ex = l + (r - l) * p
        ey = y0 - 4 * 3.5 * p * (1 - p)
        sack = 1.3 * p
        orte = [(l + (ex - l) * k / 7, y0 + (ey - y0) * k / 7 + 4 * sack * k / 7 * (1 - k / 7)) for k in range(8)]
        strich(bild, orte, (170, 184, 236))
        for k in range(6):                              # an der Leine hängen sechs Lampen, noch dunkel
            x, y = orte[k + 1]
            x, y = round(x), round(y) + 1
            an = f >= LAMPE1 + 9 * k
            c = LAMPEN[k]
            if an and f >= ALLE and (f // 8 + k) % 4 == 0:
                c = tuple(v * 3 // 5 for v in c)
            bild.rechteck(x, y, 2, 2, c if an else (96, 104, 170))
            if an and f - LAMPE1 - 9 * k < 5:           # beim Angehen blitzt es
                for dx, dy in ((-1, 0), (2, 1), (0, 2), (1, -1)):
                    bild.setze(x + dx, y + dy, WEISS)
    if offen:                                           # sie kommen aus der Tür und treffen sich unter der Kette
        bx = wegpunkt(f, ((RAUS, 14), (DA - 6, 27)))
        mx = wegpunkt(f, ((RAUS, 49), (DA - 6, 35)))
        schaubaer(bild, bx, 13, f, blick=1, froh=froh)
        maus(bild, mx, 13 - (huepft(f + 4, 1, 9) if froh else (f // 3) % 2), f, links=True, schal=(90, 230, 130))
    if froh and f > DA + 6:
        herzchen(bild, 41, 7 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)
