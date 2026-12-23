"""Die Sonne scheint, und der Schneemann schmilzt, bis nur noch sein Hut im Schnee liegt. Da kommt die Maus mit dem großen Eiskübel, wirft drei Kugeln aufeinander, Erdbeere, Vanille und Pistazie, und der kleine Bär setzt eine Waffeltüte obendrauf, und schon steht ein bunter Eismann da und zwinkert, und der Bär schleckt ihn, dass er kichert."""
from szene import szene
from _allerlei import sonne
from _beiwerk import herz
from _buehne import draussen, scheibe, weich
from _figurinen import bogen
from _form import mal
from _gestalten import huepft, maus
from _manege import SCHNEEMANN, SCHNEEMANNF
from _raffen import gerafft
from _sammelsurium import baerchen

NAME = "eiskugelmann"
TITEL = "Der Eiskugelmann"
MODELL = "Opus 5.6"

HIMMEL = (58, 124, 222)
SX, KX = 34, 7                                          # Schneemann, Eiskübel
SCHMILZT, WEG, KOMMT, STEHT, TUETE, GESICHT, SITZT, LECKT, ENDE = 14, 60, 56, 82, 156, 170, 184, 204, 254
WURF = (90, 110, 130)
ERDBEER, VANILLE, PISTAZIE = (255, 104, 160), (255, 224, 120), (132, 220, 110)
HELL = ((255, 180, 210), (255, 246, 190), (206, 250, 180))
KUGELN = ((13, (10, 12, 10), ERDBEER), (10, (8, 10, 8), VANILLE), (7, (7, 9, 9, 9, 7), PISTAZIE))    # unterste Zeile, Breiten von unten
WAFFEL, WAFFEL_D = (236, 170, 90), (180, 104, 50)


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL)


