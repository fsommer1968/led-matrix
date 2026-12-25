"""Der Schneemann hat drei Kugeln, und daneben steht eine 3. Da rollt die unterste davon, und es sind nur noch zwei, und dann rollt auch die mittlere weg, und es ist nur noch der Kopf übrig. Der hüpft davon, und zurück bleibt nur der Hut, und unter dem kommt das Feuerwerk heraus. Da rollen alle drei Kugeln zurück."""
import math

from szene import szene
from _brotdose import himmelsfeuer, ziffer
from _form import mal
from _gestalten import huepft
from _krimskrams import wegpunkt
from _raffen import gerafft
from _stell import zu

NAME = "schneemann_zaehlt_seine_kugeln"
TITEL = "Der Schneemann zählt sich"
MODELL = "Opus 5.6"

HIMMEL, SCHNEE, SCHATTEN, KOHLE, GOLD = (24, 48, 140), (240, 244, 255), (150, 172, 232), (30, 20, 60), (255, 214, 60)
#        die drei Kugeln: unten, Mitte, Kopf
UNTEN = ["..wwwww..", ".wwwwwww.", "wwwwwwwww", "wwwwwwwws", ".wwwwwss."]
MITTE = ["..www..", ".wwwww.", "wwwwwww", ".wwwss."]
KOPF = [".wwwww.", "wwwwwww", "wwwwwww", ".wwwww."]
HUT = [".hhh.", ".ooo.", "hhhhh"]
F = {"w": SCHNEE, "s": SCHATTEN, "h": (110, 60, 200), "o": GOLD}
SX, WEIT = 16, 86
R1, R2, R3, HEBT, ZURUECK, ENDE = 40, 88, 136, 178, 236, 326
DAUER = 34


def rollt(f, t):
    """Ort einer Kugel, die ab t nach rechts davonrollt."""
    u = max(0, f - t) / DAUER
    return SX + (WEIT - SX) * min(1, u * u * 0.6 + u * 0.4)


def kugel(b, muster, x, y, f, dreht):
    mal(b, x + 0.5, y, muster, F)
    if dreht:                                           # ein Kohlestück wandert beim Rollen mit
        r = len(muster) / 2
        w = (x - SX) * 0.45
        b.setze(round(x) + (r - 0.6) * math.cos(w) * 1.2, round(y) - r + 0.5 + (r - 0.9) * math.sin(w), KOHLE)


def gesicht(b, x, y, f, froh):
    x, y = round(x), round(y)
    for s in (-1, 1):
        if not (zu(f, 50, 14) or froh and (f // 9) % 2):
            b.setze(x + 2 * s, y - 2, KOHLE)
        else:
            b.setze(x + 2 * s, y - 2, SCHATTEN)
    b.rechteck(x, y - 1, 3, 1, (255, 130, 30))


def extra(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 15, HIMMEL)
        for x, y in ((3, 3), (27, 1), (48, 2), (61, 6)):
            b.setze(x, y, (190, 200, 250))
        b.rechteck(0, 15, 64, 1, SCHNEE)
    b = bild
    # Zeile, auf der jede Kugel aufliegt: rollt die unterste weg, plumpst der Rest herunter
    fall1, fall2 = wegpunkt(f, ((R1 + 10, 0), (R1 + 15, 5))), wegpunkt(f, ((R2 + 10, 0), (R2 + 15, 4)))
    ruck = 1 if any(t - 14 <= f < t and (f // 3) % 2 for t in (R1, R2, R3)) else 0
    hut_y = 3 + fall1 + fall2 + wegpunkt(f, ((R3 + 10, 0), (R3 + 15, 2.6)))
    zurueck = f >= ZURUECK
    if not zurueck:
        if f < R1 + DAUER:
            kugel(b, UNTEN, rollt(f, R1) + (ruck if f < R1 else 0), 14, f, f >= R1)
        if f < R2 + DAUER:
            kugel(b, MITTE, rollt(f, R2) + (ruck if R1 < f < R2 else 0), 9 + fall1, f, f >= R2)
            if f < R2:
                b.setze(SX, 8 + round(fall1), KOHLE)
        if f < R3 + DAUER:
            x = rollt(f, R3)
            y = 5 + fall1 + fall2 - (huepft(f - R3, 3, 9) if f >= R3 else 0)
            kugel(b, KOPF, x, y, f, False)
            gesicht(b, x, y, f, False)
    else:                                               # alle drei kommen zurück und hüpfen aufeinander
        for k, (m, ziel) in enumerate(((UNTEN, 14), (MITTE, 9), (KOPF, 5))):
            t = ZURUECK + 14 * k
            x = wegpunkt(f, ((t, WEIT - 10), (t + 30, SX)))
            if f < t:
                continue
            hoch = wegpunkt(f, ((t + 12, 14), (t + 28, ziel - (1 if k else 0)), (t + 32, ziel)))
            froh = f >= ZURUECK + 66
            kugel(b, m, x, hoch, f, f < t + 30 and k < 2)
            if k == 2:
                gesicht(b, x, hoch, f, froh)
            elif k == 1 and f >= t + 30:
                b.setze(SX, 8, KOHLE)
    # der Hut
    if f >= HEBT:
        hut_y = wegpunkt(f, ((HEBT, 13.6), (HEBT + 8, 11), (ZURUECK + 6, 11), (ZURUECK + 14, 1.6), (ZURUECK + 58, 1.6), (ZURUECK + 64, 3)))
        if f < ZURUECK + 14 and f % 6 < 3:
            hut_y -= 0.6
    mal(b, SX + 0.5, min(14, round(hut_y)) - 1 + (1 if R3 + 15 <= f < HEBT else 0), HUT, F)
    if HEBT + 6 <= f < ZURUECK + 4:                     # aus dem Hut sprühen Funken
        for k in range(16):
            v = (f + 5 * k) % 24
            w = -math.pi / 2 + ((k * 5) % 9 - 4) * 0.2
            r = 2 + v * 0.4
            y = 9 + r * math.sin(w)
            if y >= 0:
                b.setze(SX + r * math.cos(w), y, ((255, 90, 120), GOLD, (120, 230, 255), (150, 240, 120))[k % 4])
        himmelsfeuer(b, f, ((HEBT + 14, 34, 5, 4, (255, 90, 120)), (HEBT + 30, 47, 5, 4, (120, 220, 255)), (HEBT + 46, 34, 5, 4, GOLD)), HIMMEL)
    # die Zahl der Kugeln
    z = "3" if f < R1 + 16 else "2" if f < R2 + 16 else "1" if f < R3 + 16 else "0" if f < HEBT + 8 else "3" if f >= ZURUECK + 62 else ""
    if z:
        ziffer(b, z, 38, 8, GOLD)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 214)
