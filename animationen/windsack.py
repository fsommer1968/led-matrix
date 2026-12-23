"""Der rot-weiße Windsack hängt schlaff an seiner Stange, denn die Maus schläft darin. Da kommt ein Windstoß und bläst ihn prall auf, sie saust hindurch, schießt hinten heraus und landet weich im Schneehaufen, und weil das so schön war, klettert sie gleich noch einmal hinein."""
import math

from szene import szene
from _buehne import SCHNEE, draussen, weich
from _figurinen import bogen, schlaf
from _gestalten import huepft, maus
from _raffen import gerafft
from _spielkiste import laeuft

NAME = "windsack"
TITEL = "Einmal durch den Windsack"
MODELL = "Opus 5.6"

HIMMEL = (44, 100, 206)
ROT, WEISS, DUNKEL = (240, 44, 60), (255, 255, 255), (120, 20, 60)
MAST, OBEN = 15, 5                                      # Spalte des Mastes, Zeile des Rings
LANG = 16
HAUFEN = 53
WIND1, PRALL, DURCH, RAUS, STECKT, FREI, LAUF, KLETTERT, DRIN = 46, 60, 64, 76, 92, 112, 120, 146, 164
WIND2, DURCH2, RAUS2, STECKT2, FROH, SCHLAFF, ENDE = 170, 178, 190, 206, 220, 236, 254


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL)
    for b in (bild, leer):
        b.rechteck(MAST, 1, 1, 13, (226, 232, 255))
        b.setze(MAST, 0, (255, 214, 80))
        haufen(b)


def haufen(b):
    for k, halb in enumerate((3, 5, 7, 8)):
        b.rechteck(HAUFEN - halb, 10 + k, 2 * halb + 1, 1, SCHNEE)


def wind(f):
    """Wie prall steht der Windsack? 0 = schlaff, 1 = waagerecht."""
    return max(weich(f, WIND1, PRALL) * (1 - weich(f, STECKT + 6, STECKT + 26)), weich(f, WIND2, WIND2 + 10) * (1 - weich(f, SCHLAFF - 8, SCHLAFF + 6)))


def sack(b, f, p, beule=None):
    """Der Windsack am Ring; beule = wie weit die Maus darin schon gekommen ist (0 bis LANG)."""
    x, y = MAST + 1.0, OBEN + 0.0
    for k in range(2 * LANG):
        s = k / 2
        w = (1 - p) * math.pi / 2 * min(1, 0.55 + s / 5) + (0.10 * math.sin(f * 0.5 - s * 0.55) * p)
        dick = 2.6 - 0.9 * s / LANG if p > 0.3 else 1.6 + 0.6 * min(1, s / 6)
        if beule is not None and abs(s - beule) < 3.2:
            dick += 1.3 * math.cos((s - beule) / 3.2 * math.pi / 2)
        nx, ny = -math.sin(w), math.cos(w)
        farbe = ROT if int(s) // 3 % 2 == 0 else WEISS
        for q in range(-7, 8):
            if abs(q * 0.4) <= dick and (p > 0.12 or y + ny * q * 0.4 >= OBEN - 0.4):
                b.setze(x + nx * q * 0.4, y + ny * q * 0.4, farbe)
        x, y = x + 0.5 * math.cos(w), min(12.4, y + 0.5 * math.sin(w))
    if p > 0.5:                                         # hinten offen
        b.rechteck(round(x) - 1, round(y) - 1, 1, 3, DUNKEL)
    return x, y


def extra(bild, f, leer):
    p = wind(f)
    # der Wind zieht vorbei
    if p > 0.25:
        for k in range(5):
            x = (f * 3 + 17 * k) % 80 - 8
            y = (2, 12, 9, 1, 4)[k]
            if y in (4, 9) and 12 < x < 34 or y > 8 and x > 38:
                continue
            bild.rechteck(x, y, 5, 1, (170, 205, 250))
    froh = f >= FROH
    beule = None
    schlaeft = f < WIND1 + 4
    for a, r in ((DURCH, RAUS), (DURCH2, RAUS2)):
        if a <= f < r:
            beule = LANG * (f - a) / (r - a)
    # die Maus schaut oben aus dem schlaffen Sack
    if f < DURCH or DRIN <= f < DURCH2:
        t = DURCH if f < DURCH else DURCH2
        sinkt = 5 * weich(f, t - 7, t)
        maus(bild, MAST + 3 - sinkt * 0.2, OBEN + 1 + (sinkt if p < 0.5 else 0), f, zu_=schlaeft)
    sack(bild, f, p, beule)
    if schlaeft and f >= 8:
        schlaf(bild, f, 24, 4)
    # der Ring
    bild.rechteck(MAST, OBEN - 2 if p > 0.5 else OBEN, 1 if p > 0.5 else 5, 5 if p > 0.5 else 1, (255, 214, 80))
    # sie schießt heraus und landet im Schnee
    for r, st in ((RAUS, STECKT), (RAUS2, STECKT2)):
        if r <= f < st:
            x, y = bogen((f - r) / (st - r), 34, 7, HAUFEN, 12, 1.6)
            maus(bild, x, min(12, y), f)
            for k in range(3):
                bild.setze(x - 5 - 2 * k, y - 2 + k % 2, (190, 218, 255))
        u = f - st
        if 0 <= u < 12:                                 # Schnee spritzt
            for k in range(7):
                w = math.pi * (k + 0.5) / 7
                bild.setze(HAUFEN + (3 + 0.7 * u) * math.cos(w), 10 - (2 + 0.8 * u) * math.sin(w) + 0.06 * u * u, WEISS)
    if STECKT <= f < FREI or STECKT2 <= f < FROH:       # nur der Schwanz und die Füße schauen heraus
        z = (f // 3) % 2
        for dx in (-2, 1):
            bild.rechteck(HAUFEN + dx, 8 + (z if dx < 0 else 1 - z), 1, 2, (185, 188, 210))
            bild.setze(HAUFEN + dx, 7 + (z if dx < 0 else 1 - z), (255, 120, 160))
        haufen(bild)
    elif FREI <= f < LAUF:
        q = (f - FREI) / (LAUF - FREI)
        maus(bild, HAUFEN - 9 * q, 9 + 4 * q - round(3 * math.sin(math.pi * q)), f, links=True)
    elif LAUF <= f < KLETTERT:
        x, _ = laeuft(f, LAUF, KLETTERT, HAUFEN - 9, 20)
        maus(bild, x, 13 - (f // 3) % 2, f, links=True)
    elif KLETTERT <= f < DRIN:                          # sie klettert den Mast hinauf
        q = (f - KLETTERT) / (DRIN - KLETTERT)
        maus(bild, 20 - 8 * min(1, 4 * q) if q < 0.25 else 12 + 6 * max(0, (q - 0.8) / 0.2), 13 - 7 * min(1, max(0, (q - 0.2) / 0.6)) - (f // 3) % 2, f, links=q < 0.25)
    if froh:
        maus(bild, HAUFEN, 9 - huepft(f, 2, 8), f, links=True, zu_=(f // 9) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)
