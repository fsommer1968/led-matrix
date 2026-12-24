"""Um Mitternacht will der große Löwe das neue Jahr begrüßen, er reißt das Maul weit auf, doch heraus kommt nur ein winziger Pieps. Da holt die winzige Maus tief Luft, und sie brüllt so laut, dass es dem Löwen die ganze Mähne nach hinten bläst und die Sterne wackeln. Verdutzt schauen sie sich an, und das Feuerwerk platzt."""
import math

from szene import szene
from _buehne import scheibe
from _gestalten import huepft
from _krabbelkiste import lider
from _kramkiste import winternacht
from _raffen import gerafft
from _setzkasten import herzchen
from _stell import zu
from _stoeberkiste import mausgross
from _strahlen import strahlen

NAME = "loewe_piepst"
TITEL = "Der Löwe, der nur piepst"
MODELL = "Opus 5.6"

HIMMEL = (14, 22, 84)
MAEHNE, MAEHNE_D, FELL, HELL, DUNKEL = (206, 110, 40), (150, 66, 26), (255, 210, 110), (255, 246, 220), (90, 30, 40)
STERNE = ((26, 2), (34, 7), (42, 3), (61, 2))
LX, MX = 14, 52
AUF1, PIEPS1, AUF2, PIEPS2, KICHERT, HOLT, BRUELLT, STILL, KNALL, FROH, ENDE = 18, 24, 58, 64, 84, 108, 126, 174, 192, 200, 256


def hinten(bild, f, leer):
    winternacht(bild, leer, ())
    for k, (x, y) in enumerate(STERNE):
        leer.setze(x, y, (190, 200, 250))
        dx = (1 if (f // 2 + k) % 2 else -1) if BRUELLT + 6 <= f < STILL else 0
        bild.setze(x + dx, y, (190, 200, 250))


def loewe(b, x, y, f, maul=0, wind=0.0, augen="auf", froh=False):
    """Löwenkopf von vorn; maul 0 bis 2, wind bläst die ganze Mähne nach links."""
    x, y = round(x), round(y)
    for py in range(y - 8, y + 9):
        for px in range(x - 16, x + 10):
            dx, dy = px - x, py - y
            r, w = math.hypot(dx, dy), math.atan2(dy, dx)
            grenze = 5.6 + 1.8 * abs(math.sin(6.5 * w))
            if wind > 0:
                hinten_ = max(0.0, -math.cos(w))
                grenze = 4.6 + (1 - wind) * (grenze - 4.6) + wind * (9.5 * hinten_ ** 1.5 + 1.2 * ((py + f // 2) % 3 == 0) * hinten_)
                if dx < 0 and abs(dy) > 5.5 + 1.5 * (1 - wind):
                    continue
            if r <= grenze and py < 14:
                b.setze(px, py, MAEHNE_D if r > 6.2 and (py + (f // 3 if wind else 0)) % 2 or r > 7.2 and not wind else MAEHNE)
    for s in (-1, 1):
        b.rechteck(x + (4 if wind > 0.3 else 5) * s - (s < 0), y - (4 if wind > 0.3 else 5), 2, 2, FELL)
    scheibe(b, x, y, 4.4, FELL)
    for s in (-1, 1):
        if augen == "zu" or zu(f, 56, 18) and augen == "auf" or froh and (f // 9) % 2:
            b.rechteck(x + 2 * s - (s < 0), y - 1, 2, 1, DUNKEL)
        elif augen == "weit":
            b.rechteck(x + 2 * s - (s < 0), y - 3, 2, 3, (255, 255, 255))
            b.rechteck(x + 2 * s, y - 2, 1, 2, DUNKEL)
        else:
            b.rechteck(x + 2 * s, y - 2, 1, 2, DUNKEL)
    b.rechteck(x - 2, y + 1, 5, 2, HELL)
    b.rechteck(x - 1, y + 3, 3, 1, HELL)
    if maul == 2:
        scheibe(b, x, y + 2.4, 2.3, (170, 20, 50))
        b.rechteck(x - 1, y + 4, 3, 1, (255, 130, 150))
    elif maul == 1:
        b.rechteck(x, y + 2, 1, 1, (170, 20, 50))
    else:
        b.rechteck(x - 1, y + 2, 3, 1, DUNKEL)
    b.rechteck(x - 1, y, 3, 1, DUNKEL)


def extra(bild, f, leer):
    froh = f >= FROH
    # Mitternacht: das Feuerwerk
    for k, (x, y, c) in enumerate(((33, 5, (255, 90, 110)), (40, 6, (90, 200, 255)), (28, 4, (120, 230, 130)), (36, 5, (255, 214, 60)))):
        strahlen(bild, f, KNALL + 13 * k, x, y, ((255, 250, 210), c), 5, HIMMEL, 28)
    # das Brüllen der Maus: riesige Bögen laufen nach links
    brummt = BRUELLT <= f < STILL
    if brummt:
        for k in range(5):
            r = (f - BRUELLT) * 1.1 - 9 * k
            if 5 < r < 46 and f < STILL - 4:
                c = ((255, 90, 110), (255, 214, 60), (255, 150, 60))[k % 3]
                for dy in range(-7, 8):
                    if r * r > dy * dy * 1.6 and 0 <= 8 + dy < 14:
                        x = MX - 4 - math.sqrt(r * r - dy * dy * 1.6)
                        if x > 23:
                            bild.rechteck(round(x), 8 + dy, 2, 1, c)
    # der Löwe
    wind = 0.0
    if BRUELLT + 12 <= f < STILL + 6:
        wind = min(1, (f - BRUELLT - 12) / 8) * (1 if f < STILL else 1 - (f - STILL) / 6)
    piepst = PIEPS1 <= f < PIEPS1 + 20 or PIEPS2 <= f < PIEPS2 + 16
    reisst = AUF1 <= f < PIEPS1 or AUF2 <= f < PIEPS2
    maul = 2 if piepst or reisst else 1 if brummt else 0
    augen = "zu" if piepst else "weit" if BRUELLT + 4 <= f < KNALL else "auf"
    loewe(bild, LX - (1 if wind > 0.5 and (f // 2) % 2 else 0), 7 - (huepft(f, 1, 9) if froh else 0), f, maul, wind, augen, froh)
    for t in (PIEPS1, PIEPS2):                          # nur ein winziges Nötchen kommt heraus
        u = f - t
        if 2 <= u < 26:
            x, y = 23 + u * 0.35, 9 - u * 0.12
            for dx, dy in ((0, 0), (0, -1), (0, -2), (1, -2), (-1, 0)):
                bild.setze(x + dx, y + dy, (255, 236, 130))
    # die Maus
    kichert = KICHERT <= f < HOLT
    holt = HOLT <= f < BRUELLT
    mund = "zunge" if brummt else "froh" if kichert or froh else "o" if holt else "zu"
    hop = huepft(f, 2, 8) if kichert or froh else 0
    vor = -1 if brummt and (f // 2) % 2 else 1 if holt else 0
    mausgross(bild, MX + vor, 13 - hop, f, mund=mund, zu_=holt and f > HOLT + 4 or brummt)
    if holt and f > HOLT + 4 or brummt:                 # fest zugekniffene Augen
        lider(bild, MX + vor, 13)
    if froh:
        herzchen(bild, 60, 1 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 204)
