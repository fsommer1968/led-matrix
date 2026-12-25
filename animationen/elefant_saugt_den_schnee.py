"""Vor dem Haus liegt der Schnee so hoch, dass die Maus mit ihrer winzigen Schaufel nicht durchkommt. Da kommt der Elefant und saugt ihn mit dem Rüssel einfach auf, und der Weg wird frei, und er selbst wird dicker und dicker. Dann kitzelt es ihn, er hebt den Rüssel und pustet, und der ganze Schnee fällt wieder vom Himmel, der Maus genau auf den Kopf."""
import math

from szene import szene
from _form import oval, strich
from _gestalten import huepft, maus
from _krimskrams import wegpunkt
from _raffen import gerafft
from _rumpelkammer import maus_verschneit
from _stell import zu

NAME = "elefant_saugt_den_schnee"
TITEL = "Der Elefant saugt den Schnee"
MODELL = "Opus 5.6"

HIMMEL = (28, 48, 132)
SCHNEE, SCHATTEN, WEISS = (236, 241, 255), (150, 168, 226), (252, 253, 255)
KOMMT, DA, SAUGT, LEER, KITZELT, PUSTET, FAELLT, VOLL, LACHT, ENDE = 34, 66, 78, 146, 158, 178, 190, 234, 250, 306
GRAU, GRAU_D, ROSA, K = (150, 170, 222), (104, 122, 184), (236, 165, 200), (15, 15, 40)
EX = 14
HOCH = 5                                                # so hoch liegt der Schnee vor dem Haus


def haus(b):
    b.rechteck(52, 7, 12, 7, (232, 160, 104))
    for k, a in enumerate((50, 51, 53, 55)):
        b.rechteck(a, 6 - k, 64 - a, 1, (246, 249, 255) if k else (190, 206, 250))
    b.rechteck(53, 9, 4, 5, (150, 60, 70))
    b.rechteck(59, 9, 4, 3, (255, 226, 110))


def schnee(b, h):
    """Schnee auf dem Weg von x = 25 bis 51, h Zeilen hoch, die Kante leicht gewellt."""
    for x in range(26, 52):
        d = h + (0.6 * math.sin(x * 0.7) if h > 0.6 else 0)
        n = max(0, round(d))
        if x < 28:
            n = min(n, 2 * (x - 25))
        if n:
            b.rechteck(x, 14 - n, 1, n, SCHNEE)
            b.setze(x, 14 - n, WEISS)


