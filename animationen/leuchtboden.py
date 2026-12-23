"""Auf der dunklen Tanzfläche leuchtet jede Platte auf, auf die jemand tritt, doch Maus und Hase hüpfen so schnell, dass es hinter ihnen gleich wieder finster ist. Da kriecht die Schnecke herein, und unter ihrer Spur bleibt eine Platte nach der anderen an, bis der ganze Boden bunt leuchtet, und alle tanzen."""
import math

from szene import szene
from _gestalten import huepft, maus
from _manege import note
from _raffen import gerafft
from _spielkiste import haeschen
from _schelme import schnecke

NAME = "leuchtboden"
TITEL = "Die Tanzfläche"
MODELL = "Opus 5.6"

SAAL, AUS, FUGE = (16, 12, 44), (46, 44, 84), (22, 20, 52)
FARBEN = ((230, 40, 90), (40, 110, 255), (0, 170, 90), (180, 60, 240), (0, 170, 200), (240, 60, 180), (90, 90, 255), (60, 190, 60))
BODEN = 11                                              # erste Zeile der Tanzfläche
HAENDEL = 12
KRIECHT, DRUEBEN, ALLE, ENDE = 74, 186, 194, 254
# Hüpfer: Platte, auf der sie jeweils landen (alle HAENDEL Bilder)
MAUSWEG, HASENWEG = (1, 2, 0, 2, 1, 0, 2, 1), (6, 5, 7, 5, 6, 7, 5, 7)


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, BODEN, SAAL)
        for k in range(8):
            b.rechteck(8 * k, BODEN, 8, 16 - BODEN, AUS)
            b.rechteck(8 * k + 7, BODEN, 1, 16 - BODEN, FUGE)


def huepfer(f, weg):
    """Ort eines Tänzers und die Platte unter ihm; liefert (x, Höhe, Platte oder None, Bilder seit der Landung)."""
    n, v = divmod(f, HAENDEL)
    a, e = weg[n % len(weg)], weg[(n + 1) % len(weg)]
    p = min(1, v / 8)
    x = 8 * (a + (e - a) * p) + 3.5
    return x, 3.2 * math.sin(math.pi * p), e if v >= 8 else a if v < 2 else None


def schneckenort(f):
    return -8 + 65 * min(1, max(0, (f - KRIECHT) / (DRUEBEN - KRIECHT)))


def extra(bild, f, leer):
    alle = f >= ALLE
    sx = schneckenort(f)
    mx, mh, mp = huepfer(f, MAUSWEG)
    hx, hh, hp = huepfer(f + 5, HASENWEG)
    if alle:                                            # jetzt tanzen sie auf der Stelle
        mh, hh = huepft(f, 2, 8), huepft(f + 4, 2, 8)
        mx, hx = 19.5, 44.5
    # leuchtende Platten
    for k in range(8):
        c = None
        if sx - 3 > 8 * k + 4 or alle:
            c = FARBEN[k]
            if alle and (f // 8 + k) % 2:
                c = tuple(min(255, v + 60) for v in c)
        elif k in (mp, hp) and not alle:
            c = FARBEN[k]
        if c:
            bild.rechteck(8 * k, BODEN, 7, 16 - BODEN, c)
    # die Discokugel
    bild.rechteck(31, 0, 2, 1, (90, 90, 130))           # sie hängt an der Decke
    for dy, halb in ((1, 1), (2, 2), (3, 2), (4, 1)):
        for x in range(32 - halb, 32 + halb):
            bild.setze(x, dy, (240, 246, 255) if (x + dy + f // 5) % 3 == 0 else (130, 140, 190))
    if alle:                                            # Lichtpunkte wandern
        for k in range(8):
            x = (k * 9 + f * 0.5) % 68 - 2
            if not 27 < x < 36:
                bild.setze(x, 1 + (k * 5) % 4, FARBEN[(k + f // 12) % 8])
    # die beiden Tänzer hinten auf der Fläche
    maus(bild, mx, 10 - mh, f, links=mx > 32, zu_=alle and (f // 8) % 2)
    haeschen(bild, hx, 10 - hh, f, froh=alle, versatz=9)
    # vorn kriecht die Schnecke
    if -7 < sx < 70:
        sy, s0 = 15 - (huepft(f, 1, 8) if alle else 0), round(sx - 5.5)
        bild.rechteck(s0 + 8, sy - 3, 3, 3, (255, 232, 180))
        schnecke(bild, sx, sy, f, haus=(255, 120, 60), streif=(255, 220, 130), leib=(255, 232, 180))
        bild.setze(s0 + 10, sy - 5, (255, 255, 255))    # helle Augen an den Fühlern, eins davon dunkel im Gesicht
        bild.setze(s0 + 8, sy - 5, (255, 255, 255))
        bild.setze(s0 + 8, sy - 4, (255, 232, 180))
        bild.setze(s0 + 9, sy - 3, (30, 20, 50))
    if alle:
        note(bild, 6, 2 - (f // 9) % 2, (255, 230, 100))
        note(bild, 57, 2 - (f // 9 + 1) % 2, (140, 230, 255))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)
