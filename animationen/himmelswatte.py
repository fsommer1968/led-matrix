"""Das Feuerwerk ist vorbei, am Himmel hängen nur noch bunte Rauchwolken, und der kleine Bär lässt den Kopf hängen. Da dreht die Maus einen langen Stab durch den rosa und durch den blauen Rauch, bis eine dicke Zuckerwatte daran steckt, sie beißen von beiden Seiten hinein, und auf einmal funkelt es in ihren Bäuchen."""
import math

from szene import szene
from _beiwerk import herz
from _buehne import NACHT, draussen, scheibe, weich
from _gestalten import huepft, maus
from _raffen import gerafft
from _sammelsurium import baerchen
from _strahlen import strahlen

NAME = "himmelswatte"
TITEL = "Zuckerwatte vom Himmel"
MODELL = "Opus 5.6"

ROSA, ROSA_H, BLAU, BLAU_H, STAB = (255, 120, 190), (255, 190, 226), (90, 160, 255), (180, 215, 255), (255, 236, 190)
RX, LX, BX = 19, 37, 56                                 # rosa Rauch, blauer Rauch, der Bär
KOMMT, DREHT1, FERTIG1, DREHT2, FERTIG2, HIN, BEISST, LEER, ENDE = 34, 50, 88, 104, 142, 164, 172, 214, 254


def hinten(bild, f, leer):
    draussen(bild, leer, NACHT)


def rauch(b, f, x, y, p, farbe, hell):
    """Rauchwolke, die mit p kleiner wird."""
    if p > 0.08:
        w = 0.6 * math.sin(f * 0.07)
        for dx, dy, r in ((-4, 1, 1.8), (4, 0.6, 1.8), (-1.6, -0.6, 2.4), (2, 0.4, 2.4)):
            scheibe(b, x + dx * p + w, y + dy * p, r * (0.4 + 0.6 * p), farbe)
        b.rechteck(round(x - 3 * p + w), round(y - 1 * p), max(1, round(3 * p)), 1, hell)


def watte(b, x, y, r, anteil, f):
    """Zuckerwatte um (x, y), rosa, und mit anteil mehr und mehr blau gestreift."""
    for py in range(round(y - r - 1), round(y + r + 2)):
        for px in range(round(x - r - 1), round(x + r + 2)):
            d = math.hypot(px - x, py - y)
            if d <= r + 0.2:
                w = (math.atan2(py - y, px - x) * 1.6 + d * 1.1 - f * 0.12) % (2 * math.pi)
                blau = w < math.pi * anteil
                hell = d < r * 0.45
                b.setze(px, py, (BLAU_H if hell else BLAU) if blau else (ROSA_H if hell else ROSA))


def extra(bild, f, leer):
    # die letzten Raketen, dann nur noch Rauch
    for t, x, c in ((2, RX, (ROSA_H, ROSA)), (8, LX, (BLAU_H, BLAU))):
        strahlen(bild, f, t, x, 4, c, r=4, grund=NACHT, dauer=22)
    da = weich(f, 18, 30)
    p1 = da * (1 - weich(f, DREHT1 + 4, FERTIG1))
    p2 = da * (1 - weich(f, DREHT2 + 4, FERTIG2))
    rauch(bild, f, RX, 4, p1, ROSA, ROSA_H)
    rauch(bild, f, LX, 4, p2, BLAU, BLAU_H)
    # die Maus mit ihrem Stab
    mx = -5 + (RX - 6 + 5) * weich(f, KOMMT - 14, DREHT1) + (LX - RX) * weich(f, FERTIG1 + 2, DREHT2) + 6 * weich(f, FERTIG2 + 2, HIN)
    r = 1.9 * weich(f, DREHT1 + 6, FERTIG1) + 1.7 * weich(f, DREHT2 + 6, FERTIG2)
    biss = weich(f, BEISST, LEER)
    r *= 1 - biss
    dreht = DREHT1 <= f < FERTIG1 or DREHT2 <= f < FERTIG2
    satt = f >= BEISST + 16
    kaut = BEISST <= f < LEER
    hebt = huepft(f, 2, 9) if f >= LEER + 4 else 0
    if f >= KOMMT - 14:
        sx = mx + 6 + (round(math.sin(f * 0.7)) if dreht else 0)
        sy = 4
        if f < LEER + 4:
            bild.linie(round(mx) + 4, 12, round(sx), round(sy), STAB)
        if r > 0.6:
            watte(bild, sx, sy, r, weich(f, DREHT2 + 10, FERTIG2), f)
        maus(bild, mx, 13 - hebt, f, zu_=kaut and (f // 4) % 2 or satt and (f // 9) % 2)
    # der kleine Bär
    traurig = f < FERTIG2
    bx = BX - 5 * weich(f, FERTIG2 + 8, HIN)
    baerchen(bild, bx, 13 - hebt, f, zu_=traurig and f > 30 and f % 40 < 26 or kaut and (f // 4) % 2 == 0, froh=f >= LEER, geht=FERTIG2 + 8 <= f < HIN)
    # in den Bäuchen funkelt es
    if satt:
        for x in (round(mx), round(bx)):
            for k in range(3):
                if (f // 4 + k) % 3 == 0:
                    bild.setze(x - 1 + k, 12 - (k % 2) - hebt, (ROSA_H, (255, 240, 120), BLAU_H)[k])
        for k in range(3):                              # und kleine Funken steigen auf
            u = (f - BEISST - 16 + 11 * k) % 33
            for x, c in ((mx - 4 - k, ROSA), (bx + 4 + k, BLAU)):
                if f - BEISST - 16 > 11 * k and u < 26:
                    bild.setze(x, 9 - u // 3 - hebt, c if u % 6 < 4 else (255, 255, 255))
    if f >= LEER + 6:
        herz(bild, 44, 1 - (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 190)
