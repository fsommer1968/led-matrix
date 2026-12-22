"""Der Igel will mit seinen zwei Kindern über die verschneite Straße, aber kein Auto hält an. Da legt sich das Zebra quer über die Fahrbahn, das nächste Auto bremst, und die Igel spazieren über den Zebrastreifen."""
import math

from szene import eff, szene
from _buehne import weich

NAME = "zebrastreifen"
TITEL = "Der Zebrastreifen"
MODELL = "Opus 5.6"

SCHNEE, RAND, STRASSE, STRICH = (205, 222, 250), (255, 255, 255), (66, 70, 100), (120, 125, 160)
S, WS, NASE = (10, 10, 22), (255, 255, 255), (90, 80, 110)
IG = {"d": (150, 85, 40), "h": (255, 205, 150), "k": (10, 10, 20), "r": (235, 30, 50)}
IGEL = ["..ddd....", ".ddddd...", "dddddhhh.", "dddddhkh.", "dddddhhhk", ".h..h...."]
IGEL2 = IGEL[:5] + ["..hh....."]
KIND = [".dd..", "dddh.", "dddkh", ".h.h."]
KIND2 = KIND[:3] + ["..h.."]
L, R = 19, 44                                           # Straßenränder
AUTOS = [(24, (40, 130, 255)), (52, (0, 185, 110))]
KOMMT, STEHT, LIEGT, BREMST, HALT, LOS, DRUEBEN, ENDE = 72, 100, 114, 118, 132, 142, 206, 246


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, SCHNEE)
        b.rechteck(L - 1, 0, 1, 16, RAND)
        b.rechteck(R, 0, 1, 16, RAND)
        b.rechteck(L, 0, R - L, 16, STRASSE)
        for y in (1, 7, 13):
            b.rechteck(31, y, 1, 3, STRICH)


def auto(bild, y, farbe, hupt=False):
    """Ein Auto kommt von oben auf uns zugefahren."""
    x = 24
    bild.rechteck(x + 2, y, 11, 1, (255, 255, 255))      # Schnee auf dem Dach
    bild.rechteck(x + 2, y + 1, 11, 3, farbe)
    bild.rechteck(x + 3, y + 1, 9, 3, (170, 220, 255))
    bild.rechteck(x, y + 4, 15, 4, farbe)
    for lx in (x + 1, x + 11):
        bild.rechteck(lx, y + 5, 3, 2, (255, 250, 150) if not hupt else (255, 190, 0))
    bild.rechteck(x + 5, y + 6, 5, 1, (30, 30, 50))
    for lx in (x + 1, x + 11):
        bild.rechteck(lx, y + 8, 3, 1, (15, 15, 25))


def zebra(bild, f):
    if f < KOMMT:
        return
    if f < STEHT:                                       # es trabt von rechts auf die Straße
        x = 66 - 45 * weich(f, KOMMT, STEHT)
        x, y, lang, bein = round(x), 5, 19, 5
        schritt = (f // 4) % 2
    else:                                               # und legt sich quer darüber
        p = weich(f, STEHT, LIEGT)
        x, y, lang, bein = 21, round(5 + 6 * p), 19, 5 - round(5 * p)
        schritt = 0
    for k in range(lang):                               # Streifen
        bild.rechteck(x + 4 + k, y, 1, 5, S if (k // 2) % 2 else WS)
    for n, bx in enumerate((0, 4, lang - 6, lang - 2)):
        if bein > 0:
            bild.rechteck(x + 4 + bx + (1 if schritt and n % 2 else 0), y + 5, 2, bein, WS)
            bild.rechteck(x + 4 + bx + (1 if schritt and n % 2 else 0), y + 4 + bein, 2, 1, S)
    # Kopf mit Mähne
    hoch = f < LIEGT - 4
    hy = y - 4 if hoch else 11
    hx = x - 3
    if hoch:
        bild.rechteck(x + 2, y - 3, 3, 5, WS)
        bild.rechteck(x + 4, y - 4, 2, 5, S)
    bild.rechteck(hx, hy, 7, 4, WS)
    bild.rechteck(hx, hy + 1, 2, 3, NASE)
    bild.rechteck(hx + 5, hy - 1, 2, 1, S)
    if f >= LIEGT and f % 60 > 30 or f >= DRUEBEN:
        bild.rechteck(hx + 3, hy + 1, 2, 1, S)
    else:
        bild.rechteck(hx + 3, hy + 1, 1, 2, S)
    bild.rechteck(x + 4 + lang, y + 1, 1, 3, S)          # Schwanz


def weg(f, n):
    """Ort (linke Kante, Fußzeile) des Igels n: 0 = Mama, 1 und 2 = Kinder."""
    start, ziel = (9, 4, -1)[n], (55, 50, 45)[n]
    if f < LOS:
        x = -24 + (24 + start) * weich(f, 0, 20)
        for t, _ in AUTOS:                              # ein mutiger Schritt, dann schnell zurück
            x -= round(2 * weich(f, t, t + 5) * (1 - weich(f, t + 18, t + 26)))
        return x, 14
    t = LOS + 7 * n
    p = min(1, max(0, (f - t) / (DRUEBEN - LOS - 14)))
    x = start + (ziel - start) * p
    fuss = 14
    # über den Rücken: hinauf und wieder hinunter
    if x > 14:
        fuss = 14 - 4 * weich(x, 14, 21)
    if x > 44:
        fuss = 10 + 4 * weich(x, 44, 49)
    return x, fuss


def igel(bild, f):
    for n in (2, 1, 0):
        x, fuss = weg(f, n)
        t = LOS + 7 * n
        geht = f < 20 or t <= f < t + (DRUEBEN - LOS - 14)
        takt = geht and (f // 4 + n) % 2
        z = (IGEL2 if takt else IGEL) if n == 0 else (KIND2 if takt else KIND)
        if f >= DRUEBEN + 4 and (f // 6 + n) % 2:
            fuss -= 1
        bild.figur(round(x), round(fuss) - len(z) + 1, z, IG)


def extra(bild, f, leer):
    for t, farbe in AUTOS:
        if t <= f < t + 18:
            auto(bild, round(-9 + 1.5 * (f - t)), farbe)
    zebra(bild, f)
    if f >= BREMST:
        wackelt = HALT <= f < HALT + 6 and (f // 2) % 2
        auto(bild, round(-10 + 6 * math.sin(math.pi / 2 * min(1, (f - BREMST) / (HALT - BREMST)))) - (1 if wackelt else 0), (240, 40, 40), hupt=f >= DRUEBEN and (f // 6) % 2)
    igel(bild, f)


bilder = szene("kammer", [], [eff("frage", 74, 20, 6, 2), eff("ausruf", LIEGT, 18, 10, 2), eff("herz", DRUEBEN + 4, 26, 12, 5)], ende=ENDE, hinten=hinten, extra=extra)
