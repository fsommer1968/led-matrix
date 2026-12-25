"""Nach dem Fest liegt überall buntes Konfetti im Schnee, und der Bär fegt und fegt und wird nicht fertig. Da rollt sich der Igel zusammen und kugelt einmal quer durch, und jedes Schnipselchen bleibt an seinen Stacheln stecken. Der Schnee ist wieder weiß, und er ist der bunteste Igel der Welt."""
import math
import random

from szene import szene
from _form import mal, strich
from _gestalten import huepft
from _kabinett import baerseit
from _krimskrams import wegpunkt
from _raffen import gerafft
from _setzkasten import herzchen
from _stell import zu
from _wunderbeutel import BUNT

NAME = "igel_ist_der_besen"
TITEL = "Der Igel räumt auf"
MODELL = "Opus 5.6"

HIMMEL, SCHNEE, SCHNEE_D = (92, 160, 236), (244, 247, 255), (206, 218, 250)


def verstreut(anzahl):
    """Zufällig verstreute, aber immer gleiche Orte im Schnee (Spalte 0 bis 37, Zeile 9 bis 15) mit etwas Abstand."""
    z, orte = random.Random(5), []
    while len(orte) < anzahl:
        x, y = z.randrange(38), z.randrange(9, 16)
        if all(abs(x - a) + abs(y - c) > 2 for a, c in orte):
            orte.append((x, y))
    return orte


MUEDE, IGEL, ROLLT, HIN, HER, AUF, FROH, ENDE = 92, 100, 142, 180, 214, 222, 238, 296
SCHNIPSEL = [(24 + x, y, BUNT[k % 6]) for k, (x, y) in enumerate(verstreut(30))]
IGELM = ["...s.s.s.....", "..s1sSs2s....", ".s2S1sSsff...", "sSs3S4sfffff.", ".s4sSs1ffkffn", "sSs2S3sfffff.", ".s1sSs4ffff..", "...ff...ff..."]
IF = {"s": (112, 64, 52), "S": (196, 132, 92), "f": (255, 216, 176), "n": (60, 24, 44)}


def igel(b, x, y, f, bunt, links, geht=False, froh=False):
    """Igel, 13 breit und 8 hoch; bunt = in den Stacheln steckt Konfetti."""
    z = list(IGELM)
    if geht and (f // 4) % 2:
        z[-1] = "....ff.ff...."
    fb = {**IF, "k": (170, 110, 90) if zu(f, 54, 12) or froh and (f // 9) % 2 else (24, 14, 34)}
    for k in range(4):
        fb[str(k + 1)] = BUNT[k] if bunt else IF["S" if k % 2 else "s"]
    mal(b, x + 0.5, y, z, fb, links)


def kugel(b, x, y, winkel, bunt):
    """Der zusammengerollte Igel: eine Stachelkugel; bunt 0 bis 1 = so viele Schnipsel stecken schon darin."""
    for py in range(-5, 6):
        for px in range(-5, 6):
            r, w = math.hypot(px, py), math.atan2(py, px) - winkel
            if r <= 3.9 + 0.9 * (math.sin(7 * w) > 0.2):
                b.setze(x + px, y - 4 + py, IF["S"] if math.sin(7 * w + r) > 0.3 else IF["s"])
    n = round(14 * bunt)
    for k in range(n):
        w = winkel + k * 2.4
        r = 1.4 + 2.6 * ((k * 5) % 7) / 6
        b.setze(x + r * math.cos(w), y - 4 + r * math.sin(w), BUNT[k % 6])


def extra(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 7, HIMMEL)
        b.rechteck(0, 7, 64, 9, SCHNEE)
        b.rechteck(0, 7, 64, 1, SCHNEE_D)
    # wo ist die Kugel gerade
    if f < ROLLT:
        kx = 57
    elif f < HIN:
        kx = wegpunkt(f, ((ROLLT, 55), (HIN, 27)))
    else:
        kx = wegpunkt(f, ((HIN, 27), (HER, 52)))
    # das Konfetti; der Besen schiebt das vorderste nur hin und her
    fegt = f < MUEDE
    schub = round(2.7 * math.sin(f * math.pi / 13)) if fegt else 0
    for x, y, c in SCHNIPSEL:
        dx = schub if x < 34 and f > 8 else 0
        weg = f >= ROLLT and (f >= HIN or kx - 4 <= x + dx)
        if not weg:
            bild.setze(x + dx, y, c)
    # der Bär mit dem Besen, links am Rand
    froh = f >= FROH
    baerseit(bild, 8, 13 - (huepft(f, 1, 9) if froh else 0), f, zu_=MUEDE + 4 <= f < IGEL + 26, froh=froh)
    bx = 18 + (schub if fegt else 0)
    if f < FROH - 4:
        strich(bild, [(11, 7), (bx, 11)], (214, 150, 90))
        bild.rechteck(bx - 1, 11, 4, 1, (240, 90, 110))
        bild.rechteck(bx - 2, 12, 6, 2, (255, 210, 110))
    else:                                               # er stellt den Besen neben sich
        bild.rechteck(16, 4, 1, 8, (214, 150, 90))
        bild.rechteck(15, 11, 3, 1, (240, 90, 110))
        bild.rechteck(14, 12, 5, 2, (255, 210, 110))
    # Seufzer
    if MUEDE + 4 <= f < IGEL + 26:
        u = (f - MUEDE - 4) % 20
        for k in range(3):
            if u > 4 * k:
                bild.setze(16 + k * 2 + u // 6, 5 - k, (255, 255, 255))
    # der Igel
    if IGEL <= f < ROLLT - 4:
        x = wegpunkt(f, ((IGEL, 72), (IGEL + 28, 56)))
        igel(bild, x, 14, f, False, True, geht=f < IGEL + 28)
    elif ROLLT - 4 <= f < AUF:
        if f < ROLLT:
            w, bunt = 0, 0
        elif f < HIN:
            w, bunt = (kx - 55) / 4.2, min(1, (55 - kx) / 28)
        else:
            w, bunt = (kx - 55) / 4.2, 1
        kugel(bild, kx if f >= ROLLT else 56, 14, w, bunt)
    elif f >= AUF:
        igel(bild, 50, 14 - (huepft(f, 2, 9) if froh else 0), f, True, True, froh=froh)
    if f >= FROH + 8:
        herzchen(bild, 30, 1 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 212)
