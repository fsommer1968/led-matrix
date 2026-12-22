"""Der kleine Vogel will in den Süden, doch sein Koffer ist zu schwer, und er kommt nicht vom Boden weg. Er wirft Stiefel, Schal und Lampe hinaus, da geht der Koffer von selbst auf, und die Maus mit Sonnenbrille sitzt darin."""
import math

from szene import eff, szene
from _buehne import draussen, weich
from _form import mal
from _stell import platzer, stell, zu

NAME = "vogelkoffer"
TITEL = "Der schwere Koffer"
MODELL = "Opus 5.6"

HIMMEL = (40, 78, 150)
KOFFER, KOFFER_H, KOFFER_D, METALL = (205, 60, 50), (255, 120, 90), (130, 25, 35), (255, 215, 90)
VOGEL = ["...bbb...", "..bbbbb..", "..bbwkboo", "..bbbbbb.", "bbbbbwww.", ".bbbwwww.", "...www..."]
FLUEGEL_AUF = [".l.", "ll.", "lll", ".ll"]
FLUEGEL_AB = ["ll.", "lll", ".ll", "..l"]
VC = {"b": (30, 110, 255), "l": (120, 200, 255), "w": (255, 255, 255), "k": (10, 10, 30), "o": (255, 170, 30)}
KX = 30                                                 # Mitte des Koffers
ZIEHT1, MATT, AUF, WURF, ZU, ZIEHT2, SELBST, LACHT, ENDE = 14, 48, 62, (70, 86, 102), 118, 128, 160, 178, 242


def hinten(bild, f, leer):
    draussen(bild, leer, himmel=HIMMEL)


def koffer(bild, f, hub, offen):
    y = 13 - hub
    bild.rechteck(KX - 8, y - 3, 17, 4, KOFFER)
    bild.rechteck(KX - 8, y, 17, 1, KOFFER_D)
    bild.rechteck(KX - 6, y - 3, 1, 4, KOFFER_D)
    bild.rechteck(KX + 6, y - 3, 1, 4, KOFFER_D)
    bild.rechteck(KX - 1, y - 3, 3, 2, METALL)
    if offen <= 0:
        bild.rechteck(KX - 8, y - 4, 17, 1, KOFFER_H)
        bild.rechteck(KX - 2, y - 6, 5, 1, METALL)      # der Griff
        bild.setze(KX - 2, y - 5, METALL)
        bild.setze(KX + 2, y - 5, METALL)
    else:                                               # der Deckel klappt nach links hinten
        w = offen * 1.9
        for k in range(17):
            x = KX - 8 + k * math.cos(w)
            yy = y - 4 - k * math.sin(w) * 0.5
            bild.rechteck(round(x), max(0, round(yy)), 1, 2, KOFFER_H)


