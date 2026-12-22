"""Die Maus sucht das Silvesterfest und fragt den Wegweiser, der eine Pfeil zeigt nach links und der andere nach rechts, sie streiten sich und drehen sich im Kreis, bis ihnen schwindelig ist. Da zieht der Wegweiser den Pfosten aus dem Schnee und hüpft einfach mit."""
import math

from szene import szene
from _beiwerk import frage, herz
from _buehne import SCHATTEN, SCHNEE, huepft, weich
from _gestalten import maus
from _raffen import gerafft
from _schwenk import Blick, flaeche
from _strahlen import strahlen

NAME = "wegweiser"
TITEL = "Der ratlose Wegweiser"
MODELL = "Opus 5.6"

NACHT, HOLZ, HOLZ_D = (18, 22, 88), (214, 142, 84), (150, 90, 50)
ROT, BLAU, W, K = (240, 80, 80), (70, 150, 250), (255, 255, 255), (20, 14, 36)
PX = 34                                                 # hier steht der Wegweiser
FRAGT, LINKS, RECHTS, STREIT, DREHT, SCHWINDEL, ZIEHT, LOS, FEST, ENDE = 26, 40, 62, 84, 112, 150, 168, 184, 226, 254
WEG = 46                                                # so weit hüpfen sie bis zum Fest


def hinten(bild, f, leer):
    flaeche(leer, NACHT)
    bild.rechteck(0, 0, 64, 16, NACHT)


def schild(b, x, y, breit, farbe, rechts, augen, mund=None):
    """Pfeilschild, 5 hoch, vom Pfosten x aus; breit wird beim Drehen schmaler."""
    s = 1 if rechts else -1
    n = max(1, round(breit))
    for k in range(-3, n + 1):
        b.rechteck(x + s * k, y, 1, 5, farbe)
    if n > 2:                                           # die Pfeilspitze
        b.rechteck(x + s * (n + 1), y + 1, 1, 3, farbe)
        b.setze(x + s * (n + 2), y + 2, farbe)
    if n >= 6 and augen:
        for k in (3, 6):
            if augen == "zu":
                b.setze(x + s * k, y + 1, K)
            else:
                b.setze(x + s * k, y + 1, W)
                b.setze(x + s * k + (s if augen == "vor" else -s), y + 1, K)
        if mund == "auf":
            b.rechteck(x + s * 5, y + 3, 1, 2, K)
        elif mund:
            b.rechteck(x + s * 5 - 1, y + 3, 3, 1, K)


def wegweiser(b, f, x, unten, w=0.0, augen=("vor", "vor"), mund=(None, None), kipp=(0, 0)):
    """Pfosten mit zwei Schildern; w = Drehwinkel, unten = unterste Zeile des Pfostens."""
    hoch = unten - 13
    b.rechteck(x - 1, 1 + hoch, 2, 13, HOLZ)
    b.rechteck(x, 1 + hoch, 1, 13, HOLZ_D)
    b.rechteck(x - 1, 0 + hoch, 2, 1, SCHNEE)
    c = math.cos(w)
    for n, farbe in ((0, ROT), (1, BLAU)):
        rechts = (n == 1) == (c >= 0)
        schild(b, x, (2 if n == 0 else 8) + hoch + kipp[n], 10 * abs(c), farbe, rechts, augen[n], mund[n])


