"""Zum Fest fehlt die Musik, da nimmt die Maus einen großen Maiskolben und knabbert daran hin und her, und er klingt wie eine Mundharmonika. Bär und Hase tanzen dazu, die Körner springen in die Luft und platzen als weißes Popcorn-Feuerwerk, bis der Kolben ganz abgenagt ist."""
import math

from szene import szene
from _beiwerk import baer, herz
from _buehne import draussen, weich
from _gestalten import huepft
from _manege import note
from _raffen import gerafft
from _spielkiste import haeschen
from _truhe import mausvorn

NAME = "maisharmonika"
TITEL = "Die Mundharmonika aus Mais"
MODELL = "Opus 5.6"

X0, X1 = 20, 41                                         # der Kolben liegt von Spalte bis Spalte
KORN, KORN_D, KERN, KERN_D = (255, 210, 50), (232, 150, 30), (250, 232, 180), (206, 170, 120)
BLATT, BLATT_D = (90, 210, 80), (40, 150, 70)
SPIELT, LAUF, FERTIG, FROH, ENDE = 34, 46, 172, 184, 254      # drei Mal hin und her zu je 46 Bildern
BUNT = ((255, 230, 100), (140, 220, 255), (255, 150, 210))
# Popcorn: (Bild, Zielspalte, Zielzeile), jedes bleibt 36 Bilder am Himmel
KNALL = [(SPIELT + 8 + 9 * k, (22, 34, 28, 40)[k % 4], 2) for k in range(13)]


def hinten(bild, f, leer):
    draussen(bild, leer)
    for b in (bild, leer):
        for x, y in ((3, 1), (60, 2)):
            b.setze(x, y, (130, 140, 190))


def mausort(f):
    """Spalte der Maus und wie oft sie schon am Kolben entlanggelaufen ist."""
    u = min(FERTIG, max(SPIELT, f)) - SPIELT
    n, v = divmod(u, LAUF)
    p = v / LAUF
    a, e = (X0 + 2, X1 - 2) if n % 2 == 0 else (X1 - 2, X0 + 2)
    return a + (e - a) * p, n


def abgenagt(f, x):
    """So viele Reihen Körner fehlen in Spalte x."""
    m, n = mausort(f)
    if f < SPIELT:
        return 0
    if f >= FERTIG:
        return 5
    vorbei = x <= m if n % 2 == 0 else x >= m
    return 5 if n == 2 and vorbei else min(3, n + (1 if vorbei else 0))


def popcorn(b, x, y):
    x, y = round(x), round(y)
    for dx, dy in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1), (1, -1)):
        b.setze(x + dx, y + dy, (255, 252, 240))
    b.setze(x, y, (255, 226, 130))


def extra(bild, f, leer):
    spielt = SPIELT <= f < FERTIG
    froh = f >= FROH
    mx, _ = mausort(f)
    # die Maus steht hinter dem Kolben und knabbert daran entlang
    kopf = 9 - (0 if spielt else 2 if f < SPIELT else 0) + ((f // 2) % 2 if spielt else 0)
    if f < SPIELT:
        kopf = 9 - round(1 * (1 - weich(f, SPIELT - 10, SPIELT)))
    mausvorn(bild, mx, kopf, f, froh=froh, zu_=spielt and (f // 14) % 2)
    # der Kolben, 5 Zeilen dick; jede Runde fehlt eine Reihe Körner mehr
    for x in range(X0, X1 + 1):
        fehlt = abgenagt(f, x)
        rund = 1 if x in (X0, X1) else 0
        for k in range(5):
            y = 9 + k
            if rund and k in (0, 4):
                continue
            if k < fehlt:                               # der helle Kern bleibt übrig
                if k == 0:
                    continue
                c = KERN if (x + k) % 3 else KERN_D
            else:
                c = KORN if (x + k) % 2 else KORN_D
            bild.setze(x, y, c)
    # Hüllblätter rechts
    bild.rechteck(X1 + 1, 10, 3, 3, BLATT)
    bild.rechteck(X1 + 2, 9, 3, 1, BLATT)
    bild.rechteck(X1 + 3, 13, 3, 1, BLATT_D)
    bild.rechteck(X1 + 4, 11, 2, 1, BLATT_D)
    # Bär und Hase tanzen
    tanzt = spielt and f > SPIELT + 10 or froh
    baer(bild, 7 + (1 if tanzt and (f // 12) % 2 else 0), 13 - (huepft(f, 2, 12) if tanzt else 0), f, froh=tanzt)
    haeschen(bild, 57 - (1 if tanzt and (f // 12) % 2 else 0), 13 - (huepft(f + 6, 3, 12) if tanzt else 0), f, froh=tanzt, versatz=9)
    # die Körner springen und platzen auf
    for t, x1, y1 in KNALL:
        u = f - t
        x0 = mausort(t)[0] + (4 if x1 > mausort(t)[0] else -4)
        if 0 <= u < 8:
            p = u / 8
            bild.setze(x0 + (x1 - x0) * p, 7 + (y1 - 7) * p - 1.5 * math.sin(math.pi * p), KORN)
        elif 8 <= u < 44:
            if u < 12:
                for dx, dy in ((2, 0), (-2, 0), (2, 2), (-2, 2), (0, 2), (2, -1), (-2, -1)):
                    bild.setze(x1 + dx, y1 + dy, (255, 236, 170))
            popcorn(bild, x1, y1)
    if spielt:                                          # Töne links und rechts
        for k, x in enumerate((15, 48)):
            u = (f + 13 * k) % 26
            if u < 20:
                note(bild, x + u // 10, 3 - u // 8, BUNT[(f // 26 + k) % 3])
    if f >= FROH + 12:
        herz(bild, round(mx), (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)
