"""Die Gans saust die Schanze hinunter, springt ab und fliegt so weit, dass sie rechts aus dem Bild verschwindet, und die Maus schaut ihr verdutzt nach. Einmal rund um die ganze Erde geht der Sprung, und dann kommt sie von links wieder herein, mit Sonnenbrille und Blumenkette, und landet genau neben der Maus."""
import math

from szene import szene
from _buehne import scheibe
from _form import mal, zeichen
from _gestalten import huepft
from _krimskrams import schneestaub, wegpunkt
from _neubau import DUNKEL, WEISS, maus, tag
from _setzkasten import herzchen
from _stell import zu

NAME = "weltsprung"
TITEL = "Einmal um die Erde"
MODELL = "Opus 5.6"

GANS = ["........ww...", "........wkoo.", "........ww...", "........ww...", ".w.wwwwwww...", "wwgggggwww...", ".wwggggwww...", "..wwwwwww....", "....oo.oo...."]
FLUG1 = ["....ww.........", "....www........", ".....www...www.", "ww.wwwwwwwwwkoo", ".wwwwwwwwwwwww.", "...wwwwwwww....", "..oo..........."]
FLUG2 = ["...........www.", "ww.wwwwwwwwwkoo", ".wwwwwwwwwwwww.", "...wwgggwww....", "..oo.ggg.......", ".....gg........"]
GF = {"w": WEISS, "g": (190, 206, 244), "k": DUNKEL, "o": (255, 146, 40), "s": (40, 20, 60)}
KRANZ = ((255, 80, 150), (255, 214, 60), (90, 220, 130))
ALL, MEER, LAND = (16, 18, 66), (50, 130, 240), (80, 200, 110)
SAUST, AB, WEG, WELT, RUND, ZURUECK, KOMMT, LANDET, FROH, ENDE = 14, 34, 62, 80, 88, 142, 158, 182, 190, 226
MX = 50


def schanze(b):
    for x in range(0, 17):
        y = (7, 7, 8, 8, 9, 10, 10, 11, 11, 12, 12, 12, 12, 11, 11, 10, 10)[x]
        b.rechteck(x, y, 1, 14 - y, (190, 206, 246))
        b.setze(x, y, WEISS)


def rampe(x):
    return (7, 7, 8, 8, 9, 10, 10, 11, 11, 12, 12, 12, 12, 11, 11, 10, 10)[min(16, max(0, round(x)))] - 1