def elefant(b, x, f, voll, ruessel, geht, lid, blau):
    """Elefant von der Seite, schaut nach rechts; voll = 0 bis 1 macht ihn rund; ruessel = Punkte von der Wurzel an."""
    x = round(x)
    r = 1.0 * voll
    c = GRAU
    s = (f // 5) % 2 if geht else 0
    for dx in (-6 - s, 1 + s):                          # Beine
        b.rechteck(x + dx, 11, 3, 3, c)
        b.rechteck(x + dx, 13, 3, 1, GRAU_D)
    oval(b, x - 1.5 - 1.2 * r, 8 - 1.5 * r, 6.4 + 1.8 * r, 3.2 + 2.3 * r, c)
    oval(b, x + 4, 5.5, 3.6 + 0.9 * r, 3.2 + 0.4 * r, c)    # Kopf
    b.rechteck(x - 1, 4, 4, 5, ROSA)                    # Ohr
    b.rechteck(x, 3, 2, 1, ROSA)
    b.rechteck(x - 9 - round(3 * r), 7, 2, 1, GRAU_D)
    b.setze(x - 9 - round(3 * r), 8, GRAU_D)
    if lid:
        b.rechteck(x + 5, 5, 2, 1, K)
    else:
        b.rechteck(x + 5, 4, 2, 2, WEISS)
        b.rechteck(x + 6, 4, 1, 2, K)
    strich(b, [(x + 7 + dx, 6 + dy) for dx, dy in ruessel], c, 2)
    return x + 7 + ruessel[-1][0], 6 + ruessel[-1][1]


def schaufel(b, x, y):
    """Kleine Schaufel mit Stiel und Griff, das Blatt endet auf Zeile y; die Maus hält sie am Stiel."""
    b.rechteck(x, y - 5, 1, 4, (214, 140, 86))
    b.rechteck(x - 1, y - 6, 3, 1, (214, 140, 86))
    b.rechteck(x - 1, y - 1, 3, 2, (255, 214, 60))
    b.setze(x + 1, y - 3, (196, 200, 226))


def extra(bild, f, leer):
    for e in (bild, leer):
        e.rechteck(0, 0, 64, 14, HIMMEL)
        for x, y in ((3, 2), (33, 1), (45, 2)):
            e.setze(x, y, (190, 200, 250))
        e.rechteck(0, 14, 64, 1, SCHNEE)
        e.rechteck(0, 15, 64, 1, SCHATTEN)
        haus(e)
    schnee(leer, HOCH)
    if f < SAUGT:
        h = HOCH
    elif f < LEER:
        h = HOCH * (1 - (f - SAUGT) / (LEER - SAUGT))
    else:
        h = 0 if f < FAELLT + 10 else min(HOCH, HOCH * (f - FAELLT - 10) / (VOLL - FAELLT - 10))
    voll = min(1, max(0, (f - SAUGT) / (LEER - SAUGT))) if f < PUSTET else max(0, 1 - (f - PUSTET) / 40)
    voll = round(voll * 4) / 4
    # der Elefant
    x = wegpunkt(f, ((KOMMT, -14), (DA, EX)))
    geht = KOMMT <= f < DA
    ruhe = [(0, 0), (2, 2), (2, 6)]
    if f < SAUGT - 6 or f >= PUSTET + 46:
        ru = ruhe
    elif f < LEER:
        w = (f // 4) % 2
        ru = [(0, 0), (3, 1), (5, 3 + w), (7, 5 if h > 2 else 6)]
    elif f < PUSTET - 8:
        ru = ruhe if (f // 4) % 2 or f < KITZELT else [(0, 0), (2, 1), (4, 4)]
    else:
        ru = [(0, 0), (3, 0), (5, -2), (5, -5)]
    lid = zu(f, 56, 20) or KITZELT <= f < PUSTET and (f // 6) % 2 or f >= LACHT and (f // 9) % 2
    if f >= KOMMT:
        rx, ry = elefant(bild, x + ((f // 2) % 2 if KITZELT + 6 <= f < PUSTET else 0), f, voll, ru, geht, lid, voll > 0)
    # der Weg
    schnee(bild, h)
    if SAUGT <= f < LEER:                               # Flocken sausen in den Rüssel
        for k in range(7):
            u = ((f + 3 * k) % 14) / 14
            sx = 48 - (k * 7) % 22
            bild.setze(sx + (rx + 2 - sx) * u, 13 - h + (ry + 1 - 13 + h) * u - 2 * math.sin(math.pi * u), WEISS)
    if PUSTET <= f < PUSTET + 44:                       # die Fontäne
        for k in range(16):
            u = (f - PUSTET - 1.6 * k)
            if 0 <= u < 22:
                p = u / 22
                fx = rx + 1 + (6 + (k * 11) % 24) * p
                fy = 1 - 5 * math.sin(math.pi * p) * 0.6 + 12 * p * p
                if 0 <= fy < 14 - h:
                    bild.rechteck(round(fx), round(fy), 2, 1, WEISS)
    if FAELLT <= f < VOLL + 6:                          # und es schneit
        for k in range(16):
            y = ((f - FAELLT) * 0.7 + k * 4.7) % 18 - 3
            if (f - FAELLT) * 0.7 > y and y < 13 - h:
                bild.setze(24 + (k * 13) % 28, y, WEISS)
    # die Maus mit ihrer Schaufel, sie steht vor der Haustür
    fuss = 13 - round(h)
    if f < FAELLT + 14:
        mx = wegpunkt(f, ((LEER, 47), (LEER + 24, 38)))
        hop = 0
        if f < DA - 6:                                  # sie gräbt und kommt nicht voran
            hub = (0, 0, 1, 2, 1, 0)[(f // 4) % 6]
            schaufel(bild, 43, 9 - hub)
            if hub == 2:
                bild.rechteck(41, 4, 2, 1, WEISS)
        else:                                           # die Schaufel steckt nun daneben im Schnee
            schaufel(bild, 43, fuss + 1 if h > 0.5 else 13)
            if LEER <= f < PUSTET:
                hop = huepft(f, 2, 9)
        maus(bild, mx, fuss - hop, f, links=True, schal=(255, 90, 110))
    elif f >= VOLL - 4:                                 # über und über voll Schnee taucht sie wieder auf
        hop = huepft(f, 1, 9) if f >= LACHT else 0
        if f < LACHT + 6:
            maus_verschneit(bild, 38, 8, f, links=True)
        else:                                           # sie schüttelt sich, nur ein Häubchen bleibt liegen
            maus(bild, 38, 8 - hop, f, links=True, schal=(255, 90, 110))
            bild.rechteck(37, 4 - hop, 3, 1, WEISS)
    else:
        maus(bild, 38, 13, f, links=True, schal=(255, 90, 110))    # sie wird zugeschneit
        schnee(bild, h)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 206)
