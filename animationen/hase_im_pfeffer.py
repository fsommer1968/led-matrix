"""Die Maus mahlt mit der großen Mühle Pfeffer für die Pfefferkuchen, und der Berg in der Schüssel wird höher und höher. Da wackelt er, und zwei lange Ohren kommen heraus, denn der Hase liegt im Pfeffer, er niest, die Maus niest, und der Bär niest so kräftig, dass der ganze Pfeffer davonfliegt."""
import math

from szene import szene
from _beiwerk import ausruf, baer
from _buehne import weich
from _figurinen import HASE, HASEF
from _form import mal
from _gestalten import maus
from _raffen import gerafft
from _sammelkiste import niesen
from _stell import zimmer
from _truhe import Ausschnitt

NAME = "hase_im_pfeffer"
TITEL = "Der Hase im Pfeffer"
MODELL = "Opus 5.6"

WAND = (24, 84, 96)
PFEFFER, PFEFFER_H, PFEFFER_D = (124, 110, 150), (186, 176, 206), (70, 58, 100)
HOLZ, HOLZ_H, HOLZ_D, STAHL = (214, 130, 72), (255, 190, 120), (150, 84, 60), (214, 224, 248)
MX, CX, BX = 9, 28, 53
VOLL, OHREN, HASCHI, MAUSCHI, HOLT, PUST, LEER, ENDE = 78, 84, 124, 142, 158, 178, 194, 254


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, (150, 92, 70), (92, 52, 60))


def koerner(x, y):
    q = (x * 7 + y * 13 + x * y) % 5
    return PFEFFER_H if q == 0 else PFEFFER_D if q == 1 else PFEFFER


def extra(bild, f, leer):
    # die Pfeffermühle: ein Kasten mit Kurbel, und auf der Kurbel fährt die Maus im Kreis
    dreht = 8 <= f < VOLL
    bild.rechteck(MX - 5, 9, 11, 5, HOLZ)
    bild.rechteck(MX - 5, 9, 11, 1, HOLZ_H)
    bild.rechteck(MX - 3, 11, 5, 2, HOLZ_D)
    bild.setze(MX - 1, 11, (255, 226, 130))
    bild.rechteck(MX - 3, 8, 7, 1, STAHL)
    bild.rechteck(MX - 2, 7, 5, 1, STAHL)
    w = 0.32 * (min(f, VOLL) - 8) if f >= 8 else 0
    kx = MX + 4 * math.cos(w)
    bild.rechteck(MX, 6, 1, 1, STAHL)
    bild.rechteck(round(min(MX, kx)), 5, abs(round(kx) - MX) + 1, 1, STAHL)
    bild.setze(kx, 5, (240, 60, 80))
    bild.rechteck(MX + 6, 10, 3, 1, STAHL)              # der Ausguss
    mz = MAUSCHI - 6 <= f < MAUSCHI + 8 or PUST <= f < LEER or f > LEER + 16 and (f // 8) % 2
    maus(bild, kx, 4, f, links=dreht and math.sin(w) > 0, zu_=mz)
    niesen(bild, kx + 4, 3, f - MAUSCHI, weit=11)
    # Pfeffer rieselt in die Schüssel
    if dreht:
        for k in range(4):
            u = (f + 3 * k) % 12
            if u < 9:
                bild.setze(MX + 9 + u * 0.8, 9 + (u * u) / 26 - (u < 5), PFEFFER_H if k % 2 else PFEFFER)
    weg = weich(f, PUST + 2, LEER)
    hoch = 5 * weich(f, 12, VOLL)
    wackelt = round(math.sin(f * 1.1)) if VOLL <= f < OHREN + 16 else 0
    hoehe = {}
    for x in range(CX - 8, CX + 9):                     # der Berg
        d = (x - CX - wackelt) / 8.6
        hoehe[x] = round(hoch * (1 - weg) * max(0, math.cos(d * math.pi / 2)) ** 0.8)
        for y in range(10 - hoehe[x], 10):
            bild.setze(x, y, koerner(x, y))
    # der Hase im Pfeffer: erst nur die Ohren, dann schaut der Kopf aus dem Berg
    hy = 18 - 6 * weich(f, OHREN, OHREN + 8) - 2 * weich(f, OHREN + 18, OHREN + 30)
    if HASCHI - 10 <= f < HASCHI:
        hy -= 1
    if f >= PUST - 4:                                   # er duckt sich, bis der Sturm vorbei ist
        hy += 9 * weich(f, PUST - 4, PUST + 2) - 7 * weich(f, LEER + 4, LEER + 14)
    if f >= OHREN:
        z = list(HASE)
        if HASCHI - 8 <= f < HASCHI + 8 or f % 50 < 3 or f > LEER + 20 and (f // 9) % 2:
            z[3] = ".pwwp."
        mal(Ausschnitt(bild, CX - 4, 0, CX + 4, 9 if f >= LEER else 7 if f >= OHREN + 18 else 6), CX, hy, z, HASEF)
    for k, w in enumerate((9, 9, 8, 7)):                # die Schüssel
        bild.rechteck(CX - w, 10 + k, 2 * w + 1, 1, (255, 255, 255) if k == 0 else (90, 170, 255) if k == 2 else (214, 226, 255))
    niesen(bild, CX + 4, hy - 3, f - HASCHI, weit=17)
    # der Bär holt Luft und niest
    holt = weich(f, HOLT, PUST - 2) - weich(f, PUST, PUST + 5)
    bx = BX + round(3 * holt) - (2 if PUST <= f < LEER else 0)
    baer(bild, bx, 13 - round(holt), f, zu_=HOLT <= f < LEER, schreck=False, froh=f > LEER + 20)
    if PUST <= f < LEER:
        bild.rechteck(bx - 1, 6, 2, 3, (60, 20, 40))
        for k in range(5):                              # der Sturm bläst alles nach links davon
            for q in range(6):
                x = bx - 7 - (f - PUST) * 3.2 - 9 * k - q
                y = 6 + 0.8 * k + round(0.8 * math.sin(x * 0.4))
                if 0 <= x < bx - 7:
                    bild.setze(x, y, (225, 240, 255))
        for k in range(26):
            u = (f - PUST - (k % 5)) / 14
            if 0 < u < 1:
                x, y = CX + (k * 5) % 15 - 7 - 52 * u, 7 + k % 4 - 1.4 * u + math.sin(u * 6 + k)
                if y >= 0:
                    bild.setze(x, y, (PFEFFER, PFEFFER_H, PFEFFER_D)[k % 3])
    if VOLL + 4 <= f < OHREN + 22:
        ausruf(bild, 20, 0)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)
