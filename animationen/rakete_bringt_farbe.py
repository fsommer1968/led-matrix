"""Es ist die letzte Nacht im Jahr, und alles ist grau, das Haus, der Christbaum, der Bär und die Maus. Da platzt eine rote Rakete, und auf einmal ist alles rot, was rot sein soll. Dann kommt eine grüne und dann eine gelbe und zuletzt eine blaue, und nach jeder wird die Welt bunter, bis alles in Farbe leuchtet."""
import colorsys
import math

from szene import szene
from _form import tannenbaum
from _gestalten import huepft, maus
from _raffen import gerafft
from _rumpelkammer import spitzenstern
from _schatulle import sparblende
from _setzkasten import SCHNEE, aufstieg, feuerblume, herzchen
from _wunderkammer import schaubaer

NAME = "rakete_bringt_farbe"
TITEL = "Als die Farben zurückkamen"
MODELL = "Opus 5.6"

HIMMEL, ROT, DACH, FENSTER, TUER = (20, 40, 130), (226, 50, 60), (246, 249, 255), (255, 214, 70), (40, 100, 220)
# Farbe, Ort und Zeitpunkt des Knalls
KNALL = (("rot", 24, 4, 44, (255, 50, 70)), ("gruen", 26, 4, 82, (70, 230, 100)), ("gelb", 24, 4, 120, (255, 220, 50)), ("blau", 26, 4, 158, (80, 170, 255)))
FROH, ENDE = 186, 256
_KLASSE = {}


def klasse(c):
    """Zu welcher Rakete gehört die Farbe? None = Weiß, Grau und Schwarz."""
    if c not in _KLASSE:
        h, s, v = colorsys.rgb_to_hsv(*(k / 255 for k in c))
        h *= 360
        k = None
        if s > 0.25 and v > 0.05:
            k = "rot" if h < 14 or h > 318 else "gelb" if h < 66 else "gruen" if h < 172 else "blau"
        grau = round((0.35 * c[0] + 0.5 * c[1] + 0.15 * c[2]) / 24) * 24
        _KLASSE[c] = (k, (36 if c == HIMMEL else min(240, max(22, round(grau * 1.25))),) * 3)
    return _KLASSE[c]


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, HIMMEL if b is bild else klasse(HIMMEL)[1])
        b.rechteck(0, 14, 64, 1, SCHNEE if b is bild else klasse(SCHNEE)[1])
        b.rechteck(0, 15, 64, 1, (120, 150, 236) if b is bild else klasse((120, 150, 236))[1])


def welt(b, f):
    """Das Bild, wie es in Farbe aussieht."""
    froh = f >= FROH
    b.rechteck(3, 6, 15, 8, ROT)
    for k in range(4):
        b.rechteck(1 + 2 * k, 5 - k, 19 - 4 * k, 1, DACH)
    b.rechteck(5, 8, 4, 3, FENSTER)
    b.rechteck(12, 8, 4, 6, TUER)
    tannenbaum(b, 36, 3, 12, (0, 150, 60), (60, 200, 90))
    for dx, dy, c in ((-1, 6, ROT), (2, 8, FENSTER), (-3, 9, TUER), (3, 11, ROT), (-4, 12, FENSTER), (0, 11, (90, 160, 255))):
        b.rechteck(36 + dx, dy, 1, 1, c)
    spitzenstern(b, 36, 0)
    schaubaer(b, 48, 13 - (huepft(f, 2, 9) if froh else 0), f, blick=0, froh=froh)
    maus(b, 58, 13 - (huepft(f + 4, 2, 9) if froh else 0), f, links=True, schal=(60, 210, 100))


def extra(bild, f, leer):
    welt(bild, f)
    # noch fehlende Farben sind grau; nach dem Knall breitet sich die Farbe von dort her aus
    weit = {n: (f - t) * 3.2 if f >= t else -1 for n, _, _, t, _ in KNALL}
    ort = {n: (x, y) for n, x, y, _, _ in KNALL}
    for y in range(16):
        for x in range(64):
            c = bild.px[y][x]
            k, grau = klasse(c)
            if k is None:
                if weit["blau"] < 60:
                    bild.px[y][x] = grau
            elif weit[k] < 70:
                ox, oy = ort[k]
                if weit[k] < 0 or math.hypot(x - ox, y - oy) > weit[k]:
                    bild.px[y][x] = grau
    # die Raketen selbst leuchten von Anfang an
    for n, x, y, t, c in KNALL:
        aufstieg(bild, f - t + 12, x, y, y0=13, steigt=12, farbe=c)
        feuerblume(bild, f - t, x, y, c, 4, 30)
    if f > FROH + 10:
        herzchen(bild, 25, 2 + (f // 10) % 2)


bilder = sparblende(gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200))
