"""Am Neujahrsmorgen wischt der Wichtel mit einem weißen Zottelmopp das bunte Konfetti auf, hin und her, bis der Boden blitzt. Da macht der Mopp zwei Augen auf und streckt die Zunge heraus, denn es ist ein Zottelhund, er schüttelt sich, und alles liegt wieder voller Konfetti."""
import math

from basis import BUNT
from szene import eff, szene
from _buehne import huepft, weich
from _figurinen import wichtel
from _form import strich
from _raffen import gerafft
from _stell import zimmer, zu

NAME = "wischmopp"
TITEL = "Der Wischmopp"
MODELL = "Opus 5.6"

WAND, BODEN, BODEN_D = (44, 60, 150), (200, 124, 70), (116, 66, 38)
FELL, FELL_D, STIEL = (245, 240, 228), (190, 184, 200), (235, 170, 80)
FLECK = tuple((3 + (k * 13) % 59, BUNT[(k * 2) % len(BUNT)]) for k in range(20))     # Konfetti auf dem Boden
# der Wichtel schiebt den Mopp hin und her: (Bild, Mitte des Mopps)
WEG = ((0, -4), (26, 20), (34, 14), (62, 42), (70, 34), (104, 58), (112, 50), (126, 40))
HALT, AUGEN, STEHT, SCHUETTELT, FERTIG, ENDE = 126, 140, 160, 182, 208, 254


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, boden=BODEN, dunkel=BODEN_D)
    for b in (bild, leer):                              # Fenster mit der Neujahrssonne
        b.rechteck(4, 1, 13, 8, (230, 170, 100))
        b.rechteck(5, 2, 11, 6, (140, 210, 255))
        b.rechteck(11, 3, 3, 3, (255, 230, 90))
        b.rechteck(5, 7, 11, 1, (245, 248, 255))


def mopp_x(f):
    for (t0, a), (t1, b) in zip(WEG, WEG[1:]):
        if f < t1:
            return a + (b - a) * weich(f, t0, t1)
    return WEG[-1][1]


