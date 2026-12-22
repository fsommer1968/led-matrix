"""Der Osterhase hat sich im Datum geirrt und versteckt mitten im Schnee seine bunten Eier, da steht der Weihnachtsmann vor ihm und wundert sich, dem Hasen klappen vor Scham die Ohren herunter. Doch der Weihnachtsmann lacht, und ein Ei nach dem anderen hüpft an den kahlen Christbaum, und so bunt war er noch nie."""
from szene import szene
from _beiwerk import ausruf, frage, herz
from _buehne import draussen, huepft, weich
from _form import mal, tannenbaum
from _gestalten import wurf
from _raffen import gerafft
from _requisiten import santa
from _stell import zu
from _werkbank import ei

NAME = "eierbaum"
TITEL = "Der Osterhase kommt zu früh"
MODELL = "Opus 5.6"

HIMMEL = (36, 60, 156)
HASE = [".w..w.", ".p..p.", ".w..w.", ".wwww.", ".kwwk.", ".wppw.", "wwwwww", ".wwww.", ".w..w."]
SCHAM = [".wwwwww.", "wwwwwwww", "wwkwwkww", "prwppwrp", "p.wwww.p", ".wwwwww.", "..wwww..", "..w..w.."]
HF = {"w": (250, 250, 255), "p": (255, 150, 185), "k": (24, 16, 44), "r": (255, 110, 120)}
BUNT = ((255, 70, 90), (255, 200, 40), (90, 170, 255), (230, 110, 255), (255, 140, 50), (90, 225, 200))
BAUM, SX = 42, 57
HALT = (10, 18, 27)                                     # hier bleibt er stehen …
VERSTECK = (4, 12, 21)                                  # … und hier liegt danach ein Ei
AMBAUM = ((43, 6), (40, 10), (46, 9), (37, 13), (43, 13), (48, 13))
KOMMT, SIEHT, SCHAEMT, LACHT, HAENGT, FERTIG, ENDE = 60, 88, 98, 124, 134, 206, 252


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL)
    for b in (bild, leer):
        tannenbaum(b, BAUM, 2, 12)
        for x, y in ((6, 2), (23, 4), (60, 1)):
            b.setze(x, y, (200, 210, 250))


def korb(b, x, y, voll):
    b.rechteck(x - 2, y - 2, 5, 3, (222, 150, 60))
    b.rechteck(x - 2, y - 1, 5, 1, (178, 104, 40))
    for k in range(min(voll, 3)):
        b.rechteck(x - 2 + 2 * k, y - 3, 1 + (k < 2), 1, BUNT[(k + 3) % 6])


def extra(bild, f, leer):
    # der Hase hoppelt von Versteck zu Versteck
    x, y, gelegt = -8, 13, 0
    for k, ziel in enumerate(HALT):
        t = 6 + 24 * k
        von = -8 if k == 0 else HALT[k - 1]
        if f >= t:
            x = von + (ziel - von) * min(1, (f - t) / 14)
            if f < t + 14:
                y = 13 - huepft(f - t, 3, 7)
            if f >= t + 18:
                gelegt = k + 1
    flug = [(HAENGT + 11 * k, k) for k in range(6)]
    for k in range(gelegt):
        if f < flug[k][0]:
            ei(bild, VERSTECK[k], 13, BUNT[k])
    # der Weihnachtsmann stapft herein
    sx = 72 - (72 - SX) * weich(f, KOMMT, SIEHT)
    santa(bild, sx, 13 - (huepft(f, 1, 8) if f > FERTIG else 0), f, links=True, geht=KOMMT < f < SIEHT, froh=f > LACHT)
    if SIEHT <= f < LACHT:
        frage(bild, 48, 0)
    # der Hase schämt sich
    scham = SCHAEMT <= f < LACHT
    z = list(SCHAM if scham else HASE)
    if zu(f, 50, 12) and not scham:
        z[4] = ".wwww."
    if f > FERTIG - 14:                                 # der Korb ist leer, er tritt zurück und bestaunt den Baum
        x -= 6 * weich(f, FERTIG - 14, FERTIG)
    if f > FERTIG:
        y = 13 - huepft(f, 3, 9)
    elif f > HAENGT:
        y = 13 - huepft(f, 1, 11)
    if SIEHT - 4 <= f < SCHAEMT:
        ausruf(bild, round(x), 0)
    mal(bild, x, y, z, HF)
    korb(bild, round(x) + 5, round(y), 3 if f < HAENGT + 33 else max(0, 5 - (f - HAENGT) // 11))
    # ein Ei nach dem anderen kommt an den Baum
    for t, k in flug:
        if f < t:
            continue
        x0, y0 = (VERSTECK[k], 11) if k < 3 else (x + 5, 8)
        zx, zy = AMBAUM[k]
        p = min(1, (f - t) / 12)
        ex, ey = wurf(p, x0, y0, zx, zy, 3)
        ei(bild, ex, max(3, round(ey)), BUNT[k], gross=False)
    if f >= FERTIG:
        for dx, dy in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)):
            bild.setze(BAUM + dx, 2 + dy, (255, 225, 80))
        herz(bild, 12, 2 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 216)
