"""Der Nachthimmel ist ein großes dunkles Tuch, und die Maus zieht die lange Nadel hinein und wieder heraus, Stich für Stich, mit rotem, goldenem und blauem Garn, bis drei bunte Blumen darauf stehen. Um Mitternacht zupft sie einmal am Faden, und auf einmal funkeln und sprühen die gestickten Blumen wie ein richtiges Feuerwerk."""
import math

from szene import szene
from _buehne import NACHT, draussen, weich
from _gestalten import huepft, maus
from _raffen import gerafft
from _strahlen import strahlen

NAME = "nadelfeuerwerk"
TITEL = "Das gestickte Feuerwerk"
MODELL = "Opus 5.6"

BLUMEN = ((8, 6, (255, 70, 90), (255, 190, 200)), (27, 6, (255, 205, 60), (255, 246, 190)), (46, 6, (90, 160, 255), (210, 235, 255)))
STICH, ERSTE, JE, ZUPFT, SPRUEHT, ENDE = 5, 12, 50, 172, 182, 254
STICHE, NEBEN = 8, 12                                   # Stiche je Blume; so weit rechts davon steht die Maus
SILBER, HOLZ = (226, 236, 255), (240, 200, 150)


def stiche(b, k, n, farbe, hell):
    """Die ersten n Stiche einer Blume, jeder ein kurzer Faden von innen nach außen."""
    x, y = BLUMEN[k][:2]
    for j in range(n):
        w = -math.pi / 2 + j * math.pi / 4
        for q in (2, 3, 4):
            b.setze(x + round(q * 1.1 * math.cos(w)), y + round(q * 1.1 * math.sin(w)), hell if q == 4 else farbe)
    if n == STICHE:
        b.setze(x, y, hell)


def hinten(bild, f, leer):
    draussen(bild, leer, NACHT)
    for b in (bild, leer):                              # der Himmel hängt als Tuch an Wäscheklammern
        b.rechteck(0, 0, 64, 1, (60, 70, 130))
        for k, x in enumerate((1, 17, 36, 55)):
            b.rechteck(x, 0, 2, 2, ((255, 110, 120), (255, 220, 110), (120, 220, 140), (150, 180, 255))[k])


def garn(b, x, y, farbe):
    """Garnrolle in den Pfoten der Maus."""
    b.rechteck(x - 1, y, 3, 1, HOLZ)
    b.rechteck(x - 1, y + 1, 3, 2, farbe)
    b.rechteck(x - 1, y + 3, 3, 1, HOLZ)


def extra(bild, f, leer):
    k = min(2, max(0, (f - ERSTE) // JE))
    u = f - ERSTE - k * JE
    fertig = f >= ERSTE + 2 * JE + STICHE * STICH + 4
    funkelt = f >= SPRUEHT
    if funkelt:                                         # alle drei Blumen sprühen immer wieder auf
        for i, (x, y, c, h) in enumerate(BLUMEN):
            for t in (SPRUEHT + 6 * i, SPRUEHT + 6 * i + 32):
                strahlen(bild, f, t, x, y, (h, c), r=5, grund=NACHT, dauer=30)
    else:
        for i in range(k + 1):
            n = STICHE if i < k else min(STICHE, max(0, u // STICH))
            blinkt = f >= ZUPFT and (f // 2) % 2
            stiche(bild, i, n, (255, 255, 255) if blinkt else BLUMEN[i][2], BLUMEN[i][3])
    # die Maus steht rechts neben ihrer Blume und schaut hinauf
    mx = BLUMEN[k][0] + NEBEN
    farbe = BLUMEN[k][2]
    geht = k < 2 and u > STICHE * STICH
    if geht:
        mx += (BLUMEN[k + 1][0] - BLUMEN[k][0]) * weich(u, STICHE * STICH, JE - 1)
        farbe = BLUMEN[k + 1][2]
    zupft = ZUPFT - 6 <= f < SPRUEHT
    freut = f >= SPRUEHT + 4
    zieht = 2 if zupft and (f // 3) % 2 else 0
    maus(bild, mx + zieht, 13 - (huepft(f, 2, 8) if freut else 0), f, links=not geht, zu_=freut and (f // 8) % 2)
    px = round(mx) + (5 if geht else -5)
    if 0 <= u < STICHE * STICH and not fertig:          # die Nadel sticht ein und zieht den Faden nach
        x, y = BLUMEN[k][:2]
        j, p = u // STICH, (u % STICH) / (STICH - 1)
        w = -math.pi / 2 + j * math.pi / 4
        q = 1.5 + 3 * p
        nx, ny = x + q * 1.1 * math.cos(w), y + q * 1.1 * math.sin(w)
        lang = 5
        ex, ey = nx + lang, ny + lang * 0.55
        bild.linie(round(ex) + 1, round(ey), px, 10, farbe)
        bild.linie(round(nx), round(ny), round(ex), round(ey), SILBER)
        bild.setze(ex + 1, ey, SILBER)
    if not fertig:
        garn(bild, px, 10, farbe)
    elif not funkelt:                                   # nur noch der letzte Faden
        bild.linie(BLUMEN[2][0] + 4, 8, round(mx) - 4 + zieht, 11, BLUMEN[2][2])


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)
