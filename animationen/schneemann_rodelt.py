"""Zwei Kinder heben ihren Schneemann auf den Schlitten und schieben ihn oben am Hang an, sodass er ganz allein hinuntersaust. Unterwegs verliert er seinen Kopf, doch unten kommt der Kopf samt Hut hinterhergerollt und hüpft mit einem Satz wieder obenauf."""
import math

from szene import P, R, L, eff, fig, gestalt, szene
from _winterbild import winterhimmel

NAME = "schneemann_rodelt"
TITEL = "Kopf hinterher"
MODELL = "Opus 5.5"

OBEN, KANTE, FUSS = 10, 32, 47                      # Hügel: Höhe der Kuppe, Beginn und Ende des Hangs
SCHNEE, RAND = (200, 215, 240), (240, 245, 255)
FARBEN = {"w": (255, 255, 255), "k": (70, 70, 85), "o": (255, 150, 0)}
KOPF = [".kkk.", "kkkkk", ".wwk.", ".wwwo"]           # Hut und Kopf, Blick nach rechts
BAUCH = ["wwwww", "wwkww", "wwwww"]
SITZ, KUFE = (200, 0, 10), (255, 170, 0)
HEBT, SITZT, SCHUB, LOS, UNTEN, STEHT = 24, 48, 64, 80, 104, 118
DA, AUF, OBENAUF = 138, 144, 158                    # Kopf: liegt still, springt, sitzt wieder
KOPF_ENDE = 46                                      # Mitte des Kopfs, wo er liegen bleibt


def boden(x):
    if x <= KANTE:
        return OBEN
    if x >= FUSS:
        return 13
    return OBEN + round(3 * (x - KANTE) / (FUSS - KANTE))


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=True, boden=13)
        for x in range(FUSS):
            y = boden(x)
            b.rechteck(x, y, 1, 16 - y, SCHNEE)
            b.setze(x, y, RAND)


def schlitten_x(f):
    """Linke Kante des Schlittens."""
    if f < SCHUB:
        return 21
    if f < LOS:
        return 21 + 3 * (f - SCHUB) / (LOS - SCHUB)
    if f < UNTEN:
        p = (f - LOS) / (UNTEN - LOS)
        return 24 + 19 * p * p
    q = min(1, (f - UNTEN) / (STEHT - UNTEN))
    return 43 + 9 * (1 - (1 - q) ** 2)


ABWURF = next(f for f in range(LOS, UNTEN) if schlitten_x(f) + 4 > KANTE + 1)   # über der Kante fliegt der Kopf ab
ROLLT = ABWURF + 10                                 # Kopf landet auf dem Hang


def bauch_unten(sx):
    """Unterste Zeile des Schneemanns auf dem Schlitten."""
    return min(boden(sx + c) for c in range(2, 7)) - 3


def schlitten(bild, sx):
    """Schlitten, jede Spalte folgt dem Boden."""
    for c in range(10):
        x, y = sx + c, boden(sx + c) - 1
        if c < 9:
            bild.setze(x, y, KUFE)
        if c < 8:
            bild.setze(x, y - 1, SITZ)
        if c == 9:
            bild.rechteck(x, y - 2, 1, 2, KUFE)


def drehe(zeilen, k):
    """k Vierteldrehungen im Uhrzeigersinn."""
    for _ in range(k % 4):
        zeilen = ["".join(z[x] for z in reversed(zeilen)) for x in range(len(zeilen[0]))]
    return zeilen


def kopf_bahn(f, sx_abwurf, y_abwurf):
    """Mitte und untere Zeile des Kopfs sowie die Drehung."""
    landet_x = sx_abwurf + 7
    if f < ROLLT:                                       # bleibt zurück und plumpst auf den Hang
        p = (f - ABWURF) / (ROLLT - ABWURF)
        x = sx_abwurf + 4 + 3 * p
        return x, y_abwurf + (boden(landet_x) - 1 - y_abwurf) * p - 3 * math.sin(math.pi * p), 0
    if f < DA:                                          # rollt hinterher, immer langsamer
        p = (f - ROLLT) / (DA - ROLLT)
        x = landet_x + (KOPF_ENDE - landet_x) * (1 - (1 - p) ** 2)
        return x, boden(round(x)) - 1, round(4 * (x - landet_x) / (KOPF_ENDE - landet_x))
    if f < AUF:
        return KOPF_ENDE, 12, 0
    sx = round(schlitten_x(STEHT))
    ziel = bauch_unten(sx) - len(BAUCH)                 # untere Zeile des Kopfs auf dem Bauch
    p = min(1, (f - AUF) / (OBENAUF - AUF))
    x = KOPF_ENDE + (sx + 4 - KOPF_ENDE) * p
    return x, 12 + (ziel - 12) * p - 7 * math.sin(math.pi * p), 0


def kind(bild, name, x, haltung):
    bild.figur(x, 2, *gestalt(name, haltung))


def extra(bild, f, leer):
    sx = round(schlitten_x(f))
    # Kinder: heben, schieben, schauen, jubeln
    if f < HEBT:
        rot, haltung = 8, "steht"
    elif f < SITZT:
        rot, haltung = 8 + round(7 * (f - HEBT) / (SITZT - HEBT)), "jubelt"
    elif f < LOS:
        rot, haltung = sx - 6, "geht" if SCHUB <= f and (f // 4) % 2 else "steht"
    else:
        rot, haltung = 18, "steht"
    gelb = rot - 7
    if f >= OBENAUF + 4:
        kind(bild, "kind_gelb", gelb, "jubelt" if (f // 8) % 2 else "steht")
        kind(bild, "kind_rot", rot, "jubelt" if (f // 8) % 2 == 0 else "steht")
    else:
        kind(bild, "kind_gelb", gelb, haltung)
        kind(bild, "kind_rot", rot, haltung)
    # Schneemann: steht, wird gehoben, sitzt
    if f < HEBT:
        schlitten(bild, sx)
        bild.figur(15, 3, KOPF + BAUCH, FARBEN)
        return
    if f < SITZT:
        p = (f - HEBT) / (SITZT - HEBT)
        schlitten(bild, sx)
        bild.figur(round(15 + 8 * p), round(3 - 2 * p - 1.5 * math.sin(math.pi * p)), KOPF + BAUCH, FARBEN)
        return
    schlitten(bild, sx)
    oben = bauch_unten(sx) - len(BAUCH) + 1             # oberste Zeile des Bauchs
    if f < ABWURF:
        bild.figur(sx + 2, oben - len(KOPF), KOPF + BAUCH, FARBEN)
        return
    bild.figur(sx + 2, oben, BAUCH, FARBEN)
    if f >= OBENAUF:
        bild.figur(sx + 2, oben - len(KOPF), KOPF, FARBEN)
        return
    sxa = round(schlitten_x(ABWURF))
    x, y, k = kopf_bahn(f, sxa, bauch_unten(sxa) - len(BAUCH))
    zeilen = drehe(KOPF, k)
    bild.figur(round(x - len(zeilen[0]) / 2 + 0.5), round(y) - len(zeilen) + 1, zeilen, FARBEN)


bilder = szene("kammer", [],
    [eff("ausruf", ABWURF + 2, 14, 25, 0), eff("frage", STEHT + 2, 18, 56, 3), eff("stern", OBENAUF, 12, 52, 2),
     eff("stern", OBENAUF + 4, 12, 60, 4), eff("herz", OBENAUF + 14, 40, 56, 0)],
    ende=240, extra=extra, hinten=hinten)
