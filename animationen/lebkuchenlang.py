"""Der kleine Lebkuchenmann hüpft und hüpft und reicht nicht an den Stern über ihm heran, da kommt die Maus auf dem Nudelholz angerollt und rollt ihn lang und länger. Nun hat er den Stern, doch weich, wie er ist, biegt er sich im hohen Bogen wieder zum Boden, und die Maus rutscht auf ihm herunter."""
import math

from szene import eff, szene
from _buehne import huepft, scheibe, weich
from _figurinen import stern
from _gestalten import maus

NAME = "lebkuchenlang"
TITEL = "Der lange Lebkuchenmann"
MODELL = "Opus 5.6"

WAND = (30, 44, 120)
TEIG, GUSS = (214, 132, 62), (255, 250, 240)
HOLZ, HOLZ_D = (250, 215, 150), (200, 150, 90)
FX, SX = 35, 41                                         # seine Füße, der Stern
LIEGT, ROLLT, LANG, STEHT, HAT, KNICKT, BOGEN, RUTSCHT, ENDE = 62, 78, 134, 152, 160, 172, 194, 200, 250


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, WAND)
        b.rechteck(0, 14, 64, 1, (225, 215, 235))       # der bemehlte Tisch
        b.rechteck(0, 15, 64, 1, (130, 120, 170))
    if f < HAT:
        stern(bild, SX, 2 + ((f // 10) % 2 if f < 6 else 0))


def teigmann(bild, x, y, lang, winkel, biegung=0.0, dick=1.4, sprung=0, froh=False):
    """Der Mann als Teigstrang: Füße bei (x, y), winkel 0 = steht, -π/2 = liegt nach links; biegung krümmt ihn.
    Liefert die Mitte des Kopfes und seine Richtung."""
    y -= sprung
    px, py, n = x, y, 24
    punkte = []
    for k in range(n + 1):
        w = winkel + biegung * k / n
        punkte.append((px, py, w))
        px += math.sin(w) * lang / n
        py -= math.cos(w) * lang / n
    w0 = punkte[0][2]
    for s in (-1, 1):                                   # Beine
        for q in (0, 1):
            bild.setze(x + s * 1.6 * math.cos(w0) + q * math.sin(w0), y + s * 1.6 * math.sin(w0) * 0.4 - q * math.cos(w0), TEIG)
    for ax, ay, _ in punkte[3:]:
        scheibe(bild, ax, min(ay, 13 - dick + 0.4), dick - 0.2, TEIG)
    ax, ay, w = punkte[int(n * 0.66)]                   # Arme
    ay = min(ay, 13 - dick + 0.4)
    for s in (-1, 1) if biegung < 0.5 else ():
        for q in (2, 3):
            bild.setze(ax + s * q * math.cos(w), min(13, ay + s * q * math.sin(w) - (q - 2) * math.cos(w)), TEIG)
    for q, c in ((0.3, (255, 70, 90)), (0.5, (90, 230, 120))):    # Knöpfe
        bx, by, _ = punkte[int(n * q)]
        bild.setze(bx, min(by, 13 - dick + 0.4), c)
    kx, ky, w = punkte[-1]
    kx, ky = kx + math.sin(w) * 1.4, min(ky - math.cos(w) * 1.4, 11.2)
    scheibe(bild, kx, ky, 2.2, TEIG)
    dx, dy, nx, ny = math.sin(w), -math.cos(w), math.cos(w), math.sin(w)
    for s in (-1, 1):
        bild.setze(kx + nx * s + dx * 0.6, ky + ny * s + dy * 0.6, GUSS)
        if froh:
            bild.setze(kx + nx * s * 1.1 - dx * 1.0, ky + ny * s * 1.1 - dy * 1.0, GUSS)
    bild.setze(kx - dx * 1.2, ky - dy * 1.2, GUSS)
    return kx, ky, w


def rollort(f):
    """Das Nudelholz rollt herein, dreimal über ihn hin und her und wieder hinaus."""
    for t0, t1, a, b in ((ROLLT - 14, ROLLT, -6, 23), (ROLLT, ROLLT + 14, 23, 35), (ROLLT + 14, ROLLT + 28, 35, 20), (ROLLT + 28, ROLLT + 42, 20, 35), (ROLLT + 42, LANG + 8, 35, 14)):
        if t0 <= f < t1:
            return a + (b - a) * weich(f, t0, t1), b < a
    return (-9, False) if f < ROLLT else (14, False)


def nudelholz(bild, x, y, w):
    """Das Nudelholz von der Seite: eine helle Rolle mit dem Griff in der Mitte."""
    scheibe(bild, x, y, 2.1, HOLZ)
    bild.setze(x, y, (170, 80, 50))
    bild.setze(x + 1.4 * math.cos(w), y + 1.4 * math.sin(w), HOLZ_D)


def extra(bild, f, leer):
    lang = 3.2 + 5.6 * weich(f, ROLLT + 4, LANG - 8)
    if f < LIEGT:                                       # hüpft vergeblich
        u = f % 20
        sprung = round(2 * math.sin(math.pi * u / 12)) if u < 12 and f > 8 else 0
        teigmann(bild, SX, 13, lang, 0, sprung=sprung)
    elif f < LANG:                                      # legt sich flach auf den Tisch
        teigmann(bild, SX - 6 * weich(f, LIEGT, LIEGT + 8), 13, lang, -math.pi / 2 * weich(f, LIEGT, LIEGT + 10), dick=1.4 - 0.2 * weich(f, ROLLT, LANG))
    else:
        w = -math.pi / 2 * (1 - weich(f, LANG, STEHT))
        biegung = math.pi * weich(f, KNICKT, BOGEN) + (0.12 * math.sin(f * 0.5) if STEHT < f < KNICKT else 0)
        gestreckt = lang + 8.8 * weich(f, KNICKT, BOGEN)
        kx, ky, wk = teigmann(bild, FX, 13, gestreckt, w, biegung, 1.4, froh=f >= HAT)
        if f >= HAT:                                    # der Stern bleibt an seiner Hand
            q = weich(f, KNICKT, BOGEN)
            stern(bild, SX + (FX + 5.6 - SX) * q, 2 + 9 * q)
    # das Nudelholz mit der Maus obendrauf
    x, zurueck = rollort(f)
    if f < RUTSCHT:
        auf = 2 if LIEGT < f < LANG and FX - lang - 4 < x < FX + 2 else 0
        cy = 11 - auf
        if x > -8:
            nudelholz(bild, round(x), cy, x * 0.45)
            maus(bild, x, cy - 3, f, zurueck)
    else:
        nudelholz(bild, 14, 11, 0)
        r = (lang + 8.8) / math.pi                      # über den Bogen hinauf und hinunter
        mx = FX + r
        t1, t2, t3 = RUTSCHT + 12, RUTSCHT + 28, RUTSCHT + 36
        if f < t1:
            p = (f - RUTSCHT) / 12
            maus(bild, 14 + 13 * p, 8.4 + 4.6 * p, f)
        elif f < t2:
            p = (f - t1) / (t2 - t1)
            w = math.pi * (1 - 0.94 * p)
            maus(bild, mx + (r + 5 - 2.4 * math.sin(w)) * math.cos(w), 13 - (r + 2.0) * math.sin(w), f)
        else:
            q = weich(f, t2, t3)
            maus(bild, mx + r + 5 + 3 * q, 13 - (huepft(f, 2) if q >= 1 else 0), f, q >= 1)


bilder = szene("kammer", [], [eff("ausruf", HAT, 12, 30, 1), eff("herz", RUTSCHT + 34, 16, 41, 4)], ende=ENDE, hinten=hinten, extra=extra)