def extra(bild, f, leer):
    lauf = weich(f, LOS, FEST) * WEG
    blick = 46 * weich(f, LOS + 4, FEST - 4)
    b = Blick(bild, blick)
    x0 = round(blick)
    for x, y in ((6, 3), (20, 1), (52, 2), (70, 8), (3, 9)):
        b.setze(x, y, (150, 155, 215))
    b.rechteck(x0 - 1, 14, 66, 1, SCHNEE)
    b.rechteck(x0 - 1, 15, 66, 1, SCHATTEN)
    # das Fest am Ende des Wegs: Häuschen mit Lichterkette und Feuerwerk
    b.rechteck(98, 9, 12, 5, (150, 70, 100))
    for k in range(4):
        b.rechteck(97 + k, 8 - k, 14 - 2 * k, 1, SCHNEE)
    b.rechteck(100, 10, 3, 2, (255, 225, 110))
    b.rechteck(105, 10, 3, 4, (255, 180, 70))
    for k in range(6):                                  # Lichterkette
        b.setze(98 + 2 * k, 9, (ROT, (255, 215, 60), BLAU)[(k + f // 10) % 3])
    if f > LOS:
        for t, x, y, r, c in ((LOS + 16, 103, 1, 3, 0), (LOS + 32, 69, 5, 4, 1), (LOS + 44, 103, 1, 3, 2)):
            strahlen(b, f, t, x, y, (((255, 215, 70), (255, 80, 120)), ((120, 235, 255), (255, 215, 70)), ((140, 240, 140), (255, 240, 200)))[c], r, NACHT, 28)
    # der Wegweiser
    w, augen, mund, kipp, unten = 0.0, ["vor", "vor"], [None, None], [0, 0], 13
    if f % 50 in (4, 5, 6):
        augen = ["zu", "zu"]
    if LINKS <= f < LINKS + 20:                         # „da lang!“
        kipp[0], mund[0] = -((f // 4) % 2), "auf"
    if RECHTS <= f < RECHTS + 20:                       # „nein, da lang!“
        kipp[1], mund[1] = -((f // 4) % 2), "auf"
    if STREIT <= f < DREHT:
        kipp = [-((f // 3) % 2), (f // 3) % 2]
        mund = ["auf" if (f // 5) % 2 else "zu", "zu" if (f // 5) % 2 else "auf"]
        augen = ["zurueck", "zurueck"]
        if (f // 4) % 2:                                # es fliegen die Fetzen
            for dx, dy in ((-15, 1), (15, 6), (-14, 5), (14, 11)):
                b.setze(PX + dx, dy, (255, 215, 60))
    if DREHT <= f < SCHWINDEL:
        p = (f - DREHT) / (SCHWINDEL - DREHT)
        w = 8 * math.pi * p * p * (3 - 2 * p)
    if SCHWINDEL <= f < ZIEHT:                          # Sternchen vor den Augen
        augen = ["zu", "zu"]
        kipp = [round(0.6 * math.sin(f * 0.4)), round(0.6 * math.sin(f * 0.4 + 2))]
        for k in range(3):
            v = f * 0.25 + k * 2.1
            b.setze(PX + 9 * math.cos(v), 1 + math.sin(v), (255, 230, 80))
    if ZIEHT <= f < LOS:                                # zieht den Pfosten aus dem Schnee, plopp
        unten = 13 - round(weich(f, ZIEHT + 4, ZIEHT + 8))
        if f >= ZIEHT + 6:
            u = f - ZIEHT - 6
            for k in range(6):
                b.setze(PX - 5 + 2 * k, 13 - max(0, 3 - abs(u - 4)) - (k % 2), SCHNEE)
    x = PX + round(lauf)
    if f >= LOS:
        unten = 13 - huepft(f, 2, 7)
        mund = ["zu", "zu"]
    if f >= ZIEHT:
        b.rechteck(PX - 1, 14, 2, 1, (90, 104, 170))    # das Loch im Schnee
    if f >= LOS - 6:                                    # einig: beide Schilder zeigen nach rechts
        hoch = unten - 13
        b.rechteck(x - 1, 1 + hoch, 2, 13, HOLZ)
        b.rechteck(x, 1 + hoch, 1, 13, HOLZ_D)
        b.rechteck(x - 1, hoch, 2, 1, SCHNEE)
        schild(b, x, 2 + hoch, 10, ROT, True, augen[0], "zu")
        schild(b, x, 8 + hoch, 10, BLAU, True, augen[1], "zu")
    else:
        wegweiser(b, f, x, unten, w, augen, mund, kipp)
    # die Maus
    if f < FRAGT:
        mx, my, links = -5 + 18 * weich(f, 0, FRAGT - 4), 13 - (f // 4) % 2 * (f < FRAGT - 4), False
    elif f < LOS:
        mx, my, links = 13, 13, LINKS + 4 <= f < LINKS + 18
    else:
        mx, my, links = 13 + round(lauf), 13 - (f // 4) % 2 * (f < FEST), False
    if f >= FEST:
        my = 13 - huepft(f + 4, 2, 9)
    maus(b, mx, my, f, links=links, schal=(255, 215, 60), zu_=f > FEST and (f // 9) % 2 == 1)
    if FRAGT <= f < LINKS or DREHT - 6 <= f < DREHT + 24:
        frage(b, 12, 2)
    if f >= FEST + 2:
        herz(b, 58, 4)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 224)
