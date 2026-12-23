"""Nach dem Schneeschauer steht ein Regenbogen über der Wiese, und daneben bibbert der Bär vor Kälte. Da packt die Maus das eine Ende und wirft es ihm zu, der ganze Regenbogen rutscht vom Himmel herunter und wickelt sich dem Bären Runde um Runde um den Hals, und nun hat er den buntesten Schal der Welt."""
import math

from szene import szene
from _beiwerk import baer, herz
from _buehne import SCHATTEN, SCHNEE, draussen, weich
from _gestalten import huepft, maus
from _raffen import gerafft

NAME = "regenbogenschal"
TITEL = "Der Regenbogenschal"
MODELL = "Opus 5.6"

HIMMEL = (56, 96, 176)
FARBEN = ((255, 60, 80), (255, 210, 60), (70, 210, 100), (80, 150, 255))
CX, CY, R0, BX = 18, 19, 19, 53                         # Mitte und Halbmesser des Bogens, Platz des Bären
GEHT, PACKT, WIRFT, DRAN, LEER, FERTIG, ENDE = 14, 36, 46, 60, 160, 170, 254


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL, SCHNEE, SCHATTEN)


def extra(bild, f, leer):
    # der Regenbogen: bis zum Winkel weg ist er links schon verschwunden
    weg = math.pi * weich(f, DRAN + 4, LEER)
    band = f >= WIRFT and f < FERTIG
    for k, c in enumerate(FARBEN):
        r = R0 - k
        for n in range(180):
            w = math.pi * n / 180                       # 0 = rechter Fuß, pi = linker Fuß
            if w > math.pi - weg:
                break
            x, y = CX + r * math.cos(w), CY - r * math.sin(w)
            if y > 13:
                continue
            if band and w < math.pi / 2 and y > 9 + k:
                continue                                # unten rechts führt das Band schon hinüber
            bild.setze(x, y, c)
    # das Band vom Bogen zum Hals des Bären
    if WIRFT <= f < FERTIG:
        p = weich(f, WIRFT, DRAN)
        ende = 37 + (BX - 5 - 37) * p
        los = weich(f, LEER - 6, FERTIG)                # das linke Ende rutscht nach
        for k, c in enumerate(FARBEN):
            y = 9 + k
            anfang = CX + math.sqrt(max(0, (R0 - k) ** 2 - (CY - y) ** 2))
            anfang += (BX - 5 - anfang) * los
            for x in range(round(anfang), round(ende) + 1):
                hub = 0 if f >= DRAN else -round(3 * math.sin(math.pi * p) * (x - anfang) / 14)
                welle = round(0.7 * math.sin(x * 0.5 - f * 0.5)) if DRAN <= f < LEER else 0
                bild.setze(x, y + hub + welle, c)
    # der Bär bibbert, dreht sich und wird eingewickelt
    kalt = f < DRAN
    dreht = DRAN + 4 <= f < FERTIG
    x = BX + ((f // 2) % 2 if kalt and f % 24 < 14 else 0) + (round(math.sin(f * 0.7)) if dreht else 0)
    froh = f >= FERTIG + 4
    hebt = (f // 9) % 2 if froh else 0
    baer(bild, x, 13 - hebt, f, froh=froh, zu_=dreht and (f // 6) % 2)
    if f >= DRAN:                                       # der Schal wird Runde um Runde dicker
        n = 1 + min(3, int(3.99 * weich(f, DRAN, LEER)))
        breit = 5 + round(1.6 * weich(f, DRAN, LEER))
        for k in range(n):
            y = (8 if n == 4 else 9) + k
            w = breit - (1 if k == 0 and n > 2 else 0)
            for q in range(round(x) - w, round(x) + w):
                bild.setze(q, y - hebt, FARBEN[(k + (0 if not dreht else (q + f // 2) // 8)) % 4])
    if f >= FERTIG:                                     # ein Zipfel flattert
        for q in range(8):
            for k in range(2):
                bild.setze(BX - 7 - q, 10 + k + round(0.9 * math.sin(q * 0.7 - f * 0.3)) - hebt, FARBEN[(q // 2) % 4])
    # die Maus packt das Ende und wirft es hinüber
    mx = -5 + 30 * weich(f, 0, GEHT + 8) + 4 * weich(f, PACKT - 10, PACKT) - 6 * weich(f, DRAN, DRAN + 16)
    freut = f >= FERTIG or WIRFT <= f < DRAN
    maus(bild, mx, 13 - (huepft(f, 2, 8) if freut else 0), f, zu_=f >= FERTIG and (f // 8) % 2)
    if froh:
        herz(bild, 39, 4 - (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 190)
