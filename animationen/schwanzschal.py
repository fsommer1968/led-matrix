"""Das Rotkehlchen zittert auf dem Ast vor Kälte, da rutscht das Eichhörnchen näher und dreht ihm den Rücken zu. Es legt ihm den buschigen Schwanz um wie einen Schal, und aneinandergekuschelt schlafen beide im Schneefall ein."""
import math

from szene import eff, schnarchen, szene
from _pfad import pfad

NAME = "schwanzschal"
TITEL = "Der Schwanzschal"
MODELL = "Opus 5.6"

HIMMEL, STERN, AST, FLOCKE = (18, 44, 112), (150, 165, 215), (120, 62, 22), (225, 232, 255)
SCHNEE = (245, 248, 255)
RF = {"g": (124, 112, 116), "o": (255, 74, 8), "w": (238, 236, 240), "k": (10, 8, 16), "y": (255, 205, 40), "f": (170, 90, 40), "p": (255, 130, 120)}
ROTKEHLCHEN = ["...ggggg...", "..ggggggg..", ".gokoookog.", ".goooyooog.", "ggoooyooogg", "ggooooooogg", "ggwooooowgg", ".gwwwwwwwg.", "..wwwwwww..", "...f...f..."]
SCHLAEFT = ROTKEHLCHEN[:2] + [".gooooooog.", ".gkkoyokkg."] + ROTKEHLCHEN[4:]
EF = {"r": (226, 62, 6), "w": (255, 226, 190), "k": (10, 8, 16), "n": (90, 20, 10), "d": (150, 34, 0)}
KOPF = ["..r.r..", "..rrr..", ".rrrrr.", ".rrkrrr", ".rrrrwn", ".rrrww."]
KOPF_ZU = ["..r.r..", "..rrr..", ".rrrrr.", ".rrrrrr", ".rkkrwn", ".rrrww."]
LEIB = ["..rrrrw..", ".rrrrrww.", ".rrrdddw.", "rrrrrwww.", "rrrrrwww.", ".rrrrddd."]
SCHWEIF, SCHWEIF_HELL, SPITZE = (226, 62, 6), (255, 138, 44), (255, 214, 160)
RX = 16                                                 # linke Kante des Rotkehlchens
SIEHT, RUTSCHT, DA, DREHT, LEGT, WARM, SCHAUT, SCHLAF, ENDE = 26, 40, 84, 94, 100, 128, 146, 168, 250
WEG = [(RUTSCHT, 47, 0), (RUTSCHT + 10, 41, 0), (RUTSCHT + 17, 41, 0), (RUTSCHT + 27, 35, 0), (RUTSCHT + 34, 35, 0), (DA, 29, 0)]
# Stützpunkte des Schwanzes: aufrecht hinter dem Rücken (Abstand zum Po, Blick nach rechts) und um das Rotkehlchen gelegt
AUFRECHT = ((1, 0), (-3, 0), (-5, -4), (-4, -7), (-6, -9))
UMGELEGT = ((31, 10), (25, 10), (19, 10), (15, 9), (15, 5))


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, HIMMEL)
        for x, y in ((6, 3), (56, 2), (39, 1)):
            b.setze(x, y, STERN)
        b.rechteck(0, 13, 64, 1, SCHNEE)
        b.rechteck(0, 14, 64, 2, AST)


def kurve(p, i):
    """Punkt bei i (0 bis 1) auf einem weichen Bogen durch die fünf Stützpunkte."""
    s = i * 4
    k = min(3, int(s))
    u = s - k
    q = [p[max(0, k - 1)], p[k], p[k + 1], p[min(4, k + 2)]]
    return tuple(0.5 * (2 * q[1][a] + (q[2][a] - q[0][a]) * u + (2 * q[0][a] - 5 * q[1][a] + 4 * q[2][a] - q[3][a]) * u * u
                        + (3 * q[1][a] - q[0][a] - 3 * q[2][a] + q[3][a]) * u ** 3) for a in (0, 1))


def schweif(bild, punkte, von=0.0, bis=1.0):
    n = 28
    orte = [(i / n, kurve(punkte, i / n)) for i in range(n + 1) if von <= i / n <= bis]
    for i, (x, y) in orte:
        r = 1 if i < 0.12 else 2
        x, y = round(x), round(y)
        farbe = SPITZE if i > 0.93 else SCHWEIF
        bild.rechteck(x - r, y - r + 1, 2 * r + 1, 2 * r - 1, farbe)
        bild.rechteck(x - r + 1, y - r, 2 * r - 1, 2 * r + 1, farbe)
    for i, (x, y) in orte:
        if 0.15 < i < 0.9:
            bild.setze(x, y, SCHWEIF_HELL)


