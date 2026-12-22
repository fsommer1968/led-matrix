"""Dem Weihnachtsmann reißt der Sack, und alle Geschenke purzeln in den Schnee, da klappt der Pelikan seinen riesigen Schnabel auf und schaufelt sie hinein. Mit prall gefülltem Kehlsack watschelt er zum Christbaum und spuckt dort eines nach dem anderen aus."""
import math

from szene import eff, szene
from _buehne import draussen, weich
from _form import TANNE, bunt, oval, strich, tannenbaum
from _stell import platzer, stell, zu

NAME = "pelikansack"
TITEL = "Der Pelikansack"
MODELL = "Opus 5.6"

HIMMEL = (18, 32, 96)
WEISS, FEDER, SCHNABEL, SACK_P = (255, 255, 255), (185, 200, 235), (255, 140, 30), (255, 205, 90)
JUTE, JUTE_D = (205, 150, 85), (140, 90, 40)
FARBEN = [(235, 40, 60), (60, 140, 255), (190, 70, 230)]
BAND = (255, 215, 60)
LIEGT = [22, 29, 36]                                    # hier liegen die Päckchen
ZIEL = [59, 53, 47]                                     # hier stehen sie zum Schluss
TX = 53
REISST, KOMMT, SCHAUFELT, DREHT, GEHT, DA, SPUCKT, FREUT, ENDE = 26, 38, (64, 77, 90), 102, 106, 128, (132, 143, 154), 168, 197


def hinten(bild, f, leer):
    draussen(bild, leer, himmel=HIMMEL)
    for b in (bild, leer):
        tannenbaum(b, TX, 2, 12, hell=TANNE)
        for n, (dx, y) in enumerate(((-1, 5), (2, 8), (-4, 9))):
            b.setze(TX + dx, y, bunt(n))
        b.rechteck(TX, 1, 1, 2, (255, 220, 70))


def paket(bild, x, y, n):
    x, y = round(x), round(y)
    bild.rechteck(x - 2, y - 4, 5, 5, FARBEN[n])
    bild.rechteck(x, y - 4, 1, 5, BAND)
    bild.rechteck(x - 2, y - 2, 5, 1, BAND)


def pakete(bild, f):
    for n in range(3):
        a = REISST + 4 * n
        if f < a:
            continue
        if f < a + 16:                                  # purzelt heraus
            p = (f - a) / 16
            paket(bild, 13 + (LIEGT[n] - 13) * p, 9 + 4 * p - 14 * p * (1 - p), n)
        elif f < SCHAUFELT[2 - n] + 5:
            paket(bild, LIEGT[n], 13, n)
    for k in range(3):                                  # wieder ausgespuckt, das letzte zuerst
        a = SPUCKT[k]
        n = k
        if a <= f < a + 14:
            p = (f - a) / 14
            paket(bild, 42 + (ZIEL[k] - 42) * p, 6 + 7 * p - 16 * p * (1 - p), n)
        elif f >= a + 14:
            paket(bild, ZIEL[k], 13, n)


