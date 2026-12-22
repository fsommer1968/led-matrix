"""Die Maus findet im Schnee zwei riesige rote Stiefel und steigt hinein, mit dem ersten Schritt steht sie in der Wüste, mit dem zweiten mitten im Meer und mit dem dritten auf dem Mond. Erschrocken springt sie zurück, da stehen zwei gewaltige Beine in Ringelsocken und warten auf ihre Stiefel."""
import math

from szene import szene
from _beiwerk import ausruf, frage, herz
from _buehne import huepft, scheibe, weich
from _form import mal
from _gestalten import maus
from _raffen import gerafft
from _schwenk import Blick
from _stell import zu

NAME = "siebenmeilenstiefel"
TITEL = "Die Siebenmeilenstiefel"
MODELL = "Opus 5.6"

ROT, ROT_D, SOHLE, PELZ, MEER = (232, 44, 60), (160, 26, 50), (90, 50, 40), (255, 250, 240), (30, 110, 220)
STIEFEL = ["wwwwww..", "wwwwww..", ".rrrr...", ".rrrr...", ".drrrr..", ".drrrrrr", ".ddrrrrr", ".ssssss."]
SF = {"w": PELZ, "r": ROT, "d": ROT_D, "s": SOHLE}
WEITE = 100                                             # so weit liegen die Orte auseinander
START = 30
FINDET, REIN, S1, S2, S3, HUI, HEIM, BEINE, HER, AN, ENDE = 22, 38, 60, 88, 116, 146, 168, 180, 200, 216, 254
SPRUNG = 14


def ort(f):
    """Stiefel auf der Bühne: (x, Höhe über dem Boden)."""
    x, y = START, 0
    for k, t in enumerate((S1, S2, S3)):
        p = min(1, max(0, (f - t) / SPRUNG))
        x += WEITE * p
        y += 2.4 * math.sin(math.pi * p)
    p = min(1, max(0, (f - HUI) / (HEIM - HUI)))
    x -= 3 * WEITE * p * p * (3 - 2 * p)
    y += 2.4 * math.sin(math.pi * p) ** 0.5
    return x, round(y)


