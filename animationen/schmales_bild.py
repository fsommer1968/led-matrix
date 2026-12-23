"""Der kleine Bär und die Bärin stehen am Silvesterabend weit auseinander, und keiner traut sich. Da wird das Bild von beiden Seiten schmaler und schmaler und schiebt sie aufeinander zu, bis sie Nase an Nase stehen, und als sie sich küssen, geht es wieder weit auf, und das ganze Feuerwerk ist da."""
from szene import szene
from _beiwerk import ausruf, herz
from _buehne import draussen, weich
from _figurinen import zittern
from _gestalten import huepft
from _raffen import gerafft
from _sammelsurium import baerchen
from _schmuckkasten import baerin
from _strahlen import strahlen

NAME = "schmales_bild"
TITEL = "Das Bild wird schmaler"
MODELL = "Opus 5.6"

HIMMEL = (40, 54, 150)
LX, RX = 9, 54
GUCKT, ENG, NAH, KUSS, WEIT, ENDE = 24, 58, 150, 158, 180, 254
KANTE, RAND = (0, 0, 0), (255, 200, 70)


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL)
    for b in (bild, leer):
        for x, y in ((4, 2), (20, 4), (33, 1), (47, 3), (61, 2)):
            b.setze(x, y, (170, 180, 230))


def schwarz(f):
    """Breite des schwarzen Randes auf jeder Seite; in drei Schüben."""
    if f < WEIT:
        return 25.4 * (0.34 * weich(f, ENG, ENG + 26) + 0.33 * weich(f, ENG + 32, ENG + 56) + 0.33 * weich(f, ENG + 62, NAH))
    return 25.4 * (1 - weich(f, WEIT, WEIT + 10))


def extra(bild, f, leer):
    r = schwarz(f)
    schiebt = f >= ENG and f < NAH and schwarz(f + 1) - r > 0.12
    if f < WEIT:
        lx, rx = max(LX, r + 3.4), min(RX, 63 - r - 3.4)
    else:
        lx, rx = 25.4 + 3.4, 63 - 25.4 - 3.4
    # Feuerwerk hinter den beiden
    if f >= WEIT + 4:
        for k, (t, x, y, c) in enumerate(((0, 10, 5, (255, 90, 110)), (9, 53, 5, (90, 190, 255)), (22, 17, 4, (255, 220, 80)), (31, 47, 4, (120, 240, 140)),
                                          (42, 7, 7, (255, 130, 230)), (47, 57, 7, (255, 170, 60)))):
            strahlen(bild, f, WEIT + 4 + t, x, y, ((255, 250, 220), c), r=5, grund=HIMMEL, dauer=30)
    kuss = KUSS <= f
    hopp = huepft(f, 1, 12) if f >= WEIT + 16 else 0
    ruck = zittern(f) if schiebt else 0
    rot = f >= GUCKT                                    # rote Backen
    for x, s in ((lx, 1), (rx, -1)):
        x = round(x + (0.6 if s < 0 else -0.4)) + (ruck if s > 0 else -ruck)
        y = 13 - hopp
        zu_ = kuss and f < WEIT + 2 or GUCKT + 14 <= f < GUCKT + 22
        (baerchen if s > 0 else baerin)(bild, x, y, f, zu_=zu_, froh=f >= WEIT + 14)
        if rot:
            for q in (-3, 3):
                bild.setze(x + q, y - 3, (255, 110, 110))
    if GUCKT <= f < GUCKT + 24:                         # beide schauen kurz herüber und wieder weg
        for x in (LX + 6, RX - 6):
            herz(bild, x, 3 + (f // 8) % 2)
    if KUSS <= f:
        herz(bild, 28, 1 + (f // 9) % 2)
    # der schwarze Rand schiebt
    b_ = round(r)
    if b_ > 0:
        bild.rechteck(0, 0, b_, 16, KANTE)
        bild.rechteck(64 - b_, 0, b_, 16, KANTE)
        bild.rechteck(b_ - 1, 0, 1, 16, RAND)
        bild.rechteck(64 - b_, 0, 1, 16, RAND)
    if ENG + 2 <= f < ENG + 22 and f < NAH:
        ausruf(bild, 31, 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)
