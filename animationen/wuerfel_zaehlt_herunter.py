"""Die Maus schubst den riesigen Würfel an, und er zeigt drei Punkte. Sie schubst noch einmal, und es sind zwei, und dann ist es nur noch einer. Beim letzten Mal ist gar kein Punkt mehr da, und die Maus wundert sich. Da macht der Würfel zwei Augen auf und lacht, denn null heißt Mitternacht, und das Feuerwerk platzt."""
import math

from szene import szene
from _brotdose import ZIFFERN, himmelsfeuer
from _form import mal, zeichen
from _gestalten import huepft, maus
from _kramkiste import winternacht
from _krimskrams import dreh
from _raffen import gerafft
from _stell import zu

NAME = "wuerfel_zaehlt_herunter"
TITEL = "Der Würfel zählt herunter"
MODELL = "Opus 5.6"

HIMMEL = (16, 26, 96)
WEISS, GRAU, K, ROT = (250, 251, 255), (186, 200, 240), (30, 24, 70), (236, 46, 76)
SEITE = 11
XE = (20, 31, 42, 53)                                   # hier liegt er nach jedem Schubs
ROLLT = (34, 78, 122)                                   # Beginn der drei Rollen
DAUER = 16
WUNDERT, AUGEN, KNALL, ENDE = 142, 172, 190, 304
PUNKTE = {3: ((1, 1), (4, 4), (7, 7)), 2: ((1, 7), (7, 1)), 1: ((5, 5),), 0: ()}


def muster(n):
    """Würfelseite mit n dicken Punkten, 11×11, die Ecken abgerundet."""
    z = [["w"] * SEITE for _ in range(SEITE)]
    for a in (0, SEITE - 1):
        for c in (0, SEITE - 1):
            z[a][c] = "."
    for k in range(1, SEITE - 1):
        z[SEITE - 1][k] = "g"
        z[k][SEITE - 1] = "g"
    for x, y in PUNKTE[n]:                              # runde Punkte, 2×2, der eine in der Mitte 3×3
        for dy in range(3 if n == 1 else 2):
            for dx in range(3 if n == 1 else 2):
                z[y + dy - (n == 1)][x + dx - (n == 1)] = "k"
    return ["".join(r) for r in z]


def extra(bild, f, leer):
    winternacht(bild, leer, ((34, 0), (46, 2), (62, 0)), HIMMEL)
    phase = sum(f >= t for t in ROLLT)
    n = 3 - phase
    roll = phase and f < ROLLT[phase - 1] + DAUER
    farben = {"w": WEISS, "g": GRAU, "k": K, "r": ROT}
    if roll:                                            # er kippt über seine Kante
        p = (f - ROLLT[phase - 1]) / DAUER
        p = p * p * (3 - 2 * p)
        w = p * math.pi / 2
        kante_x, kante_y = XE[phase - 1] + SEITE / 2 - 0.5, 13.5
        r = SEITE / 2 * math.sqrt(2)
        a = math.pi * 0.75 - w
        cx, cy = kante_x + 0.5 + r * math.cos(a), kante_y - r * math.sin(a)
        dreh(bild, cx, cy, muster(n + 1 if p < 0.5 else n), farben, w if p < 0.5 else w - math.pi / 2)
        x = cx
    else:
        x = XE[phase]
        hop = huepft(f, 1, 9) if f >= KNALL else 0
        mal(bild, x + 0.5, 13 - hop, muster(n), farben)
        if f >= AUGEN:                                  # zwei Augen und ein lachender Mund
            y = 13 - hop
            for s in (-1, 1):
                ax = x + 2 * s - (s < 0)
                if f < AUGEN + 4 or zu(f, 50, 10) or f >= KNALL and (f // 10) % 2:
                    bild.rechteck(ax, y - 6, 2, 1, K)
                else:
                    bild.rechteck(ax, y - 8, 2, 3, K)
                    bild.setze(ax, y - 8, (255, 255, 255))
            if f >= AUGEN + 4:
                bild.rechteck(x - 2, y - 3, 5, 1, ROT)
                bild.rechteck(x - 1, y - 2, 3, 1, (255, 130, 150))
                bild.setze(x - 3, y - 4, ROT)
                bild.setze(x + 3, y - 4, ROT)
    # die Ziffer am Himmel
    if not roll and f < KNALL and f >= 12:
        mal(bild, 6.5, 7, ZIFFERN[str(n)], {"y": ((255, 214, 60), (120, 230, 130), (110, 210, 255), (255, 90, 120))[n]})
    # die Maus schubst
    steht = (XE[phase - 1] + (XE[phase] - XE[phase - 1]) * min(1, (f - ROLLT[phase - 1]) / DAUER) if roll else XE[phase]) - 9
    mx, hop = steht, 0
    for t in ROLLT:
        if t - 14 <= f < t:                             # sie nimmt Anlauf
            mx -= 3 * math.sin((f - t + 14) / 14 * math.pi)
    if roll:
        hop = (f // 3) % 2
    if f >= KNALL:
        hop = huepft(f, 2, 10)
        mx = steht - 1
    maus(bild, mx, 13 - hop, f, schal=(255, 90, 110))
    zeichen(bild, f, "frage", WUNDERT, 26, round(steht) - 2, 2, (255, 230, 90))
    if f >= KNALL:
        himmelsfeuer(bild, f, ((KNALL, 12, 6, 5, (255, 90, 120)), (KNALL + 26, 27, 6, 5, (255, 214, 60)), (KNALL + 52, 12, 6, 5, (110, 220, 255)), (KNALL + 78, 27, 6, 5, (130, 240, 130))), HIMMEL)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 206)
