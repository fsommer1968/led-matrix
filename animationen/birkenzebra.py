"""Im Birkenwald zählt die Maus mit zugehaltenen Augen, und die anderen verstecken sich, den dicken Bären hinter dem dünnen Stamm findet sie sofort, und auch die Ohren des Hasen schauen heraus, nur das Zebra ist nirgends zu sehen. Ratlos setzen sich alle hin, da blinzelt mitten zwischen den schwarz-weißen Stämmen ein Auge, und das Zebra tritt vor und verbeugt sich."""
from szene import szene
from _beiwerk import ausruf, baer, frage
from _buehne import SCHNEE, draussen, huepft, weich
from _figurinen import hase
from _form import mal
from _gestalten import maus
from _manege import herzen
from _raffen import gerafft
from _sammelsurium import laufweg

NAME = "birkenzebra"
TITEL = "Verstecken im Birkenwald"
MODELL = "Opus 5.6"

HIMMEL = (70, 120, 206)
WEISS, DUNKEL = (250, 250, 255), (26, 22, 50)
ZEBRA = ["..........k..k.", ".........kwwkw.", ".........kwwwww", "........kwkwekw", "........kwwkwww", ".........kwknnn", ".wkwwkwwkwwk...", "wwkwwkwwkwwk...", "wwkwwkwwkwww...", "k.wwwwwwwwww...", "k.ww.ww..ww.ww.", "..kw.wk..kw.wk.", "..kk.kk..kk.kk."]
ZF = {"k": DUNKEL, "w": WEISS, "e": (30, 110, 240), "n": (90, 80, 120)}
WL, WR = 24, 45                                         # der dichte Wald
ZAEHLT, SUCHT, BAER, HASE, RATLOS, BLINZELT, KOMMT, DA, ENDE = 8, 44, 66, 90, 112, 140, 164, 184, 254
BX, HX = 56, 17


def stamm(b, x, breit=3, blass=0.0):
    x = round(x)
    c = tuple(round(v + (w - v) * blass) for v, w in zip(WEISS, HIMMEL))
    d = tuple(round(v + (w - v) * blass) for v, w in zip(DUNKEL, HIMMEL))
    b.rechteck(x, 0, breit, 14, c)
    for k in range(3):
        y = (3 + x * 5 + 5 * k) % 13
        b.rechteck(x + (k + x) % 2, y, breit - 1, 1, d)


def wald(b, blass):
    """Dicht an dicht: weiße Stämme und schwarze Lücken."""
    d = tuple(round(v + (w - v) * blass) for v, w in zip(DUNKEL, HIMMEL))
    b.rechteck(WL, 0, WR - WL + 1, 14, d)
    for x in range(WL, WR, 5):
        stamm(b, x, 3, blass)


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL)
    blass = round(0.72 * weich(f, KOMMT, DA) * 6) / 6
    for b in (bild, leer):
        wald(b, blass if b is bild else 0)


def extra(bild, f, leer):
    # der Bär hinter dem dünnen Stamm
    if f >= ZAEHLT + 4:
        bx, geht, _ = laufweg(f, (ZAEHLT + 4, 70), (ZAEHLT + 24, BX), (BAER + 10, BX))
        froh = f >= DA
        baer(bild, bx, 13 - (huepft(f, 1, 9) if froh else 0), f, zu_=ZAEHLT + 24 <= f < BAER, schreck=BAER <= f < BAER + 12, froh=froh)
    vor = f >= BAER + 12
    if not vor:
        stamm(bild, BX - 1)
    else:                                               # er tritt vor den Stamm
        stamm(bild, BX - 1)
        baer(bild, BX, 13 - (huepft(f, 1, 9) if f >= DA else 0), f, froh=f >= DA)
    # der Hase hinter dem Schneehaufen
    if f >= ZAEHLT + 2:
        hx, geht, _ = laufweg(f, (ZAEHLT + 2, 26), (ZAEHLT + 16, HX))
        tief = 1 if ZAEHLT + 16 <= f < HASE else 0
        hoch = huepft(f, 3, 7) if HASE <= f < HASE + 14 or geht else huepft(f, 1, 9) if f >= DA else 0
        if tief:
            hase(bild, hx, 13 + tief, f)
        else:
            hase(bild, hx, 13 - hoch, f, froh=f >= DA)
    if f < HASE + 6:                                    # der Haufen
        for x in range(HX - 5, HX + 6):
            h = round(5.4 * (1 - ((x - HX) / 6) ** 2))
            bild.rechteck(x, 14 - h, 1, h, SCHNEE)
    bild.rechteck(0, 14, 64, 1, SCHNEE)
    bild.rechteck(0, 15, 64, 1, (120, 136, 192))
    # das Auge zwischen den Stämmen
    if BLINZELT <= f < KOMMT:
        offen = (f - BLINZELT) % 12 < 8
        if offen:
            bild.rechteck(37, 5, 2, 2, (255, 225, 90))
            bild.setze(38, 6, (20, 16, 40))
    if f >= KOMMT:
        z = list(ZEBRA)
        if (f // 9) % 6 == 0:
            z[3] = "........kwkwwkw"
        x, y = 34, 13
        if DA + 8 <= f < DA + 26:                       # es verbeugt sich
            z = ["..............."] * 3 + ["...........k..k", "..........kwwkw", ".wkwwk....wwwww", "wwkwwkwwkwkwekw", "wwkwwkwwkwkwwww", "wwkwwkwwkwwknnn"] + z[9:]
        p = weich(f, KOMMT, KOMMT + 10)
        fb = {k: tuple(round(a + (c - a) * p) for a, c in zip((140, 150, 190), v)) for k, v in ZF.items()}
        mal(bild, x, y, z, fb)
    # die Maus
    if f < SUCHT:                                       # sie hält sich die Augen zu
        maus(bild, 6, 13, f, links=True, zu_=True)
        n = (f - ZAEHLT) // 11
        for k in range(max(0, min(3, n + 1))):
            bild.rechteck(4 + 3 * k, 3, 2, 2, (255, 225, 90))
    else:
        x, _, _ = laufweg(f, (SUCHT + 8, 6), (SUCHT + 16, 8))
        maus(bild, x, 13 - (huepft(f, 2, 8) if f >= DA or BAER <= f < BAER + 8 else 0), f)
    if BAER <= f < BAER + 14:
        ausruf(bild, 50, 1, (255, 225, 90))
    if HASE - 8 <= f < HASE:
        ausruf(bild, 17, 0, (255, 225, 90))
    if RATLOS <= f < BLINZELT + 6:
        frage(bild, 8, 2, (255, 225, 90))
        frage(bild, 17, 0, (255, 225, 90))
    if f >= DA + 28:
        herzen(bild, f, DA + 28, ((9, 3),))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