def lage(b, x, y, breiten, farbe, glanz=None):
    """Eine Kugel aus Zeilen, die unterste auf Zeile y."""
    for k, w in enumerate(breiten):
        b.rechteck(round(x) - w // 2, round(y) - k, w, 1, farbe)
    if glanz:
        b.rechteck(round(x) - breiten[-1] // 2 + 1, round(y) - len(breiten) + 2, 2, 1, glanz)


def gesicht(b, x, y, f, froh, zwinkert=False):
    """Augen auf Zeile y, darunter Möhre und Mund."""
    k = (30, 20, 60)
    if not (froh and (f // 9) % 2):
        b.rechteck(x - 2, y, 1, 2, k)
    else:
        b.rechteck(x - 3, y, 2, 1, k)
    if zwinkert or froh and (f // 9) % 2:
        b.rechteck(x + 1, y, 2, 1, k)
    else:
        b.rechteck(x + 1, y, 1, 2, k)
    b.rechteck(x, y + 2, 3, 1, (255, 120, 30))
    b.rechteck(x - 1, y + 3, 2, 1, (170, 40, 90))


def tuete(b, x, y):
    """Waffeltüte mit der Spitze nach oben, Rand auf Zeile y."""
    for k, w in enumerate((5, 3, 1)):
        b.rechteck(round(x) - w // 2, round(y) - k, w, 1, WAFFEL)
    b.setze(round(x) - 1, round(y), WAFFEL_D)
    b.setze(round(x) + 1, round(y), WAFFEL_D)
    b.setze(round(x), round(y) - 1, WAFFEL_D)


def extra(bild, f, leer):
    # die Sonne, dann schiebt sich eine Wolke davor
    if f < 92:
        sonne(bild, 56, 5, f, strahlt=f < 80)
    q = weich(f, 66, 90)
    if q > 0:
        x = 74 - 18 * q
        for dx, dy, w in ((-5, 7, 13), (-6, 5, 15), (-6, 6, 15), (-5, 4, 11), (-3, 3, 7), (-1, 2, 5)):
            bild.rechteck(round(x) + dx, dy, w, 1, (226, 236, 255) if dy < 7 else (176, 196, 236))
    # der Schneemann schmilzt, und sein Hut sinkt mit ihm in den Schnee
    p = weich(f, SCHMILZT, WEG)
    n = round(10 * (1 - p))
    if f < WURF[0] + 14:
        koerper = SCHNEEMANN[3:]
        weg = (8, 7, 9, 6, 4, 3, 0, 5, 2, 1)[: 10 - n]   # in dieser Reihenfolge schwinden die Zeilen, damit nichts flackert
        z = [r for k, r in enumerate(koerper) if k not in weg]
        if p < 0.9:
            mal(bild, SX, 13, z if p > 0 else koerper, SCHNEEMANNF)
            for k in range(3):                          # es tropft
                if p > 0.04:
                    u = (f + 7 * k) % 16
                    bild.setze(SX - 6 + 6 * k, 6 + u * 0.5, (190, 226, 255))
        if p > 0.3:                                     # die Pfütze wird breiter
            w = round(6 + 14 * p)
            bild.rechteck(SX - w // 2, 13, w, 1, (190, 220, 255))
    hy = 13 - (n + 1) if p < 0.9 else 13
    hx = SX
    if f >= WURF[0] + 10:                               # die erste Kugel schubst den Hut hoch, der Maus auf den Kopf
        hx, hy = bogen((f - WURF[0] - 10) / 12, SX, 13, KX + 11, 8, 4)
    if f < WURF[0] + 22:
        mal(bild, hx, hy, SCHNEEMANN[:3], SCHNEEMANNF)
    # Maus und Eiskübel kommen von links
    r = weich(f, KOMMT, STEHT)
    kx = KX - 26 * (1 - r)
    weg = [f >= t for t in WURF]
    for k, (dx, c) in enumerate(((-3, ERDBEER), (0, VANILLE), (3, PISTAZIE))):
        if not weg[k]:
            bild.rechteck(round(kx) + dx - 1, 6, 3, 2, c)
            bild.setze(round(kx) + dx - 1, 6, HELL[k])
    for dy, (a, w) in enumerate(((-5, 11), (-5, 11), (-4, 9), (-4, 9), (-4, 9), (-3, 7))):
        bild.rechteck(round(kx) + a, 8 + dy, w, 1, (255, 140, 60) if dy != 1 else (255, 240, 220))
    mx = kx + 11
    wirft = any(t <= f < t + 8 for t in WURF)
    froh = f >= GESICHT
    my = 13 - (huepft(f, 2, 8) if froh else 2 if wirft and f < WURF[0] + 8 else 1 if wirft else (f // 4) % 2 if KOMMT <= f < STEHT else 0)
    maus(bild, mx, my, f, zu_=froh and (f // 9) % 2)
    if f >= WURF[0] + 22:
        mal(bild, round(mx), my - 5, [".hhhh.", ".hhhh.", "hhhhhh"], SCHNEEMANNF)
    # die drei Kugeln fliegen
    wackelt = ((f // 3) % 2) if f >= LECKT and (f // 12) % 3 else 0
    for k, (y, breiten, c) in enumerate(KUGELN):
        t = WURF[k]
        if f >= t:
            u = (f - t) / 14
            if u < 1:
                x, yy = bogen(u, mx + 7, 8, SX, y - 2, 3)
                scheibe(bild, round(x), max(3, round(yy)), 3, c)
                bild.rechteck(round(x) - 1, max(3, round(yy)) - 2, 2, 1, HELL[k])
            else:
                platt = f < t + 18 and k < 2
                w = [b + 2 for b in breiten[:-1]] if platt else breiten
                lage(bild, SX + (wackelt if k else 0), y, w, c, HELL[k])
    # der kleine Bär bringt die Tüte
    if f >= TUETE - 26:
        bx = 72 - 23 * weich(f, TUETE - 26, TUETE)
        if f >= SITZT + 6:
            bx = 49 - 6 * weich(f, SITZT + 6, LECKT)
        geht = f < TUETE or SITZT + 6 <= f < LECKT
        baerchen(bild, bx, 13, f, geht=geht, froh=f >= LECKT)
        if f < GESICHT:
            u = (f - TUETE) / (GESICHT - TUETE)
            tx, ty = bogen(u, bx, 6, SX, 2, 0.5)
            tuete(bild, tx, max(2, ty))
        if f >= LECKT and (f // 5) % 2:                 # schleck
            bild.rechteck(SX + 6, 10, 2, 1, (255, 60, 90))
    if f >= GESICHT:
        tuete(bild, SX + wackelt, 2)
        gesicht(bild, SX + wackelt, 4, f, f >= LECKT, zwinkert=SITZT - 4 <= f < SITZT + 8)
    if f >= LECKT + 8:
        herz(bild, 43, 2 - (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)
