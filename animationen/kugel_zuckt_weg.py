"""Am Christbaum hängt ganz außen eine rote Kugel, und der Kater springt danach. Im letzten Augenblick zieht der Baum den Zweig hoch, denn er hat Augen und kichert, und beim zweiten Sprung wieder. Traurig dreht sich der Kater um, da lässt der Baum die Kugel genau vor seine Pfoten fallen, und er stupst sie vergnügt hin und her."""
from szene import szene
from _form import strich, tannenbaum
from _gestalten import wurf
from _krimskrams import wegpunkt
from _raffen import gerafft
from _rumpelkammer import lampen
from _schatulle import seitenkater
from _setzkasten import herzchen
from _stell import zimmer, zu

NAME = "kugel_zuckt_weg"
TITEL = "Der Baum, der den Kater neckt"
MODELL = "Opus 5.6"

WAND, BODEN, BODEN_D = (56, 44, 120), (206, 128, 76), (134, 80, 60)
GRUEN, HELL, ROT = (0, 125, 50), (30, 165, 75), (250, 40, 60)
KOMMT, S1, S2, KICHERT, TRAURIG, WIRFT, LIEGT, ENDE = 26, 40, 74, 96, 104, 140, 160, 240
BX = 17
LAMPEN = ((15, 3), (20, 5), (12, 7), (21, 9), (10, 11), (17, 12), (25, 11))


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, BODEN, BODEN_D)


def kugel(b, x, y):
    """Christbaumkugel 5×5 mit Kappe und Glanz, Mitte bei (x, y)."""
    x, y = round(x), round(y)
    b.rechteck(x - 1, y - 2, 3, 5, ROT)
    b.rechteck(x - 2, y - 1, 5, 3, ROT)
    b.setze(x - 1, y - 1, (255, 220, 220))
    b.setze(x, y - 3, (255, 214, 60))


def extra(bild, f, leer):
    froh = f >= LIEGT
    # wie hoch zieht der Baum seinen Zweig? 0 = hängt, 1 = ganz oben
    hoch = 0
    for t in (S1, S2):
        hoch = max(hoch, wegpunkt(f, ((t + 2, 0), (t + 7, 1), (t + 20, 1), (t + 28, 0))))
    kichert = S1 + 8 < f < S1 + 26 or S2 + 8 < f < TRAURIG or froh
    wackel = (f // 3) % 2 if kichert and not froh else 0
    tannenbaum(bild, BX, 0, 12)
    lampen(bild, LAMPEN, f)
    # der Zweig mit der Kugel ragt weit nach rechts heraus
    ex, ey = 35, 4 - 3 * hoch
    if WIRFT <= f < WIRFT + 10:
        ey = 4 - 2 * (1 - abs((f - WIRFT) / 5 - 1))
    strich(bild, [(BX + 5, 6), (28, 5 - 1.5 * hoch), (ex, ey)], GRUEN, 2)
    for q in range(5):                                  # Nadeln am Zweig
        zx = 24 + 2 * q + q // 2
        zy = 6 - 1.6 * hoch * q / 5 - (q > 1) - (2 * hoch if q > 3 else q > 3)
        bild.setze(zx, zy + (2 if q % 2 else -1), HELL)
    bild.setze(ex + 1, round(ey), HELL)
    bild.setze(ex + 2, round(ey) + 1, HELL)
    # das Gesicht des Baums
    for s in (-1, 1):
        x = BX + 2 * s
        if kichert and not froh and (f // 5) % 2 or zu(f, 50, 30):
            bild.rechteck(x - (s < 0), 6, 2, 1, (0, 60, 40))
        else:
            bild.rechteck(x - (s < 0), 5, 2, 2, (255, 255, 255))
            bild.setze(x + (s > 0), 6, (20, 14, 40))
    bild.rechteck(BX - 1, 9, 3, 1 + kichert, (250, 70, 100))
    if kichert:
        bild.setze(BX - 2, 8, (250, 70, 100))
        bild.setze(BX + 2, 8, (250, 70, 100))
    # die Kugel hängt am Zweig, bis er sie dem Kater schenkt
    if f < WIRFT + 6:
        bild.rechteck(ex + 1, round(ey) + 2, 1, 1, (255, 236, 160))
        kugel(bild, ex + 1, round(ey) + 5)
    # der Kater
    dy = 0
    for t in (S1, S2):
        if t <= f < t + 16:
            u = (f - t) / 15
            dy = round(4 * 4 * u * (1 - u))
    if f < TRAURIG:
        kx = wegpunkt(f, ((0, 74), (KOMMT, 48), (S1, 48), (S1 + 8, 46), (S1 + 16, 46), (S1 + 26, 48)))
        seitenkater(bild, kx, 13 - min(3, dy), f, links=True, geht=f < KOMMT)
    elif f < LIEGT + 6:                                 # er dreht sich weg und lässt den Kopf hängen
        seitenkater(bild, 54, 13, f, augen="zu" if f > TRAURIG + 8 else "auf", nickt=1 if f > TRAURIG + 8 else 0)
        if f > TRAURIG + 8:                             # gesenkte Lider
            bild.rechteck(53, 8, 2, 1, (150, 66, 20))
            bild.rechteck(56, 8, 2, 1, (150, 66, 20))
    else:
        kx = wegpunkt(f, ((LIEGT + 6, 54), (LIEGT + 16, 52)))
        hop = round(abs(((f % 14) - 7) / 7) * 2) if f > LIEGT + 16 else 0
        seitenkater(bild, kx, 13 - hop, f, links=True)
    if f >= WIRFT + 6:
        x, y = wurf(min(1, (f - WIRFT - 6) / (LIEGT - WIRFT - 6)), 36, 9, 41, 11, 1.0)
        if f > LIEGT + 16:                              # der Kater stupst sie immer wieder an
            u = (f - LIEGT - 16) % 28
            x -= 4 * u / 14 if u < 14 else 4 * (28 - u) / 14
        kugel(bild, x, min(11, y))
    if f > LIEGT + 22:
        herzchen(bild, 43, 1 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 196)
