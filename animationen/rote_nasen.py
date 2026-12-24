"""Das Rentier hat als Einziges eine rote Nase, die anderen kichern, und es lässt den Kopf hängen. Da hüpft die Maus, und eine rote Beere plumpst ihr vom Zweig genau auf die Nase, und dann dem Hasen und dann dem Bären. Nun haben alle vier rote Nasen, und das Rentier strahlt."""
from szene import szene
from _beiwerk import ausruf
from _gestalten import huepft
from _raffen import gerafft
from _setzkasten import SCHATTEN, SCHNEE, nacht
from _zauberkiste import NASE_IN, KOEPFE, kopf

NAME = "rote_nasen"
TITEL = "Heute tragen alle Rot"
MODELL = "Opus 5.6"

ROT, BLATT, BLATT_H = (255, 32, 44), (0, 140, 70), (60, 200, 100)
ORTE = {"rentier": 8, "maus": 25, "hase": 39, "baer": 53}
KICHERN, TRAURIG, STILL, ALLE, ENDE = 14, 42, 66, 192, 262
SPRUNG = {"maus": 84, "hase": 118, "baer": 152}         # bei jedem Sprung fällt eine Beere
FALL = 9


def hinten(bild, f, leer):
    nacht(bild, leer, ())


def zweig(b, f):
    """Stechpalmenzweig am oberen Rand mit einer Beere über jedem, der noch keine hat."""
    b.rechteck(20, 0, 40, 1, BLATT)
    for x in (21, 28, 35, 42, 49, 56):
        b.rechteck(x, 1, 3, 1, BLATT_H)
    for art, t in SPRUNG.items():
        if f < t + 4:
            b.rechteck(ORTE[art] - 1, 1, 3, 2, ROT)
            b.setze(ORTE[art] - 1, 1, (255, 200, 200))


def extra(bild, f, leer):
    zweig(bild, f)
    alle = f >= ALLE
    kichert = KICHERN <= f < STILL
    for n, (art, x) in enumerate(ORTE.items()):
        hop, augen = 0, "auf"
        if art == "rentier":
            rot = True
            if TRAURIG <= f < SPRUNG["maus"] + 14:
                hop, augen = 0, "zu"
            elif alle:
                hop, augen = huepft(f, 1, 9), "froh" if (f // 14) % 3 else "auf"
            elif f % 50 in (20, 21, 22):
                augen = "zu"
        else:
            t = SPRUNG[art]
            rot = f >= t + 4 + FALL
            if kichert:
                hop, augen = huepft(f + 3 * n, 1, 5), "froh"
            elif t <= f < t + 8:
                hop = huepft(f - t, 1, 8)
            elif t + 4 + FALL <= f < t + 28:
                hop, augen = huepft(f, 1, 7), "froh"
            elif alle:
                hop, augen = huepft(f + 3 * n, 1, 9), "froh" if (f // 14 + n) % 3 else "auf"
            elif (f + 17 * n) % 50 in (20, 21, 22):
                augen = "zu"
        kopf(bild, art, x, 13 - hop, augen, rot, glanz=True)
        if art != "rentier" and t + 4 <= f < t + 4 + FALL:      # die Beere fällt
            ziel = 13 - len(KOEPFE[art]) + 1 + NASE_IN[art][0] + (art == "hase")
            y = 1 + (ziel - 2) * ((f - t - 4) / FALL) ** 2
            bild.rechteck(x - 1, round(y), 3, 3, ROT)
            bild.setze(x - 1, round(y), (255, 200, 200))
    if TRAURIG + 4 <= f < SPRUNG["maus"] + 8:           # eine Träne
        u = (f - TRAURIG) % 16
        if u < 12:
            bild.rechteck(5, 9 + u // 4, 1, 2, (120, 200, 255))
    if SPRUNG["maus"] + 16 <= f < SPRUNG["maus"] + 30:
        ausruf(bild, 17, 1)
    bild.rechteck(0, 14, 64, 1, SCHNEE)
    bild.rechteck(0, 15, 64, 1, SCHATTEN)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 164)
