"""Die kleine Wolke ist grau und schmutzig und weint, denn aus ihr fällt nur grauer Schnee. Da steckt die Maus sie in die Waschmaschine, es dreht sich und schäumt, und heraus schwebt eine blitzweiße, flauschige Wolke, und nun schneit es weiß, bis alles weiß ist."""
import math

from szene import szene
from _buehne import scheibe, weich
from _figurinen import zittern
from _allerlei import wolke
from _gestalten import huepft, maus
from _raffen import gerafft
from _setzkasten import herzchen
from _stell import mischen
from _wundertuete import verkleinert

NAME = "wolkenwaesche"
TITEL = "Wolke im Schongang"
MODELL = "Opus 5.6"

HIMMEL = (70, 136, 222)
SCHMUTZ, SCHMUTZ_D, SAUBER, SAUBER_D = (124, 126, 146), (84, 86, 110), (255, 255, 255), (190, 210, 250)
GRASS, GRASS_D, WEISS, SCHATTEN = (96, 150, 90), (60, 104, 70), (250, 251, 255), (180, 200, 246)
GEHAEUSE, RAND, GLAS = (226, 232, 246), (150, 164, 206), (40, 70, 150)
WX, WY = 49, 8                                          # Mitte des Bullauges
SINKT, SCHIEBT, DRIN, WAESCHT, FERTIG, HERAUS, OBEN, SCHNEIT, ENDE = 40, 60, 92, 98, 150, 156, 184, 190, 254


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, HIMMEL)
        b.rechteck(0, 14, 64, 1, GRASS)
        b.rechteck(0, 15, 64, 1, GRASS_D)


