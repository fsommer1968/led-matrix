"""Der kleine Engel steht auf einer Wolke und jongliert mit drei Sternen, bis ihm einer zu weit davonfliegt und als Sternschnuppe über den Himmel saust. Mit einem Hechtsprung von der Wolke fängt er ihn wieder ein, flattert zurück und jongliert vergnügt weiter."""
import math

from szene import eff, gestalt, sternchen, szene
from _pfad import pfad

NAME = "sternjongleur"
TITEL = "Der Sternjongleur"
MODELL = "Opus 5.5"

HIMMEL, FUNKEL = (4, 6, 30), (110, 110, 150)
WOLKE, RAND = (60, 70, 115), (120, 130, 180)
STERN, SCHWEIF = (255, 210, 0), (255, 140, 0)
EX, EY = 12, 6                                      # linke obere Ecke des Engels auf der Wolke
LINKS, RECHTS, HAND = EX - 3, EX + 9, EY + 3          # wo die Sterne gefangen und geworfen werden
WEG, SPRUNG, GEFANGEN, ZURUECK, DA = 98, 108, 134, 144, 182
TAKT = 36
ENGEL = gestalt("engel")
HECHT = gestalt("engel", liegend=True)
FLATTERN = [gestalt("engel", "geht", k) for k in (0, 1)]
SCHNUPPE = [(WEG, EX + 3, HAND - 8), (GEFANGEN, 50, 9)]   # fliegt vom höchsten Punkt geradeaus davon
FLUG = [(SPRUNG, EX, EY), (SPRUNG + 4, EX + 4, EY + 1), (GEFANGEN, 42, 6), (ZURUECK, 46, 4), (DA, EX, EY)]
RUHE = [(EX - 3, 11), (EX + 10, 11)]                 # hier warten die beiden anderen Sterne auf der Wolke


def wolke(b, x, y, breit, hell=1.0):
    farbe, rand = [tuple(round(c * hell) for c in w) for w in (WOLKE, RAND)]
    b.rechteck(x + 2, y, breit - 4, 1, rand)
    b.rechteck(x, y + 1, breit, 16 - y, farbe)
    b.rechteck(x + 2, y + 1, breit - 4, 1, farbe)
    b.setze(x + 1, y + 1, rand)
    b.setze(x + breit - 2, y + 1, rand)


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, HIMMEL)
        for sx, sy in ((3, 3), (30, 1), (39, 12), (58, 4), (26, 9)):
            b.setze(sx, sy, FUNKEL)
        wolke(b, 40, 14, 22, 0.6)
        wolke(b, 6, 12, 20)


def jonglier(f, k):
    """Ort des Sterns k: Bogen von der linken zur rechten Hand, unten schnell zurück."""
    s = ((f / TAKT) + k / 3) % 1
    if s < 0.75:
        q = s / 0.75
        return LINKS + (RECHTS - LINKS) * q, HAND - 8 * math.sin(math.pi * q)
    q = (s - 0.75) / 0.25
    return RECHTS + (LINKS - RECHTS) * q, HAND + 1


def engelort(f):
    x, y = pfad(f, FLUG)
    return round(x), round(y)


def sterne(f):
    """Orte der drei Sterne; der dritte ist ab WEG die Sternschnuppe."""
    orte = [jonglier(f, k) for k in range(3)]
    if f < WEG or f >= DA + 10:
        return orte
    for k in (0, 1):                                    # fallen auf die Wolke, solange der Engel fort ist
        if f >= SPRUNG:
            a, b = (jonglier(SPRUNG, k), RUHE[k]) if f < DA else (RUHE[k], orte[k])
            p = min(1, (f - SPRUNG) / 6) if f < DA else (f - DA) / 10
            orte[k] = (a[0] + (b[0] - a[0]) * p, a[1] + (b[1] - a[1]) * p)
    if f < GEFANGEN:
        orte[2] = pfad(f, SCHNUPPE)
    elif f < DA:
        x, y = engelort(f)
        orte[2] = (x + 8, y + 3) if f < ZURUECK else (x - 2, y + 4)
    else:
        a, p = (EX - 2, EY + 4), (f - DA) / 10
        orte[2] = (a[0] + (orte[2][0] - a[0]) * p, a[1] + (orte[2][1] - a[1]) * p)
    return orte


def extra(bild, f, leer):
    orte = sterne(f)
    if WEG <= f < GEFANGEN:                             # Schweif der Sternschnuppe
        x, y = orte[2]
        for d in range(1, 6):
            bild.setze(round(x - 2 * d), round(y - 0.4 * d), SCHWEIF if d < 3 else (120, 60, 0))
    hinter = [k for k, (x, y) in enumerate(orte) if (y >= HAND + 1 or SPRUNG <= f < DA) and (k < 2 or f < WEG)]
    for k in hinter:                                    # unten wandern die Sterne hinter dem Engel zurück
        sternchen(bild, round(orte[k][0]), round(orte[k][1]))
    if f < SPRUNG or f >= DA:
        bild.figur(EX, EY, *ENGEL)
    else:
        x, y = engelort(f)
        if f < SPRUNG + 4:                              # stößt sich ab
            bild.figur(x, y, *ENGEL)
        elif f < ZURUECK:                               # Hechtsprung, Kopf voran
            bild.figur(x, y, *HECHT)
        else:                                           # flattert mit dem Stern zurück
            zeilen, farben = FLATTERN[(f // 3) % 2]
            bild.figur(x, y + (f // 3) % 2, zeilen, farben)
    for k, (x, y) in enumerate(orte):
        if k not in hinter:
            sternchen(bild, round(x), round(y), farbe=(255, 255, 160) if k == 2 and WEG <= f < GEFANGEN else STERN)


bilder = szene("kammer", [],
    [eff("ausruf", WEG + 2, 14, 4, 3), eff("herz", DA + 14, 30, EX + 14, 5)],
    ende=240, extra=extra, hinten=hinten)
