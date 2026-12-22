"""Das wilde Rentier bockt und lässt keinen auf sich sitzen, der Wichtel fliegt in hohem Bogen in den Schnee und der Weihnachtsmann gleich hinterher. Da klettert die Maus hinauf und krault es hinter dem Ohr, es wird ganz weich in den Knien, und die Maus reitet auf ihm davon."""
import math

from szene import szene
from _beiwerk import ausruf
from _buehne import SCHATTEN, draussen, weich
from _figurinen import WICHTELF, bogen
from _form import mal
from _gestalten import maus
from _manege import herzen
from _raffen import gerafft
from _tiere import RENTIER, RENTIERF
from _werkbank import WICHTELSITZT, WSF, gedreht

NAME = "rentierrodeo"
TITEL = "Rodeo auf dem wilden Rentier"
MODELL = "Opus 5.6"

HIMMEL = (54, 116, 214)
SCHNEE = (232, 238, 252)
WM = ["...rrw..", "..rrrr..", ".wwwwww.", ".hhkhkh.", ".hhhhnn.", ".wwwwww.", "rrwwwwr.", ".rryrrr.", "..rrkk.."]
WMF = {"r": (230, 35, 50), "w": (255, 255, 255), "h": (245, 200, 165), "k": (40, 28, 56), "n": (250, 140, 120), "y": (255, 205, 50)}
RX = 20
WURF1, RAUF2, DRAUF2, WURF2, MAUS, KRAULT, WEICH_, AUF, ENDE = 42, 58, 72, 100, 118, 142, 154, 190, 254
H1, H2 = 45, 57                                         # die beiden Schneehaufen


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL, schnee=SCHNEE)
    for b in (bild, leer):
        b.rechteck(38, 2, 8, 2, (170, 206, 250))
        b.rechteck(40, 1, 4, 1, (170, 206, 250))


def haufen(b, x):
    for k, br in enumerate((11, 9, 5)):
        b.rechteck(x - br // 2, 13 - k, br, 1, (255, 255, 255))
    b.rechteck(x - 5, 13, 11, 1, (196, 210, 244))


def beine(b, x, f, hose, schuh):
    """Kopfüber im Schnee: zwei strampelnde Beine."""
    s = (f // 4) % 2
    for dx, d in ((-2, s), (1, 1 - s)):
        b.rechteck(x + dx, 7 + d, 2, 4 - d, hose)
        b.rechteck(x + dx, 5 + d, 2 if dx > 0 else 2, 2, schuh)


def extra(bild, f, leer):
    bockt = f < WURF1 + 6 or DRAUF2 <= f < WURF2 + 6
    phase = f * 0.42
    winkel = 0.32 * math.sin(phase) if bockt and f > 8 else 0
    hoch = round(2 * abs(math.sin(phase))) if bockt and f > 8 else 0
    # das Rentier (schaut nach rechts)
    ab = f >= AUF
    rx, links = RX, False
    if ab:
        rx, links = RX - 34 * weich(f, AUF + 8, ENDE - 4), True
    z = list(RENTIER)
    krault = KRAULT <= f
    if krault and not ab or ab and (f // 12) % 2:
        z[4] = z[4].replace("wk", "bb")
    sinkt = round(3 * weich(f, WEICH_, WEICH_ + 16) - 3 * weich(f, AUF, AUF + 8)) if f >= WEICH_ else 0
    farben = RENTIERF
    if winkel:
        gedreht(bild, rx, 7.5 - hoch, z, farben, winkel, links=not links)
        for k in range(3):                              # der Schnee fliegt
            if (f // 2 + k) % 3 == 0:
                bild.setze(rx - 6 + 6 * k, 12 - k % 2, (255, 255, 255))
    else:
        if ab and (f // 4) % 2:
            z[-2], z[-1] = "....b.b.b.b.", "....d.d.d.d."
        # weiche Knie: die Beine werden kürzer
        mal(bild, rx, 13, z[:12 - sinkt], farben, links=not links)
    # der Wichtel
    if f < WURF1:
        dy = 7 - hoch + round(1.5 * math.sin(phase + 1))
        mal(bild, rx - 2, max(6, dy), WICHTELSITZT, WSF)
    elif f < WURF1 + 18:
        p = (f - WURF1) / 18
        x, y = bogen(p, rx - 2, 4, H1, 10, 4)
        gedreht(bild, x, max(4, y), WICHTELSITZT, WSF, 4.2 * p)
    elif f < AUF + 6:
        beine(bild, H1, f, WICHTELF["g"], (190, 120, 70))
    # der Weihnachtsmann
    if RAUF2 - 14 <= f < DRAUF2:
        if f < RAUF2:
            x, y = -6 + 12 * weich(f, RAUF2 - 14, RAUF2), 13
        else:
            x, y = bogen((f - RAUF2) / (DRAUF2 - RAUF2), 6, 13, rx - 2, 7, 2)
        mal(bild, x, max(8, y), WM, WMF)
    elif DRAUF2 <= f < WURF2:
        mal(bild, rx - 2, max(8, 8 - hoch + round(1.5 * math.sin(phase + 1))), WM, WMF)
    elif WURF2 <= f < WURF2 + 18:
        p = (f - WURF2) / 18
        x, y = bogen(p, rx - 2, 4, H2, 10, 2)
        gedreht(bild, x, max(5, y), WM, WMF, 4.2 * p)
    elif WURF2 + 18 <= f < AUF + 6:
        beine(bild, H2, f + 3, WMF["r"], WMF["k"])
    for x, t in ((H1, WURF1 + 16), (H2, WURF2 + 16)):
        if t <= f < t + 10:                             # plumps
            for k in range(5):
                bild.setze(x - 6 + 3 * k, 9 - (f - t) // 3 + abs(k - 2), (255, 255, 255))
    if f >= AUF + 6:                                    # beide schauen verdutzt heraus
        mal(bild, H1, 11, WICHTELSITZT[:5], WSF, True)
        mal(bild, H2, 12, WM[:6], WMF, True)
        if f < AUF + 40:
            ausruf(bild, 39, 5)
            ausruf(bild, 51, 2)
    haufen(bild, H1)
    haufen(bild, H2)
    bild.rechteck(0, 14, 64, 1, SCHNEE)
    bild.rechteck(0, 15, 64, 1, SCHATTEN)
    # die Maus
    if f >= MAUS:
        if f < KRAULT - 12:
            maus(bild, -4 + 13 * weich(f, MAUS, KRAULT - 14), 13 - (f // 4) % 2, f)
        elif f < KRAULT:
            x, y = bogen((f - KRAULT + 12) / 12, 9, 13, rx - 1, 7, 3)
            maus(bild, x, y, f)
        elif not ab:
            maus(bild, rx - 1 + (f // 4) % 2, 7 + sinkt, f)
            bild.setze(rx + 2 + (f // 4) % 2, 5 + sinkt, (185, 188, 210))
        else:
            maus(bild, rx + 1, 7 + sinkt - (f // 5) % 2, f, links=True)
        if WEICH_ - 4 < f:
            herzen(bild, f, WEICH_ - 4, ((round(rx) - 8, 4), (round(rx) + 9, 3)))
    if WURF2 + 20 < f < MAUS + 12:
        for dx in (0, 2):                               # es schnaubt
            bild.setze(rx + 8 + dx + (f // 3) % 2, 6, (255, 255, 255))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