def maschine(b, f, dx, offen):
    """Waschmaschine mit rundem Fenster, 17 breit und 14 hoch."""
    x = WX - 8 + dx
    b.rechteck(x, 0, 17, 14, GEHAEUSE)
    b.rechteck(x, 0, 17, 1, RAND)
    b.rechteck(x, 0, 1, 14, RAND)
    b.rechteck(x + 16, 0, 1, 14, RAND)
    b.rechteck(x + 2, 1, 4, 1, (90, 200, 255))
    b.setze(x + 12, 1, (255, 80, 90) if WAESCHT <= f < FERTIG and (f // 5) % 2 else (90, 220, 110))
    b.setze(x + 14, 1, RAND)
    scheibe(b, WX + dx, WY, 5.3, RAND)
    scheibe(b, WX + dx, WY, 4.3, GLAS)
    if WAESCHT <= f < FERTIG:                           # die Wolke dreht sich im Schaum und wird heller
        p = (f - WAESCHT) / (FERTIG - WAESCHT)
        c = mischen(SCHMUTZ, SAUBER, round(p * 5) / 5)
        w = f * 0.42
        for k, (q, r) in enumerate(((2.2, 1.9), (2.2, 1.6), (2.0, 1.3))):
            a = w + k * 2.1
            scheibe(b, WX + dx + q * math.cos(a), WY + q * math.sin(a), r, c)
        for k in range(3):
            a = -w * 0.7 + k * 2.1
            b.setze(WX + dx + 3.4 * math.cos(a), WY + 3.4 * math.sin(a), (190, 236, 255))


def blasen(b, f):
    """Seifenblasen steigen links aus der Maschine."""
    for k in range(6):
        u = f - WAESCHT - 9 * k
        if 0 <= u < 34:
            x, y = round(WX - 12 - (u * 0.5 + 5 * (k % 3))), round(4 - u * 0.08 + 1.2 * math.sin(u * 0.2 + k))
            c = ((190, 236, 255), (255, 200, 240), (220, 255, 220))[k % 3]
            if k % 2:
                for dx, dy in ((0, -1), (1, -1), (2, 0), (2, 1), (1, 2), (0, 2), (-1, 1), (-1, 0)):
                    b.setze(x + dx, y + dy, c)
            else:
                b.setze(x, y, c)


def flocken(b, f, t, x0, x1, farbe, grund, takt=30):
    """Schnee fällt ab t unter der Wolke."""
    for k in range(8):
        u = f - t - (k * 7) % takt
        if u >= 0:
            u %= takt
            x = x0 + (k * 11) % (x1 - x0 + 1)
            y = 7 + u * 0.3
            if y < 14:
                b.setze(x + round(math.sin(u * 0.2 + k)), y, farbe)


def extra(bild, f, leer):
    laeuft = WAESCHT <= f < FERTIG
    dx = zittern(f) if laeuft else 0
    offen = SCHIEBT <= f < WAESCHT or FERTIG <= f < OBEN
    # der Boden wird am Ende weiß
    if f >= SCHNEIT:
        p = weich(f, SCHNEIT, SCHNEIT + 36)
        for x in range(64):
            if abs(x - 17) < 50 * p + 2 * ((x * 5) % 3):
                bild.setze(x, 14, WEISS)
                bild.setze(x, 15, SCHATTEN)
    maschine(bild, f, dx, offen)
    if laeuft:
        blasen(bild, f)
    # die schmutzige Wolke sinkt herab und wird hineingeschoben
    if f < DRIN:
        sinkt = weich(f, SINKT, SCHIEBT)
        rein = weich(f, SCHIEBT, DRIN)
        x, y = 17 + 32 * rein, 4 + 4 * sinkt
        if f < SINKT + 6:
            flocken(bild, f, -30, 12, 23, (66, 60, 80), None)
        if rein < 0.45:
            wolke(bild, x, y, f, SCHMUTZ, SCHMUTZ_D, laune="traurig")
            if f < SINKT:
                for k, s in enumerate((-1, 3)):
                    u = (f + 9 * k) % 18
                    if u < 9:
                        bild.setze(x + s + (1 if s > 0 else -1), y + 2 + u // 2, (120, 200, 255))
        else:                                           # vor dem Bullauge wird sie klein
            g = 1 - 0.55 * (rein - 0.45) / 0.55
            verkleinert(bild, lambda e, x0, y0: wolke(e, x0, y0 - 4, 1, SCHMUTZ, SCHMUTZ_D, laune="zu"), x, y + 4 * g, g)
    elif f < WAESCHT:
        scheibe(bild, WX, WY, 3, SCHMUTZ)
    if FERTIG <= f:                                     # blitzweiß wieder heraus und hinauf
        p = weich(f, HERAUS, OBEN)
        if f < HERAUS:
            scheibe(bild, WX, WY, 3, SAUBER)
        else:
            g = min(1, 0.45 + 0.9 * p)
            x, y = WX - 32 * p, 8 - 4 * min(1, 2 * p)
            verkleinert(bild, lambda e, x0, y0: wolke(e, x0, y0 - 4, f if g > 0.95 else 1, SAUBER, SAUBER_D, laune="froh"), x, y + 4 * g, g)
            if p >= 1 and (f // 6) % 3 == 0:
                for a, c in ((10, 1), (28, 2), (27, 6)):
                    bild.setze(a, c, (255, 250, 180))
        if f >= SCHNEIT:
            flocken(bild, f, SCHNEIT, 4, 36, (255, 255, 255), None, 24)
    # die Maus schiebt an, wartet und freut sich
    froh = f >= SCHNEIT + 8
    mx = min(31, 5 + 32 * weich(f, SCHIEBT, DRIN))
    schiebt = SCHIEBT <= f < DRIN - 8
    maus(bild, mx + (1 if schiebt and (f // 5) % 2 else 0), 13 - (huepft(f, 2, 10) if froh else 0), f, links=f >= HERAUS + 10 and f < SCHNEIT, zu_=froh and (f // 10) % 2 == 0)
    if froh:
        herzchen(bild, 33, 1 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 170)
