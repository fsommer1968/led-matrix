"""Die winzige Maus führt den Kater an der Leine spazieren, der Kater hält selbst eine Leine, und daran geht der Hund, und der führt den riesigen Elefanten. Auf einmal wird es ganz hinten straff, und alle müssen stehen bleiben und warten, denn der Elefant führt eine Schnecke aus."""
from szene import szene
from _beiwerk import ausruf, herz
from _buehne import draussen, weich
from _fundus import elefant
from _gestalten import maus
from _raffen import gerafft
from _schelme import schnecke
from _truhe import hund, kater

NAME = "gassi_gehen"
TITEL = "Wer führt hier wen?"
MODELL = "Opus 5.6"

HIMMEL = (58, 120, 214)
LEINEN = ((255, 60, 80), (255, 226, 90), (250, 250, 255), (255, 120, 220))
# Abstand hinter der Maus in Spalten
KATER, HUND, ELEFANT, SCHNECKE = 19, 43, 70, 130
STRAFF, WEITER, ENDE = 134, 196, 254


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL)
    for b in (bild, leer):
        for x in (12, 45):
            b.rechteck(x, 2, 8, 1, (150, 190, 246))
            b.rechteck(x + 2, 1, 4, 1, (150, 190, 246))


def leine(b, x0, y0, x1, y1, farbe, locker):
    """Leine zwischen zwei Pfoten, hängt durch, solange sie locker ist."""
    x0, x1 = round(x0), round(x1)                       # ganze Spalten, sonst entstehen Lücken
    n = max(1, abs(x1 - x0))
    for k in range(n + 1):
        p = k / n
        b.setze(x0 + round((x1 - x0) * p), y0 + (y1 - y0) * p + locker * 4 * p * (1 - p), farbe)


def extra(bild, f, leer):
    # die Reihe zieht vorbei; dann bleibt der Elefant an der Schnecke hängen
    vorn = -4 + 0.94 * min(f, STRAFF)
    if f >= WEITER:
        vorn += 0.06 * (f - WEITER)
    geht = f < STRAFF or f >= WEITER
    ruck = 1 if STRAFF <= f < STRAFF + 3 else 0
    ex = vorn - ELEFANT - ruck
    # die Schnecke kriecht gemächlich nach
    sx = vorn - SCHNECKE
    if f >= STRAFF:
        s0 = -4 + 0.94 * STRAFF - SCHNECKE
        sx = s0 + 27 * weich(f, STRAFF + 10, WEITER + 10) + (0.06 * (f - WEITER) if f >= WEITER else 0)
    locker = 1.0 if geht else 1.6
    hoch = (f // 4) % 2 if geht else 0
    # Schnecke und ihre Leine zuerst, dann alle anderen
    straff = max(0, 2.6 * weich(f, STRAFF + 8, WEITER)) if f >= STRAFF else 0.0
    if f > 100:
        leine(bild, ex - 9, 6, sx + 3, 9, LEINEN[3], straff)
        schnecke(bild, sx, 13, f)
    warten = STRAFF + 8 <= f < WEITER
    elefant(bild, ex, 13, f if geht else 0, [(0, 0), (0, 2), (0, 5)] if not warten else [(0, 0), (0, 2), (-1, 4)], links=warten, geht=geht, froh=False)
    hx = vorn - HUND
    if hx < 74:
        leine(bild, hx - 5, 8, ex + 8, 9, LEINEN[2], locker)
        hund(bild, hx, 13, f, geht=geht)
        bild.rechteck(round(hx) + 1, 9, 3, 1, LEINEN[1])
    kx = vorn - KATER
    if kx < 76:
        leine(bild, kx - 8, 9, hx + 2, 9, LEINEN[1], locker)
        kater(bild, kx, 13, f, geht=geht)
        bild.rechteck(round(kx) - 1, 10, 4, 1, LEINEN[0])
    if vorn < 80:
        leine(bild, vorn - 3, 11, kx + 3, 10, LEINEN[0], locker)
        maus(bild, vorn, 13 - hoch, f)
    if STRAFF + 2 <= f < STRAFF + 20:
        ausruf(bild, round(ex) - 12, 0)
    if f >= WEITER + 8:
        herz(bild, round(sx) + 6, 2 - (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 210)
