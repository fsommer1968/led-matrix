"""Oben auf dem Berg gibt die Maus ihrem Wunschzettel einen Schubs, und die dicke Rolle rollt sich den ganzen Hang hinunter ab, vorbei an Ball, Teddy, Auto und Stern, bis vor die Füße des Weihnachtsmanns. Der staunt noch über die lange Liste, da saust die Maus selbst darauf herunter und plumpst mitten in seinen Sack, denn mitfahren war ihr größter Wunsch."""
import math

from szene import szene
from _buehne import scheibe
from _form import mal, zeichen
from _gestalten import huepft
from _krimskrams import wegpunkt
from _neubau import DUNKEL, HAUT, WEISS, maus
from _raffen import gerafft
from _setzkasten import herzchen
from _stell import zu

NAME = "wunschzettelrutsche"
TITEL = "Der längste Wunschzettel"
MODELL = "Opus 5.6"

HIMMEL, HANG, HANG_H = (24, 36, 112), (104, 130, 214), (170, 192, 248)
PAPIER, PAPIER_D, ROT = (255, 250, 230), (226, 200, 150), (236, 36, 56)
SANTA = ["....rrrr...", "..rrrrrrww.", ".rrrrrr.ww.", ".wwwwwwww..", "..hhkhkh...", "..hhhnhh...", ".wwwwwwww..", ".wwwmwwww..", "..wwwwww...", ".rrwwwwrr..", ".rrrwwrrr..", ".yyyyyyyy..", "..rr..rr...", "..bb..bb..."]
SF = {"r": ROT, "w": WEISS, "h": HAUT, "k": DUNKEL, "n": (240, 130, 110), "m": (190, 40, 70), "y": (255, 200, 50), "b": (120, 70, 90)}
BILDER = ((("rrr", "rwr", "rrr"), {"r": (240, 40, 60), "w": WEISS}),                    # Ball
          (("b.b", "bbb", "kbk"), {"b": (180, 100, 50), "k": (180, 100, 50)}),          # Teddy
          (("gyg", "yyy", "gyg"), {"g": (30, 160, 80), "y": (255, 220, 90)}),          # Geschenk
          ((".cc", "ccc", "k.k"), {"c": (40, 110, 240), "k": (50, 40, 70)}),            # Auto
          ((".y.", "yyy", "y.y"), {"y": (240, 170, 20)}),                               # Stern
          (("h.h", "hhh", ".h."), {"h": (255, 70, 140)}))                               # Herz
SCHUBS, ROLLT, UNTEN, LIEST, STAUNT, RUTSCHT, SACK_, SCHAUT, FROH, ENDE = 34, 38, 92, 98, 112, 140, 168, 178, 190, 232
SX, KX = 57, 46


def grund(x):
    """Oberste Zeile des Hangs."""
    return 9 if x < 13 else min(14, round(9 + 5 * (x - 13) / 22))


