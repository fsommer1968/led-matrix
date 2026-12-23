"""Vier Kerzen mit Gesichtern stehen in einer Reihe, die größte schaut stolz auf die kleinste hinunter, da fährt der Wind durchs Zimmer und bläst eine nach der anderen aus. Nur die kleinste brennt im Schutz der Großen weiter, sie gibt der nächsten das Licht, so wandert es bis zur größten, und die verneigt sich vor ihr."""
import math

from szene import szene
from _buehne import weich
from _manege import herzen
from _raffen import gerafft
from _stell import zu

NAME = "kleinste_kerze"
TITEL = "Die kleinste Kerze"
MODELL = "Opus 5.6"

WAND = ((14, 10, 44), (44, 22, 62), (72, 32, 72), (98, 42, 78), (126, 54, 80))    # je nachdem, wie viele brennen
TISCH, TISCH_D = (214, 140, 84), (140, 84, 56)
X = (9, 24, 39, 54)
HOCH = (4, 6, 8, 10)
FARBE = ((255, 215, 90), (90, 210, 130), (90, 160, 255), (240, 60, 80))
WACHS = (255, 250, 235)
WIND, AUS, DUNKEL, ENDE = 44, (999, 88, 76, 62), 100, 254
AN = (0, 146, 170, 194)                                 # ab hier brennt sie wieder
SPRUNG, VERNEIGT = 128, 212


def brennt(k, f):
    return not AUS[k] <= f < AN[k]


def hinten(bild, f, leer):
    n = sum(brennt(k, f) for k in range(4))
    bild.rechteck(0, 0, 64, 14, WAND[n])
    leer.rechteck(0, 0, 64, 14, WAND[4])
    for b in (bild, leer):
        b.rechteck(0, 14, 64, 1, TISCH)
        b.rechteck(0, 15, 64, 1, TISCH_D)


def flamme(b, f, x, y, neigung=0):
    """Flamme auf dem Docht, unterste Zeile y; neigung > 0 = nach links gedrückt."""
    z = (f // 4) % 2
    b.rechteck(round(x) - 1, y, 2, 1, (255, 120, 30))
    b.rechteck(round(x - 1 - 0.6 * neigung), y - 1, 2, 1, (255, 200, 50))
    if neigung < 2:
        b.rechteck(round(x - 1 - 1.2 * neigung) + (z if not neigung else 0), y - 2, 1, 1, (255, 240, 150))
    else:
        b.setze(round(x) - 3, y - 1, (255, 240, 150))


def kerze(b, k, x, unten, f, blick=0, augen="auf", mund="froh", kuerzer=0, neigung=0):
    h = HOCH[k] - kuerzer
    x, oben = round(x), unten - h + 1
    b.rechteck(x - 3, oben, 6, h, FARBE[k])
    b.rechteck(x - 3, oben, 6, 1, WACHS)                # weißes Wachs oben, ein Tropfen läuft
    b.setze(x + 2, oben + 1, WACHS)
    ay = oben + 1
    dunkel = (24, 14, 44)
    if augen == "zu" or zu(f, 46, 9 + 8 * k):
        for dx in (-2, 1):
            b.setze(x + dx + blick, ay, (110, 60, 70))
    else:
        for dx in (-2, 1):
            b.setze(x + dx + blick, ay, dunkel)
            if augen == "weit":
                b.setze(x + dx + blick, ay, WACHS)
    if mund == "froh":
        b.rechteck(x - 1 + blick, ay + 1, 2, 1, (200, 40, 70) if k != 3 else (120, 10, 40))
    elif mund == "o":
        b.setze(x + blick, ay + 1, dunkel)
        b.setze(x - 1 + blick, ay + 1, dunkel)
    if brennt(k, f):
        flamme(b, f, x, oben - 1, neigung)
    else:
        b.setze(x, oben - 1, (90, 80, 90))              # nur der Docht
        u = f - AUS[k]
        if u < 26:
            for q in range(3):
                b.setze(x + (q + u // 5) % 2, oben - 2 - (u // 4 + q * 2) % 6, (150, 150, 180))


def satz(f, t, hoch, hin):
    """Zeilen über dem Tisch: kleine Hüpfer unterwegs, ein großer Satz beim Anzünden."""
    if t - 8 <= f <= t + 4:
        return round((hoch + 0.4) * math.sin(math.pi * (f - t + 8) / 12))
    return round(abs(math.sin(f * 0.6))) if 0.02 < hin < 0.98 else 0


def extra(bild, f, leer):
    # der Wind kommt von rechts
    if WIND <= f < DUNKEL:
        for q in range(4):
            x0 = 64 - (f - WIND) * 3 + 21 * q
            x0 = x0 % 84 - 10 if f < DUNKEL - 8 else x0
            bild.rechteck(x0, (1, 4, 9, 6)[q], 9, 1, (190, 210, 255))
    for k in (3, 2, 1, 0):
        x, unten, blick, augen, mund, kurz, neig = X[k], 13, 0, "auf", "froh", 0, 0
        if f < WIND:                                    # die Große schaut stolz hinunter, die Kleine hinauf
            blick = -1 if k else 1
            if k == 0:
                mund = "o" if (f // 12) % 2 else "froh"
            if k == 3 and (f // 14) % 2:
                augen = "zu"
        elif f < DUNKEL:
            mund, neig = "o", 1 if (f // 3) % 2 else 2
            if k == 0:
                augen, neig = "zu", 1
            if f >= AUS[k]:
                neig = 0
        elif not brennt(k, f):
            augen, mund, blick = "auf", "o", -1
        if k == 0 and f >= DUNKEL:
            if f < SPRUNG:
                blick = 1
            elif f < AN[1] + 14:                        # sie hüpft zur Nachbarin und gibt ihr das Licht
                hin = weich(f, SPRUNG, AN[1] - 4) * (1 - weich(f, AN[1] + 2, AN[1] + 14))
                x = X[0] + 9 * hin
                unten = 13 - satz(f, AN[1], 3, hin)
                blick = 1
        if k in (1, 2) and AN[k] + 8 <= f < AN[k + 1] + 12:
            hin = weich(f, AN[k] + 8, AN[k + 1] - 3) * (1 - weich(f, AN[k + 1] + 1, AN[k + 1] + 12))
            x = X[k] + 8 * hin
            unten = 13 - satz(f, AN[k + 1], 3, hin)
            blick = 1
        if f >= VERNEIGT:
            if k:
                blick = -1
                kurz = round(2 * (k if k < 3 else 2.5) * weich((f - VERNEIGT) % 40, 0, 8) * (1 - weich((f - VERNEIGT) % 40, 24, 32)) * 0.6)
                augen = "zu" if kurz else "auf"
            else:
                unten = 13 - (2 if (f // 5) % 2 else 0)
        kerze(bild, k, x, unten, f, blick, augen, mund, kurz, neig)
    if f >= VERNEIGT + 4:
        herzen(bild, f, VERNEIGT + 4, ((14, 6),))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