def dinge(bild, f):
    """Stiefel, Schal und Lampe fliegen heraus und bleiben im Schnee liegen."""
    for n, (t, zx) in enumerate(zip(WURF, (52, 7, 59))):
        u = f - t
        if u < 0:
            continue
        p = min(1, u / 16)
        x, y = round(KX + (zx - KX) * p), round(8 + 5 * p - 20 * p * (1 - p))
        if n == 0:
            bild.rechteck(x - 2, y - 4, 3, 5, (255, 190, 40))
            bild.rechteck(x - 2, y - 1, 5, 2, (255, 190, 40))
            bild.rechteck(x - 2, y - 4, 3, 1, (255, 255, 255))
        elif n == 1:                                    # der geringelte Schal, am Boden zusammengesunken
            for k in range(9):
                w = round(1.2 * math.sin(k * 0.8 + (u * 0.5 if p < 1 else 0)))
                bild.rechteck(x - 4 + k, y - 1 + (w if p < 1 else 0), 1, 2, (60, 200, 110) if k // 2 % 2 else (255, 255, 255))
        else:
            bild.rechteck(x, y - 4, 1, 4, (200, 205, 225))
            bild.rechteck(x - 1, y, 3, 1, (200, 205, 225))
            bild.rechteck(x - 1, y - 6, 3, 1, (255, 110, 190))
            bild.rechteck(x - 2, y - 5, 5, 1, (255, 110, 190))


def vogel(bild, f, x, y, schlaegt, links=False, matt=False, froh=False):
    z = list(VOGEL)
    if zu(f, 40) or matt or froh and (f // 12) % 2:
        z[2] = z[2].replace("wk", "ll")
    mal(bild, x, y, z, VC, links)
    fl = FLUEGEL_AUF if schlaegt and (f // 2) % 2 else FLUEGEL_AB
    s = 1 if links else -1
    if schlaegt:
        mal(bild, x + s * 1, y - (4 if (f // 2) % 2 else 1), fl, VC, links)
    else:
        bild.rechteck(round(x) - (1 if not links else 0), round(y) - 3, 2, 2, VC["l"])


def maus(bild, f):
    if f < SELBST + 4:
        return
    p = weich(f, SELBST + 4, SELBST + 14)
    y = 13 - 4 * p
    hub = (f // 7) % 2 if f >= LACHT else 0
    stell(bild, "maeuschen", KX + 1, y - hub, "schreck", 0)
    yy = round(y - hub) - 4
    bild.rechteck(KX - 2, yy, 5, 1, (15, 15, 30))       # Sonnenbrille
    bild.rechteck(KX - 2, yy, 2, 2, (15, 15, 30))
    bild.rechteck(KX + 1, yy, 2, 2, (15, 15, 30))
    bild.setze(KX - 2, yy, (120, 200, 255))
    bild.setze(KX + 1, yy, (120, 200, 255))
    if f >= LACHT:                                      # und ein kleiner Sonnenschirm
        for k in range(3):
            bild.rechteck(KX + 9 - k * 2, 2 + k, 1 + 4 * k, 1, (255, 225, 70) if k % 2 else (255, 80, 90))
        bild.rechteck(KX + 9, 5, 1, 4, (240, 240, 250))


def extra(bild, f, leer):
    zieht = ZIEHT1 <= f < MATT or ZIEHT2 <= f < SELBST - 6
    ruck = 0
    if ZIEHT1 + 8 <= f < MATT:                          # er hebt ihn kaum einen Fingerbreit
        ruck = 1 if (f // 5) % 3 == 0 else 0
    elif ZIEHT2 + 4 <= f < SELBST - 6:
        ruck = 1 if (f // 5) % 2 == 0 else 0
    offen = weich(f, AUF, AUF + 7) * (1 - weich(f, ZU, ZU + 6)) if f < SELBST else weich(f, SELBST, SELBST + 6)
    dinge(bild, f)
    if f >= SELBST:
        maus(bild, f)
    koffer(bild, f, ruck, offen)
    # Wo der Vogel gerade ist
    if f < ZIEHT1:
        p = weich(f, 0, ZIEHT1)
        vogel(bild, f, -6 + (KX + 6) * p, 6, True)
    elif zieht:
        vogel(bild, f, KX, 6 - ruck, True)
    elif f < AUF:                                       # völlig außer Atem
        p = weich(f, MATT, MATT + 8)
        vogel(bild, f, KX + 17 * p, 6 + 7 * p, p < 1, True, matt=p >= 1 and (f // 6) % 2 == 0)
    elif f < ZIEHT2:
        wirft = any(0 <= f - t < 6 for t in WURF)
        vogel(bild, f, KX + 17 - (2 if wirft else 0), 13 - (2 if wirft else 0), wirft, True)
    else:                                               # huch!
        p = weich(f, SELBST - 6, SELBST + 6)
        hub = (f // 7) % 2 if f >= LACHT else 0
        vogel(bild, f, KX + 18 * p, 6 + 7 * p - hub, p < 1, True, froh=f >= LACHT)
    platzer(bild, f, SELBST + 2, KX, 7, METALL, 7, 9)
    if MATT <= f < AUF or ZIEHT1 + 14 <= f < MATT:      # Schweißtropfen
        if (f // 4) % 2:
            bild.setze(KX - 7, 1, (255, 255, 255))
            bild.setze(KX + 7, 2, (255, 255, 255))


bilder = szene("kammer", [], [eff("frage", MATT + 4, 12, 55, 1), eff("ausruf", SELBST + 6, 12, 56, 1), eff("herz", LACHT + 6, 32, 20, 3)], ende=ENDE, hinten=hinten, extra=extra)
