"""Am kürzesten Tag im Jahr kräht der Hahn, und die Sonne schaut mit der Schlafmütze über den Berg, gähnt und geht gleich wieder unter. Er kräht noch einmal, und sie macht nur ein Auge auf, da stellt ihr die Maus eine Tasse dampfenden Kakao auf den Berg, und sie kommt hervor, trinkt mit dem Strohhalm und strahlt hell über das ganze Land."""
import math

from szene import szene
from _form import anteil, mal, oval, strich
from _krimskrams import himmelsfarbe, wegpunkt
from _raffen import gerafft
from _schatulle import sparblende
from _stell import zu

NAME = "kurzer_tag"
TITEL = "Kakao für die Wintersonne"
MODELL = "Opus 5.6"

DUNKEL, WEISS = (40, 16, 40), (255, 255, 255)
HIMMEL = ((20, 24, 84), (92, 60, 150), (92, 164, 240))   # Nacht, Dämmerung, Tag
SCHNEE = ((110, 124, 200), (170, 170, 230), (240, 244, 255))
FLANKE = ((70, 84, 160), (120, 124, 200), (170, 192, 244))
HALM = (255, 130, 200)
SONNE = ((255, 150, 40), (255, 214, 50))                 # noch müde, dann ausgeruht
HAHN = [".....r.r..", ".....rrr..", "g....wwww.", "gg...wwkoo", "ggg..wwwr.", ".gwwwwwwr.", ".wwwwwww..", "..wwwww...", "...o.o...."]
HF = {"w": (255, 250, 240), "r": (240, 45, 60), "k": (24, 16, 40), "o": (255, 175, 40), "g": (50, 190, 140)}
MAUS = ["...bb......", "..baab.b...", "..baabbbb..", "...bbbbbbb.", "...bbbbbbbn", "..gggggg...", "a.gggggg...", "a.gggggg...", ".aabb.bb..."]
MF = {"a": (255, 130, 170), "b": (214, 218, 240), "n": (255, 80, 130), "g": (0, 180, 110), "d": (70, 60, 110)}
SX = 33                                                  # hier steht die Sonne
BERG = ((13, 14), (20, 11), (25, 10), (46, 10), (55, 11), (63, 12))
TASSE = 43                                               # linke Kante der Tasse auf dem Grat
KRAEHT1, AUF1, GAEHNT, AB1, KRAEHT2, AUF2, BLINZELT, MAUS_T, STEHT, RIECHT, TRINKT, STRAHLT, ENDE = 10, 24, 40, 56, 72, 90, 98, 104, 130, 138, 152, 182, 240


def grat(x):
    for (x0, y0), (x1, y1) in zip(BERG, BERG[1:]):
        if x0 <= x <= x1:
            return round(y0 + (y1 - y0) * (x - x0) / (x1 - x0))
    return 14


