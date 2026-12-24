"""Der große Bär spielt mit uns Verstecken, er hält sich die Tatzen vor die Augen, und kuckuck, da ist er wieder und lacht. Beim zweiten Mal steckt ihm die Maus heimlich eine rote Kugel auf die Nase. Und beim dritten Mal sitzt auf einmal die Maus selbst auf der roten Nase, und er schielt sie an und staunt."""
import math

from szene import szene
from _buehne import scheibe, weich
from _figurinen import kugel
from _form import mal
from _gestalten import maus
from _raffen import gerafft
from _schwenk import flaeche
from _setzkasten import herzchen
from _stell import zu
from _stoeberkiste import MAUSSITZT, MGF, baergesicht, tatze

NAME = "kuckuck_da"
TITEL = "Kuckuck, da!"
MODELL = "Opus 5.6"

WAND = (44, 52, 132)
BX = 34
# (Tatzen gehen hoch, Tatzen gehen weg)
ZU = ((20, 50), (84, 128), (164, 206))
SCHNELL, KUGEL, SITZT, ENDE = 8, 112, 190, 262


def hinten(bild, f, leer):
    flaeche(leer, WAND)
    flaeche(bild, WAND)


def bedeckt(f):
    """0 = Tatzen unten, 1 = ganz vor dem Gesicht."""
    return max(weich(f, a, a + SCHNELL) - weich(f, b, b + 6) for a, b in ZU)


def extra(bild, f, leer):
    p = bedeckt(f)
    seit = min([f - b - 3 for a, b in ZU if f >= b + 3] or [999])
    rot, oben = f >= KUGEL, f >= SITZT
    hop = (f // 5) % 2 if 6 <= seit < 28 and not oben else 0
    if p >= 1:
        augen, mund = "zu", "froh"
    elif oben:
        augen, mund = "schielt" if f < 240 else "froh", "o" if f < 236 else "froh"
    elif seit < 30:
        augen, mund = "weit" if seit < 6 or rot and seit < 16 else "froh", "o" if rot and seit < 12 else "lacht"
    else:
        augen, mund = "auf", "froh"
    baergesicht(bild, BX, 8 + hop, augen, mund)
    if rot:
        scheibe(bild, BX, 9 + hop, 2.3, (240, 40, 60))
        bild.setze(BX - 1, 8 + hop, (255, 200, 210))
    # die Tatzen vor den Augen
    for s in (-1, 1):
        tatze(bild, BX + s * (17 - 10 * p), 21 - 16 * p + (1 if p >= 1 and (f // 12) % 2 else 0), s)
    # die Maus schleicht sich an, während er nichts sieht
    for t, bleibt in ((90, False), (170, True)):
        u = f - t
        if 0 <= u < 14:                                 # sie läuft herbei
            x, y = 2 + 14 * u / 14, 15 - (f // 3) % 2
        elif 14 <= u < 22:                              # und springt zur Nase hinauf
            q = (u - 14) / 8
            x, y = 16 + (BX - 7 - 16 + 7 * bleibt) * q, 15 - (3 + 6 * bleibt) * math.sin(q * math.pi / 2)
        elif not bleibt and 22 <= u < 40:               # leise wieder fort
            q = (u - 22) / 18
            x, y = BX - 7 - (BX + 1) * q, 15 - (f // 3) % 2 - 3 * max(0, 1 - 5 * q)
        else:
            continue
        maus(bild, x, y, f, links=u >= 22)
        if not bleibt and u < 22:
            kugel(bild, x + (4 if u >= 14 else 0), y - (4 if u >= 14 else 6), (240, 40, 60), kappe=False)
    if oben:                                            # nun sitzt sie auf der roten Nase
        mal(bild, BX + 0.5, 6, [z.replace("k", "b") if zu(f, 46, 14) else z for z in MAUSSITZT], MGF)
    for a, b in ZU[:2]:
        if b + 8 <= f < b + 28:
            herzchen(bild, 6, 3 + (f // 10) % 2)
            herzchen(bild, 60, 4 - (f // 10) % 2)
    if f >= 240:
        herzchen(bild, 6, 3 + (f // 10) % 2)
        herzchen(bild, 60, 4 - (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)
