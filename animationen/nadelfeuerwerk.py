"""Die Maus stickt mit einer riesigen Nadel bunte Blumen auf ein dunkelblaues Tuch, Stich für Stich, eine rote, eine goldene und eine blaue, und der Faden läuft durch das große Nadelöhr hinterher. Dann zupft sie einmal kräftig am Fadenende, und die gestickten Blumen platzen auf und sprühen wie ein richtiges Feuerwerk."""
import math

from szene import szene
from _brotdose import himmelsfeuer
from _form import strich, zeichen
from _gestalten import huepft
from _krimskrams import wegpunkt
from _neubau import WEISS, maus
from _raffen import gerafft

NAME = "nadelfeuerwerk"
TITEL = "Gesticktes Feuerwerk"
MODELL = "Opus 5.6"

STOFF, NAHT = (28, 42, 124), (120, 146, 230)
NADEL, NADEL_D = (236, 240, 255), (160, 172, 210)
GRUEN, MITTE = (60, 210, 110), (255, 240, 170)
BLUMEN = ((8, (255, 80, 100)), (23, (255, 206, 60)), (38, (90, 200, 255)))
MUSTER = ["..ppp..", ".pppp.p"[:7], "ppmmmpp", "ppmmmpp", "ppmmmpp", ".pp.pp.", "...s...", ".s.s.s.", "..sss..", "...s..."]
MUSTER[1] = ".ppppp."
MUSTER[5] = ".ppppp."
# Reihenfolge der Stiche: zuerst der Stängel von unten, dann die Blüte im Kreis herum, zuletzt die Mitte
STICHE = [(3, 9), (3, 8), (2, 8), (1, 7), (4, 8), (5, 7), (3, 7), (3, 6)]
RAND = [(x, y) for y in range(6) for x in range(7) if MUSTER[y][x] == "p"]
RAND.sort(key=lambda p: math.atan2(p[0] - 3, p[1] - 2.5))
KERN = [(x, y) for y in range(6) for x in range(7) if MUSTER[y][x] == "m"]
STICHE += RAND + KERN
FANGT, JE, FERTIG, ZUPFT, SPRUEHT, ENDE = 12, 46, 150, 164, 172, 230
OY = 3


def tuch(b):
    """Dunkelblaues Tuch mit gestrichelter Naht oben und unten."""
    b.rechteck(0, 0, 64, 16, STOFF)
    for x in range(1, 64, 4):
        b.rechteck(x, 0, 2, 1, NAHT)
        b.rechteck(x, 15, 2, 1, NAHT)


def blume(b, bx, farbe, n, dy=0):
    for x, y in STICHE[:n]:
        c = MUSTER[y][x]
        f = GRUEN if c == "s" else MITTE if c == "m" else farbe
        if c == "p" and (x + y) % 2:                    # wie Stich neben Stich: hell und dunkel im Wechsel
            f = tuple(v * 3 // 4 for v in f)
        b.setze(bx - 3 + x, OY + y + dy, f)


def nadel(b, x, y):
    """Riesige Nadel, die Spitze links bei (x, y), rechts das Nadelöhr."""
    x, y = round(x), round(y)
    b.rechteck(x, y, 9, 1, NADEL)
    b.rechteck(x + 9, y - 1, 3, 1, NADEL)
    b.rechteck(x + 9, y + 1, 3, 1, NADEL)
    b.setze(x + 12, y, NADEL)
    b.setze(x, y, NADEL_D)


def extra(bild, f, leer):
    tuch(bild)
    tuch(leer)
    k = min(2, max(0, (f - FANGT) // JE))
    u = f - FANGT - JE * k
    alle = len(STICHE)
    n = max(0, min(alle, 1 + u * alle // (JE - 8))) if f >= FANGT else 0
    if f < SPRUEHT:
        ruck = (0, -1)[(f // 2) % 2] if f >= ZUPFT else 0
        for j, (bx, farbe) in enumerate(BLUMEN):
            blume(bild, bx, farbe, alle if j < k or f >= FERTIG else n if j == k else 0, ruck)
    if f < FERTIG:
        bx, farbe = BLUMEN[k]
        sx, sy = STICHE[max(0, min(alle - 1, n - 1))]
        px, py = bx - 3 + sx, OY + sy
        zieht = 0.5 - 0.5 * math.cos(u * 2 * math.pi / 8) if f >= FANGT else 1      # hinein und wieder heraus
        if u > JE - 8:
            zieht = 1
        faden = GRUEN if n <= 8 else MITTE if n > 8 + len(RAND) else farbe
        nx, ny = px + 1 + 5 * zieht, max(2, min(12, py + round(zieht)))
        ohr = (nx + 10, ny)
        strich(bild, [(px, py), ((px + ohr[0]) / 2, min(13, max(py, ny) + 3)), (ohr[0], ny + 1)], faden)
        nadel(bild, nx, ny)
        strich(bild, [ohr, (ohr[0] + 2, ny + 1)], faden)
        for q in range(4):                              # das lose Fadenende weht hinterher
            bild.setze(ohr[0] + 1 + q, min(13, ny + 2 + q), faden)
        mx = min(58, round(ohr[0]) + 9)
        maus(bild, mx, 13, f, links=True)
        strich(bild, [(mx - 4, 10), (round(ohr[0]) + 3, ny)], (200, 204, 228))      # der Arm mit der Nadel
        bild.setze(round(ohr[0]) + 3, ny, (255, 130, 170))
    else:
        mx = wegpunkt(f, ((FERTIG, 57), (ZUPFT - 4, 52), (ZUPFT, 58)))
        if f < SPRUEHT:                                 # ein weißer Faden verbindet alle drei, daran zupft sie
            straff = f >= ZUPFT
            x0 = BLUMEN[0][0]
            for j in range(3):
                a = BLUMEN[j][0]
                c = BLUMEN[j + 1][0] if j < 2 else round(mx) - 6
                strich(bild, [(a, 13), ((a + c) / 2, 13 if straff else 14), (c, 13 if j < 2 else 10)], WEISS)
        froh = f >= SPRUEHT + 6
        maus(bild, mx, 13 - (huepft(f, 1, 8) if froh else 0), f, links=True, arm="vor" if f < SPRUEHT else "", froh=froh)
        zeichen(bild, f, "ausruf", ZUPFT - 4, 12, 46, 1, (255, 236, 90))
        if f >= SPRUEHT:                                # jede Blume steht noch, bis genau an ihrer Stelle das Feuerwerk platzt
            for j, (bx, farbe) in enumerate(BLUMEN):
                if f < SPRUEHT + 4 * j + 3:
                    blume(bild, bx, farbe, alle)
            himmelsfeuer(bild, f, [(SPRUEHT + 4 * j + 20 * r, bx + (4 if j == 2 else 1 if j == 0 else 3), 7, 6, BLUMEN[(j + r) % 3][1]) for r in range(3) for j, (bx, _) in enumerate(BLUMEN)], STOFF)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 206)
