"""Hinter der hohen Hecke knallt das Silvesterfeuerwerk, und die beiden Kinder sehen nichts davon, bis das kleine dem großen auf die Schultern klettert. Der Turm wackelt und kippt um in den Schnee, und ausgerechnet im Liegen sehen die beiden die allergrößte Rakete am besten."""
import math

from basis import Bild
from szene import blume, eff, gestalt, szene
from _winterbild import winterhimmel
from _pfad import pfad

NAME = "kinderturm"
TITEL = "Der Kinderturm"
MODELL = "Opus 5.5"

HECKE, BLATT, SCHNEEKAPPE = (0, 70, 30), (0, 110, 45), (215, 225, 250)
GX, FUSS = 14, 17                                   # linke Kante und Mitte des großen Kindes (Körper 16–18)
GROSS = gestalt("kind_rot")
KF = {"m": (255, 0, 160), "h": (214, 173, 143), "a": (50, 25, 10), "j": (150, 0, 255), "k": (255, 0, 160)}
KLEIN = ([".m.", "mmm", "hha", "jjj", "jjj", "k.k"], KF)
KLEIN_JUBEL = (["h.m.h", "jmmmj", ".hha.", ".jjj.", ".jjj."], KF)
KLEIN_LIEGT = ([".mhjjk", "mmhjj.", ".majjk"], KF)
HOCH, OBEN, WACKELT, KIPPT, LIEGT = 60, 76, 96, 116, 126
STEIGT, KNALL = 140, 162
KLETTERN = [(HOCH, 9, 8), (68, 12, 3), (OBEN, 16, 1)]


class Puffer(Bild):
    """Sammelt Punkte statt zu malen, damit der ganze Turm schräg gestellt werden kann."""
    def __init__(self):
        self.punkte = {}

    def setze(self, x, y, farbe):
        self.punkte[(round(x), round(y))] = farbe


def hecke(b):
    b.rechteck(26, 5, 22, 9, HECKE)
    for x in range(26, 48):
        if x % 4 == 1:
            b.setze(x, 4, HECKE)
        if x % 3 == 0:
            b.setze(x, 7 + x % 5, BLATT)
    for x in range(26, 48, 2):
        b.setze(x, 5 - (x % 4 == 1), SCHNEEKAPPE)


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=True, boden=13)


def turm(f):
    """Großes Kind mit dem kleinen auf den Schultern, als Punkte."""
    p = Puffer()
    p.figur(GX, 6, *GROSS)
    if (f // 6) % 2 and f < WACKELT + 8:               # das kleine jubelt: endlich sieht es das Feuerwerk
        p.figur(GX + 1, 1, *KLEIN_JUBEL)
    else:
        p.figur(GX + 2, 1, KLEIN[0][:5], KF)
    for x in (GX + 1, GX + 5):                      # die Beine baumeln links und rechts vom Kopf
        p.setze(x, 6, KF["j"])
        p.setze(x, 7, KF["k"])
    return p.punkte


def extra(bild, f, leer):
    # kleines Feuerwerk hinter der Hecke: man sieht nur, was über sie hinausragt
    for t, x, farbe in ((14, 36, (0, 200, 255)), (34, 42, (255, 0, 160)), (52, 31, (255, 220, 0)), (82, 38, (120, 255, 80)),
                        (98, 33, (255, 0, 160)), (112, 43, (0, 200, 255)), (200, 40, (255, 0, 160)), (220, 32, (120, 255, 80))):
        blume(bild, f, t, x, 5, farbe, 4)
    u = f - STEIGT                                      # die allergrößte Rakete steigt hoch über die Hecke
    if 0 <= u < KNALL - STEIGT:
        y = 12 - u * 9 // (KNALL - STEIGT)
        bild.setze(36, y, (255, 230, 150))
        bild.setze(36, y + 1, (255, 90, 0))
    for k, (dx, dy, farbe, r) in enumerate(((0, 0, (255, 255, 230), 8), (-9, 1, (255, 40, 20), 5), (9, 0, (0, 200, 255), 5))):
        blume(bild, f, KNALL + k * 4, 36 + dx, 3 + dy, farbe, r)
    u = f - KNALL - 12
    if 0 <= u < 50:                                     # goldener Funkenregen
        for k in range(8):
            v = u - k * 2
            if v >= 0 and 2 + v // 4 < 12:
                bild.setze(29 + k * 2, 2 + v // 4 + k % 2, (255, 190, 40) if (v // 2 + k) % 3 else (255, 255, 200))
    hecke(bild)
    if f < HOCH:                                        # nebeneinander; das kleine hüpft vergeblich
        bild.figur(GX, 6, *GROSS)
        hops = round(3 * math.sin(math.pi * ((f - 18) % 20) / 10)) if 18 <= f < 58 and (f - 18) % 20 < 10 else 0
        bild.figur(9, 8 - hops, *KLEIN)
    elif f < OBEN:                                      # klettert hinauf
        bild.figur(GX, 6, *GROSS)
        x, y = pfad(f, KLETTERN)
        bild.figur(round(x), round(y), *(KLEIN[0][:5], KF))
        if f < 68:
            bild.setze(round(x) + 1, round(y) + 5, KF["k"])
    elif f < LIEGT:                                     # oben: wackelt immer mehr und kippt nach hinten
        if f < WACKELT:
            w = 0
        elif f < KIPPT:                                 # schwankt immer stärker hin und her
            w = 0.12 * (f - WACKELT) / (KIPPT - WACKELT) * math.sin((f - WACKELT) / 2.5)
        else:                                           # kippt um die Füße des großen Kindes nach hinten
            w = 0.1 + 1.45 * ((f - KIPPT) / (LIEGT - KIPPT)) ** 1.5
        for (x, y), farbe in turm(f).items():
            dx, dy = x - FUSS, 13 - y
            bild.setze(FUSS + dx * math.cos(w) - dy * math.sin(w), 13 - dx * math.sin(w) - dy * math.cos(w), farbe)
    else:                                               # liegen im Schnee und schauen nach oben
        zeilen, farben = gestalt("kind_rot", liegend=True)
        bild.figur(FUSS - 7, 14 - len(zeilen), zeilen, farben, spiegeln=True)
        bild.figur(FUSS - 16, 11, *KLEIN_LIEGT)
        if f >= KNALL + 8 and (f // 6) % 2:             # strampeln vor Freude
            bild.setze(FUSS, 10, GROSS[1]["k"])
            bild.setze(FUSS - 11, 10, KF["k"])


bilder = szene("kammer", [],
    [eff("frage", 50, 14, 10, 1), eff("stern", LIEGT, 12, 9, 7), eff("herz", KNALL + 20, 40, 12, 6)],
    ende=240, hinten=hinten, extra=extra)
