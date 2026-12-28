"""Nach getaner Arbeit schläft der Weihnachtsmann im Sessel und schnarcht, und bei jedem Atemzug wächst an seiner Nase eine große Blase und wird wieder klein. Die Katze auf seinem Schoß schaut ganz genau zu, holt aus und patscht sie weg, da rutscht ihm vor Schreck die Mütze ins Gesicht, und er schnarcht einfach darunter weiter."""
import math

from szene import szene
from _buehne import scheibe
from _form import zeichen
from _kramkiste import schlafz5
from _krimskrams import wegpunkt
from _neubau import HAUT, KATERF, WEISS, kater
from _raffen import gerafft
from _setzkasten import herzchen

NAME = "weihnachtsmann_schlaf"
TITEL = "Schnarchblasen"
MODELL = "Opus 5.6"

WAND, SESSEL, SESSEL_H, SESSEL_D = (66, 56, 140), (40, 150, 110), (80, 196, 150), (24, 104, 84)
ROT, ROT_D, NASE, LID = (236, 40, 60), (180, 24, 50), (255, 140, 120), (130, 70, 80)
BLASE, BLASE_H, RAND = (150, 214, 255), (240, 250, 255), (90, 160, 236)
EINS, ZWEI, DREI, PATSCH, PLOPP, WACH, RUTSCHT, WEITER, ENDE = 12, 54, 96, 124, 130, 134, 146, 164, 232
SX, KX = 20, 45


def atem(f):
    """Halbmesser der Blase: sie wächst beim Ausatmen und schrumpft beim Einatmen."""
    for t in (EINS, ZWEI):
        if t <= f < t + 40:
            return 0.8 + 3.0 * math.sin(math.pi * (f - t) / 40) ** 1.2
    if DREI <= f < PLOPP:
        return min(4.4, 0.8 + 3.6 * math.sin(math.pi / 2 * min(1, (f - DREI) / 24)))
    if f >= WEITER:
        return 0.8 + 3.0 * abs(math.sin(math.pi * (f - WEITER) / 36)) ** 1.2
    return 0


def santa(b, f, tief, wach):
    """Großes Gesicht im Sessel; tief = um so viele Zeilen ist die Mütze heruntergerutscht."""
    hebt = 1 if not wach and atem(f) > 2.2 else 0
    # Gesicht
    b.rechteck(SX - 7, 5 + tief, 15, 6 - tief, HAUT)
    if wach:
        for s in (-1, 1):
            b.rechteck(SX + 4 * s - 1, 5, 3, 3, WEISS)
            b.rechteck(SX + 4 * s, 6, 1, 2, (30, 16, 40))
    elif not tief:
        for s in (-1, 1):                               # geschlossene Augen
            b.rechteck(SX + 4 * s - 1, 7, 3, 1, LID)
            b.setze(SX + 5 * s, 6, LID)
    for s in (-1, 1):                                   # rote Backen
        b.rechteck(SX + 6 * s - (s > 0), 9, 2, 1, (255, 160, 150))
    # Bart
    for r, h in enumerate((8, 9, 9, 8, 7, 6)):
        b.rechteck(SX - h, 10 + r, 2 * h + 1, 1, WEISS)
    b.rechteck(SX - 4, 9, 9, 2, WEISS)                  # Schnurrbart
    b.rechteck(SX - 1, 12, 3, 1 + hebt, (170, 40, 70))
    b.rechteck(SX - 1, 7, 3, 3, NASE)
    b.setze(SX - 1, 7, (255, 190, 176))
    # Mütze
    for r, h in enumerate((4, 6, 7)):
        b.rechteck(SX - h, r + tief, 2 * h + 1, 1, ROT)
    if tief:
        b.rechteck(SX - 3, 0, 7, tief, ROT)
    b.rechteck(SX - 9, 3 + tief, 19, 2, WEISS)
    b.rechteck(SX - 10, 1 + tief, 3, 2, ROT)            # der Zipfel hängt zur Seite
    b.rechteck(SX - 12, 3 + tief, 3, 3, WEISS)
    if tief > 2:                                        # die Nase schaut unter dem Rand hervor
        b.rechteck(SX - 1, 9, 3, 2, NASE)
        b.setze(SX - 1, 9, (255, 190, 176))


def blase(b, x, y, r):
    scheibe(b, x, y, r, RAND)
    scheibe(b, x, y, r - 0.9, BLASE)
    if r > 1.5:
        b.rechteck(round(x - r * 0.45), round(y - r * 0.55), 2 if r > 3 else 1, 1, BLASE_H)
        b.setze(round(x - r * 0.6), round(y - r * 0.1), BLASE_H)


def extra(bild, f, leer):
    for e in (bild, leer):
        e.rechteck(0, 0, 64, 16, WAND)
        e.rechteck(4, 1, 33, 15, SESSEL)                # der Ohrensessel
        e.rechteck(5, 0, 31, 1, SESSEL)
        e.rechteck(4, 1, 1, 15, SESSEL_H)
        e.rechteck(33, 9, 31, 7, SESSEL_D)
    bild.rechteck(32, 11, 25, 5, ROT)                   # sein Schoß unter der Katze
    bild.rechteck(32, 15, 25, 1, ROT_D)
    wach = PLOPP + 2 <= f < RUTSCHT + 4
    tief = round(wegpunkt(f, ((RUTSCHT, 0), (RUTSCHT + 8, 4)))) if f >= RUTSCHT else 0
    santa(bild, f, tief, wach)
    # die Katze schaut der Blase zu, die Pfote schon bereit
    r = atem(f)
    lauert = DREI + 8 <= f < PLOPP
    schlaegt = PATSCH <= f < PLOPP + 6
    froh = PLOPP + 8 <= f < WEITER
    kater(bild, KX, 12, f, augen="weit" if lauert or f >= WEITER and r > 2.5 else "froh" if froh else "auf", blick=-1, farben={"o": (170, 176, 216), "d": (70, 60, 120), "n": (255, 130, 160)})
    fell = (170, 176, 216)
    if schlaegt:                                        # patsch!
        bild.rechteck(KX - 10, 7, 6, 2, fell)
        bild.rechteck(KX - 12, 6, 3, 3, WEISS)
    elif lauert or f >= WEITER + 40 and r > 2.5:
        v = (f // 4) % 2
        bild.rechteck(KX - 7, 5 - v, 2, 4, fell)
        bild.rechteck(KX - 8, 3 - v, 3, 3, WEISS)
    # die Blase hängt an der Nase
    if r > 0:
        ny = 8 + (3 if f >= WEITER else 0)
        blase(bild, SX + 2 + r, ny, r)
    if PLOPP <= f < PLOPP + 10:                         # plopp: Tropfen spritzen
        u = f - PLOPP
        for k in range(8):
            w = k * math.pi / 4
            q = 3 + 0.7 * u
            if u < 7 or k % 2:
                bild.setze(SX + 7 + q * math.cos(w), 7 + q * 0.8 * math.sin(w), BLASE_H)
    zeichen(bild, f, "ausruf", PLOPP + 2, 14, 32, 0, (255, 236, 90))
    if f < DREI or f >= WEITER + 6:
        schlafz5(bild, f, 55, 3, (190, 206, 255))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 200)
