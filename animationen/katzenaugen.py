"""Mitten im schönsten Tanz geht die Lampe kaputt, und alles steht im Dunkeln, nur zwei grüne Katzenaugen leuchten. Die Maus schaut sie an und hat eine Idee, der Kater reißt die Augen weit auf, und wie zwei Scheinwerfer streicht ihr Licht über die Tanzfläche, und das Fest geht weiter."""
import math

from szene import szene
from _beiwerk import ausruf
from _buehne import huepft, weich
from _gestalten import maus
from _kabinett import wenig_farben
from _raffen import gerafft
from _sammelsurium import baerchen
from _stell import platzer
from _truhe import katersitzt
from basis import Bild

NAME = "katzenaugen"
TITEL = "Die Katzenaugen"
MODELL = "Opus 5.6"

WAND, BODEN, BODEN_D = (120, 60, 180), (240, 160, 80), (160, 100, 80)
DUNKEL = (0, 0, 40)
FLACKERT, KAPUTT, IDEE, HIN, WEIT, ENDE = 58, 68, 98, 106, 124, 254
KX = 7


def zimmerbild(b):
    b.rechteck(0, 0, 64, 14, WAND)
    b.rechteck(0, 14, 64, 1, BODEN)
    b.rechteck(0, 15, 64, 1, BODEN_D)


def hinten(bild, f, leer):
    leer.rechteck(0, 0, 64, 16, DUNKEL)


def kegel(x, y, zx, zy):
    """Liegt der Punkt im Lichtkegel vom Auge (10, 6) zum Fleck (zx, zy)?"""
    ax, ay = KX + 3, 6
    dx, dy = zx - ax, zy - ay
    n = math.hypot(dx, dy)
    t = ((x - ax) * dx + (y - ay) * dy) / n
    if t < 1:
        return False
    d = abs((x - ax) * dy - (y - ay) * dx) / n
    return d <= 0.6 + 5.4 * t / n and t <= n + 5


def extra(bild, f, leer):
    tanzt = f < KAPUTT or f >= WEIT + 8
    hell = Bild()
    zimmerbild(hell)
    # Lampe
    if f < KAPUTT:
        hell.rechteck(36, 0, 1, 2, (255, 230, 200))
        hell.rechteck(35, 2, 3, 3, (255, 240, 150))
        hell.setze(36, 5, (255, 240, 150))
    # die Tänzer
    h = huepft(f, 2, 9) if tanzt else 0
    h2 = huepft(f + 5, 2, 9) if tanzt else 0
    dreh = (f // 18) % 2 == 0 if tanzt else True
    q = weich(f, HIN, HIN + 12) - weich(f, WEIT + 4, WEIT + 16)     # eine Maus schaut dem Kater in die Augen
    maus(hell, 24 - 7 * q, 13 - h, f, links=not dreh or q > 0.05, schal=(255, 80, 90))
    maus(hell, 31, 13 - h2, f, links=dreh, schal=(90, 200, 255), versatz=9)
    baerchen(hell, 46, 13 - h2, f, froh=tanzt)
    maus(hell, 56, 13 - h, f, links=True, schal=(255, 220, 80), versatz=4)
    # Beleuchtung: Lampe, Dunkelheit oder zwei grüne Lichtkegel
    an = f < FLACKERT or f < KAPUTT and (f // 3) % 2 == 0
    if an:
        bild.px = [list(z) for z in hell.px]
    else:
        bild.rechteck(0, 0, 64, 16, DUNKEL)
        weit = f >= WEIT
        z1, z2 = 28 + 6 * math.sin((f - WEIT) * 0.07), 50 + 5 * math.sin((f - WEIT) * 0.055 + 1)
        for y in range(16):
            for x in range(64):
                c = hell.px[y][x]
                eins, zwei = weit and x > KX + 3 and kegel(x, y, z1, 11), weit and x > KX + 3 and kegel(x, y, z2, 10)
                if eins or zwei:                        # das eine Auge leuchtet grün, das andere golden
                    bild.px[y][x] = c if c != WAND else (110, 170, 80) if eins and zwei else (40, 130, 100) if eins else (150, 120, 40)
                elif c not in (WAND, BODEN, BODEN_D):
                    bild.px[y][x] = (40, 40, 80)        # Schattenrisse
                elif y == 14:
                    bild.px[y][x] = (40, 20, 80)
    platzer(bild, f, KAPUTT, 36, 3, (255, 240, 170), 4, 12)
    # der Kater
    if an:
        katersitzt(bild, KX, 13, f, augen="auf")
    else:
        weit = f >= WEIT
        dunkel = {"o": (70, 44, 80), "w": (90, 80, 120), "n": (90, 50, 100), "g": (120, 255, 120), "k": (20, 40, 30)}
        katersitzt(bild, KX, 13, f if f % 52 not in (14, 15, 16) else f + 4, augen="weit" if weit else "auf", farben=dunkel)
        if weit:
            for dx in (-2, -1, 1, 2):
                bild.setze(KX + dx, 5, (220, 255, 200))
                bild.setze(KX + dx, 6, (120, 255, 120))
    if IDEE <= f < HIN + 14:
        ausruf(bild, round(24 - 7 * q), 3, (255, 230, 90))


bilder = wenig_farben(gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208))
