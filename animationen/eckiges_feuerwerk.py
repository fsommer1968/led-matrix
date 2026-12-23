"""Der kleine grüne Außerirdische will mitfeiern, doch bei ihm zu Hause ist das Feuerwerk viereckig. Die Maus schießt ein rundes, er schießt ein eckiges, und beide schauen verdutzt, da schießen sie zugleich, und aus rund und eckig wird das schönste von allen."""
import math

from szene import szene
from _beiwerk import frage, herz
from _buehne import draussen, weich
from _form import mal
from _gestalten import huepft, maus
from _raffen import gerafft
from _raritaeten import alien
from _stell import mischen

NAME = "eckiges_feuerwerk"
TITEL = "Rund und eckig"
MODELL = "Opus 5.6"

NACHT = (14, 20, 82)
WARM, KALT = ((255, 90, 110), (255, 214, 60)), ((90, 240, 255), (180, 255, 110))
MX, AX = 6, 57
UFO = ["...hhh...", "..hhhhh..", "ggggggggg", ".y.y.y.y."]
UF = {"h": (170, 230, 255), "g": (200, 206, 240), "y": (255, 220, 70)}
LANDET, M1, A1, WUNDERT, BEIDE, ENDE = 28, 40, 86, 128, 150, 254
STEIG = 14


def hinten(bild, f, leer):
    draussen(bild, leer, NACHT)
    for b in (bild, leer):
        for x, y in ((14, 2), (50, 1), (4, 5), (60, 3)):
            b.setze(x, y, (150, 160, 226))


def kringel(b, x, y, r, farbe, eckig, hell=1.0):
    """Ein Funkenring: rund oder viereckig, jeder zweite Punkt leuchtet."""
    c = mischen(NACHT, farbe, hell)
    r = round(r)
    if eckig:                                           # Funken im gleichen Abstand auf einem Quadrat
        for k in range(-r, r + 1, 2 if r > 2 else 1):
            for px, py in ((x + k, y - r), (x + k, y + r), (x - r, y + k), (x + r, y + k)):
                b.setze(px, py, c)
    else:                                               # oder auf einem Kreis, mit kleinen Strahlen nach innen
        n = 8 if r < 4 else 12
        for k in range(n):
            w = 2 * math.pi * k / n
            b.setze(x + r * math.cos(w), y + r * math.sin(w), c)
            if r > 3:
                b.setze(x + (r - 1) * math.cos(w), y + (r - 1) * math.sin(w), c)


def feuerwerk(b, f, t, x, y, farben, eckig, r=6, dauer=46):
    u = f - t
    if not 0 <= u < dauer:
        return
    hell = 1 if u < dauer - 14 else 0.6 if u < dauer - 7 else 0.3
    for n, c in ((0, farben[0]), (1, farben[1])):
        q = min(r - 3 * n, (u - 4 * n) * 0.6)
        if q >= 1:
            kringel(b, x, y, q, c, eckig, hell)
    b.setze(x, y, mischen(NACHT, (255, 255, 255), hell))


def rakete(b, f, t, x0, y0, x1, y1, c):
    u = f - t
    if 0 <= u < STEIG:
        p = u / STEIG
        for k in range(4):
            q = max(0, p - 0.07 * k)
            b.setze(x0 + (x1 - x0) * q ** 2.2, y0 + (y1 - y0) * min(1, q * 1.5) ** 0.8, ((255, 255, 255), c, (255, 200, 60), (180, 90, 60))[k])


def extra(bild, f, leer):
    # das kleine Raumschiff setzt ihn ab
    if f < LANDET + 14:
        p = weich(f, 0, LANDET - 6)
        x, y = 78 - 24 * p, 3
        if f >= LANDET:
            y = 3 - 9 * ((f - LANDET) / 14) ** 1.5
        mal(bild, x + 0.5, y, UFO, UF)
        if LANDET - 6 <= f < LANDET + 4:
            for k in range(4, 14):
                b = 2 + (k - 4) // 3
                if (k + f // 2) % 3:                    # Lichtstreifen wandern im Strahl
                    bild.rechteck(54 - b, k, 2 * b + 1, 1, (120, 130, 90))
    if f >= LANDET - 4:
        verdutzt = M1 + STEIG + 4 <= f < A1 - 8 or WUNDERT <= f < BEIDE - 6
        froh = f >= BEIDE + STEIG + 8
        ay = 13 - (huepft(f, 1, 10) if froh else 0)
        alien(bild, AX if f >= LANDET + 4 else AX - 3 + 3 * weich(f, LANDET - 4, LANDET + 4), ay, f, froh=froh, staunt=verdutzt)
    froh = f >= BEIDE + STEIG + 8
    maus(bild, MX, 13 - (huepft(f, 1, 9) if froh else 0), f, zu_=froh and (f // 9) % 2 == 0)
    # erst rund, dann eckig
    rakete(bild, f, M1, MX + 6, 13, 24, 6, WARM[0])
    feuerwerk(bild, f, M1 + STEIG, 24, 6, WARM, False, 5)
    rakete(bild, f, A1, AX - 6, 13, 40, 6, KALT[0])
    feuerwerk(bild, f, A1 + STEIG, 40, 6, KALT, True, 5)
    if A1 + STEIG + 6 <= f < A1 + STEIG + 34:
        frage(bild, MX + 3, 2)
    if M1 + STEIG + 6 <= f < M1 + STEIG + 30:
        frage(bild, AX - 8, 3)
    # und dann beide zugleich in der Mitte
    rakete(bild, f, BEIDE, MX + 6, 13, 30, 6, WARM[0])
    rakete(bild, f, BEIDE, AX - 6, 13, 34, 6, KALT[0])
    u = f - BEIDE - STEIG
    if u >= 0:
        q = 1 + min(6, u * 0.4)
        blink = (f // 9) % 3
        ringe = ((6, KALT[0], True), (4, WARM[0], False), (2, KALT[1], True))
        for k, (r, c, e) in enumerate(ringe):
            r2 = min(r, q * r / 6)
            if r2 >= 1:
                kringel(bild, 32, 7, r2, (255, 255, 255) if blink == k and u > 20 else c, e)
        if u > 16:
            for k in range(8):                          # Funken an den Seiten, mal rund, mal eckig
                w = k * math.pi / 4 + 0.39
                r = 10 + (u // 4 + 3 * k) % 6
                x, y = 32 + r * math.cos(w), 6 + 0.6 * r * math.sin(w)
                if y < 9 and abs(x - 32) > 8:
                    bild.setze(x, y, (WARM + KALT)[k % 4])
        bild.setze(32, 7, (255, 255, 255))
    if froh and u > 30:
        herz(bild, 15, 9 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 190)