def gans(b, x, y, f, fliegt=False, urlaub=False, froh=False):
    z = list((FLUG1 if (f // 4) % 2 else FLUG2) if fliegt else GANS)
    if not urlaub and (zu(f, 50, 18) or froh and (f // 9) % 2):
        z = [r.replace("k", "g") for r in z]
    x, y = round(x), round(y)
    mal(b, x, y, z, GF)
    if urlaub:                                          # Sonnenbrille und Blumenkette
        x0, y0 = round(x - len(z[0]) / 2), y - len(z) + 1
        r = next(i for i, r in enumerate(z) if "k" in r)
        q = z[r].index("k")
        b.rechteck(x0 + q - 1, y0 + r, 3, 1, GF["s"])
        b.setze(x0 + q, y0 + r + 1, GF["s"])
        if fliegt:
            for k in range(3):
                b.setze(x0 + q - 3, y0 + r - 1 + k, KRANZ[k])
        else:
            for k in range(4):
                b.setze(x0 + q - 1 + k, y0 + r + 2 + (k in (1, 2)), KRANZ[k % 3])
                b.setze(x0 + q - 1 + k, y0 + r + 3 + (k in (1, 2)), KRANZ[(k + 1) % 3])


def erde(b, f):
    """Die Erde im All: Meer, Länder, weiße Pole; darum fliegt die Gans auf einer gepunkteten Bahn."""
    b.rechteck(0, 0, 64, 16, ALL)
    for x, y in ((4, 3), (12, 12), (20, 2), (47, 1), (54, 13), (60, 5), (9, 7)):
        b.setze(x, y, (190, 200, 250))
    u = min(1, max(0, (f - RUND) / (ZURUECK - RUND - 4)))
    w = math.pi * (1 + 2 * u)
    bahn = [(32 + 24 * math.cos(math.pi * (1 + 2 * k / 40)), 8 + 4.6 * -math.sin(math.pi * (1 + 2 * k / 40))) for k in range(round(40 * u))]
    hinten = [p for k, p in enumerate(bahn) if k >= 20]
    for k, (x, y) in enumerate(hinten):
        if k % 2 == 0:
            b.setze(x, y, (150, 170, 255))
    gx, gy = 32 + 24 * math.cos(w), 8 - 4.6 * math.sin(w)
    klein = ["..ww..", "wwwwko", ".www.."] if (f // 4) % 2 else [".....", "wwwwko", ".www..", ".w...."]
    if u >= 0.5:                                        # auf der Rückseite fliegt sie nach links, hinter der Erde
        mal(b, gx, gy + 1, klein, GF, links=True)
    scheibe(b, 32, 8, 7.4, MEER)
    dreh = (f - WELT) * 0.12
    for q, r, n in ((-9, -3, 5), (-8, -2, 6), (-7, -1, 4), (-6, 0, 3), (2, -4, 5), (1, -3, 7), (3, -2, 5), (4, 2, 4), (3, 3, 5), (13, -1, 5), (12, 0, 6), (14, 1, 3)):
        for k in range(n):
            px = (q + k - dreh + 12) % 25 - 12
            if px * px + r * r < 50:
                b.setze(32 + px, 8 + r, LAND)
    b.rechteck(29, 1, 7, 1, WEISS)
    b.rechteck(29, 15, 7, 1, WEISS)
    for k, (x, y) in enumerate(bahn[:20]):
        if k % 2 == 0:
            b.setze(x, y, (255, 240, 170))
    if u < 0.5:
        mal(b, gx, gy + 1, klein, GF)


def extra(bild, f, leer):
    tag(bild, leer)
    for e in (bild, leer):
        schanze(e)
    if WELT <= f < KOMMT - 8:
        erde(bild, f)
        for u, auf in ((f - WELT, True), (KOMMT - 9 - f, True)):       # Blende: Ein Kreis öffnet und schließt sich
            if u < 8:
                r = 5 + 5 * u
                for y in range(16):
                    for x in range(64):
                        if math.hypot(x - 32, (y - 8) * 1.4) > r:
                            bild.setze(x, y, (130, 186, 250))
        return
    # die Gans
    if f < AB:
        x = wegpunkt(f, ((SAUST, 5), (AB, 16)))
        gans(bild, x, rampe(x + 1), f)
    elif f < WEG:
        p = (f - AB) / (WEG - AB)
        gans(bild, 16 + 58 * p, 9 - 5 * min(1, 2.2 * p), f if p < 0.3 else 4, fliegt=True)
        for k in range(3):
            bild.rechteck(round(16 + 58 * p) - 11 - 4 * k, 5 + 2 * k, 3, 1, WEISS)
    elif f >= KOMMT:
        if f < LANDET:
            p = (f - KOMMT) / (LANDET - KOMMT)
            gans(bild, -9 + 42 * p, 6 + 7 * p ** 2.2, f, fliegt=True, urlaub=True)
        else:
            froh = f >= FROH
            gans(bild, 33, 13 - (huepft(f, 1, 8) if froh else 0), f, urlaub=True, froh=froh)
            schneestaub(bild, 33, 13, f - LANDET, 5, WEISS, 12)
    # die Maus schaut ihr nach, wartet und jubelt
    links = f < AB + 16 or f >= KOMMT - 2
    froh = f >= FROH
    maus(bild, MX, 13 - (huepft(f, 2, 8) if froh else 0), f, links=links, froh=froh, schal=(240, 60, 90))
    zeichen(bild, f, "frage", WEG + 2, WELT - WEG, 40, 1, (255, 236, 90))
    zeichen(bild, f, "ausruf", KOMMT + 8, 16, 60, 0, (255, 60, 90))
    if froh:
        herzchen(bild, 44, 0)


bilder = szene("kammer", [], [], ende=ENDE, extra=extra)
