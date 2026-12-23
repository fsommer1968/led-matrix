"""Die Maus schwebt in ihrer Gondel hoch über das Tal, da steigt der dicke Bär in die nächste, und das Seil hängt so weit durch, dass die Gondel auf dem Schnee aufsitzt. Er schaut sich um, streckt unten die Beine durch den Boden und läuft mitsamt der Gondel los, bis er die Maus einholt und vor sich her schiebt, dass es nur so saust."""
import math

from szene import szene
from _beiwerk import ausruf, frage, tropfen
from _buehne import weich
from _gestalten import maus
from _form import mal
from _manege import herzen
from _raffen import gerafft
from _schelme import fahrtwind
from _stell import zu

NAME = "laufgondel"
TITEL = "Die Gondel mit Beinen"
MODELL = "Opus 5.6"

HIMMEL, BERG, GIPFEL, SCHNEE, SCHATTEN = (124, 190, 250), (92, 140, 214), (236, 244, 255), (255, 255, 255), (170, 194, 236)
SEIL = (70, 70, 120)
ROT, ROT_H, BLAU, BLAU_H, GLAS = (235, 50, 70), (255, 130, 130), (50, 100, 230), (130, 180, 255), (220, 242, 255)
BAERKOPF = ["bb.....bb", "bbbbbbbbb", "bbkbbbkbb", "bbbnnnbbb", "bbbnknbbb"]
BF = {"b": (190, 114, 54), "n": (245, 208, 155), "k": (24, 14, 34)}
STEIGT, SITZT, SCHAUT, BEINE, LAEUFT, SCHIEBT, SAUST, ENDE = 34, 58, 62, 88, 104, 152, 160, 254


def lauf(f):
    """Wie weit die Landschaft vorbeigezogen ist."""
    s = 0.25 * min(f, STEIGT)
    if f > LAEUFT:
        s += 0.7 * (min(f, SCHIEBT) - LAEUFT)
    if f > SCHIEBT:
        s += 1.6 * (f - SCHIEBT)
    return s


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, HIMMEL)
        b.rechteck(0, 14, 64, 1, SCHNEE)
        b.rechteck(0, 15, 64, 1, SCHATTEN)
    w = lauf(f)
    for k in range(3):                                  # ferne Berge
        x = round((20 + 32 * k - 0.35 * w) % 96) - 16
        for q in range(7):
            bild.rechteck(x - q, 7 + q, 2 * q + 1, 1, GIPFEL if q < 2 else BERG)
    for k in range(4):                                  # Hügelchen im Schnee ziehen vorbei
        x = round((8 + 22 * k - w) % 88) - 8
        bild.rechteck(x, 15, 5, 1, SCHNEE)


def gondel(b, x, y, breit, hoch, farbe, hell, seil_y):
    """Gondel mit Fenster: Mitte bei x, unterste Zeile y."""
    x, y = round(x), round(y)
    x0 = x - breit // 2
    b.rechteck(x, seil_y, 1, y - hoch + 1 - seil_y, SEIL)
    b.rechteck(x - 1, seil_y, 3, 1, (40, 40, 80))
    b.rechteck(x0, y - hoch + 1, breit, hoch, farbe)
    b.rechteck(x0 + 1, y - hoch + 1, breit - 2, 1, hell)
    b.rechteck(x0 + 1, y - hoch + 2, breit - 2, hoch - 4, GLAS)


def extra(bild, f, leer):
    # Orte der beiden Gondeln
    mx = 14 + 0.62 * min(f, STEIGT + 12)                # Maus
    mx = min(mx, 43) + 6 * weich(f, SCHIEBT, SCHIEBT + 10) + 1.5 * math.sin(f * 0.1) * (f > SAUST)
    sitzt = weich(f, STEIGT, SITZT)
    da = weich(f, STEIGT - 20, STEIGT)                  # die leere Gondel fährt herein
    hebt = weich(f, BEINE, LAEUFT)
    rennt = f >= LAEUFT
    bx = -12 + 26 * da + 17 * weich(f, LAEUFT, SCHIEBT) + 6 * weich(f, SCHIEBT, SCHIEBT + 10) + 1.5 * math.sin(f * 0.1) * (f > SAUST)
    by = 9 + 4 * sitzt - 3 * hebt
    tief = round(3 * sitzt - 2 * hebt)
    # das Seil hängt beim Bären durch
    bxr = round(bx)
    for x in range(64):
        if x <= bxr:
            y = tief * max(0, x + 14) / (bxr + 14) if bxr > -14 else 0
        else:
            y = tief * max(0, 1 - (x - bxr) / 16)
        bild.setze(x, round(y), SEIL)
    # die Maus in ihrer kleinen roten Gondel
    schaukel = 1 if f >= SCHIEBT and (f // 3) % 2 else 0
    gondel(bild, mx, 9 + schaukel, 11, 8, ROT, ROT_H, 0)
    maus(bild, mx + 0.5, 7 + schaukel, f, links=SITZT - 10 <= f < SAUST, zu_=f > SAUST and (f // 9) % 2 == 0)
    # der Bär in der blauen
    gondel(bild, bx, by, 15, 10, BLAU, BLAU_H, tief)
    z = list(BAERKOPF)
    links = SCHAUT <= f < BEINE and (f // 9) % 2
    if zu(f, 50, 10) or f > SAUST and (f // 9) % 2:
        z[2] = "bbbbbbbbb"
    k = -1 if links else 1 if f < LAEUFT and f >= SCHAUT else 0
    mal(bild, bxr + 0.5 + k, round(by) - 3, z, BF)
    if f >= BEINE:                                      # die Beine
        s = (f // 3) % 4 if rennt else 0
        for q, vor in ((-3, (0, 1, 2, 1)[s]), (3, (2, 1, 0, 1)[s])):
            v = vor - 1 if rennt else 0
            unten = 13 - (1 if rennt and v == 0 and s % 2 and (q > 0) == (s == 1) else 0)
            hoch = max(0, unten - round(by))
            bild.rechteck(bxr + q - 1 + v, round(by) + 1, 3, hoch, BF["b"])
            if hoch:
                bild.rechteck(bxr + q - 1 + 2 * v, unten, 4, 1, (140, 76, 36))
    if SITZT - 4 <= f < SITZT + 10:                     # es rumst
        for s in (-1, 1):
            bild.rechteck(bxr + s * (9 + (f - SITZT) // 3), 13, 2, 1, SCHNEE)
        ausruf(bild, 28, 3, (220, 40, 60))
    if SCHAUT + 8 <= f < BEINE:
        frage(bild, 27, 4, (40, 50, 160))
    if LAEUFT + 10 <= f < SCHIEBT:
        tropfen(bild, f, bxr + 9, 4, (40, 90, 230))
    if f >= SCHIEBT:
        fahrtwind(bild, f, bxr - 9, 3, 4, 7, (255, 255, 255))
    if f >= SAUST + 14:
        herzen(bild, f, SAUST + 14, ((59, 3),), farbe=(240, 40, 100))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 190)
