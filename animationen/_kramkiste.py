"""Figuren und Kniffe der siebenundsechzigsten Welle in hellen Farben: kleiner Stern mit Gesicht, Maulwurf mit Helm, gleichmäßig abgetastete Linienzüge für Ziffern, Lichterkette an der Wand, deutliches Schlaf-Z, Krokodil, das als Zeichen für größer beginnt, Fuchskopf, Löwenkopf und Nacht als gemeinsamer Anfang und Schluss."""
import math

from _form import mal, oval, strich
from _setzkasten import SCHATTEN, SCHNEE, STERNE
from _stell import zu

LAMPEN = ((255, 80, 90), (255, 214, 60), (90, 190, 255), (120, 230, 130), (255, 130, 220), (255, 150, 60))


def lichterreihe(b, f, x0=0, x1=63, y=0, takt=9):
    """Bunte Lichterkette oben an der Wand: dünner Faden mit Lämpchen alle sechs Spalten, sie blinken gemächlich."""
    b.rechteck(x0, y, x1 - x0 + 1, 1, (70, 50, 90))
    for k, x in enumerate(range(x0 + 2, x1 - 1, 6)):
        c = LAMPEN[k % 6]
        b.rechteck(x, y + 1, 2, 1, c if (f // takt + k) % 4 else tuple(v // 2 for v in c))


STERNKIND = ["...s...", "..sss..", "sssssss", ".sksks.", ".ssmss.", ".ss.ss.", "ss...ss"]


def sternkind(b, x, y, f, augen="auf", farbe=(255, 214, 60), mund=(226, 60, 90)):
    """Kleiner Stern mit Gesicht, 7 breit und 7 hoch, um (x, y); augen: auf, zu."""
    z = list(STERNKIND)
    if augen == "zu" or zu(f, 54, 20):
        z[3] = ".sssss."
    mal(b, x + 0.5, y + 3, z, {"s": farbe, "k": (70, 30, 50), "m": mund})


MAULWURF = ["..yyy..", ".yyyyy.", ".mmmmm.", "mkmmmkm", "mmpppmm", "pmmpmmp", "ppmmmpp"]


def maulwurf(b, x, y, f, links=False, graebt=False):
    """Maulwurf mit gelbem Helm, rosa Nase und Schaufelpfoten, 7 breit und 7 hoch."""
    z = list(MAULWURF)
    if zu(f, 48, 12):
        z[3] = "mmmmmmm"
    if graebt and (f // 3) % 2:
        z[4], z[5], z[6] = "pmpppmp", "pmmpmmp", ".mmmmm."
    mal(b, x + 0.5, y, z, {"m": (104, 100, 176), "y": (255, 214, 60), "k": (16, 12, 36), "p": (255, 150, 176)}, links)


def abgetastet(ecken, n):
    """n Punkte in gleichen Abständen auf dem Linienzug durch die Ecken."""
    laengen = [math.hypot(x1 - x0, y1 - y0) for (x0, y0), (x1, y1) in zip(ecken, ecken[1:])]
    ganz, orte, k, vorher = sum(laengen), [], 0, 0.0
    for i in range(n):
        ziel = ganz * i / (n - 1)
        while k < len(laengen) - 1 and vorher + laengen[k] < ziel:
            vorher += laengen[k]
            k += 1
        p = min(1, (ziel - vorher) / laengen[k]) if laengen[k] else 0
        (x0, y0), (x1, y1) = ecken[k], ecken[k + 1]
        orte.append((x0 + (x1 - x0) * p, y0 + (y1 - y0) * p))
    return orte


def winternacht(b, leer, sterne=STERNE, himmel=(14, 22, 84)):
    """Nachthimmel und Schnee auf beide Ebenen: gemeinsamer Anfang und Schluss für Bühnen mit Kamerafahrt."""
    for e in (b, leer):
        e.rechteck(0, 0, 64, 14, himmel)
        for x, y in sterne:
            e.setze(x, y, (190, 200, 250))
        e.rechteck(0, 14, 64, 1, SCHNEE)
        e.rechteck(0, 15, 64, 1, SCHATTEN)


def schlafz5(b, f, x, y, farbe=(200, 210, 255)):
    """Großes Schlaf-Z, 5 breit und 5 hoch, linke Spalte x, oberste Zeile y; steigt zwei Zeilen auf und beginnt wieder von vorn."""
    u = f % 40
    if u < 32:
        x, y = round(x) + u // 16, round(y) - u // 12
        for dy, z in enumerate(("zzzzz", "...zz", "..zz.", ".zz..", "zzzzz")):
            for dx, c in enumerate(z):
                if c == "z":
                    b.setze(x + dx, y + dy, farbe)


KROKO, KROKO_D = (70, 214, 96), (30, 150, 80)


def krokodil(b, x, s, winkel, wach, f, laeuft=False, froh=False):
    """Erst nur das Zeichen: zwei dicke Striche von der Spitze (x, 7) aus, offen nach s. Ist es wach, hat es Auge, Zähne und hinter der Spitze Leib, Beine und Schwanz."""
    x = round(x)
    dx, dy = 11 * math.cos(winkel), 11 * math.sin(winkel)
    if wach:
        oval(b, x - s * 6, 9, 6.5, 2.6, KROKO)
        for k in range(4):                              # der Schwanz läuft spitz aus
            b.rechteck(x - s * (12 + k), 9 + k // 2, 1, 3 - k // 2, KROKO)
        for k in (3, 6, 9):                             # Zacken auf dem Rücken
            b.rechteck(x - s * k, 6, 1, 1, KROKO_D)
        schritt = (f // 4) % 2 if laeuft else 0
        for k in (3, 9):
            b.rechteck(x - s * (k + schritt) - (s > 0), 11, 2, 3, KROKO_D)
    for u in (-1, 1):
        strich(b, [(x, 7 - (u < 0)), (x + s * dx, 7 + u * dy - (u < 0))], KROKO if u < 0 else KROKO_D, 2)
        if wach and winkel > 0.3:                       # Zähne sitzen innen an den Kiefern
            c = KROKO if u < 0 else KROKO_D
            for q in (5, 7, 9, 11):
                zx = x + s * q
                zeile = [y for y in range(16) if b.hole(zx, y) == c]
                if zeile:
                    b.setze(zx, max(zeile) + 1 if u < 0 else min(zeile) - 1, (255, 255, 255))
    if wach:
        ax, ay = x + s - (s < 0) * 2, round(7 - math.sin(winkel) * 2) - 3
        b.rechteck(ax, ay, 3, 3, KROKO)
        if zu(f, 40, 12) or froh and (f // 10) % 2:
            b.rechteck(ax, ay + 1, 3, 1, (20, 14, 40))
        else:
            b.rechteck(ax, ay, 3, 2, (255, 255, 255))
            b.rechteck(ax + (2 if s > 0 else 0), ay, 1, 2, (20, 14, 40))


FUCHSKOPF = ["f.........f", "ff.......ff", "fffffffffff", "ffkkfffkkff", "wwfffffffww", "wwwwfffwwww", ".wwwwkwwww.", "...wwwww..."]


def fuchskopf(b, x, y, f, wach=True):
    """Fuchskopf von vorn, 11 breit und 8 hoch, Mitte unten bei (x, y); schlafend mit geschlossenen Augen."""
    z = list(FUCHSKOPF)
    if wach and not zu(f, 48, 6):
        z[2], z[3] = "ffwwfffwwff", "ffwkfffwkff"
    mal(b, x + 0.5, y, z, {"f": (255, 128, 40), "w": (255, 250, 242), "k": (30, 16, 36)})


def loewenmond(b, x, y, f, bruellt=False, gross=1.0):
    """Löwenkopf von vorn, rund 15 breit und 14 hoch, um (x, y): Mähne, runde Ohren, helle Schnauze; gross 0 bis 1 lässt die Mähne wachsen."""
    from _buehne import scheibe
    x, y, k = round(x), round(y), (110, 40, 40)
    for py in range(y - 8, y + 9):
        for px in range(x - 9, x + 10):
            r, w = math.hypot(px - x, py - y), math.atan2(py - y, px - x)
            if r <= 4 + (1.6 + 1.8 * abs(math.sin(6.5 * w + (0.15 if (f // 6) % 2 else 0)))) * gross:
                b.setze(px, py, (150, 66, 26) if r > 6.2 else (206, 110, 40))
    for s in (-1, 1):
        b.rechteck(x + 5 * s - (s < 0), y - 5, 2, 2, (255, 210, 110))
    scheibe(b, x, y, 4.4, (255, 210, 110))
    for s in (-1, 1):
        if zu(f, 56, 18):
            b.rechteck(x + 2 * s - (s < 0), y - 1, 2, 1, (60, 40, 90))
        else:
            b.rechteck(x + 2 * s, y - 2, 1, 2, (60, 40, 90))
    b.rechteck(x - 2, y + 1, 5, 2, (255, 246, 220))
    b.rechteck(x - 1, y + 3, 3, 1, (255, 246, 220))
    b.rechteck(x - 1, y, 3, 1, k)
    b.setze(x, y + 1, k)
    if bruellt:
        b.rechteck(x - 1, y + 2, 3, 2, (170, 20, 50))
        b.setze(x, y + 3, (255, 130, 150))
    else:
        b.rechteck(x - 1, y + 2, 3, 1, k)
