"""Auf dem Fernseher von Maus und Kater flimmert es nur grau, da schaut das Rentier herein, und kaum hält es sein Geweih daneben, ist das Bild bunt und klar. Es geht, und es flimmert wieder, da stellen ihm die beiden schnell einen Teller Kekse hin, und es bleibt."""
from szene import eff, gestalt, szene
from _buehne import huepft, weich
from _form import mal
from _gestalten import maus
from _raffen import gerafft
from _stell import zimmer, zu
from _tiere import rentier

NAME = "geweihantenne"
TITEL = "Die Geweihantenne"
MODELL = "Opus 5.6"

WAND, BODEN, BODEN_D = (62, 34, 104), (180, 104, 56), (104, 56, 30)
KASTEN, KASTEN_D, KNOPF = (232, 140, 60), (150, 84, 40), (255, 235, 180)
TX, TB = 26, 19                                         # Fernseher: linke Kante und Breite
KF = {"a": (255, 125, 20), "b": (20, 14, 34), "c": (255, 225, 190), "p": (255, 150, 170)}
SITZT = gestalt("kater", "sitzt")[0]
RX = 54                                                 # hier hilft das Geweih
KOMMT, KLAR1, GEHT, WEG, HOLT, STELLT, KLAR2, ENDE = 30, 54, 86, 102, 112, 134, 156, 254


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, boden=BODEN, dunkel=BODEN_D)


def klar(f):
    return KLAR1 <= f < GEHT + 4 or f >= KLAR2


def fernseher(bild, f):
    bild.rechteck(TX, 3, TB, 10, KASTEN)
    bild.rechteck(TX, 12, TB, 1, KASTEN_D)
    bild.rechteck(TX + 2, 13, 2, 1, KASTEN_D)
    bild.rechteck(TX + TB - 4, 13, 2, 1, KASTEN_D)
    for y in (5, 8):
        bild.rechteck(TX + TB - 3, y, 2, 2, KNOPF)
    x0, b = TX + 1, TB - 5
    if not klar(f):                                     # Geflimmer
        for y in range(8):
            for k in range(b):
                g = ((k // 2 * 7 + y * 5 + f // 3 * 11) * (y + 3 + f // 3 % 5)) % 7
                bild.setze(x0 + k, 4 + y, (210, 214, 226) if g < 2 else (120, 124, 144) if g < 4 else (56, 58, 78))
        return
    u = f if f < WEG else f - KLAR2                     # ein bunter Film: Sonne, Wiese, ein Drachen steigt
    bild.rechteck(x0, 4, b, 5, (90, 200, 255))
    bild.rechteck(x0, 9, b, 3, (70, 210, 90))
    bild.rechteck(x0 + b - 4, 4, 3, 3, (255, 235, 70))
    hx = x0 + 1 + (u // 5) % (b - 4)                    # ein roter Ball hüpft über die Wiese
    hy = 9 - (0, 2, 3, 2)[(u // 3) % 4]
    bild.rechteck(hx, hy, 3, 3, (255, 50, 80))
    bild.setze(hx, hy, (255, 200, 210))
    bild.setze(x0 + 2, 11, (255, 255, 255))
    bild.setze(x0 + 9, 10, (255, 230, 80))


def extra(bild, f, leer):
    # die alte Antenne auf dem Kasten
    m = TX + TB // 2
    for k in range(3):
        bild.setze(m - 1 - k, 2 - k, (200, 204, 226))
        bild.setze(m + 1 + k, 2 - k, (200, 204, 226))
    fernseher(bild, f)
    # das Rentier: kommt, geht wieder, kommt zurück und bleibt
    if f < GEHT:
        x, geht, links = 72 - (72 - RX) * weich(f, KOMMT, KLAR1), KOMMT < f < KLAR1, True
    elif f < STELLT:
        x, geht, links = RX + (72 - RX) * weich(f, GEHT, WEG), f < WEG, False
    else:
        x, geht, links = 72 - (72 - RX) * weich(f, STELLT + 2, KLAR2), f < KLAR2, True
    rentier(bild, x, 13, f, links=links, geht=geht, frisst=f > KLAR2 + 6)
    if klar(f) and f > KLAR1:                           # Funkwellen vom Geweih zur Antenne
        for k in range(3):
            if (f // 4) % 4 > k:
                bild.rechteck(44 - 3 * k, 0 + k % 2, 2, 1, (255, 240, 120))
    # Kater und Maus sitzen davor
    froh = KLAR1 + 4 < f < GEHT or f > KLAR2 + 4
    hopp = huepft(f, 2, 9) if froh else 0
    z = list(SITZT)
    if zu(f, 47, 12):
        z[2] = z[2].replace("b", "a")
    mal(bild, 7, 13 - (hopp if not f > KLAR2 + 40 else 0), z, KF)
    # die Maus holt den Teller und kommt zurück
    mx, links, laeuft = 18, False, False
    if HOLT <= f < STELLT:
        mx, laeuft = 18 + 24 * weich(f, HOLT, STELLT), True
    elif STELLT <= f < STELLT + 20:
        mx, links, laeuft = 42 - 24 * weich(f, STELLT, STELLT + 20), True, True
    maus(bild, mx, 13 - (hopp if not laeuft else (f // 3) % 2), f, links=links, versatz=9)
    tx = mx + 5 if f < STELLT else 47
    if f >= HOLT:                                       # Teller mit Keksen
        rest = 3 - (f > KLAR2 + 24) - (f > KLAR2 + 54)
        y = 11 if f < STELLT else 13
        bild.rechteck(round(tx) - 2, y, 5, 1, (245, 245, 255))
        for k in range(rest):
            bild.rechteck(round(tx) - 2 + 2 * k - (k > 1), y - 1 - (k == 2), 2, 1, (255, 190, 90))


bilder = gerafft(szene("kammer", [], [eff("frage", 14, 20, 12, 1), eff("ausruf", WEG - 2, 14, 13, 1), eff("herz", KLAR2 + 20, 26, 14, 4)], ende=ENDE, hinten=hinten, extra=extra), 222)
