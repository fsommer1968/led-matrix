"""Der Hund zieht die Maus auf dem Schlitten durch den Schnee, schneller und schneller, da reißt das Seil. Er merkt nichts und rennt allein davon, und die Maus sitzt da und schaut ihm nach. Da kommt er auf der anderen Seite wieder herein, einmal um die ganze Welt, stößt von hinten an den Schlitten, und nun schiebt er."""
from szene import szene
from _beiwerk import ausruf, frage
from _flohmarkt import strecke
from _gestalten import huepft, maus
from _klimperkasten import schlitten
from _krimskrams import schneestaub
from _kramkiste import winternacht
from _raffen import gerafft
from _setzkasten import SCHATTEN, herzchen, tanne
from _stell import platzer
from _truhe import hund

NAME = "hund_schiebt_schlitten"
TITEL = "Einmal um die ganze Welt"
MODELL = "Opus 5.6"

REISST, STEHT, ALLEIN, KOMMT, STOESST, SCHIEBT, FROH, ENDE = 78, 100, 122, 150, 182, 192, 206, 262
SX = 24
FERN = (24, 92, 104)


def hinten(bild, f, leer):
    winternacht(bild, leer, ())


def gefahren(f):
    """Wie viele Spalten ist die Landschaft schon vorbeigezogen?"""
    def tempo(g):
        if g < REISST:
            return 0.5 + 0.9 * min(1, g / 50)
        if g < STEHT:
            return 1.4 * (1 - (g - REISST) / (STEHT - REISST))
        if g < STOESST:
            return 0.0
        return min(1.0, (g - STOESST) / 16)
    return sum(tempo(g) for g in range(f))


def extra(bild, f, leer):
    s = gefahren(f)
    muster = [(x, lambda b, px: tanne(b, px, 13, FERN, False)) for x in (10, 40, 66, 92, 148, 177, 208, 238)]
    strecke(bild, s, muster)
    for k in range(16):                                 # Spuren im Schnee ziehen mit
        x = k * 21 + 4 - s
        if 0 <= x < 62:
            bild.rechteck(round(x), 14, 3, 1, SCHATTEN)
    froh = f >= FROH
    # der Schlitten mit der Maus
    stoss = 2 if STOESST <= f < STOESST + 4 else 0
    sx = SX + stoss
    ruckelt = 1 if STOESST <= f < STOESST + 3 else 0
    hop = huepft(f, 2, 9) if froh and (f // 18) % 2 == 0 else 0
    links = STOESST - 14 <= f < SCHIEBT + 4
    schlitten(bild, sx, 13 - ruckelt, lambda b: maus(b, sx - 1, 8 - ruckelt - hop, f, links=links, schal=(255, 214, 60)))
    # der Hund
    if f < REISST + 40:
        dx = 50 if f < REISST else 50 + 0.9 * (f - REISST) + 0.02 * (f - REISST) ** 2
        lauf = (f // 3) % 2
        if dx < 74:
            hund(bild, dx, 13 - lauf, f, geht=True)
        if f < REISST:                                  # das Seil ist straff gespannt
            for x in range(sx + 7, 45):
                bild.setze(x, 10 + (1 if (x + f // 2) % 9 == 0 and f > REISST - 16 else 0), (255, 170, 90))
        else:                                           # die beiden Enden
            for k in range(6):
                bild.setze(dx - 7 - k, 10 + k // 3 + (f // 3) % 2, (255, 170, 90))
    if f >= REISST:
        for k in range(5):
            bild.setze(sx + 7 + k, 11 + min(2, k), (255, 170, 90))
        platzer(bild, f, REISST, 37, 9, (255, 255, 200), 6, 12)
    if f >= KOMMT:
        if f < STOESST:
            dx = -10 + (sx - 14 + 10) * (f - KOMMT) / (STOESST - KOMMT)
            hund(bild, dx, 13 - (f // 3) % 2, f, geht=True)
        else:
            hund(bild, sx - 14 - (1 if froh and (f // 6) % 2 else 0), 13 - ((f // 3) % 2 if f > SCHIEBT else 0), f, geht=f > SCHIEBT, froh=True)
    schneestaub(bild, sx, 13, f - STOESST, 7)
    # Zeichen
    if REISST + 4 <= f < STEHT + 6:
        ausruf(bild, sx + 3, 0)
    if ALLEIN <= f < KOMMT + 6:
        frage(bild, sx + 2, 0, (255, 214, 0))
    if froh:
        herzchen(bild, 38, 2 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 206)
