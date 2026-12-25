"""Der Weihnachtsmann stapft in der Nacht über ein weißes Dach zum Schornstein und klettert hinein. Da geht der Blick nach unten, und dort sind zwei Augen und eine Möhre, denn das Dach ist der Kopf vom riesigen Schneemann, und der Schornstein ist sein blauer Hut. Er schielt nach oben, und der Weihnachtsmann schaut verlegen heraus."""
import math

from szene import szene
from _beiwerk import ausruf
from _form import anteil
from _fundus import ebene
from _krabbelkiste import kleinsanta
from _krimskrams import wegpunkt
from _raffen import gerafft
from _stell import zu

NAME = "hut_mit_weihnachtsmann"
TITEL = "Was für ein Schornstein"
MODELL = "Opus 5.6"

NACHT = (16, 22, 82)
SCHNEE = (238, 243, 255)
HUT, HUT_D, BAND = (76, 112, 226), (44, 66, 160), (255, 196, 60)
KOHLE, MOEHRE = (30, 22, 60), (255, 136, 36)
STERNE = ((4, 1), (17, 3), (59, 1))
MX = 34
KY, RX, RY = 24, 40, 16                                 # Mitte und Halbmesser vom Kopf in der Welt
HOCH, STEIGT, DRIN, RUNTER, GESICHT, RAUF, OBEN, GUCKT, ENDE = 8, 58, 84, 96, 128, 172, 192, 200, 274


def grund(x):
    """Zeile der Oberfläche vom Kopf in Spalte x."""
    d = (x - MX) / RX
    return KY - RY * math.sqrt(max(0, 1 - d * d)) if abs(d) < 1 else 99


def extra(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, NACHT)
    oy = wegpunkt(f, ((RUNTER, -4), (GESICHT, 8), (RAUF, 8), (OBEN, -1)))   # Kamera: diese Zeile der Welt liegt oben
    o = round(oy)
    for x, y in STERNE:
        for b in (bild, leer):
            b.setze(x, y, (190, 200, 250))
    welt = [[None] * 64 for _ in range(16)]

    def setze(x, y, c):
        y = round(y) - o
        if 0 <= round(x) < 64 and 0 <= y < 16:
            welt[y][round(x)] = c

    def rechteck(x, y, w, h, c):
        for py in range(y, y + h):
            for px in range(x, x + w):
                setze(px, py, c)

    # der Weihnachtsmann hinter dem Schornsteinrand
    sx = wegpunkt(f, ((HOCH, 12), (STEIGT, 24)))
    santa = ebene()
    geht = HOCH < f < STEIGT
    if f < STEIGT:
        kleinsanta(santa, sx, round(grund(sx)) - o, f, geht=geht)
    elif f < DRIN:                                      # er klettert hinauf und lässt sich hineinrutschen
        p = anteil(f, STEIGT, STEIGT + 12)
        q = anteil(f, STEIGT + 14, DRIN)
        y = grund(24) + (5 - grund(24)) * p - 1.0 * math.sin(math.pi * p) + 9 * q
        kleinsanta(santa, 24 + (MX - 24) * p, round(y) - o, f)
    elif f >= GUCKT:
        n = min(5, (f - GUCKT) // 3)
        kleinsanta(santa, MX, 4 + 7 - n - o, f)
    # Kopf vom Schneemann
    for py in range(16):
        for px in range(64):
            if ((px - MX) / (RX + 0.2)) ** 2 + ((py + o - KY) / (RY + 0.2)) ** 2 <= 1:
                welt[py][px] = SCHNEE
    # Hut mit Band und Krempe, auf dem Dach ist er der Schornstein
    rechteck(MX - 6, 4, 13, 5, HUT)
    rechteck(MX - 6, 4, 13, 1, (246, 249, 255))
    rechteck(MX - 6, 7, 13, 1, BAND)
    rechteck(MX - 9, 9, 19, 1, HUT_D)
    # Gesicht: Kohlenaugen mit Glanz, Möhre und Mund
    blick = 1 if f >= RAUF - 14 else 0
    for s in (-1, 1):
        ex = MX + 9 * s
        if zu(f, 46, 12) or f > GUCKT + 40 and (f // 10) % 2:
            rechteck(ex - 2, 14, 4, 1, KOHLE)
        else:
            rechteck(ex - 2, 12 - blick, 4, 4, KOHLE)
            setze(ex - 1, 13 - blick, (255, 255, 255))
    rechteck(MX - 1, 15, 4, 3, MOEHRE)
    rechteck(MX + 3, 16, 4, 2, MOEHRE)
    rechteck(MX + 7, 17, 2, 1, (226, 100, 30))
    for k, dy in ((-8, 0), (-5, 1), (-2, 2), (1, 2), (4, 1), (7, 0)):
        rechteck(MX + k, 20 + dy, 2, 1, KOHLE)
    # erst der Weihnachtsmann, dann Kopf und Hut davor
    vorn = f < STEIGT + 5
    if vorn:
        for y in range(16):
            for x in range(64):
                if welt[y][x]:
                    bild.px[y][x] = welt[y][x]
    for y in range(16):
        for x in range(64):
            if santa.px[y][x]:
                bild.px[y][x] = santa.px[y][x]
    if not vorn:
        for y in range(16):
            for x in range(64):
                if welt[y][x]:
                    bild.px[y][x] = welt[y][x]
    if GUCKT + 16 <= f < GUCKT + 40:
        ausruf(bild, 43, 0)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 210)