def hahn(b, f, kraeht=False):
    """Weißer Hahn, 10 breit und 9 hoch; beim Krähen laufen Schallbögen nach rechts."""
    z, y = list(HAHN), 13
    if kraeht:
        z[2], z[3], z[4] = "g....wwwwo", "gg...wkwo.", "ggg..wwwoo"
    elif zu(f, 50, 17):
        z[3] = "gg...wwwoo"
    mal(b, 6, y, z, HF)
    if kraeht:                                           # Schallbögen
        k = (f // 3) % 3
        for r in range(k + 1):
            m, h = 13 + 3 * r, 1 + r
            b.rechteck(m, y - 8 - h, 1, 2 * h + 1, (255, 226, 90))
            b.setze(m - 1, y - 9 - h, (255, 226, 90))
            b.setze(m - 1, y - 7 + h, (255, 226, 90))


def tasse(b, x, y, voll, f, dampft=True, halm=True, neigt=0.0):
    """Große rote Tasse mit Henkel, 6 breit und 5 hoch, y = unterste Zeile; voll 0 bis 1."""
    b.rechteck(x, y - 4, 6, 5, (255, 70, 80))
    b.rechteck(x + 1, y - 4, 4, 1, (120, 60, 40) if voll > 0.15 else (150, 30, 50))
    b.rechteck(x, y, 6, 1, (190, 30, 60))
    b.rechteck(x + 6, y - 3, 2, 1, (255, 70, 80))
    b.rechteck(x + 7, y - 2, 1, 1, (255, 70, 80))
    b.rechteck(x + 6, y - 1, 2, 1, (255, 70, 80))
    if halm:                                             # der Strohhalm steckt schon drin
        strich(b, [(x + 1, y - 4), (x + 1 - round(4 * neigt), y - 8 + round(2 * neigt))], HALM)
    if dampft:
        for k in range(4):
            b.setze(x + 4 + round(math.sin((f * 0.35 + k * 1.4))), y - 6 - k, (230, 236, 255))


def maus(b, x, y, f, geht=False, froh=False, traegt=False):
    """Maus im grünen Pulli, schaut nach links, 11 breit und 9 hoch."""
    z = list(MAUS)
    if geht and (f // 3) % 2:
        z[8] = ".aa.bbb...."
    x, y = round(x), round(y)
    mal(b, x + 0.5, y, z, MF, True)
    if froh and (f // 8) % 2 or zu(f, 50, 10):
        b.rechteck(x - 2, y - 5, 2, 1, MF["d"])
    else:
        b.rechteck(x - 2, y - 6, 1, 2, DUNKEL)
    if traegt:
        b.rechteck(x - 5, y - 2, 3, 1, MF["g"])
        b.setze(x - 6, y - 2, MF["a"])


def sonne(b, cy, f, wach, augen="muede", mund="zu", muetze=True, strahlt=0.0):
    """Große Sonne, Mitte (SX, cy); wach 0 bis 1 = Farbe; augen: muede, zu, eins, auf, froh; mund: zu, gaehnt, trinkt, lacht."""
    c = SONNE[1] if wach > 0.5 else SONNE[0]
    cy = round(cy)
    if strahlt > 0:
        for k in range(12):
            w = k * math.pi / 6 + (f // 6 % 2) * math.pi / 12
            if abs(math.cos(w)) < 0.45:                   # oben ist kein Platz, unten ist der Berg
                continue
            for q in range(7, 7 + round(2 * strahlt)):
                b.setze(SX + q * 1.1 * math.cos(w), cy + q * math.sin(w), (255, 226, 90))
    if not strahlt:                                      # müde, kurze Strahlen an den Seiten
        for s in (-1, 1):
            for x, y in ((8, 0), (9, 0), (7, -4), (8, -5), (7, 4), (8, 5)):
                b.setze(SX + s * x, cy + y, (255, 190, 60) if wach > 0.5 else (226, 120, 40))
    for r, h in enumerate((2, 4, 4, 5, 5, 5, 5, 5, 4, 4, 2)):
        b.rechteck(SX - h, cy - 5 + r, 2 * h + 1, 1, c)
    for s in (-1, 1):
        x = SX + s * 3 - (s > 0)
        if augen == "zu" or augen == "eins" and s > 0:
            b.rechteck(x, cy, 2, 1, DUNKEL)
        elif augen == "froh":
            b.rechteck(x - (s < 0), cy - 1, 3, 1, DUNKEL)
            b.setze(x - (s < 0), cy, DUNKEL)
            b.setze(x + 2 - (s < 0), cy, DUNKEL)
        else:
            b.rechteck(x, cy - 1, 2, 2, WEISS)
            b.rechteck(x + (1 if augen == "auf" else 0), cy - 1, 1, 2, DUNKEL)
            if augen == "muede":                        # schwere Lider
                b.rechteck(x, cy - 1, 2, 1, (236, 120, 30))
                b.rechteck(x, cy, 2, 1, DUNKEL)
    if mund == "gaehnt":
        b.rechteck(SX - 1, cy + 1, 3, 4, (150, 20, 50))
        b.rechteck(SX - 2, cy + 2, 5, 2, (150, 20, 50))
        b.rechteck(SX - 1, cy + 3, 3, 1, (255, 120, 120))
    elif mund == "trinkt":
        b.rechteck(SX + 1, cy + 2, 2, 2, (190, 40, 40))
    elif mund == "lacht":
        b.rechteck(SX - 2, cy + 2, 5, 1, (170, 30, 40))
        b.rechteck(SX - 1, cy + 3, 3, 1, (255, 120, 120))
        for s in (-5, 4):
            b.rechteck(SX + s, cy + 1, 2, 1, (255, 150, 70))
    else:
        b.rechteck(SX - 1, cy + 2, 3, 1, (190, 70, 30))
    if muetze:
        schlafmuetze(b, cy)


def schlafmuetze(b, cy):
    """Blaue Schlafmütze mit Bommel, sitzt auf der Sonne mit der Mitte cy."""
    b.figur(SX - 4, cy - 6, ["...pppppp..", ".pppppppppp", "wwwwwwwwwpp", "..........w"], {"p": (36, 70, 235), "w": WEISS})


def schlaf(b, f, x, y):
    u = f % 24
    if u < 20:
        k = u // 7
        b.figur(x + k, y - k, ["zzzz", "..z.", ".z..", "zzzz"], {"z": WEISS})


def extra(bild, f, leer):
    hell = wegpunkt(f, ((AUF1, 0), (AUF1 + 14, 0.5), (AB1, 0.5), (AB1 + 12, 0), (AUF2, 0), (AUF2 + 8, 0.25), (RIECHT, 0.25), (TRINKT, 0.5), (STRAHLT, 1), (ENDE - 9, 1), (ENDE, 1)))
    himmel, schnee, flanke = (himmelsfarbe(s, hell) for s in (HIMMEL, SCHNEE, FLANKE))
    leer.rechteck(0, 0, 64, 14, HIMMEL[0])
    bild.rechteck(0, 0, 64, 14, himmel)
    b = bild
    cy = wegpunkt(f, ((AUF1, 18), (AUF1 + 14, 6), (AB1, 6), (AB1 + 12, 18), (AUF2, 18), (BLINZELT, 9), (RIECHT + 6, 9), (TRINKT, 6)))
    if hell < 0.3:
        for x, y in ((14, 2), (24, 5), (55, 2)):
            b.setze(x, y, (210, 216, 255))
    if cy < 17:
        if f < GAEHNT:
            sonne(b, cy, f, 0, "muede")
        elif f < KRAEHT2:
            sonne(b, cy, f, 0, "zu", "gaehnt" if f < AB1 + 2 else "zu")
        elif f < RIECHT:
            sonne(b, cy, f, 0, "eins" if f < BLINZELT + 12 else "zu")
        elif f < TRINKT:
            sonne(b, cy, f, 0, "auf")
        elif f < STRAHLT:
            sonne(b, cy, f, (f - TRINKT) / (STRAHLT - TRINKT), "auf", "trinkt", strahlt=0)
        else:
            sonne(b, cy, f, 1, "froh" if (f // 12) % 2 else "auf", "lacht", muetze=False, strahlt=min(1, (f - STRAHLT) / 8))
    for e, s, l in ((b, schnee, flanke), (leer, SCHNEE[0], FLANKE[0])):
        for x in range(64):
            y = grat(x)
            e.rechteck(x, y, 1, 16 - y, l)
            e.setze(x, y, s)
            if 29 < x < 48:
                e.setze(x, y + 1, s)
    if f >= STRAHLT:                                     # die Schlafmütze braucht sie nun nicht mehr
        p = min(1, (f - STRAHLT) / 12)                   # sie rutscht herunter und landet im Schnee
        b.figur(round(SX - 10 - 3 * p), round(6 * p * p), ["..ww...", "..wppp.", ".pppppp", ".pppppp", "wwwwwww"], {"p": (36, 70, 235), "w": WEISS})
    if BLINZELT + 14 <= f < RIECHT - 4:
        schlaf(b, f, 21, 5)
    hahn(b, f, KRAEHT1 <= f < AUF1 or KRAEHT2 <= f < AUF2 or f >= STRAHLT + 6 and (f // 12) % 2 == 0)
    # die Maus bringt den Kakao
    if f >= MAUS_T:
        x = wegpunkt(f, ((MAUS_T, 74), (STEHT, 58)))
        y = grat(min(63, round(x))) - 1
        voll = 1 if f < TRINKT else 1 - (f - TRINKT) / (STRAHLT - TRINKT - 4)
        tasse(b, round(x) - 14 if f < STEHT else TASSE, (y if f < STEHT else 9), voll, f, f < TRINKT, not TRINKT <= f < STRAHLT, anteil(f, TRINKT - 8, TRINKT))
        if TRINKT <= f < STRAHLT:                        # Strohhalm
            strich(b, [(SX + 3, cy + 2), (TASSE + 1, 5)], HALM)
        hopst = 2 if f > STRAHLT + 4 and (f // 5) % 2 else 0
        maus(b, x, y - hopst, f, geht=f < STEHT, froh=f > STRAHLT, traegt=f < STEHT)


bilder = gerafft(sparblende(szene("kammer", [], [], ende=ENDE, extra=extra)), 208)
