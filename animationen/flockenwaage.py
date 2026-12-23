"""Der kleine Elefant sitzt unten auf der Wippe und wartet, dass jemand mit ihm wippt, doch auf der anderen Seite landet nur eine Schneeflocke, und nichts rührt sich. Es schneit und schneit, der Haufen drüben wird immer höher, und auf einmal hebt sich die Wippe, und die vielen kleinen Flocken tragen den dicken Elefanten in die Höhe."""
import math

from szene import szene
from _beiwerk import ausruf, herz
from _buehne import draussen, weich
from _raffen import gerafft
from _spielkiste import elefantchen

NAME = "flockenwaage"
TITEL = "Viele Flocken und ein Elefant"
MODELL = "Opus 5.6"

HIMMEL = (36, 78, 184)
MITTE, ACHSE, LINKS, RECHTS = 32, 10, 16, 48            # Mitte der Wippe, Zeile der Achse, Plätze
BALKEN, BALKEN_D, BOCK = (255, 200, 70), (226, 120, 50), (240, 70, 90)
FLOCKE1, LANDET, WARTET, SCHNEIT, KIPPT, OBEN, ENDE = 22, 48, 74, 80, 178, 196, 254


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL)


def neigung(f):
    """-1 = links unten, 1 = rechts unten; wippt am Ende nach."""
    if f < KIPPT:
        return -1 + 0.10 * weich(f, KIPPT - 14, KIPPT) * ((f // 2) % 2)
    if f < OBEN:
        return -1 + 2 * weich(f, KIPPT, OBEN)
    u = f - OBEN
    return 1 - 0.45 * abs(math.sin(u * 0.16)) * math.exp(-u / 34)


def balken(x, n):
    """Zeile des Balkens in Spalte x."""
    return ACHSE + 2.6 * n * (x - MITTE) / 20


def haufen(f):
    """Höhe des Schneehaufens in Zeilen."""
    if f < LANDET:
        return 0
    if f < SCHNEIT + 16:
        return 0.6
    return 0.6 + 5.4 * min(1, (f - SCHNEIT - 16) / (KIPPT - SCHNEIT - 22))


def flocke(b, x, y, gross=False):
    x, y = round(x), round(y)
    b.setze(x, y, (255, 255, 255))
    if gross:
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            b.setze(x + dx, y + dy, (220, 234, 255))


def extra(bild, f, leer):
    n = neigung(f)
    froh = f >= OBEN + 2
    # der Bock
    for k in range(4):
        bild.rechteck(MITTE - k, ACHSE + k, 2 * k + 1, 1, BOCK)
    # der Schneehaufen auf der rechten Seite
    h = haufen(f)
    by = balken(RECHTS, n)
    if h >= 0.5:
        r = round(h)
        for k in range(max(1, r)):
            halb = round((2.2 + 0.85 * h) * math.sqrt(max(0.05, 1 - (k / (h + 0.6)) ** 2))) if h > 1 else 1
            y = round(by) - 1 - k
            bild.rechteck(RECHTS - halb, y, 2 * halb + 1, 1, (250, 252, 255))
            for x in range(RECHTS - halb + 1, RECHTS + halb):       # einzelne Flocken bleiben zu sehen
                if (x * 5 + k * 3) % 7 == 0:
                    bild.setze(x, y, (184, 206, 246))
    # der Balken
    for x in range(MITTE - 21, MITTE + 22):
        y = round(balken(x, n))
        bild.setze(x, y, BALKEN)
        bild.setze(x, y + 1, BALKEN_D)
    bild.rechteck(MITTE - 1, ACHSE, 3, 2, (255, 255, 255))
    bild.setze(MITTE - 21, round(balken(MITTE - 21, n)) - 1, BOCK)      # Griffe
    if h < 3:
        bild.setze(MITTE + 21, round(balken(MITTE + 21, n)) - 1, BOCK)
    # der kleine Elefant
    ey = balken(LINKS, n) - 1
    muede = WARTET <= f < SCHNEIT + 30
    elefantchen(bild, LINKS, ey, f, froh=froh and f > OBEN + 10, zu_=muede and (f // 12) % 2, ruessel=1 if froh or KIPPT <= f else 0)
    if muede and (f // 12) % 2 or LANDET + 10 <= f < WARTET:    # ein Seufzer
        bild.setze(25 + (f // 4) % 3, 8 - (f // 4) % 3, (200, 220, 255))
    if KIPPT - 12 <= f < KIPPT + 8:
        ausruf(bild, 27, 0)
    # eine einzige große Flocke schwebt herunter
    if FLOCKE1 <= f < LANDET:
        p = (f - FLOCKE1) / (LANDET - FLOCKE1)
        flocke(bild, RECHTS + 2.5 * math.sin(p * 9) * (1 - p), -1 + (balken(RECHTS, -1) - 0.5) * p, gross=True)
    # dann schneit es und schneit
    if SCHNEIT <= f < KIPPT + 4:
        for k in range(12):
            y0 = (f - SCHNEIT) * 0.42 - 1.6 * k
            if y0 < 0:
                continue
            y = y0 % 19 - 2
            x = RECHTS - 7 + (k * 5) % 15 + round(math.sin((f + 11 * k) / 8))
            if y < by - 1 - h and y < 13 and f - SCHNEIT < (KIPPT - SCHNEIT + 4) + y:
                flocke(bild, x, y, gross=k % 4 == 0)
    if f >= OBEN + 16:
        herz(bild, 29, 1 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)
