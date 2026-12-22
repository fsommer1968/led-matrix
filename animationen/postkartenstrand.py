"""Der Pinguin findet im Schnee eine große Postkarte mit Palme und Sonne, neugierig springt er hinein und legt sich in den Sand. Doch er wird immer röter, da springt er dampfend wieder heraus und bäuchlings in den Schnee."""
import math

from basis import mischen
from szene import eff, szene
from _buehne import draussen, scheibe, weich
from _figurinen import PINGU, PINGUF, bogen
from _form import mal
from _raffen import gerafft
from _stell import zu

NAME = "postkartenstrand"
TITEL = "Der Postkartenstrand"
MODELL = "Opus 5.6"

NACHT = (22, 34, 112)
KX, KO, KB, KH = 27, 0, 34, 14                          # die Karte: linke Kante, oben, Breite, Höhe
RAND, HIMMEL, MEER, SAND = (255, 255, 255), (90, 205, 255), (20, 130, 230), (255, 220, 120)
STAMM, BLATT = (170, 100, 50), (40, 180, 80)
LIEGT = ["......kkkk..", "kkkkkkkwkkoo", "wwwwwwwwwkk.", "..oo..oo...."]
BAUCH = ["......kkkk..", ".kkkkkkkkkk.", "okkkkkkkwkoo", "..wwwwwwww.."]
FINDET, SPRINGT, DRIN, LIEGT_T, ROT, HOPP, SCHNEE_T, ENDE = 34, 58, 74, 88, 104, 168, 184, 250


def hinten(bild, f, leer):
    draussen(bild, leer, NACHT)
    for b in (bild, leer):
        b.setze(5, 3, (170, 180, 235))
        b.setze(18, 1, (170, 180, 235))


def karte(bild, f):
    bild.rechteck(KX, KO, KB, KH, RAND)
    bild.rechteck(KX + 1, KO + 1, KB - 2, 7, HIMMEL)
    bild.rechteck(KX + 1, KO + 8, KB - 2, 2, MEER)
    bild.rechteck(KX + 1, KO + 10, KB - 2, 3, SAND)
    lacht = DRIN < f < HOPP
    scheibe(bild, 53, 4, 2.6 if lacht and (f // 10) % 2 else 2.2, (255, 225, 60))
    # die Palme wiegt sich im Wind
    for y in range(5, 11):
        bild.rechteck(34 - (1 if y > 8 else 0), y, 2, 1, STAMM)
    wiegt = round(0.6 * math.sin(f * 0.12))
    for dx, dy in ((-4, 1), (-3, 0), (-2, 0), (-1, 0), (0, 0), (1, 0), (2, 0), (3, 0), (4, 1), (-5, 2), (5, 2), (-2, -1), (3, -1), (-3, 1), (3, 1)):
        bild.setze(35 + dx + wiegt, 4 + dy, BLATT)


def farben(rot):
    """Je länger er in der Sonne liegt, desto röter wird er."""
    return {"k": mischen(PINGUF["k"], (170, 30, 50), rot), "w": mischen(PINGUF["w"], (255, 80, 80), rot), "o": PINGUF["o"]}


def extra(bild, f, leer):
    karte(bild, f)
    rot = weich(f, ROT, HOPP - 14) * (1 - weich(f, SCHNEE_T + 4, SCHNEE_T + 34))
    pf = farben(round(rot * 5) / 5)
    z = list(PINGU)
    if zu(f, 47, 12):
        z[2] = ".kwwwoo"
    if f < SPRINGT:                                     # kommt gewatschelt und staunt
        x = -6 + 22 * weich(f, 2, FINDET)
        if f < FINDET and (f // 4) % 2:
            z[-1] = "..oo.oo"
        mal(bild, x, 13, z, pf)
    elif f < DRIN:                                      # hopp, hinein ins Bild
        x, y = bogen((f - SPRINGT) / (DRIN - SPRINGT), 16, 13, 43, 11, 3)
        mal(bild, x, y, z, pf)
    elif f < LIEGT_T:
        mal(bild, 43, 11, z, pf)
    elif f < HOPP - 6:                                  # liegt in der Sonne, die Augen zu
        mal(bild, 45, 12, LIEGT, pf)
        if f > ROT + 24:                                # Schweißtropfen
            u = (f % 14) // 4
            bild.setze(47 - u, 6 - u, (240, 250, 255))
            bild.setze(51 + u, 7 - u, (240, 250, 255))
    elif f < HOPP:                                      # springt erschrocken auf
        mal(bild, 43, 11 - 2 * math.sin((f - HOPP + 6) * math.pi / 6), PINGU, pf)
    elif f < SCHNEE_T:                                  # und in hohem Bogen hinaus in den Schnee
        p = (f - HOPP) / (SCHNEE_T - HOPP)
        x, y = bogen(p, 43, 11, 13, 13, 2)
        mal(bild, x, y, PINGU if p < 0.4 else BAUCH, pf, links=True)
    else:
        mal(bild, 13, 13, BAUCH, pf, links=True)
        if f < SCHNEE_T + 34:                           # es zischt und dampft
            for k in range(5):
                u = (f + 5 * k) % 20
                bild.rechteck(6 + 3 * k + round(math.sin(u * 0.5)), 9 - u // 3, 2, 1, (235, 240, 255) if u < 12 else (150, 160, 215))
        for s in (-1, 1):                               # der Schnee spritzt
            u = f - SCHNEE_T
            if u < 8:
                for k in range(3):
                    bild.setze(13 + s * (6 + u // 2 + 2 * k), 12 - u // 2 + k, (255, 255, 255))


bilder = gerafft(szene("kammer", [], [eff("frage", FINDET, 20, 12, 0), eff("ausruf", HOPP - 6, 14, 24, 0), eff("herz", SCHNEE_T + 36, 24, 13, 5)], ende=ENDE, hinten=hinten, extra=extra), 236)
