"""In der dunklen Winternacht leuchtet ein Zelt, und auf der Zeltwand wächst der Schatten eines Ungeheuers mit Hörnern und Krallen. Der Bär draußen zittert und kneift die Augen zu, da geht das Zelt auf, und heraus kommt nur die kleine Maus, die mit zwei Zweigen Schattentheater spielt."""
import math

from szene import szene
from _beiwerk import ausruf, herz
from _buehne import draussen, weich
from _figurinen import zittern
from _gestalten import huepft, maus
from _raffen import gerafft
from _sammelsurium import baerchen

NAME = "zeltschatten"
TITEL = "Das Ungeheuer im Zelt"
MODELL = "Opus 5.6"

HIMMEL = (12, 18, 66)
ZELT, HALB = 42, 19                                     # Mitte und halbe Breite des Zeltes
LICHT, SAUM, SCHATTENF = (255, 206, 96), (240, 100, 70), (92, 34, 70)
WAECHST, BRUELLT, ANGST, AUF, RAUS, DA, SPIELT, ENDE = 20, 78, 86, 128, 142, 170, 196, 254
MONSTER = ["h.......h", "hh.....hh", ".hhhhhhh.", ".hoohooh.", ".hoohooh.", ".hhhhhhh.", ".hohhhoh.", "..hooohh."]


def rand(y):
    """Halbe Breite der Zeltkuppel in Zeile y (1 bis 13)."""
    q = (13.5 - y) / 12.8
    return HALB * math.sqrt(max(0, 1 - q * q))


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL, (170, 184, 230), (92, 106, 168))
    for b in (bild, leer):
        for x, y in ((4, 2), (15, 4), (22, 1), (61, 2)):
            b.setze(x, y, (150, 164, 224))


def zelt(b, f, auf):
    for y in range(1, 14):
        h = round(rand(y))
        b.rechteck(ZELT - h, y, 2 * h + 1, 1, LICHT)
        b.setze(ZELT - h, y, SAUM)
        b.setze(ZELT + h, y, SAUM)
        if y == 1:
            b.rechteck(ZELT - h, y, 2 * h + 1, 1, SAUM)
        for q in (-0.5, 0.5):                           # Nähte: es ist eine Zeltkuppel
            b.setze(ZELT + q * h, y, (240, 170, 70))
    b.rechteck(ZELT, 0, 1, 1, SAUM)
    for s in (-1, 1):                                   # Leinen mit Heringen
        for k in range(4):
            b.setze(ZELT + s * (HALB + k - 0), 10 + k, (214, 224, 255))


def ungeheuer(b, x, p, f):
    """Schatten auf der Zeltwand: p = Größe von 0 bis 1; die Arme mit den Krallen heben und senken sich."""
    hoch = max(2, round(8 * p))
    breit = max(3, round(9 * p))
    oben = 13 - round(10.4 * p)
    for r in range(hoch):
        z = MONSTER[min(7, int((r + 0.5) * 8 / hoch))]
        for c in range(breit):
            q = z[min(8, int((c + 0.5) * 9 / breit))]
            if q == "h" or q == "z":
                b.setze(x - breit // 2 + c, oben + r, SCHATTENF)
    b.rechteck(x - round(2 * p), oben + hoch, round(4 * p) + 1, 14 - oben - hoch, SCHATTENF)
    if p > 0.55:                                        # Arme mit drei Krallen
        a = (f // 9) % 2
        for s in (-1, 1):
            ax = x + s * round(8 * p)
            y = oben + round(7 * p) - (a if s > 0 else 1 - a)
            for k in range(3, round(8 * p) + 1):
                b.setze(x + s * k, y + 2, SCHATTENF)
            for k in (-1, 0, 1):
                b.rechteck(ax + s * (k + 1) - (0 if s > 0 else 0), y - 1 + abs(k), 1, 3 - abs(k), SCHATTENF)


def zweig(b, x, y, links=False):
    """Kleiner Tannenzweig mit Gabel."""
    s = -1 if links else 1
    for dx, dy in ((0, 0), (0, -1), (s, -2), (-s, -1), (s, -1), (0, -3)):
        b.setze(x + dx, y + dy, (110, 220, 110))


def extra(bild, f, leer):
    zelt(bild, f, 0)
    gross = weich(f, WAECHST, BRUELLT) * (1 - weich(f, AUF - 14, AUF))
    if gross > 0.3:
        ungeheuer(bild, ZELT + round(1.5 * math.sin(f / 13)), gross, f)
    # der Eingang schlägt auf
    auf = weich(f, AUF, AUF + 12)
    if auf > 0:
        w = round(5 * auf)
        for y in range(5, 14):
            h = min(w, round((y - 4) * 0.9))
            bild.rechteck(ZELT - 8 - h, y, 2 * h + 1, 1, (255, 244, 200))
            bild.setze(ZELT - 8 - h - 1, y, SAUM)
            bild.setze(ZELT - 8 + h + 1, y, SAUM)
    # die Maus mit ihren zwei Zweigen
    if f >= RAUS:
        mx = 34 - 17 * weich(f, RAUS, DA)
        hoch = huepft(f, 1, 10) if f >= SPIELT else (f // 3) % 2 if f < DA else 0
        maus(bild, mx, 13 - hoch, f, links=True, zu_=f >= SPIELT and (f // 9) % 2 == 0)
        h = (f // 6) % 2
        for s, q in ((-1, h), (1, 1 - h)):              # in jeder Pfote einen Zweig
            bild.setze(mx + 3 * s, 11 - hoch - q, (206, 210, 232))
            zweig(bild, round(mx) + 4 * s, 10 - hoch - q, s < 0)
    # der Bär
    bang = ANGST - 30 <= f < DA
    schock = ANGST <= f < AUF + 8
    if f < ANGST:
        bx = 15 - 2 * weich(f, ANGST - 30, ANGST)
    else:
        bx = 13 - 6 * weich(f, ANGST, ANGST + 10)
    froh = f >= SPIELT - 8
    baerchen(bild, bx + (zittern(f) if bang and f >= ANGST - 14 else 0), 13 - (huepft(f, 1, 12) if froh else 0), f,
             zu_=schock, froh=froh, staunt=ANGST - 26 <= f < ANGST or DA - 14 <= f < DA + 8)
    if schock:                                          # er hält sich die Tatzen vor die Augen
        for dx in (-3, -2, 1, 2):
            bild.rechteck(round(bx) + dx, 9, 1, 2, (235, 180, 115))
    if ANGST - 26 <= f < ANGST + 6:
        ausruf(bild, 7, 1)
    if froh:
        herz(bild, 12, 1 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 180)
