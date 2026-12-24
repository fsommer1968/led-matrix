"""Der Pinguin angelt am Wasser, in dem sich der Mond spiegelt, da hängt auf einmal der helle Fleck am Haken. Er zieht und zieht, und oben am Himmel ruckt der echte Mond und kommt immer tiefer, bis er verdutzt neben ihm auf dem Eis sitzt, und nun darf er selbst einmal angeln."""
import math

from szene import szene
from _beiwerk import ausruf, tropfen
from _figurinen import bogen, zittern
from _krimskrams import wegpunkt
from _raffen import gerafft
from _sammelsurium import mond
from _setzkasten import herzchen, pingu

NAME = "mond_am_haken"
TITEL = "Ein dicker Fang"
MODELL = "Opus 5.6"

NACHT, WASSER, EIS, EIS_D = (14, 22, 84), (24, 74, 170), (232, 242, 255), (150, 190, 240)
STERNE = ((3, 1), (21, 1), (31, 3), (41, 1), (62, 9))
UFER = 31                                               # hier endet das Eis
ZUCKT, ZUG1, ZUG2, ZUG3, SPRUNG, SITZT, ZWEI, ENDE = 38, 58, 86, 114, 144, 160, 182, 254
# Ort des Monds: dreimal ruckt er näher und tiefer
MX = ((0, 55), (ZUG1, 55), (ZUG1 + 14, 49), (ZUG2, 49), (ZUG2 + 14, 44), (ZUG3, 44), (ZUG3 + 16, 39), (SPRUNG, 39))
MY = ((0, 4.5), (ZUG1, 4.5), (ZUG1 + 14, 5), (ZUG2, 5), (ZUG2 + 14, 6), (ZUG3, 6), (ZUG3 + 16, 7), (SPRUNG, 7))


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 12, NACHT)
        for x, y in STERNE:
            b.setze(x, y, (190, 200, 250))
        b.rechteck(0, 12, 64, 4, WASSER)
        b.rechteck(0, 12, UFER, 1, EIS)
        b.rechteck(0, 13, UFER, 3, EIS_D)


def rute(b, hx, hy, sx, sy, ex, ey, farbe=(230, 170, 100)):
    """Angelrute von der Flosse (hx, hy) zur Spitze (sx, sy), die Schnur hängt bis (ex, ey)."""
    b.linie(round(sx), round(sy), round(ex), round(ey), (200, 214, 255))
    b.linie(round(hx), round(hy), round(sx), round(sy), farbe)


def extra(bild, f, leer):
    zieht = any(t <= f < t + 16 for t in (ZUG1, ZUG2, ZUG3))
    zerrt = zieht and (f // 3) % 2
    x, y = (wegpunkt(f, MX), wegpunkt(f, MY)) if f < SPRUNG else bogen((f - SPRUNG) / (SITZT - SPRUNG), 39, 7, 24, 7, 0.6)
    x = round(x) + (1 if zerrt else 0)
    if f < SPRUNG:                                      # das Spiegelbild liegt genau unter dem Mond
        klein = max(0, (f - SPRUNG + 8) // 2)           # es wird schmal, sobald der Mond das Wasser verlässt
        for k, breit in enumerate((7 - 2 * klein, 9 - 2 * klein, 7 - 2 * klein)):
            if breit < 1:
                continue
            d = round(math.sin((f + 9 * k) / 7))
            bild.rechteck(x - breit // 2 + d, 13 + k, breit, 1, (255, 236, 160))
    elif f < SITZT:
        for k in range(5):                              # es tropft
            bild.setze(x - 4 + 2 * k, min(13, 11 + (f + k) % 4), (170, 214, 255))
    staunt = ZUG1 + 4 <= f < SITZT + 14
    froh = f >= ZWEI + 10
    mond(bild, x, round(y), 4.3, f, blick=0 if f < SPRUNG else -1 if f < ZWEI else 1, mund="o" if staunt else "froh", dunkel=(255, 238, 176))
    if f >= ZWEI:                                       # auch der Mond bekommt eine Angel
        sx, sy = 38, 4
        rute(bild, 29, 9, sx, sy, sx + 3, 13 + (f // 12) % 2)
        bild.setze(sx + 3, 13 + (f // 12) % 2, (255, 80, 90))
    # der Pinguin mit seiner Angel
    px = 9 - (1 if zerrt else 0) - 3 * wegpunkt(f, ((SPRUNG, 0), (SITZT, 1)))
    pingu(bild, px, 11, f, froh=froh, staunt=SITZT <= f < SITZT + 12, schal=(255, 70, 90))
    if f < SPRUNG:
        haengt = f >= ZUCKT
        sx, sy = (22, 5) if haengt else (24, 2)
        if zerrt:
            sx, sy = 20, 4
        zuckt = zittern(f) if ZUCKT <= f < ZUG1 else 0
        rute(bild, px + 3, 8, sx + zuckt, sy, x - 4 if haengt else 48, 13)
        if not haengt:
            bild.setze(48, 13 + (f // 10) % 2, (255, 80, 90))
    elif f < ZWEI:                                      # solange der Mond staunt, hält er die Angel steil hoch
        rute(bild, px + 3, 9, px + 6, 2, px + 7, 5)
    if ZUCKT <= f < ZUCKT + 16:
        ausruf(bild, 16, 0)
    if zieht:
        tropfen(bild, f, 3, 3, weit=-1)
    if froh:
        herzchen(bild, 13, 1 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 190)
