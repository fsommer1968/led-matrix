"""Die große Turmuhr hat kein Zifferblatt mehr, da ist nur ein rundes dunkles Loch, und keiner weiß, wann das neue Jahr anfängt. Da wandert der volle Mond über den Himmel und bleibt genau hinter dem Loch stehen. Auf einmal leuchtet die Uhr wieder, die Zeiger springen auf zwölf, und das Feuerwerk platzt."""
import math

from szene import szene
from _beiwerk import ausruf, frage
from _form import strich
from _gestalten import huepft, maus
from _krabbelkiste import ruck
from _krimskrams import wegpunkt
from _kramkiste import winternacht
from _raffen import gerafft
from _rappelkiste import runde
from _sammelsurium import mond
from _strahlen import strahlen
from _wunderkammer import schaubaer

NAME = "mond_als_zifferblatt"
TITEL = "Die Mond-Uhr"
MODELL = "Opus 5.6"

HIMMEL, LOCH = (14, 22, 84), (8, 12, 48)
STEIN, STEIN_D, DACH = (124, 116, 190), (88, 80, 150), (236, 80, 90)
X, Y, R = 32, 7, 5
KOMMT, DAHINTER, SPRINGT, ZWOELF, KNALL, ENDE = 48, 118, 134, 150, 160, 262


def hinten(bild, f, leer):
    winternacht(bild, leer, ((47, 2), (57, 1), (63, 6)))
    mx = wegpunkt(f, ((KOMMT, -8), (DAHINTER, X)))
    if f >= KOMMT and mx < X - 0.5:                     # der Mond zieht hinter den Turm
        mond(bild, mx, Y, 5, f, blick=1)


def zeiger(b, w, lang, farbe):
    """Zeiger ab der Mitte; w = 0 zeigt nach oben, im Uhrzeigersinn."""
    strich(b, [(X, Y), (X + lang * math.sin(w), Y - lang * math.cos(w))], farbe)


def extra(bild, f, leer):
    # der Turm mit dem runden Loch
    mx = wegpunkt(f, ((KOMMT, -8), (DAHINTER, X)))
    for y in range(1, 14):
        halb = 9 if y > 1 else 7
        for x in range(X - halb, X + halb + 1):
            d = math.hypot(x - X, y - Y)
            if d > R + 0.2:
                rand = d <= R + 1.1
                bild.setze(x, y, STEIN_D if rand or x == X + halb else STEIN)
            else:                                       # durch das Loch sieht man den Himmel oder den Mond
                hell = math.hypot(x - mx, y - Y) <= 5.2
                bild.setze(x, y, (255, 238, 176) if hell else LOCH)
    bild.rechteck(X - 10, 13, 21, 1, STEIN_D)
    bild.rechteck(X - 6, 0, 13, 1, DACH)
    bild.rechteck(X - 9, 1, 19, 1, DACH)
    # die Zeiger hängen schlaff herunter und springen dann auf zwölf
    an = f >= DAHINTER - 4
    farbe = (180, 40, 80) if an else (150, 156, 220)
    p = wegpunkt(f, ((SPRINGT, 0), (ZWOELF, 1)))
    if f < ZWOELF:
        w1, w2 = math.pi * (1 - p) + 0.35 * (1 - p), -math.pi * (1 - p) - 0.35 * (1 - p)
    else:
        w1 = 0.5 * ruck(f - ZWOELF, 1.0, 4.0, 20)
        w2 = -w1
    zeiger(bild, w1, 4, farbe)
    zeiger(bild, w2, 3, farbe)
    if an:                                              # Punkte für 12, 3, 6 und 9
        for dx, dy in ((0, -5), (5, 0), (0, 5), (-5, 0)):
            bild.setze(X + dx, Y + dy, (180, 40, 80))
    if f >= KNALL + 20:                                 # nun lacht der Mond durch die Uhr
        zu = f % 44 < 5
        for s in (-1, 1):
            bild.rechteck(X + 2 * s, Y - 1 + zu, 1, 1 if zu else 2, (60, 40, 90))
        bild.setze(X - 2, Y + 2, (60, 40, 90))
        bild.setze(X + 2, Y + 2, (60, 40, 90))
        bild.rechteck(X - 1, Y + 3, 3, 1, (60, 40, 90))
    froh = f >= KNALL
    schaubaer(bild, 48, 13 - (huepft(f, 2, 9) if froh else 0), f, blick=0 if froh else -1, froh=froh)
    maus(bild, 58, 13 - (huepft(f + 4, 2, 9) if froh else 0), f, links=True, schal=(255, 90, 110))
    if 14 <= f < KOMMT + 6:
        frage(bild, 58, 2)
    if DAHINTER <= f < SPRINGT:
        ausruf(bild, 58, 2)
    strahlen(bild, f, KNALL, 17, 5, ((255, 250, 210), (255, 90, 120)), 4, HIMMEL, 30)
    strahlen(bild, f, KNALL + 12, 6, 5, ((255, 250, 210), (110, 236, 130)), 4, HIMMEL, 30)
    strahlen(bild, f, KNALL + 38, 17, 5, ((255, 250, 210), (110, 200, 255)), 4, HIMMEL, 30)
    strahlen(bild, f, KNALL + 50, 6, 5, ((255, 250, 210), (255, 214, 60)), 4, HIMMEL, 30)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 206)
