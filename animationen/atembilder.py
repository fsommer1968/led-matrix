"""Es ist so kalt, dass man den Atem sieht, und jeder haucht, woran er denkt. Aus dem Wölkchen der Maus wird ein Käse, aus dem des Hasen eine Möhre, doch aus dem des Katers wird eine Maus. Die Maus erschrickt, da haucht der Kater schnell noch eines, und das ist ein Herz."""
import math

from szene import szene
from _beiwerk import ausruf
from _buehne import draussen, scheibe, weich
from _figurinen import zittern
from _form import mal
from _gestalten import MAUS, MF, huepft, maus
from _raffen import gerafft
from _spielkiste import haeschen
from _truhe import katersitzt

NAME = "atembilder"
TITEL = "Atemwolken mit Gedanken"
MODELL = "Opus 5.6"

HIMMEL = (36, 62, 150)
MX, HX, KX = 7, 26, 54
HAUCH = (206, 224, 255)
KAESE = ["....yy.", "..yyyy.", "yyyyoyy", "yoyyyyy", "yyyyyoy"]
MOEHRE = ["....g.g", ".....gg", "...ooog", "..oooo.", ".oooo..", "ooo....", "o......"]
HERZ = [".rr.rr.", "rwrrrrr", "rrrrrrr", ".rrrrr.", "..rrr..", "...r..."]
BILD = {"kaese": (KAESE, {"y": (255, 214, 50), "o": (220, 140, 30)}), "moehre": (MOEHRE, {"o": (255, 130, 30), "g": (90, 230, 90)}),
        "maus": (MAUS, {**MF, "b": (216, 220, 242)}), "herz": (HERZ, {"r": (255, 60, 110), "w": (255, 200, 220)})}
# was, ab wann, Ort des Mundes, Ort des Bildes, bis wann
HAUCHT = (("kaese", 22, (MX + 3, 10), (MX + 6, 5), 116), ("moehre", 56, (HX + 2, 9), (HX + 9, 4), 150), ("maus", 92, (KX - 3, 8), (KX - 11, 7), 158),
          ("herz", 182, (KX - 3, 8), (KX - 12, 7), 254))
ERSCHRICKT, GUT, ENDE = 118, 212, 254


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL)
    for b in (bild, leer):
        for x, y in ((3, 2), (18, 1), (60, 1), (47, 3)):
            b.setze(x, y, (150, 170, 232))


def hauch(b, f, was, t, mund, ort, bis):
    u = f - t
    if u < 0 or f > bis:
        return
    x = mund[0] + (ort[0] - mund[0]) * weich(u, 0, 16)
    y = mund[1] + (ort[1] - mund[1]) * weich(u, 0, 16)
    vergeht = weich(f, bis - 14, bis) if bis < ENDE else 0
    if u < 24 or vergeht > 0.35:                        # Dampfwölkchen
        p = weich(u, 0, 16) if u < 24 else 1 - vergeht
        r = 0.6 + 2.2 * p
        for dx, dy, q in ((0, 0, 1), (-2.6, 0.6, 0.75), (2.6, 0.4, 0.75), (0.8, -1.4, 0.7)):
            if r * q > 0.7:
                scheibe(b, x + dx * p, y + dy * p, r * q, HAUCH if q != 0.7 else (236, 244, 255))
    else:
        z, fb = BILD[was]
        schweb = round(0.8 * math.sin(f / 9))
        mal(b, x + 0.5, y + len(z) // 2 + schweb, z, fb, links=was == "maus")


def extra(bild, f, leer):
    # die Maus: haucht, erschrickt, versteckt sich hinter dem Hasen und kommt erleichtert zurück
    zurueck = weich(f, GUT, GUT + 14)
    flucht = weich(f, ERSCHRICKT + 12, ERSCHRICKT + 24) * (1 - zurueck)
    bang = ERSCHRICKT <= f < GUT
    froh = f >= GUT + 14
    mx = MX + 11 * flucht
    hoch = 2 if ERSCHRICKT <= f < ERSCHRICKT + 4 else huepft(f, 2, 11) if froh else 0
    maus(bild, mx + (zittern(f) if bang else 0), 13 - hoch, f, zu_=froh and (f // 9) % 2 == 0)
    haeschen(bild, HX + 0, 13 - (huepft(f, 1, 13) if froh else 0), f, froh=froh)
    traurig = 150 <= f < 182
    maul = "zu"
    augen = "weit" if 134 <= f < 176 else "zu" if froh and (f // 9) % 2 else "links"
    katersitzt(bild, KX, 13, f, augen=augen, maul=maul, nickt=0)
    if 136 <= f < 172:                                  # erschrockener Kater: so war das nicht gemeint
        ausruf(bild, KX + 6, 1)
    for h in HAUCHT:
        hauch(bild, f, *h)
    if ERSCHRICKT <= f < ERSCHRICKT + 34:
        ausruf(bild, MX + round(11 * flucht), 3 - hoch // 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 190)