def pelikan(bild, f):
    if f < KOMMT:
        return
    voll = sum(f >= t + 5 for t in SCHAUFELT) - sum(f >= t for t in SPUCKT)
    links = f < DREHT
    s = -1 if links else 1
    # Weg: von rechts herein, Halt vor jedem Päckchen
    halte = [LIEGT[2] + 13, LIEGT[1] + 13, LIEGT[0] + 13]
    if f < SCHAUFELT[0] - 6:
        x, laeuft = 82 - (82 - halte[0]) * (f - KOMMT) / (SCHAUFELT[0] - 6 - KOMMT), True
    elif f < DREHT:
        k = sum(f >= t + 7 for t in SCHAUFELT)
        k = min(k, 2)
        x = halte[k] if f >= SCHAUFELT[k] - 2 else halte[k] + 7 * (SCHAUFELT[k] - 2 - f) / 5 if k else halte[0]
        laeuft = f < SCHAUFELT[k] - 2 and k > 0
    else:
        x, laeuft = halte[2] - 6 * weich(f, GEHT, DA), GEHT <= f < DA
    tief = 0                                            # Kopf im Schnee beim Schaufeln
    for t in SCHAUFELT:
        tief = max(tief, 7 * math.sin(math.pi * min(1, max(0, (f - t + 4) / 12))))
    tief = round(tief)
    spuckt = any(t - 3 <= f < t + 5 for t in SPUCKT)
    hub = (f // 4) % 2 if laeuft else (f // 7) % 2 if f >= FREUT else 0
    x = round(x)
    oval(bild, x, 9 - hub, 4.6, 2.8, WEISS)
    bild.rechteck(x - 2 * s - 2, 8 - hub, 5, 2, FEDER)
    bild.rechteck(x - 6 * s, 7 - hub, 2, 2, FEDER)
    for k, dx in enumerate((-1, 2)):
        d = (f // 4 + k) % 2 if laeuft else 0
        bild.rechteck(x + dx, 12, 1, 2 - d, SCHNABEL)
        bild.rechteck(x + dx + (s if s > 0 else -1), 13 - d, 1, 1, SCHNABEL)
    kx, ky = x + 5 * s, 2 - hub + tief
    strich(bild, [(x + 3 * s, 8 - hub), (x + 4 * s, 5 - hub + tief // 2), (kx, ky + 1)], WEISS, 2)
    bild.rechteck(kx - 1, ky - 1, 4, 3, WEISS)
    auge = (15, 15, 40) if not zu(f, 46) else FEDER
    bild.setze(kx + (2 if s > 0 else 0) - (0 if s > 0 else 0), ky, auge)
    # der große Schnabel: oben schmal, unten der dehnbare Kehlsack
    a = kx + (3 if s > 0 else -2)
    offen = 1 if tief > 2 or spuckt else 0
    for k in range(9):
        bx = a + s * k
        auf = round(k * 0.4) if offen else 0
        bild.setze(bx, ky - auf, SCHNABEL)
        if k < 8:
            bauch = round((0.8 + 1.5 * voll) * math.sin(math.pi * (k + 1) / 9.5)) + 1
            bild.rechteck(bx, ky + 1, 1, min(bauch, 13 - ky), SACK_P)
        else:
            bild.setze(bx, ky + 1, SCHNABEL)
    for n in range(voll):                               # die Farben schimmern durch
        bild.rechteck(a + s * (2 + 2 * n), ky + 2 + n % 2, 1, 2, FARBEN[2 - n] if f < SPUCKT[0] else FARBEN[2 - n])


def chef(bild, f):
    x, h = 10, "steht"
    if f < REISST:
        x = -8 + 18 * weich(f, 2, REISST - 6)
        h = "geht" if f < REISST - 6 else "steht"
    elif DREHT - 6 <= f < GEHT + 4 or f >= FREUT:
        h = "jubelt"
    elif GEHT + 4 <= f < DA:
        x, h = 10 + 6 * weich(f, GEHT + 4, DA), "geht"
    if f >= DA:
        x = 16
    # der Sack auf der Schulter: erst prall, dann ein leerer Lappen
    if f < REISST + 12:
        r = 3.6 - max(0, f - REISST) * 0.14
        oval(bild, x - 5, 6 + max(0, f - REISST) * 0.2, r, r, JUTE)
        bild.rechteck(round(x) - 3, 3, 2, 1, JUTE_D)
        if f >= REISST:
            bild.rechteck(round(x) - 6, 7, 2, 3, JUTE_D)
    elif f < GEHT:                                      # der leere Sack liegt am Boden
        bild.rechteck(1, 13, 5, 1, JUTE)
        bild.rechteck(2, 12, 2, 1, JUTE)
    stell(bild, "weihnachtsmann", x, 13, h, f // 6)


def extra(bild, f, leer):
    chef(bild, f)
    pakete(bild, f)
    pelikan(bild, f)
    platzer(bild, f, REISST, 6, 8, JUTE, 6, 9)


bilder = szene("kammer", [], [eff("ausruf", REISST + 4, 16, 17, 0), eff("herz", DREHT - 2, 16, 17, 2), eff("herz", FREUT + 2, 30, 24, 3)], ende=ENDE, hinten=hinten, extra=extra)
