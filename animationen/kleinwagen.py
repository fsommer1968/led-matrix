"""Ein winziges rotes Auto fährt zum Silvesterfest vor, heraus klettert die Maus, dann der Hase, dann der dicke Bär und zuletzt sogar der große Elefant, alle mit Partyhütchen. Und das leere Auto trägt er zum Schluss auf seinem Rüssel."""
import math

from basis import Bild
from szene import eff, szene
from _buehne import draussen, huepft, weich
from _figurinen import hase
from _form import mal, strich
from _gestalten import baer, maus
from _raffen import gerafft
from _strahlen import strahlen

NAME = "kleinwagen"
TITEL = "Der Kleinwagen"
MODELL = "Opus 5.6"

NACHT = (16, 22, 84)
AUTO = ["...rrrrrrr...", "..rssrrssrr..", "..rssrrssrr..", "rrrrrrrrrrrrr", "yrrrrdrrrrrrr", ".kkk.....kkk."]
AF = {"r": (240, 40, 60), "s": (150, 215, 250), "y": (255, 235, 120), "d": (150, 20, 40), "k": (60, 60, 90)}
ELE = [".........bbbbbbbb...", ".bbbbb.bbbbbbbbbbbb.", "bbbbbbbbbbbbbbbbbbbb", "bkbbeeeebbbbbbbbbbbb", "bbbbeeeeebbbbbbbbbbb", "bbbbeeeeebbbbbbbbbbb", "bbbbeeeebbbbbbbbbbbb",
       ".zbbbeebbbbbbbbbbbbb", "zz.bbbbbbbbbbbbbbbb.", "...bbbb.bbbb..bbbbb.", "...bbb...bbb..bbbbb.", "...ddd...ddd..ddddd."]
HAUT, EF = (150, 170, 222), {"b": (150, 170, 222), "e": (200, 165, 220), "d": (104, 122, 184), "k": (15, 15, 40), "z": (255, 255, 245)}
AX, TUER = 7, 13                                        # Mitte des Autos, seine rechte Kante
DA = 24
# (steigt aus, ist an seinem Platz, Platz)
MAUS_, HASE_, BAER_, ELE_ = (34, 52, 61), (56, 74, 54), (80, 106, 44), (118, 160, 16)
HEBT, HOCH, ENDE = 172, 190, 254


class Rechts(Bild):
    """Zeichnet nur, was rechts von der Autotür liegt: So steigen die Tiere aus dem kleinen Auto."""

    def __init__(self, bild, grenze):
        self.px, self.grenze = bild.px, grenze

    def setze(self, x, y, farbe):
        if round(x) > self.grenze:
            super().setze(x, y, farbe)


def hinten(bild, f, leer):
    draussen(bild, leer, himmel=NACHT)


def huetchen(bild, x, y, farbe):
    """Partyhütchen, 3 breit und 3 hoch, unterste Zeile y."""
    x, y = round(x), round(y)
    bild.rechteck(x - 1, y, 3, 1, farbe)
    bild.rechteck(x, y - 1, 1, 1, farbe)
    bild.setze(x, y - 2, (255, 255, 255))


def geht(f, bahn):
    t0, t1, ziel = bahn
    return min(1, max(0, (f - t0) / (t1 - t0)))


def extra(bild, f, leer):
    froh = f >= HOCH
    # Feuerwerk über den Gästen
    for t, x, y, c in ((4, 59, 4, 0), (30, 58, 4, 1)):
        strahlen(bild, f, HOCH + t, x, y, (((255, 215, 70), (255, 80, 120)), ((120, 235, 255), (255, 215, 70)), ((255, 130, 220), (255, 240, 200)))[c], 4, NACHT, 24)
    b = Rechts(bild, TUER) if f < HEBT else bild
    # der Elefant kommt rückwärts heraus, zuletzt der Kopf
    if f >= ELE_[0]:
        p = geht(f, ELE_)
        p = 0.35 * weich(p, 0, 0.4) + 0.65 * weich(p, 0.55, 1)      # er steckt kurz fest
        ex = round(-8 + (ELE_[2] + 8) * p)
        ey = 2
        if p < 0.4 and f < ELE_[0] + 30:
            ex += (f // 2) % 2
        b.figur(ex, ey, ELE, EF)
        x0, y0 = ex, ey + 5
        if f < HEBT:
            strich(b, [(x0 - 1, y0), (x0 - 2, y0 + 3)], HAUT, 2)
        huetchen(b, ex + 3, 2, (255, 215, 60))
    if f >= BAER_[0]:
        p = geht(f, BAER_)
        x = 5 + (BAER_[2] - 5) * p
        hoch = (f // 4) % 2 if p < 1 else huepft(f, 1, 9) if froh else 0
        baer(b, x, 13 - hoch, f, froh=froh)
        huetchen(b, x, 2 - hoch, (240, 60, 90))
    if f >= HASE_[0]:
        p = geht(f, HASE_)
        x = 8 + (HASE_[2] - 8) * p
        hoch = huepft(f, 2, 6) if p < 1 else huepft(f + 4, 2, 8) if froh else 0
        hase(b, x, 13 - hoch, f, froh=froh)
        huetchen(b, x, 6 - hoch, (90, 210, 255))
    if f >= MAUS_[0]:
        p = geht(f, MAUS_)
        x = 9 + (MAUS_[2] - 9) * p
        hoch = (f // 3) % 2 if p < 1 else huepft(f, 2, 7) if froh else 0
        maus(b, x, 13 - hoch, f, p >= 1)
        huetchen(b, x - (0 if p >= 1 else 1), 8 - hoch, (130, 240, 130))
    # das Auto
    p = weich(f, 0, DA)
    x, y = AX - 24 * (1 - p), 13
    wackelt = any(t[0] - 5 <= f < t[0] + (t[1] - t[0]) * 0.7 for t in (MAUS_, HASE_, BAER_, ELE_)) and (f // 2) % 2
    if f < HEBT:
        mal(bild, x, y - (1 if wackelt else 0) - ((f // 4) % 2 if p < 1 else 0), AUTO, AF, False)
        if p < 1:
            for k in range(2):
                bild.rechteck(round(x) - 9 - 3 * k - f % 3, 12 - k, 2, 1, (150, 158, 200))
    else:                                               # auf dem Rüssel in die Höhe
        q = weich(f, HEBT, HOCH)
        wipp = (f // 8) % 2 if froh else 0
        cy = 13 - 6 * q - wipp
        x0, y0 = ELE_[2], 7
        strich(bild, [(x0 - 1, y0), (x0 - 5, min(12, max(y0, round(cy) + 1) + 1)), (AX, min(12, round(cy) + 1))], HAUT, 2)
        mal(bild, AX, round(cy), AUTO, AF)


bilder = gerafft(szene("kammer", [], [eff("ausruf", ELE_[0] + 14, 14, 58, 0)], ende=ENDE, hinten=hinten, extra=extra), 224)