def schwanz(f):
    x = round(pfad(f, WEG)[0])
    if f < DREHT:                                       # Blick nach links, der Schwanz steht rechts
        wippt = round(math.sin(f * 0.15)) if f < RUTSCHT else 0
        return [(x + 8 - dx, 10 + dy) if k < 3 else (x + 8 - dx + wippt, 10 + dy) for k, (dx, dy) in enumerate(AUFRECHT)]
    auf = [(x + dx, 10 + dy) for dx, dy in AUFRECHT]
    p = min(1, max(0, (f - LEGT) / (WARM - LEGT)))
    p = p * p * (3 - 2 * p)
    hebt = 4 * math.sin(math.pi * p)                    # im Bogen über das Rotkehlchen hinweg
    return [(a + (c - a) * p, b + (d - b) * p - hebt * (k / 4)) for k, ((a, b), (c, d)) in enumerate(zip(auf, UMGELEGT))]


def eichhoernchen(bild, f):
    x = round(pfad(f, WEG)[0])
    links = f < DREHT
    zieht = f >= RUTSCHT and any(a <= f < b for a, b in ((RUTSCHT, RUTSCHT + 10), (RUTSCHT + 17, RUTSCHT + 27), (RUTSCHT + 34, DA)))
    zu = f >= SCHLAF or f % 67 < 3
    hoch = 1 if zieht and (f // 3) % 2 else 0
    y = 7 - hoch
    atem = (f // 22) % 2 if f >= SCHLAF else 0
    bild.figur(x, y, LEIB, EF, spiegeln=links)
    kopf_links = links or f >= SCHAUT
    kx = x + (0 if links else 2) - (1 if f >= SCHLAF else 0)
    if not links and f >= SCHAUT:
        kx -= 1
    bild.figur(kx, y - 6 + atem, KOPF_ZU if zu else KOPF, EF, spiegeln=kopf_links)
    return kx, y - 6 + atem


def rotkehlchen(bild, f):
    kalt = f < LEGT + 14
    dx = (f // 2) % 2 if kalt else 0
    zu = f >= SCHLAF - 8 or f % 53 < 3
    neigt = 1 if f >= SCHAUT + 8 else 0
    bild.figur(RX + dx + neigt, 3, SCHLAEFT if zu else ROTKEHLCHEN, RF)
    if WARM <= f:                                       # rote Bäckchen
        bild.setze(RX + 2 + neigt, 6 + (1 if zu else 0), RF["p"])
        bild.setze(RX + 8 + neigt, 6 + (1 if zu else 0), RF["p"])
    if kalt:                                            # kleine Atemwölkchen
        u = f % 26
        if u < 14:
            bild.setze(RX - 2 - u // 3, 6 - u // 6, (170, 195, 240))
            if u > 5:
                bild.setze(RX - 4 - u // 3, 5 - u // 6, (110, 135, 200))


def extra(bild, f, leer):
    for k in range(4):                                  # ruhiger Schneefall
        weg = (k * 6.1 + (3 + k % 2) * 15 * f / ENDE) % 15 - 2
        if weg < 12.5:
            bild.setze((k * 17 + 5 + round(1.3 * math.sin(f * 0.05 + k))) % 64, weg, FLOCKE)
    punkte = schwanz(f)
    if f >= LEGT:                                       # die Spitze schlingt sich hinter dem Rücken herum
        schweif(bild, punkte, von=0.72)
    elif f >= DREHT:
        schweif(bild, punkte)
    rotkehlchen(bild, f)
    if f < DREHT:
        schweif(bild, punkte)
    kx, ky = eichhoernchen(bild, f)
    if f >= LEGT:
        schweif(bild, punkte, bis=0.72)
    if f >= SCHLAF + 22:                                # der Schnee deckt sie zu
        n = min(5, 1 + (f - SCHLAF - 22) // 9)
        bild.rechteck(RX + 6 - n // 2, 2, n, 1, SCHNEE)
        bild.rechteck(kx + 1, ky + 1, min(5, n), 1, SCHNEE)
    if f >= SCHLAF + 6:
        schnarchen(bild, f, 41, 5)


bilder = szene("kammer", [], [eff("ausruf", SIEHT, 14, 43, 1), eff("herz", WARM + 4, 34, 41, 6)], ende=ENDE, hinten=hinten, extra=extra)
