"""Das Kind schießt im Tal eine Rakete über den linken Berg, und über dem Berg gegenüber platzt sofort eine genau gleiche, als spiele das Echo mit. Bei der letzten antwortet das Echo mit einer doppelt so großen."""
import math

from szene import blume, eff, gestalt, szene
from basis import WEISS, mischen

NAME = "echorakete"
TITEL = "Das Feuerwerksecho"
MODELL = "Opus 5.5"

HIMMEL, BERG, GIPFEL, TAL = (4, 6, 30), (45, 50, 105), (220, 230, 250), (190, 205, 235)
KX = 29                                             # linke Kante des Kindes
KIND, KF = gestalt("kind_rot", "steht")
JUBEL, _ = gestalt("kind_rot", "jubelt")
# (Knall links, Farbe); das Echo rechts folgt ECHO Bilder später, gespiegelt
SCHUESSE = ((30, (255, 0, 160)), (80, (0, 200, 255)), (130, (255, 200, 0)), (180, (0, 230, 80)))
ECHO, LX, RX, KY = 7, 11, 52, 3
STEIGT = 14                                         # so lange steigt die Rakete
BUNT = ((255, 0, 0), (255, 200, 0), (0, 230, 80), (0, 200, 255), (190, 90, 255), (255, 0, 160))


def berg(b, mitte, breit):
    for y in range(5, 13):
        w = (y - 4) * breit // 8
        b.rechteck(mitte - w, y, 2 * w + 1, 1, BERG)
        if y < 7:
            b.rechteck(mitte - w, y, 2 * w + 1, 1, GIPFEL)


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, HIMMEL)
        berg(b, LX, 12)
        berg(b, RX, 12)
        b.rechteck(0, 13, 64, 3, TAL)
        for sx, sy in ((30, 1), (24, 6), (38, 4)):
            b.setze(sx, sy, (150, 150, 190))


def riesig(bild, f, t):
    """Die Antwort des Echos: ein doppelt so großer, bunter Ring."""
    u = f - t
    if not 0 <= u < 40:
        return
    hell = 1 if u < 24 else 0.5 if u < 33 else 0.25
    r = min(8, 1 + u * 0.45)
    for k in range(20):
        w = k * math.pi / 10
        bild.setze(RX + r * math.cos(w), 6 + r * 0.75 * math.sin(w), mischen((0, 0, 0), BUNT[k % 6], hell))
    if u > 5:
        for k in range(10):
            w = k * math.pi / 5 + 0.3
            bild.setze(RX + r * 0.5 * math.cos(w), 6 + r * 0.38 * math.sin(w), mischen((0, 0, 0), WEISS, hell * 0.8))


def extra(bild, f, leer):
    for i, (t, farbe) in enumerate(SCHUESSE):
        u = f - (t - STEIGT)
        if 0 <= u < STEIGT:                         # Leuchtspur vom Kind zum linken Berg
            p = u / STEIGT
            x, y = KX + 1 + (LX - KX - 1) * p, 11 + (KY - 11) * p
            bild.setze(x, y, (255, 220, 150))
            bild.setze(x + 1, y + 1, (120, 60, 0))
        blume(bild, f, t, LX, KY, farbe, 4)
        if i < len(SCHUESSE) - 1:
            blume(bild, f, t + ECHO, RX, KY, farbe, 4)
        else:
            riesig(bild, f, t + ECHO)
    # das Kind schaut erst zum eigenen Knall, dann zum Echo hinüber
    letzte = SCHUESSE[-1][0] + ECHO
    if f >= letzte + 6 and (f // 6) % 2:
        bild.figur(KX, 5, JUBEL, KF)
    else:
        rechts = any(t + ECHO <= f < t + 40 for t, _ in SCHUESSE) or f >= letzte
        bild.figur(KX, 5, KIND, KF, spiegeln=not rechts)


bilder = szene("kammer", [],
    [eff("frage", 44, 18, KX + 3, 0), eff("ausruf", 190, 14, KX + 3, 0), eff("herz", 214, 22, KX + 3, 0)],
    ende=240, hinten=hinten, extra=extra)
