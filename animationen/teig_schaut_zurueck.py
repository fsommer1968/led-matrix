"""Auf dem Tisch liegt ein großer heller Teig, und die Maus sticht links ein rundes Plätzchen aus und rechts eines und darunter einen Mond. Da haben die drei Löcher auf einmal Augen und einen Mund, und der Teig lacht sie an. Vor Schreck wirft sie ihm ein Plätzchen in den Mund, und er kaut und leckt sich die Lippen."""
import math

from szene import szene
from _beiwerk import ausruf
from _form import anteil, oval
from _gestalten import huepft, maus, wurf
from _raffen import gerafft
from _rappelkiste import runde
from _stell import zu

NAME = "teig_schaut_zurueck"
TITEL = "Der Teig schaut zurück"
MODELL = "Opus 5.6"

TISCH, TISCH_H = (40, 84, 128), (52, 100, 150)          # blaue Tischdecke
TEIG, TEIG_D, LOCH = (255, 226, 160), (222, 176, 104), (40, 20, 52)
KEKS, KEKS_D = (246, 178, 92), (206, 126, 58)
STICH, STICH_D = (236, 48, 76), (166, 24, 60)
CX, CY = 32, 7
AUGE_L, AUGE_R, MUND = (24, 5), (40, 5), (32, 10)
EINS, ZWEI, DREI, WEG, WACH, WIRFT, KAUT, LECKT, ENDE = 22, 58, 94, 122, 138, 172, 188, 222, 284


def ausgestochen(b, x, y, f):
    """Ausgestochenes rundes Plätzchen."""
    x, y = round(x), round(y)
    runde(b, x, y, 2.2, KEKS)
    b.setze(x - 1, y, KEKS_D)
    b.setze(x + 1, y + 1, KEKS_D)
    b.setze(x + 1, y - 1, KEKS_D)


def mondkeks(b, x, y):
    for dx in range(-4, 5):
        h = round(2 * (dx / 4) ** 2)
        b.rechteck(round(x) + dx, round(y) + 1 - h, 1, 2, KEKS)


def ringform(b, x, y):
    """Ausstecher von oben: ein roter Ring."""
    for k in range(20):
        w = k * math.pi / 10
        b.setze(x + 3.1 * math.cos(w), y + 3.1 * math.sin(w), STICH if k < 12 else STICH_D)


def extra(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, TISCH)
        for x in range(0, 64, 8):                       # Karos
            b.rechteck(x, 0, 1, 16, TISCH_H)
        for y in (3, 11):
            b.rechteck(0, y, 64, 1, TISCH_H)
    oval(bild, CX, CY + 1, 18, 6.7, TEIG_D)
    oval(bild, CX, CY, 18, 6.7, TEIG)
    wach = f >= WACH
    kaut = KAUT <= f < LECKT
    # die drei Löcher; wach sind sie Augen und Mund
    for k, (x, y) in enumerate((AUGE_L, AUGE_R)):
        if f >= (EINS, ZWEI)[k] + 10:
            if wach and (zu(f, 44, 26) or f > LECKT and (f // 10) % 2):
                bild.rechteck(x - 2, y, 5, 1, LOCH)
            else:
                runde(bild, x, y, 2.2, LOCH)
                if wach:                                # ein Glanzpunkt wandert dorthin, wo die Maus steht
                    bild.rechteck(x + (0 if f < WACH + 8 else 1), y - 1, 2, 2, (255, 255, 255))
    if f >= DREI + 10:
        x, y = MUND
        if kaut:
            bild.rechteck(x - 3, y + (f // 5) % 2, 7, 1, LOCH)
            for s in (-1, 1):                           # volle Backen
                runde(bild, x + 8 * s, y - 1, 1.5, (255, 170, 130))
        elif WIRFT - 6 <= f < KAUT:                     # weit offen
            oval(bild, x, y, 4, 2.4, LOCH)
        else:
            for dx in range(-5, 6):
                h = round(2 * (dx / 5) ** 2)
                bild.rechteck(x + dx, y + 1 - h, 1, 2, LOCH)
            if f >= LECKT:                              # die Zunge fährt über die Lippen
                q = x + round(3 * math.sin((f - LECKT) * math.pi / 14)) if f < LECKT + 42 else x
                bild.rechteck(q - 1, y + 2, 3, 2, (255, 110, 140))
    # die Plätzchen hüpfen heraus und bleiben daneben liegen
    for k, (t, ort, ziel) in enumerate(((EINS, AUGE_L, (60, 3)), (ZWEI, AUGE_R, (54, 3)))):
        p = anteil(f, t + 10, t + 24)
        if f >= t + 10:
            x, y = wurf(p, *ort, *ziel, 2.2)
            if k == 1 and f >= WIRFT:                   # dieses fliegt zurück in den Mund
                q = anteil(f, WIRFT, KAUT)
                x, y = wurf(q, *ziel, *MUND, -2)    # unter dem Auge hindurch
                if q >= 1:
                    continue
            ausgestochen(bild, x, y, f)
    if f >= DREI + 10:
        p = anteil(f, DREI + 10, DREI + 24)
        x, y = wurf(p, *MUND, 6, 7, -1)
        mondkeks(bild, x, y)
    # die Maus mit dem Ausstecher hüpft von einer Stelle zur nächsten
    def ort(k):
        return (AUGE_L, AUGE_R, MUND)[k]
    halte = ((EINS - 12, (7, 11)), (EINS, ort(0)), (EINS + 10, ort(0)), (ZWEI - 10, ort(0)), (ZWEI, ort(1)), (DREI - 10, ort(1)), (DREI, ort(2)), (WEG - 8, ort(2)), (WEG, (59, 14)))
    x, y = halte[0][1]
    h = 0
    for (t0, a), (t1, c) in zip(halte, halte[1:]):
        if t0 <= f < t1:
            p = (f - t0) / (t1 - t0)
            x, y = a[0] + (c[0] - a[0]) * p, a[1] + (c[1] - a[1]) * p
            h = 3 * math.sin(math.pi * p) if a != c else 0
            break
        if f >= t1:
            x, y = c
    drauf = EINS - 12 <= f < WEG - 8
    if drauf and f < DREI:
        ringform(bild, x, y - h * 0.6)
    elif DREI <= f < WEG - 8:                           # für den Mund nimmt sie die Mondform
        for dx in range(-6, 7):
            h2 = round(2.4 * (dx / 6) ** 2)
            bild.rechteck(MUND[0] + dx, MUND[1] - h2, 1, 1, STICH)
            bild.rechteck(MUND[0] + dx, MUND[1] + 3 - h2 - (abs(dx) > 4), 1, 1, STICH_D)
    if f >= WEG:
        froh = f >= LECKT
        hop = huepft(f, 2, 8) if froh or WACH <= f < WACH + 16 else 0
        maus(bild, 59, 14 - hop, f, links=True, schal=(255, 90, 120))
    elif f < EINS - 12:
        ringform(bild, 7, 11)
        maus(bild, 7, 10, f, schal=(255, 90, 120))
    else:
        maus(bild, x, max(4, y - 1 - h + (1 if f < WEG - 8 else 1)), f, schal=(255, 90, 120))
    if WACH + 2 <= f < WIRFT - 4:
        ausruf(bild, 53, 9)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 210)