def zottel(bild, x, y, breit, hoch, f, bunt_, wild=0.0):
    """Zotteliges Fell aus einzelnen Strähnen; bunt_ = so viele Schnipsel hängen darin."""
    x, y = round(x), round(y)
    for k in range(-breit, breit + 1):
        o = round(hoch * math.sqrt(max(0, 1 - (k / (breit + 0.6)) ** 2)))
        lang = 1 if k % 3 == 0 else 0
        weht = round(wild * math.sin(f * 1.3 + k))
        for j in range(0, o + 1):                       # dicht, darüber einzelne dunklere Strähnen
            bild.setze(x + k, y - j, FELL)
        if k % 3 == 0:
            for j in range(-lang, o):
                bild.setze(x + k + (weht if j < o - 1 else 0), y - j, FELL_D)
        if abs(k) == breit and wild > 1:                # beim Schütteln stehen die Zotteln ab
            for j in (1, 3):
                bild.setze(x + k + (1 if k > 0 else -1) * (1 + (f // 2 + j) % 2), y - j, FELL)
    for n in range(bunt_):
        k = -breit + 1 + (n * 5) % (2 * breit - 1)
        bild.setze(x + k, y - 1 - (n * 2) % max(1, hoch - 1), BUNT[(n * 2) % len(BUNT)])


def extra(bild, f, leer):
    x = mopp_x(f)
    weit = max(mopp_x(t) for t in range(0, min(f, HALT) + 1, 2)) if f > 0 else -9
    # Konfetti auf dem Boden, soweit noch nicht gewischt; zum Schluss wieder überall
    wieder = f >= SCHUETTELT + 6
    n_drin = 0
    for k, (fx, c) in enumerate(FLECK):
        if fx > weit + 6:
            bild.rechteck(fx, 13, 2, 1, c)
            if k % 3 == 0:
                bild.setze(fx, 12, c)
        else:
            n_drin += 1
    if wieder:
        for k in range(30):                             # der Hund schüttelt sich, alles fliegt
            t0 = SCHUETTELT + 6 + (k * 7) % 22
            u = f - t0
            if u < 0:
                continue
            zx = 1 + (k * 23) % 61
            c = BUNT[(k * 2 + 1) % len(BUNT)]
            p = min(1, u / 20)
            y = 9 + 4 * p - 4 * (2.4 + (k % 4) * 0.4) * p * (1 - p)
            if p < 1:
                bild.rechteck(round(WEG[-1][1] + (zx - WEG[-1][1]) * p), max(0, round(y)), 2, 1 + k % 2, c)
            else:
                bild.rechteck(zx, 13, 2, 1, c)
    bunt_ = min(12, n_drin) if f < SCHUETTELT + 8 else max(0, 12 - (f - SCHUETTELT - 8) // 2)
    # der Wichtel: schiebt, wundert sich, lacht
    wx = x - 13
    schiebt = f < HALT
    if f >= STEHT - 4:
        wx = x - 13 - 7 * weich(f, STEHT - 4, STEHT + 6)
    froh = f >= FERTIG + 6
    # Mopp: der Stiel ist der Schwanz
    if f < STEHT:
        geh = 1 if schiebt and (f // 5) % 2 else 0
        zottel(bild, x, 13, 7, 5, f, bunt_, wild=0.8 if schiebt else 0)
        strich(bild, [(x - 5, 10), (wx + 3, 5)], STIEL)
        if f >= AUGEN:                                  # zwei Augen gehen auf
            for s in (1, 5):
                bild.rechteck(round(x) + s, 9, 1, 1 if f < AUGEN + 5 or zu(f, 30, 3) else 2, (24, 16, 40))
            bild.rechteck(round(x) + 3, 11, 2, 1, (60, 44, 70))
        wichtel(bild, wx, 13 - geh, f, geht=schiebt)
        if f < STEHT - 4:
            bild.rechteck(round(wx) + 2, 5, 2, 2, (245, 200, 165))
    else:                                               # der Hund steht auf, der Schwanz wedelt
        schuettelt = SCHUETTELT <= f < FERTIG
        dx = (f // 2) % 2 * 2 - 1 if schuettelt else 0
        hoch = round(2 * weich(f, STEHT, STEHT + 8))
        for k in (-5, -2, 3, 6):
            bild.rechteck(round(x) + k + dx, 12, 2, 2, FELL_D)
        zottel(bild, x + dx, 12 - hoch, 7, 6, f, bunt_, wild=1.6 if schuettelt else 0)
        w = 0 if schuettelt else (f // 4) % 2
        strich(bild, [(x - 7 + dx, 8), (x - 9 + dx + w, 5), (x - 9 + dx + 2 * w, 2)], STIEL)
        zu_ = schuettelt or zu(f, 34, 8) or froh and (f // 10) % 2
        for s in (1, 5):
            bild.rechteck(round(x) + s + dx, 7 if not zu_ else 8, 1, 2 if not zu_ else 1, (24, 16, 40))
        bild.rechteck(round(x) + 3 + dx, 9, 2, 1, (60, 44, 70))
        bild.rechteck(round(x) + 3 + dx, 10, 2, 2, (255, 90, 120))
        wichtel(bild, wx, 13 - (huepft(f, 2, 9) if froh else 0), f, froh=froh)
    if 112 < f < AUGEN:                                 # der Boden blitzt
        for k, (gx, gy) in enumerate(((8, 13), (22, 12), (52, 13), (60, 12))):
            if (f // 4 + k) % 3 == 0:
                bild.setze(gx, gy, (255, 255, 255))
                bild.setze(gx - 1, gy, (255, 240, 200))
                bild.setze(gx + 1, gy, (255, 240, 200))
                bild.setze(gx, gy - 1, (255, 240, 200))


bilder = gerafft(szene("kammer", [], [eff("ausruf", AUGEN + 4, 16, 33, 0), eff("herz", FERTIG + 14, 24, 28, 4)], ende=ENDE, hinten=hinten, extra=extra), 224)
