"""Der Kater sitzt vor dem Mauseloch und starrt hinein, vor dem Fenster wird es Nacht und wieder Tag, und er rührt sich nicht. Da kommt die Maus durch ein anderes Loch hinter seinem Rücken herein, setzt sich neben ihn und starrt gespannt mit, sie reicht ihm sogar einen Keks, und erst nach dem letzten Bissen merkt er, wer da sitzt."""
from szene import szene
from _beiwerk import ausruf, herz
from _buehne import scheibe, weich
from _fundgrube import kleinkeks
from _gestalten import maus
from _raffen import gerafft
from _requisiten import rahmen
from _stell import mischen, zimmer
from _truhe import Ausschnitt, kater

NAME = "vor_dem_loch"
TITEL = "Der Kater vor dem Mauseloch"
MODELL = "Opus 5.6"

WAND = (120, 60, 110)
TAG, NACHTBLAU = (110, 190, 255), (14, 18, 70)
KOMMT, NEBEN, REICHT, KAUT, MERKT, KUSS, FORT, ENDE = 84, 128, 146, 158, 190, 208, 222, 254
KX = 40


def loch(b, x):
    """Mauseloch in der Fußleiste, 7 breit und 6 hoch."""
    b.rechteck(x, 9, 7, 5, (26, 12, 40))
    b.rechteck(x + 1, 8, 5, 1, (26, 12, 40))


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, (232, 160, 116), (156, 90, 96))
    hell = 1 - weich(f, 20, 30) + weich(f, 52, 62)
    for b in (bild, leer):
        p = hell if b is bild else 1
        rahmen(b, 17, 0, 13, 9, (255, 214, 150), mischen(NACHTBLAU, TAG, round(p * 4) / 4))
        if p > 0.8:
            scheibe(b, 24, 4, 2, (255, 225, 80))
        elif p < 0.2:
            scheibe(b, 23, 4, 2, (255, 246, 200))
            scheibe(b, 24.4, 3, 1.4, NACHTBLAU)
            b.setze(27, 5, (255, 240, 170))
        loch(b, 56)
        loch(b, 2)


def extra(bild, f, leer):
    # die Maus schlüpft hinter ihm aus dem anderen Loch und läuft hinter ihm vorbei
    if f >= KOMMT:
        if f < FORT:
            mx = 5 + 46 * weich(f, KOMMT + 6, NEBEN)
            laeuft = KOMMT + 6 <= f < NEBEN
        else:
            mx, laeuft = 51 + 12 * weich(f, FORT, FORT + 14), True
        ziel = Ausschnitt(bild, 2, 0, 62, 15) if f < FORT else Ausschnitt(bild, 0, 0, 61, 15)
        if mx < 62:
            maus(ziel, mx, 13 - ((f // 3) % 2 if laeuft else 0), f, links=KUSS <= f < FORT)
    # der Kater starrt
    if MERKT <= f:
        augen, maul = "weit", "zu"
    else:
        augen, maul = "zu" if f % 60 in (40, 41, 42) else "auf", "auf" if KAUT <= f < MERKT - 8 and (f // 4) % 2 else "zu"
    kater(bild, KX, 13, f, augen=augen, maul=maul)
    if REICHT <= f < KAUT:                              # der Keks wandert zum Maul
        u = weich(f, REICHT, KAUT - 2)
        kleinkeks(bild, 51 - 5 * u, 6 + u)
    if MERKT <= f < KUSS:
        ausruf(bild, 49, 0)
    if KUSS <= f < FORT + 20:
        herz(bild, 49, 2 + (f // 9) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 210)
