"""Dem Kind rutscht auf den Skiern die Mütze über die Augen, und es saust blind den Hang hinunter genau auf die Tannen zu, doch jede macht im letzten Augenblick einen großen Satz über das Kind hinweg. Unten schiebt es die Mütze hoch und jubelt, wie gut es fährt, und hinter ihm plumpsen die Tannen erschöpft in den Schnee."""
import math

from szene import szene
from _beiwerk import ausruf, tropfen
from _buehne import huepft, weich
from _figurinen import KIND, KINDF
from _form import mal
from _manege import funkeln, herzen
from _raffen import gerafft
from _schelme import fahrtwind
from _stell import zu

NAME = "springtannen"
TITEL = "Die Tannen springen"
MODELL = "Opus 5.6"

HIMMEL, BERG, SCHNEE, SCHATTEN = (116, 186, 250), (170, 212, 255), (255, 255, 255), (160, 186, 234)
TANNE = ["...t...", "..ttt..", "..tht..", ".ttttt.", ".wktwk.", "ttttttt", "thttrht", "..s.s.."]
STEHT = TANNE[:6] + ["thttttt", "...s..."]
MUEDE = ["".join(TANNE[7 - k][x] for k in range(8)).replace("w", "t") for x in range(7)]   # umgefallen, Spitze rechts
TF = {"t": (20, 140, 70), "h": (90, 210, 110), "w": (255, 255, 255), "k": (16, 24, 40), "s": (140, 84, 50), "r": (230, 60, 80)}
KX, TEMPO = 21, 1.15
TREFFER = (58, 88, 118, 136, 154)                       # wann das Kind bei der n-ten Tanne wäre
RUTSCHT, BLIND, HALT, SCHIEBT, JUBELT, PLUMPS, ENDE = 18, 30, 172, 186, 194, 206, 254


def weg(f):
    """Zurückgelegter Weg: das Kind bremst bei HALT ab."""
    if f <= HALT:
        return TEMPO * f
    u = min(f - HALT, 14)
    return TEMPO * (HALT + u - u * u / 28)


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, HIMMEL)
        b.rechteck(0, 14, 64, 1, SCHNEE)
        b.rechteck(0, 15, 64, 1, SCHATTEN)
    w = weg(f)
    for k in range(2):                                  # ferner Berg
        x = round((30 + 60 * k - 0.2 * w) % 120) - 28
        for q in range(8):
            bild.rechteck(x - 2 * q, 6 + q, 4 * q + 2, 1, BERG)
    for k in range(4):
        x = round((6 + 21 * k - w) % 84) - 10
        bild.rechteck(x, 15, 6, 1, SCHNEE)


def kind(b, x, y, f, blind=0.0, froh=False, faehrt=True):
    """Kind auf Skiern; blind = 0 (Mütze oben) bis 1 (über den Augen)."""
    x, y = round(x), round(y)
    z = list(KIND)
    if froh and (f // 9) % 2 or zu(f, 50, 9):
        z[3] = ".hhhh."
    if blind > 0.7:
        z = ["......", "..w...", ".rrrr.", "rrrrrr", "rhhhhr"] + z[5:]
    elif blind > 0.2:
        z = ["......", "..w...", ".rrrr.", "rrrrrr", ".hhhh."] + z[5:]
    if froh:
        z[4], z[5] = "hhhhhh", "hbbbbh"
        z[6] = ".bbbb."
    mal(b, x, y - 1, z, KINDF)
    b.rechteck(x - 5, y, 11, 1, (240, 60, 90))          # Skier
    b.setze(x + 6, y - 1, (240, 60, 90))
    if faehrt:                                          # Stöcke
        b.linie(x + 3, y - 4, x + 5 + (f // 6) % 2, y - 1, (70, 70, 120))


def extra(bild, f, leer):
    w = weg(f)
    # die Tannen kommen von rechts und springen über das Kind
    if f < SCHIEBT:
        for n, t in enumerate(TREFFER):
            x = KX + TEMPO * t - w
            if not -6 < x < 70:
                continue
            if x > KX + 24 or f > HALT and x < KX - 24:
                mal(bild, x, 13, STEHT, TF)
                if x < KX + 34:                         # sie sieht das Kind kommen
                    ausruf(bild, round(x) + 5, 0, (230, 40, 60))
            else:
                p = min(1, max(0, (KX + 24 - x) / 48))
                y = 13 - 9.6 * math.sin(math.pi * p)
                mal(bild, x, y, TANNE, TF)
    # das Kind
    kx = KX + 24 * weich(f, HALT, SCHIEBT)
    blind = weich(f, RUTSCHT, BLIND) - weich(f, SCHIEBT, SCHIEBT + 6)
    froh = f >= JUBELT
    h = huepft(f, 2, 8) if froh else (1 if f < HALT and (f // 5) % 4 == 0 else 0)
    kind(bild, kx, 13 - h, f, blind, froh, faehrt=f < HALT + 6)
    if BLIND - 4 <= f < BLIND + 10:
        ausruf(bild, KX + 6, 1, (230, 40, 60))
    if f < HALT:
        fahrtwind(bild, f, round(kx) - 6, 7, 3, 6, (255, 255, 255))
    elif f < SCHIEBT:                                   # Schnee stiebt beim Bremsen
        for k in range(8):
            u = (f + 3 * k) % 9
            bild.setze(round(kx) + 7 + u * 0.7, 13 - u * 0.8 + k % 3, SCHNEE)
    # die Tannen hüpfen müde herbei und plumpsen in den Schnee
    if f >= SCHIEBT:
        for n in range(3):
            zx = (30, 18, 6)[n]
            t = PLUMPS + 5 * n
            x = zx - 40 + 40 * weich(f, SCHIEBT + 3 * n, t)
            if f < t:
                mal(bild, x, 13 - huepft(f + 4 * n, 3, 7), TANNE, TF)
            else:                                       # umgefallen, die Zunge hängt heraus
                mal(bild, zx, 13, MUEDE, TF)
                if f < t + 30:
                    tropfen(bild, f + 3 * n, zx + 1, 5, (40, 90, 230))
    if froh:
        herzen(bild, f, JUBELT, ((54, 4),), farbe=(240, 40, 100))
        if f < JUBELT + 16:
            funkeln(bild, f, 45, 5, (255, 255, 200), 7)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
