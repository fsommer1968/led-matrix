"""Mitten im Schnee steht ein roter Hügel, und oben darauf liegt ein dicker weißer Ball. Die Maus klettert hinauf und macht es sich auf dem Ball gemütlich, da wackelt der ganze Hügel und hebt sich in die Höhe. Darunter schauen zwei Augen heraus, eine rote Nase und ein weißer Bart, denn der Hügel ist die Mütze vom Weihnachtsmann."""
from szene import szene
from _beiwerk import ausruf
from _gestalten import huepft, maus
from _krimskrams import wegpunkt
from _raffen import gerafft
from _setzkasten import SCHATTEN, SCHNEE, herzchen, nacht

NAME = "bommel_huegel"
TITEL = "Der weiße Ball auf dem roten Hügel"
MODELL = "Opus 5.6"

ROT, ROT_D, HAUT, NASE, WEISS = (226, 34, 48), (160, 20, 50), (250, 206, 172), (255, 104, 96), (255, 255, 255)
CX = 30
KLETTERT, OBEN, WACKELT, HOCH, AUGEN, LACHT, ENDE = 26, 66, 100, 126, 150, 186, 262
HALB = (5, 8, 11, 13, 14)                               # halbe Breite der Mütze je Zeile
GESICHT = ["..hhhheehhhhhhhhheehhhh..", "..hhhheehhhnnnhhheehhhh..", ".whrrhhhhhnnnnnhhhhhrrhw.", "wwwwwwwwwwwwwwwwwwwwwwwww", "wwwwwwwsswwwwwwwsswwwwwww"]


def hinten(bild, f, leer):
    nacht(bild, leer, ((4, 3), (14, 1), (48, 2), (58, 5), (61, 1)))


def extra(bild, f, leer):
    hub = round(wegpunkt(f, ((HOCH, 0), (HOCH + 20, 5))))
    dx = (1 if (f // 3) % 2 else -1) if WACKELT <= f < WACKELT + 8 or WACKELT + 14 <= f < HOCH + 16 else 0
    x = CX + dx
    # die Mütze: erst ein Hügel im Schnee, dann hebt sie sich
    bild.rechteck(x - 2, 5 - hub, 5, 4, WEISS)
    bild.rechteck(x - 3, 6 - hub, 7, 2, WEISS)          # der runde Bommel
    bild.rechteck(x - 2, 8 - hub, 5, 1, (206, 214, 244))
    for k, h in enumerate(HALB):
        bild.rechteck(x - h, 9 - hub + k, 2 * h + 1, 1, ROT)
        bild.rechteck(x + h - 1, 9 - hub + k, 2, 1, ROT_D)
    for r in range(2):                                  # der weiße Rand
        if 14 - hub + r < 14:
            bild.rechteck(x - 15, 14 - hub + r, 31, 1, WEISS)
    # darunter das Gesicht
    lacht = f >= LACHT
    for r, z in enumerate(GESICHT):
        y = 16 - hub + r
        if y > 15 or hub < 2:
            continue
        for k, c in enumerate(z):
            if c == ".":
                continue
            farbe = {"h": HAUT, "e": (24, 16, 44), "r": (255, 150, 140), "n": NASE, "w": WEISS, "s": (196, 206, 240)}[c]
            if c == "e" and ((f < AUGEN or f % 50 in (4, 5, 6) or lacht and (f // 9) % 2) and r == 0):
                farbe = HAUT
            bild.setze(x - 12 + k, y, farbe)
    if hub == 5 and lacht:
        bild.rechteck(x - 2, 14, 5, 1, (190, 40, 70))
    # die Maus
    if f < HOCH:
        mx = wegpunkt(f, ((0, -5), (KLETTERT, 12), (OBEN, CX), (ENDE, CX)))
        stufen = ((12, 13), (14, 12), (16, 11), (18, 10), (21, 9), (24, 8), (99, 4))    # Füße immer auf dem Hang
        y = next(b for a, b in stufen if mx <= a)
        maus(bild, mx + dx, min(13, y), f, schal=(90, 210, 255), zu_=OBEN + 20 <= f < WACKELT)
    else:                                               # sie rutscht hinunter und staunt
        p = min(1, (f - HOCH) / 18)
        mx = CX + 25 * p
        y = 4 + 9 * p * p - 2 * (1 - p) * p * 2
        if f >= LACHT:
            y -= huepft(f, 2, 9)
        maus(bild, mx, y, f, links=p == 1, schal=(90, 210, 255))
    if HOCH + 26 <= f < LACHT - 4:
        ausruf(bild, 55, 2)
    if f >= LACHT + 6:
        herzchen(bild, 55, 1 + (f // 10) % 2)
    bild.rechteck(0, 14, x - 13 if hub else 64, 1, SCHNEE)
    bild.rechteck(0, 15, x - 13 if hub else 64, 1, SCHATTEN)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)
