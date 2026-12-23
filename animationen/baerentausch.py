"""Der Braunbär wäre gern so weiß wie der Eisbär, und der Eisbär wäre gern so braun wie er. Der eine wälzt sich im Schnee, der andere badet im Kakao, und als sie sich wieder begegnen, erkennt keiner den anderen, da schütteln sie sich, und nun haben beide lauter Flecken."""
import math

from szene import szene
from _beiwerk import BAER, BAERF, frage, herz
from _buehne import draussen, weich
from _figurinen import zittern
from _form import mal
from _gestalten import huepft
from _raffen import gerafft
from _stell import zu
from _truhe import Ausschnitt

NAME = "baerentausch"
TITEL = "Weiß wie du, braun wie du"
MODELL = "Opus 5.6"

HIMMEL = (36, 84, 190)
BRAUN = {"b": BAERF["b"], "o": BAERF["o"], "n": BAERF["n"]}
WEISS = {"b": (250, 250, 255), "o": (214, 226, 250), "n": (196, 210, 246)}
TOPF, KAKAO, HAUFEN = (255, 90, 110), (150, 78, 40), (238, 244, 255)
GEHT, DRIN, RAUS, TRIFFT, SCHUETTELT, FERTIG, ENDE = 34, 56, 104, 134, 168, 192, 254


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL)


def baer(b, x, y, f, farben, zu_=False, froh=False, staunt=False, flecken=None, weiss=0):
    z = list(BAER)
    if zu_ or zu(f, 50, 16) or froh and (f // 9) % 2:
        z[2] = "bbnbbbbnbb"
    if froh:
        z[5] = ".bbbkkbbb."
    if staunt:
        z[5] = ".bbbkkbbb."
    if flecken:                                         # lauter Flecken in der anderen Farbe
        for zeile, spalte, breit in ((0, 7, 2), (1, 7, 3), (4, 1, 2), (6, 0, 3), (7, 0, 3), (7, 8, 2), (8, 7, 3), (9, 7, 2), (9, 3, 2), (10, 1, 3)):
            r = z[zeile]
            z[zeile] = "".join("f" if spalte <= k < spalte + breit and c in "bo" else c for k, c in enumerate(r))
    mal(b, x, y, z, {**farben, "k": (24, 14, 34), "f": flecken or (0, 0, 0)})
    for r in range(len(z) - weiss, len(z)):             # von unten nach oben bleibt der Schnee hängen
        mal(b, x, y - len(z) + 1 + r, [z[r]], {**WEISS, "k": (24, 14, 34)})


def haufen(b):
    for k, h in enumerate((1, 2, 3, 4, 4, 4, 3, 4, 3, 2, 1)):
        b.rechteck(1 + k, 14 - h, 1, h, HAUFEN)
        b.setze(1 + k, 14 - h, (255, 255, 255))


def topf(b, f, vorn=True):
    if vorn:
        b.rechteck(50, 8, 13, 6, TOPF)
        b.rechteck(50, 8, 13, 1, (255, 190, 200))
        b.rechteck(52, 10, 2, 2, (255, 220, 225))
        for x, y in ((49, 9), (48, 9), (47, 10), (47, 11), (48, 12), (49, 12)):      # Henkel: es ist eine große Tasse
            b.setze(x, y, TOPF)
    else:
        b.rechteck(51, 7, 11, 1, KAKAO)
        if not DRIN - 14 <= f < RAUS + 14:              # er dampft
            for k in range(2):
                u = (f // 3 + 5 * k) % 10
                b.rechteck(54 + 4 * k + (u // 3) % 2, 6 - u // 2, 1, 2, (150, 176, 232))


def extra(bild, f, leer):
    # Wege: aufeinander zu, auseinander, wieder zurück
    lx = 24 - 17 * weich(f, GEHT, DRIN) + 15 * weich(f, RAUS, TRIFFT)
    rx = 38 + 18.5 * weich(f, GEHT, DRIN) - 16.5 * weich(f, RAUS, TRIFFT)
    im = DRIN <= f < RAUS
    ruck = zittern(f)
    schuettelt = SCHUETTELT <= f < FERTIG
    fertig = f >= FERTIG
    # links: im Schneehaufen gewälzt
    # der Eisbär taucht in den Kakao
    topf(bild, f, vorn=False)
    ry = 13
    if DRIN - 10 <= f < RAUS + 10:
        hinein = weich(f, DRIN - 10, DRIN) * (1 - weich(f, RAUS, RAUS + 10))
        ry = 13 - 3 * math.sin(math.pi * hinein)
        if im:                                          # Kopf über dem Rand, einmal ganz untertauchen
            ry = 12 + 9 * weich(f, 64, 72) * (1 - weich(f, 80, 88))
    farbe_l = WEISS if f >= RAUS - 8 else BRAUN
    farbe_r = BRAUN if f >= 76 else WEISS
    if fertig:
        baer(bild, lx, 13 - huepft(f, 1, 10), f, WEISS, froh=True, flecken=BRAUN["b"])
        baer(bild, rx, 13 - huepft(f + 5, 1, 10), f + 9, BRAUN, froh=True, flecken=WEISS["b"])
    else:
        s = ruck if schuettelt else 0
        unten = Ausschnitt(bild, 0, 0, 63, 13)
        baer(unten, lx + s + (2 * math.sin(f / 4) if im else 0), 13 + (2 if im else 0), f, farbe_l, zu_=im or schuettelt, staunt=TRIFFT + 4 <= f < SCHUETTELT, weiss=round(11 * min(1, max(0, (f - DRIN) / 36))) if f < RAUS - 8 else 0)
        baer(Ausschnitt(bild, 0, 0, 63, 7) if im else unten, rx - s, ry, f + 20, farbe_r, zu_=schuettelt or im and (f // 9) % 2 == 0, staunt=TRIFFT + 4 <= f < SCHUETTELT)
    haufen(bild)
    topf(bild, f)
    if im:
        for k in range(5):                              # Schnee stiebt, Kakao spritzt
            u = (f + 5 * k) % 14
            bild.setze(2 + 3 * k, 9 - u // 2, (255, 255, 255))
            if 64 <= f < 90:
                bild.setze(50 + 3 * k, 7 - u // 3, KAKAO)
    if TRIFFT + 6 <= f < SCHUETTELT - 2:
        frage(bild, 15 - 1, 0)
        frage(bild, 47, 0)
    if schuettelt:                                      # beim Schütteln fliegt alles durcheinander
        for k in range(16):
            w = k * math.pi / 8 + f * 0.3
            r = 5 + (f * 0.8 + 3 * k) % 9
            cx, c = (lx, WEISS["b"]) if k % 2 else (rx, (206, 118, 50))
            bild.setze(cx + r * math.cos(w), 7 + 0.7 * r * math.sin(w), c)
    if fertig:
        herz(bild, 31, 1 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 190)