def buehne(b):
    """Vier Orte nebeneinander: Schnee, Wüste, Meer, Mond – jeder breiter als das Bild."""
    b.rechteck(-18, 0, 100, 13, (20, 30, 104))
    b.rechteck(-18, 13, 100, 1, (230, 238, 255))
    b.rechteck(-18, 14, 100, 2, (130, 148, 208))
    for k in range(9):                                  # eine Tanne
        b.rechteck(8 - k // 2, 4 + k, 2 * (k // 2) + 1, 1, (240, 246, 255) if k < 2 else (0, 130, 76))
    b.rechteck(82, 0, 100, 12, (110, 190, 250))         # Wüste
    b.rechteck(82, 12, 100, 1, (255, 224, 130))
    b.rechteck(82, 13, 100, 3, (240, 190, 90))
    scheibe(b, 109, 3, 2.6, (255, 240, 120))
    for x, y, br, h in ((153, 3, 3, 9), (150, 5, 1, 3), (150, 8, 3, 1), (156, 7, 3, 1), (158, 4, 1, 3)):
        b.rechteck(x, y, br, h, (40, 160, 80))
    b.rechteck(182, 0, 100, 12, (150, 215, 255))        # Meer
    b.rechteck(182, 12, 100, 4, MEER)
    for x in range(184, 282, 8):
        b.rechteck(x, 12, 3, 1, (150, 215, 255))
    b.rechteck(282, 0, 110, 12, (8, 8, 36))             # Mond
    b.rechteck(282, 12, 110, 1, (232, 230, 214))
    b.rechteck(282, 13, 110, 3, (170, 168, 160))
    for x, w in ((303, 6), (346, 7), (372, 5)):
        b.rechteck(x, 13, w, 1, (110, 108, 112))
    for x, y in ((304, 3), (310, 8), (344, 9), (360, 2), (341, 1)):
        b.setze(x, y, (255, 255, 230))
    scheibe(b, 354, 5, 3, (60, 140, 250))               # die ferne Erde
    b.rechteck(352, 3, 3, 2, (70, 200, 110))
    b.rechteck(354, 6, 2, 1, (70, 200, 110))


def fisch(b, f, x, y):
    mal(b, x, y, ["..ooo..o", ".okoooo.", "ooooooo.", "..ooo..o"] if not zu(f, 20, 5) else ["..ooo..o", ".ooooo..", "ooooooo.", "..ooo..o"], {"o": (255, 140, 50), "k": (20, 14, 40)})


def hinten(bild, f, leer):
    x, hoch = ort(f)
    cam = x - START
    b = Blick(bild, cam)
    buehne(b)
    buehne(Blick(leer, 0))
    if S2 + 10 <= f < HUI + 8:                          # im Meer schaut ein Fisch zu
        fisch(b, f, 252, 12 - round(1.5 * math.sin((f - S2) * 0.2)))
        b.rechteck(246, 13, 12, 3, MEER)
    grund = 12 if f >= S1 and f < HEIM - 4 else 13
    if S2 + SPRUNG <= f < S3:                           # im Wasser stehen sie tief
        grund = 14
    y = grund - hoch
    # die Stiefel, im Schnee zuerst halb versunken
    an = f >= AN
    if not an:
        drin = f >= REIN
        wackel = (f // 3) % 2 if REIN <= f < REIN + 12 else 0
        geht = any(0 <= f - t < SPRUNG for t in (S1, S2, S3)) or HUI <= f < HEIM
        for s in (-1, 1):
            mal(b, x + 5 * s + wackel, y - (1 if geht and (f // 3 + (s > 0)) % 2 else 0), STIEFEL, SF)
        if drin and f < HER:                            # oben schaut die Maus heraus
            kopf = [".aa.aa.", ".abbba.", ".bkbkb.", "..bab..", "..bbb.."]
            if zu(f, 34, 4):
                kopf[2] = ".bbbbb."
            schreck = S1 + SPRUNG <= f < S1 + 26 or S2 + SPRUNG <= f < S2 + 26 or S3 + SPRUNG <= f < S3 + 26
            mal(b, x - 5, y - 7 - (1 if schreck and (f // 3) % 2 else 0), kopf, {"a": (255, 130, 165), "b": (196, 200, 226), "k": (16, 12, 30)})
        if S2 + SPRUNG <= f < S3:
            b.rechteck(round(x) - 12, 13, 25, 1, MEER)
            b.rechteck(round(x) - 12, 12, 2, 1, (240, 250, 255))
            b.rechteck(round(x) + 11, 12, 2, 1, (240, 250, 255))
    for t in (S1, S2, S3):
        if t + SPRUNG <= f < t + SPRUNG + 9:
            ausruf(bild, 38, 0, (255, 90, 60) if t < S3 else (255, 215, 0))
    if f < REIN:                                        # sie findet die Stiefel und klettert hinein
        if f < FINDET + 6:
            maus(b, 72 - 28 * weich(f, 4, FINDET), 13 - (f // 3) % 2 if f < FINDET else 13, f, links=True)
            if f >= FINDET - 4:
                frage(b, 45, 3)
        else:
            p = (f - FINDET - 6) / (REIN - FINDET - 6)
            maus(b, 44 - 19 * p, 13 - 6 * p - 6 * math.sin(math.pi * p) * 0.6, f, links=True)
    # die gewaltigen Beine in Ringelsocken
    if f >= BEINE:
        unten = round(13 * weich(f, BEINE, BEINE + 12)) if f < HER else 13
        cx = 50 if f < HER else 50 - 20 * weich(f, HER, AN - 4)
        hebt = f < AN and f >= HER
        for s in (-1, 1):
            h = unten
            if hebt:                                    # über die Stiefel gehoben und hinein
                p = weich(f, HER, AN)
                h = round(13 - 9 * math.sin(math.pi * min(1, p * 1.15)) ** 0.7) if p < 0.87 else 13
            if an:
                h = 13 - (2 if ((f - AN) // 8 + (s > 0)) % 2 and f > AN + 12 else 0)
            for y in range(0, h - 1 if not an else h - 7):
                b.rechteck(round(cx) + 5 * s - 2, y, 4, 1, ((250, 250, 255), (70, 180, 110))[((h - y) // 2) % 2])
            if not an:
                b.rechteck(round(cx) + 5 * s - 2, h - 1, 7, 2, (70, 180, 110))
                b.rechteck(round(cx) + 5 * s + 3, h - 1, 2, 2, (250, 250, 255))
            else:
                mal(b, cx + 5 * s, h, STIEFEL, SF)
    if f >= HER:                                        # die Maus ist hinausgehüpft und schaut hinauf
        p = min(1, (f - HER) / 10)
        mx = 25 - 12 * p + 0
        my = 5 + 8 * p - 5 * math.sin(math.pi * p)
        maus(b, mx, min(13, my) - (huepft(f, 2, 8) if f > AN + 14 else 0), f, zu_=f > AN + 14 and (f // 9) % 2 == 1)
        if f > AN + 14:
            herz(b, 12, 3 - (f // 10) % 2)
    if BEINE + 4 <= f < HER:
        ausruf(b, 38, 1)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten), 226)
