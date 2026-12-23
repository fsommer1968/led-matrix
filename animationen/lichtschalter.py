"""Mitten in der Landschaft steht ein großer Lichtschalter, der Hase will spielen und schaltet den Tag an, der Bär will schlafen und schaltet ihn wieder aus, hell, dunkel, hell, dunkel. Da kommt die Maus und schiebt den Schalter genau in die Mitte, der Himmel wird rot und golden, und alle drei schauen zusammen den Sonnenuntergang an."""
import math

from szene import szene
from _beiwerk import baer, herz, zzz
from _buehne import NACHT, scheibe, weich
from _figurinen import hase
from _gestalten import huepft, maus
from _raffen import gerafft
from _stell import mischen

NAME = "lichtschalter"
TITEL = "Der Schalter für Tag und Nacht"
MODELL = "Opus 5.6"

TAG = (96, 180, 250)
SCHNEE_T, SCHNEE_N, SCHNEE_A = (240, 246, 255), (110, 130, 200), (255, 196, 160)
# (Bild, hell?) der Hase schaltet an, der Bär schaltet aus
SCHALTET = ((26, 0), (52, 1), (76, 0), (98, 1), (118, 0))
KOMMT, MITTE, ENDE = 128, 158, 254
SX, HX, BX, LX = 21, 8, 41, 57                          # Schalter, Hase, Bär, Sonne und Mond


def helligkeit(f):
    """1 = Tag, 0 = Nacht; jeder Wechsel braucht acht Bilder, nichts flackert."""
    p = 1.0
    for t, hell in SCHALTET:
        if f >= t:
            u = min(1, (f - t) / 8)
            p = u if hell else 1 - u
    return round(p * 4) / 4


def hinten(bild, f, leer):
    p = helligkeit(f)
    abend = weich(f, MITTE + 8, MITTE + 24)
    sinkt = 13 * weich(f, MITTE - 2, MITTE + 8)          # der Mond geht unter, bevor der Abend kommt
    for b, q in ((bild, p), (leer, 1.0)):
        b.rechteck(0, 0, 64, 14, mischen(NACHT, TAG, q))
        # die Sonne steigt auf, der Mond geht unter – oder umgekehrt
        if b is leer or abend == 0:
            if q > 0.3:
                scheibe(b, LX, 4 + 12 * (1 - q), 3, (255, 220, 60))
            if q < 0.6:
                scheibe(b, LX, 4 + 12 * q + sinkt, 3, (255, 246, 200))
                scheibe(b, LX + 1.6, 3 + 12 * q + sinkt, 2.3, mischen(NACHT, TAG, q))
            if q == 0:
                for x, y in ((3, 3), (14, 1), (29, 3), (49, 9)):
                    b.setze(x, y, (255, 236, 160))
        b.rechteck(0, 14, 64, 2, mischen(SCHNEE_N, SCHNEE_T, q))
    if abend > 0:                                       # Rot und Gold in fünf breiten Streifen
        grenzen = ((0, (120, 50, 130)), (4, (200, 60, 110)), (7, (250, 90, 70)), (10, (255, 150, 50)), (12, (255, 205, 80)))
        for y in range(14):
            c = [c for z, c in grenzen if y >= z][-1]
            bild.rechteck(0, y, 64, 1, mischen(NACHT, c, round(abend * 5) / 5))
        scheibe(bild, LX, 12 + 1.6 * weich(f, MITTE + 28, ENDE), 5.4 * abend, (255, 236, 120))
        bild.rechteck(0, 14, 64, 2, mischen(SCHNEE_N, SCHNEE_A, round(abend * 5) / 5))
        if abend > 0.9:
            for y, w in ((14, 5), (15, 3)):
                bild.rechteck(LX - w, y, 2 * w + 1, 1, (255, 240, 170))


def schalter(b, stand):
    """Großer weißer Kippschalter; stand = 1 oben (Tag), 0 unten (Nacht)."""
    b.rechteck(SX - 1, 12, 3, 2, (150, 150, 190))
    b.rechteck(SX - 4, 1, 9, 11, (150, 156, 200))
    b.rechteck(SX - 3, 2, 7, 9, (255, 255, 255))
    b.rechteck(SX - 1, 3, 3, 7, (96, 100, 150))
    y = round(7 - 4 * stand)
    b.rechteck(SX - 2, y, 5, 3, (255, 90, 110))
    b.rechteck(SX - 2, y, 5, 1, (255, 180, 190))


def extra(bild, f, leer):
    p = helligkeit(f)
    # wo steht der Hebel gerade?
    stand = 1.0
    for t, hell in SCHALTET:
        if f >= t - 3:
            u = min(1, (f - t + 3) / 4)
            stand = u if hell else 1 - u
    if f >= MITTE - 4:
        stand = 0.5 * weich(f, MITTE - 4, MITTE + 2)
    schalter(bild, stand)
    ruhig = f >= MITTE + 18
    # der Hase springt an den Schalter, spielt am Tag und sitzt nachts traurig da
    hx, hy = HX, 13
    for t, hell in SCHALTET:
        if hell and t - 14 <= f < t + 12:
            hx = HX + 5 * (weich(f, t - 14, t - 6) - weich(f, t + 2, t + 12))
            if t - 8 <= f < t + 2:
                hy = 13 - 4 * math.sin(math.pi * (f - t + 8) / 10)
    if p == 1 and hx == HX and not ruhig and f < SCHALTET[-1][0] + 4:
        hy = 13 - huepft(f, 3, 8)
    hase(bild, hx, max(7, hy), f, geht=hx != HX, froh=p == 1 and not ruhig)
    # die Maus läuft hinter dem Bären zum Schalter und schiebt den Hebel genau in die Mitte
    if f >= KOMMT:
        mx = 72 - 43 * weich(f, KOMMT, MITTE - 10)
        hebt = 3 * math.sin(math.pi * min(1, max(0, (f - MITTE + 8) / 14)))
        maus(bild, mx, 13 - hebt, f, links=f < MITTE + 10)
    # der Bär schaltet aus und schläft im Stehen ein
    bx = BX
    for t, hell in SCHALTET:
        if not hell and t - 14 <= f < t + 12:
            bx = BX - 9 * (weich(f, t - 14, t - 6) - weich(f, t + 2, t + 12))
            if t - 6 <= f < t + 2:
                bild.rechteck(round(bx) - 8, 6 + max(0, f - t + 3) // 2, 4, 2, (190, 114, 54))
    baer(bild, bx, 13, f, zu_=p < 0.5 and not ruhig and f < KOMMT + 14, froh=False)
    if p == 0 and f < KOMMT + 6:
        zzz(bild, f, BX + 7, 3)
    if ruhig:
        herz(bild, 30, 2 + (f // 14) % 2, (255, 230, 240))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 190)
