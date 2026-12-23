"""Die Maus macht eine Kaugummiblase, größer und größer, bis sie daran in den Himmel schwebt, genau vor den Mond. Da platzt sie ihm mitten auf den Mund, die Maus plumpst weich in den Schnee, und der Mond kaut verdutzt und macht nun selbst eine riesige rosa Blase, die um Mitternacht als Feuerwerk zerspringt."""
import math

from szene import szene
from _beiwerk import ausruf
from _buehne import NACHT, draussen, scheibe, weich
from _gestalten import huepft, maus
from _raffen import gerafft
from _sammelsurium import mond
from _stell import platzer
from _strahlen import strahlen

NAME = "kaugummimond"
TITEL = "Der Mond mit der Kaugummiblase"
MODELL = "Opus 5.6"

ROSA, ROSA_H = (255, 110, 180), (255, 210, 232)
MX, MY, R = 55, 6, 6                                    # der Mond
BLAEST, HEBT, KNALL, LANDET, KAUT, MONDBLASE, GROSS, PENG, ENDE = 14, 62, 116, 136, 124, 160, 200, 208, 254


def hinten(bild, f, leer):
    draussen(bild, leer)
    for b in (bild, leer):
        for x, y in ((5, 2), (25, 3)):
            b.setze(x, y, (130, 140, 190))


def blase(b, x, y, r):
    if r < 0.7:
        b.setze(x, y, ROSA)
        return
    scheibe(b, x, y, r, ROSA)
    if r >= 2:
        b.setze(x - r * 0.4, y - r * 0.5, ROSA_H)
        b.setze(x - r * 0.4 + 1, y - r * 0.5, ROSA_H)
        b.setze(x - r * 0.6, y - r * 0.5 + 1, ROSA_H)


def extra(bild, f, leer):
    # der Mond
    kaut = KAUT <= f < MONDBLASE
    if f < KNALL:
        mund, blick = "froh" if f < HEBT + 24 else "o", -1
    elif kaut:
        mund, blick = "kaut", -1
    elif f < PENG:
        mund, blick = "o", -2
    else:
        mund, blick = "froh", -1
    mond(bild, MX, MY, R, f, blick=blick, mund=mund, zu_=KNALL <= f < KAUT or f >= PENG + 6 and (f // 10) % 2)
    if KNALL <= f < KAUT + 14:                          # rosa Kleckse um den Mund
        for dx, dy in ((-4, 1), (-3, 2), (-4, 3), (-2, 3), (-1, 1), (0, 3), (1, 2)):
            if f < KAUT + 2 * ((dx + dy) % 5):
                bild.rechteck(MX + dx - 1, MY + dy, 2, 1, ROSA)
    # die Maus und ihre Blase
    if f < HEBT:
        x, y = 12, 13
        r = 3.4 * weich(f, BLAEST, HEBT - 4) + (0.3 if (f // 6) % 2 and f > BLAEST else 0)
    elif f < KNALL:
        p = weich(f, HEBT, KNALL)
        x, y = 12 + 28 * p, 13 - 3 * p - 1.2 * math.sin(f * 0.16) * (0 < p < 1) * min(1, 4 * p) * min(1, 4 * (1 - p))
        r = 3.4
    elif f < LANDET:
        p = (f - KNALL) / (LANDET - KNALL)
        x, y, r = 40 - 22 * p, 10 + 3 * p * p - 2 * math.sin(math.pi * p), 0
    else:
        x, y, r = 18, 13 - (huepft(f, 2, 8) if f >= PENG + 4 else 0), 0
    froh = f >= PENG + 4
    links = KNALL <= f < LANDET
    maus(bild, x, y, f, links=links, zu_=HEBT + 10 <= f < KNALL - 20 and (f // 12) % 3 == 0 or froh and (f // 9) % 2)
    if BLAEST <= f < KNALL and r > 0.4:                 # die Blase vor ihrem Maul, sie zieht nach oben
        blase(bild, round(x) + 3 + r * 0.9, round(y) - 2 - r * 0.75, r)
    elif 6 < f < BLAEST:
        if (f // 3) % 2:
            bild.setze(x + 1, 12, ROSA)
    if HEBT <= f < KNALL - 6:                           # die Beine zappeln
        s = (f // 3) % 2
        bild.setze(round(x) - 1 + s, round(y) + 1, (185, 188, 210))
        bild.setze(round(x) + 1 - s, round(y) + 1, (185, 188, 210))
    platzer(bild, f, KNALL, MX - 8, MY + 2, ROSA, r=6, dauer=9)
    if LANDET <= f < LANDET + 8:                        # plumps
        u = f - LANDET
        for s in (-1, 1):
            bild.rechteck(18 + s * (4 + u // 2), 12 - u // 3, 2, 1, (240, 246, 255))
    if KAUT + 14 <= f < MONDBLASE:
        ausruf(bild, 18, 2)
    # die Blase des Mondes
    if MONDBLASE <= f < PENG:
        r = 6 * weich(f, MONDBLASE, GROSS) + (0.3 if (f // 5) % 2 else 0)
        blase(bild, MX - 5 - r * 0.95, 7.5, r)
    # um Mitternacht zerspringt sie
    x, y = MX - 11, 7
    if PENG <= f < PENG + 14:
        u = f - PENG
        for k in range(16):
            w = k * math.pi / 8
            px = x - 1 + (4 + u * 0.9) * math.cos(w)
            if px < MX - R:
                bild.setze(px, y + (4 + u * 0.7) * math.sin(w), ROSA if k % 2 else ROSA_H)
    strahlen(bild, f, PENG + 3, 38, 6, (ROSA_H, ROSA), r=6, grund=NACHT, dauer=38)
    strahlen(bild, f, PENG + 12, 27, 4, ((255, 250, 200), (255, 190, 40)), r=4, grund=NACHT, dauer=30)
    strahlen(bild, f, PENG + 18, 5, 4, ((225, 250, 255), (80, 190, 255)), r=4, grund=NACHT, dauer=28)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)