def sack(b, f, wackelt, offen=True):
    """Brauner Sack mit roter Kordel und Flicken, 10 breit und 8 hoch."""
    v = (f // 2) % 2 if wackelt else 0
    for r, (a, n) in enumerate(((-3, 7), (-2, 5), (-3, 7), (-4, 9), (-5, 10), (-5, 10), (-5, 10), (-4, 8))):
        b.rechteck(KX + a + v, 6 + r, n, 1, (200, 130, 70) if r != 1 else (240, 60, 80))
    if offen:
        b.rechteck(KX - 2 + v, 6, 5, 1, (110, 60, 50))
    b.rechteck(KX + 1 + v, 10, 2, 2, (255, 206, 90))


def zettel(b, bis):
    """Das Papier liegt vom Berg bis zur Spalte bis auf dem Hang; alle fünf Spalten ein gemalter Wunsch."""
    for x in range(11, round(bis) + 1):
        y = grund(x)
        b.rechteck(x, y - 4, 1, 5, PAPIER)
        k, q = divmod(x - 12, 5)
        if 0 <= q < 3 and k >= 0:
            m, fb = BILDER[k % 6]
            y0 = grund(12 + 5 * k + 1)
            for r in range(3):
                if m[r][q] != ".":
                    b.setze(x, min(y0, y + 1) - 3 + r, fb[m[r][q]])


def rolle(b, x, y, r, f, dreht):
    scheibe(b, x, y, r, PAPIER)
    w = f * 0.5 if dreht else 0
    for k in range(5):                                  # die Spirale im Papier
        q = r * (1 - k / 5)
        b.setze(x + q * math.cos(w + k * 1.5), y + q * math.sin(w + k * 1.5), PAPIER_D)


def santa(b, x, f, augen="auf", froh=False, hop=0):
    z = list(SANTA)
    if zu(f, 52, 16) or froh and (f // 9) % 2:
        z[4] = z[4].replace("k", "n")
    mal(b, x, 13 - hop, z, SF, links=True)
    if augen == "weit":
        b.rechteck(round(x) - 2, 4 - hop, 2, 1, WEISS)


def extra(bild, f, leer):
    for e in (bild, leer):
        e.rechteck(0, 0, 64, 16, HIMMEL)
        e.setze(28, 3, (190, 200, 250))
        for x in range(64):
            y = grund(x)
            e.rechteck(x, y, 1, 16 - y, HANG)
            e.setze(x, y, HANG_H)
    froh = f >= FROH
    # der Zettel rollt sich ab
    bis = 0 if f < ROLLT else wegpunkt(f, ((ROLLT, 12), (UNTEN, 40)))
    if bis:
        zettel(bild, bis)
    sack(bild, f, SACK_ <= f < SCHAUT)
    if f < ROLLT:
        rolle(bild, 15, 5, 3.4, f, False)
        bild.rechteck(14, 2, 2, 7, ROT)                 # mit roter Schleife zugebunden
    elif f < UNTEN:
        r = 3.4 - 1.8 * (f - ROLLT) / (UNTEN - ROLLT)
        rolle(bild, bis + r, grund(round(bis + 1)) - 1 - r, r, f, True)
        for k in range(2):
            bild.rechteck(round(bis) - 5 - 5 * k, grund(round(bis)) - 8 + 2 * k, 3, 1, (190, 206, 255))
    # der Weihnachtsmann nimmt das Ende und liest
    staunt = STAUNT <= f < SACK_
    santa(bild, SX, f, augen="weit" if staunt else "auf", froh=froh, hop=huepft(f, 1, 8) if froh else 0)
    zeichen(bild, f, "ausruf", STAUNT, 20, 49, 0, (255, 236, 90))
    # die Maus: schubsen, warten, hinterherrutschen, hinein in den Sack
    if f < RUTSCHT:
        stoesst = SCHUBS <= f < SCHUBS + 6
        maus(bild, 5 + (1 if stoesst else 0), 8, f, arm="vor" if f < SCHUBS + 8 else "hoch" if f > UNTEN else "", froh=f > UNTEN)
    elif f < SACK_:
        p = (f - RUTSCHT) / (SACK_ - RUTSCHT)
        x = 6 + 40 * p ** 1.3
        if x < 37:
            y = grund(round(x)) - 1
        else:
            q = (x - 37) / 9
            y = 13 - 8 * math.sin(math.pi * q * 0.55)
        maus(bild, x, y, f, arm="hoch", froh=True)
        if x < 36:
            for k in range(3):
                bild.rechteck(round(x) - 9 - 4 * k, round(y) - 5 + 2 * k, 3, 1, (190, 206, 255))
    elif f >= SCHAUT:                                   # der Kopf schaut oben heraus
        n = min(5, f - SCHAUT)
        kopf = ["...aa.....", "..aaaa.b..", "..aaaabbb.", "...aabbkbb" if not (zu(f, 46, 12) or froh and (f // 9) % 2) else "...aabbdbb", "...bbbbbba"]
        for r in range(n):
            for q, c in enumerate(kopf[r]):
                if c != ".":
                    bild.setze(KX - 5 + q, 6 - n + r, {"a": (255, 130, 170), "b": (200, 204, 228), "k": DUNKEL, "d": (120, 110, 150)}[c])
        if froh:
            herzchen(bild, 34, 0 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 172)
