"""Die Maus piepst ins Mikrofon, und aus der großen Box kommt es so laut, dass es den kleinen Bären davonbläst. Er kommt zurück, hält sich an der Laterne fest und flattert waagerecht im Schall, da dreht er heimlich die Box um, und als die Maus wieder singt, bläst es sie selbst zum Bild hinaus."""
import math

from szene import szene
from _beiwerk import ausruf
from _buehne import draussen, huepft, scheibe, weich
from _gestalten import MAUS, MF, maus
from _manege import note
from _pfad import pfad
from _raffen import gerafft
from _sammelsurium import BAERCHEN, BCF, baerchen
from _werkbank import gedreht

NAME = "lautsprecher"
TITEL = "Das große Echo aus der Box"
MODELL = "Opus 5.6"

HIMMEL = (30, 24, 100)
BOX, BOX_H, TON = (92, 70, 190), (140, 116, 236), (255, 226, 100)
# die Maus singt (Beginn, Ende)
SINGT = ((14, 40), (72, 108), (166, 186))
WEG, ZURUECK, DA, LOS, HIN, DREHT, FERTIG, KEHRT, FLIEGT, LEER, KOMMT, ENDE = 20, 46, 64, 112, 126, 130, 144, 158, 172, 190, 204, 254
BX, LX, MX = 28, 47, 7


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL)
    for b in (bild, leer):
        for x, y in ((3, 2), (18, 1), (59, 2)):
            b.setze(x, y, (140, 146, 220))


def box(b, dreh, brummt):
    """Lautsprecherbox; dreh = 1 schaut nach rechts, -1 nach links."""
    w = 6 if abs(dreh) > 0.4 else 4
    d = brummt % 2
    b.rechteck(BX - w + 1, 2 - d, 2 * w - 1, 12 + d, BOX)
    b.rechteck(BX - w + 1, 2 - d, 2 * w - 1, 1, BOX_H)
    s = 1 if dreh > 0 else -1
    if abs(dreh) > 0.4:                                 # zwei Trichter an der Seite
        for y, h in ((5, 2), (10, 3)):
            for k in range(3):
                hh = h - (2 - k) + d
                if hh > 0:
                    b.rechteck(BX + s * (w - 1 + k), y - hh + 1, 1, 2 * hh - 1, (40, 30, 90) if k == 2 else (200, 206, 240))
        for y, r in ((5, 1.6), (10, 3 if d else 2.6)):  # die Lautsprecher auf der Vorderseite
            scheibe(b, BX, y, r, (206, 212, 244))
            scheibe(b, BX, y, r - 1, (40, 30, 90))


def schall(b, f, t0, s, bis):
    """Schallwellen laufen als dicke Bögen von der Box weg."""
    for k in range(4):
        u = (f - t0 + 8 * k) % 32
        if f - t0 < 32 - 8 * k and f - t0 + 8 * k < 32 and k:
            continue
        x = BX + s * (10 + u * 1.3)
        h = min(6, 2 + u // 4)
        for dy in range(-h, h + 1):
            xx = x - s * (dy * dy) / (h * 1.6)
            if 0 <= xx < 64 and (xx - BX) * s > 8 and (xx - bis) * s < 0:
                b.setze(xx, 8 + dy if 8 + dy < 14 else 13, TON)


def extra(bild, f, leer):
    singt = next((t for t, e in SINGT if t <= f < e), None)
    dreh = 1 if f < DREHT else math.cos(math.pi * weich(f, DREHT, FERTIG))
    # die Laterne
    bild.rechteck(LX, 3, 1, 11, (150, 160, 214))
    bild.rechteck(LX - 1, 0, 3, 3, (255, 236, 150))
    # die Box und der Schall
    if singt is not None:
        schall(bild, f, singt + 4, 1 if f < DREHT else -1, -1 if f > DREHT else LX if singt == SINGT[1][0] else 64)
    box(bild, dreh, (f // 2) % 2 if singt is not None and f > singt + 3 else 0)
    # das Mikrofon
    if f < FLIEGT:
        bild.rechteck(12, 8, 1, 6, (170, 180, 224))
        bild.rechteck(12, 7, 2, 2, (255, 90, 130))
    # die Maus
    if f < FLIEGT:
        maus(bild, MX, 13 - (1 if singt is not None and (f // 4) % 2 else 0), f, zu_=singt is not None)
        if singt is not None and f < SINGT[2][1] and singt != SINGT[2][0]:
            note(bild, 3 + (f // 8) % 2, 3 - (f // 8) % 3 + 1, (255, 150, 210))
    elif f < LEER:                                      # sie wird selbst davongeblasen
        u = (f - FLIEGT) / (LEER - FLIEGT)
        gedreht(bild, MX - 18 * u * u, 10 - 4 * math.sin(math.pi * min(1, u * 1.2)), MAUS, MF, -5 * u)
    elif f >= KOMMT:
        x = -6 + (MX + 6) * weich(f, KOMMT, KOMMT + 14)
        maus(bild, x, 13 - ((f // 3) % 2 if f < KOMMT + 14 else huepft(f, 1, 7)), f, zu_=f > KOMMT + 18 and (f // 9) % 2 == 0)
        if f >= KOMMT + 12:
            bild.rechteck(12, 13, 5, 1, (170, 180, 224))    # das Mikrofon liegt im Schnee
            bild.rechteck(17, 12, 2, 2, (255, 90, 130))
    # der kleine Bär
    if f < WEG:
        baerchen(bild, 54, 13, f)
    elif f < ZURUECK - 6:                               # davongeblasen
        u = (f - WEG) / (ZURUECK - 6 - WEG)
        gedreht(bild, 54 + 22 * u ** 1.3, 10 - 4 * math.sin(math.pi * min(1, u * 1.4)), BAERCHEN, BCF, 5 * u)
    elif f < SINGT[1][0] + 6:
        x = 72 - (72 - LX - 5) * weich(f, ZURUECK, DA)
        baerchen(bild, x, 13, f, geht=ZURUECK <= f < DA)
        if f > DA:
            bild.setze(LX + 1, 10, BCF["b"])
    elif f < LOS:                                       # er hält sich fest und flattert waagerecht
        p = weich(f, SINGT[1][0] + 6, SINGT[1][0] + 14) - weich(f, LOS - 6, LOS)
        flattert = round(math.sin(f * 0.9)) if p > 0.9 else 0
        gedreht(bild, LX + 6, 10 - 3 * p + flattert, BAERCHEN, BCF, -math.pi / 2 * p)
        bild.rechteck(LX + 1, round(10 - 3 * p) - 1, 2, 1, BCF["b"])
    else:
        # über den Schnee zur Box, dreht sie um und versteckt sich dahinter
        x, _ = pfad(f, [(LOS, LX + 6, 0), (HIN, 39, 0), (FERTIG + 4, 39, 0), (KEHRT, 40, 0)])
        freut = f > FLIEGT
        baerchen(bild, x, 13 - (huepft(f, 2, 7) if freut else 0), f, geht=LOS <= f < HIN, froh=freut, zu_=HIN <= f < DREHT)
        if DREHT - 4 <= f < FERTIG:
            bild.rechteck(BX + 6, 9, round(x) - 3 - BX - 6, 1, BCF["b"])
    if ZURUECK + 20 <= f < SINGT[1][0] + 2 or KEHRT - 8 <= f < SINGT[2][0]:
        ausruf(bild, 53 if f < 100 else 40, 0)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 240)
