"""Hinter dem weißen Hügel zieht ein goldener Stern vorbei, und die drei Könige laufen ihm eilig nach. Bleibt er stehen, dann bleiben sie auch stehen, und läuft er weiter, dann laufen sie auch. Da ist der Hügel zu Ende, und unter dem Stern kommt ein Christbaum hervor, den trägt der kleine Bär nach Hause."""
from szene import szene
from _beiwerk import ausruf
from _form import mal
from _gestalten import huepft
from _krimskrams import wegpunkt
from _kramkiste import winternacht
from _raffen import gerafft
from _rumpelkammer import spitzenstern
from _setzkasten import herzchen
from _tiere import koenig
from _wunderkammer import schaubaer

NAME = "koenige_folgen_dem_baum"
TITEL = "Dem Stern nach"
MODELL = "Opus 5.6"

HALT1, LOS1, HALT2, LOS2, RAUS, FROH, ENDE = 56, 84, 112, 138, 176, 200, 262
STERN = ((0, 1), (HALT1, 21), (LOS1, 21), (HALT2, 35), (LOS2, 35), (RAUS, 55))
ZUG = ((4, -10), (HALT1 + 6, 23), (LOS1 + 6, 23), (HALT2 + 6, 37), (LOS2 + 6, 37), (RAUS - 14, 40))
BAUM = ["...g...", "..ggg..", ".grggg.", "..ggg..", ".ggbgg.", "ggggggg"]
FERN, RAND = (100, 92, 180), (236, 242, 255)


def hoehe(x):
    """Zeilen des Hügels über dem Boden in Spalte x."""
    if x <= 39:
        return 10 if x % 17 > 3 else 11
    return max(0, round(10 - ((x - 39) / 9) ** 2 * 10))


def hinten(bild, f, leer):
    winternacht(bild, leer, ((13, 1), (44, 2), (61, 5)))
    # Bär und Baum laufen hinter dem Hügel
    sx = wegpunkt(f, STERN)
    laeuft = f < HALT1 or LOS1 <= f < HALT2 or LOS2 <= f < RAUS
    hop = (f // 4) % 2 if laeuft else huepft(f, 1, 9) if f >= FROH else 0
    schaubaer(bild, sx, 13 - (0 if f < FROH else hop), f, blick=-1 if RAUS <= f < FROH else 0 if f >= FROH else 1, froh=f >= FROH)
    mal(bild, sx + 0.5, 7 - hop, BAUM, {"g": (0, 160, 74), "r": (255, 90, 100), "b": (90, 190, 255)})
    spitzenstern(bild, sx, 0)
    hoch = hop if f >= FROH else 0
    for s in (-4, 4):                                   # er hält ihn mit beiden Armen hoch
        bild.rechteck(round(sx) + s, 5 - hoch, 1, 5, (190, 114, 54))
        bild.setze(round(sx) + s, 5 - hoch, (236, 180, 116))
    for b in (bild, leer):
        for x in range(50):
            h = hoehe(x)
            if h:
                b.rechteck(x, 14 - h, 1, h, FERN)
                b.rechteck(x, 14 - h, 1, 1 if x < 41 else 2 if h > 2 else h, RAND)


def extra(bild, f, leer):
    kx = wegpunkt(f, ZUG)
    laeuft = f < HALT1 + 6 or LOS1 + 6 <= f < HALT2 + 6 or LOS2 + 6 <= f < RAUS - 14
    froh = f >= FROH
    for n in (2, 1, 0):
        hop = huepft(f + 4 * n, 1, 9) if froh else (f // 4 + n) % 2 if laeuft else 0
        koenig(bild, kx - 8 * n, 13 - hop, f, n, geht=laeuft)
    if RAUS - 6 <= f < FROH:
        ausruf(bild, 48, 2)
    if froh and f > FROH + 6:
        herzchen(bild, 48, 1 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 206)
