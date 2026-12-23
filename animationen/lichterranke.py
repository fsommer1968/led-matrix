"""Der Christbaum ist noch ganz kahl, da steckt die Maus ein buntes Lämpchen in den Blumentopf und gießt es. Eine grüne Ranke wächst heraus und wickelt sich rund um den Baum hinauf, überall gehen kleine Lichter auf wie Blüten, und ganz oben öffnet sich eine Knospe, und es ist der Stern."""
import math

from szene import szene
from _buehne import weich
from _figurinen import stern
from _form import mal, tannenbaum
from _gestalten import huepft, maus
from _raffen import gerafft
from _stell import zimmer

NAME = "lichterranke"
TITEL = "Die Lichterranke"
MODELL = "Opus 5.6"

WAND = (50, 38, 100)
BAUM, TOPF = 45, 23                                     # Mitte des Baums, Mitte des Blumentopfs
RANKE, RANKE_D = (150, 246, 80), (90, 190, 60)
LICHT = ((255, 70, 90), (255, 220, 60), (90, 180, 255), (255, 120, 220), (255, 150, 50))
# Weg der Ranke; None = hinter dem Baum herum
WEG = [(23, 4), (24, 3), (27, 3), (31, 6), (34, 11), (36, 12), (53, 10), None, (38, 9), (51, 7), None, (41, 6), (48, 4), None, (43, 3), (45, 2)]
STECKT, GIESST, WAECHST, OBEN, BLUEHT, ENDE = 34, 56, 76, 176, 190, 254
KANNE = ["..k.....", ".k.kk..b", "kbbbb.b.", "kbbbbb..", ".bbbb..."]


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND)
    for b in (bild, leer):
        tannenbaum(b, BAUM, 2, 12)


def punkte():
    """Alle Bildpunkte der Ranke der Reihe nach; hinter dem Baum wächst sie unsichtbar weiter."""
    liste, vor = [], None
    for p in WEG:
        if p is None:
            liste += [None] * 6
            vor = None
            continue
        if vor:
            n = max(abs(p[0] - vor[0]), abs(p[1] - vor[1]))
            for k in range(1, n + 1):
                liste.append((round(vor[0] + (p[0] - vor[0]) * k / n), round(vor[1] + (p[1] - vor[1]) * k / n)))
        else:
            liste.append(p)
        vor = p
    return liste


ALLE = punkte()
LAMPEN = [k for k, p in enumerate(ALLE) if p and k > 17 and k % 4 == 1]


def extra(bild, f, leer):
    # die Ranke
    n = round(len(ALLE) * min(1, max(0, (f - WAECHST) / (OBEN - WAECHST))))
    for k, p in enumerate(ALLE[:n]):
        if p:
            bild.setze(*p, RANKE if k % 3 else RANKE_D)
            if k in (4, 9):                            # Blättchen
                bild.setze(p[0], p[1] - 1, RANKE)
                bild.setze(p[0] + 1, p[1] - 1, RANKE)
    for i, k in enumerate(LAMPEN):
        if n > k + 3:
            x, y = ALLE[k]
            c = LICHT[i % 5]
            if (f // 10 + i) % 4 == 0 and f > OBEN:
                c = tuple(v * 2 // 3 for v in c)
            bild.setze(x, y, c)
            bild.setze(x, y + 1, c)
    if n and n < len(ALLE) and ALLE[n - 1]:
        bild.setze(*ALLE[n - 1], (230, 255, 170))
    # der Blumentopf
    bild.rechteck(TOPF - 4, 10, 9, 1, (255, 150, 90))
    bild.rechteck(TOPF - 3, 11, 7, 3, (226, 104, 60))
    bild.rechteck(TOPF - 3, 9, 7, 1, (120, 66, 60))
    # ganz oben: erst eine Knospe, dann der Stern
    if f >= OBEN:
        if f < BLUEHT:
            dick = f >= OBEN + 7
            bild.rechteck(BAUM - 1, 0 if dick else 1, 3, 3 if dick else 2, (255, 120, 190))
            bild.setze(BAUM, 0 if dick else 1, (255, 210, 235))
        else:
            stern(bild, BAUM, 2)
    # das Lämpchen
    froh = f >= BLUEHT + 4
    mx = 13
    if f < STECKT + 6:
        q = weich(f, STECKT - 8, STECKT)
        lx, ly = 17 + (TOPF - 17) * q, 12 - 4 * q - 4 * math.sin(math.pi * q)
    else:
        lx, ly = TOPF, 8
    bild.setze(lx, ly, (214, 220, 240))
    bild.rechteck(round(lx) - 1, round(ly) - 2, 3, 2, (255, 80, 90))
    bild.setze(lx, round(ly) - 3, (255, 80, 90))
    bild.setze(round(lx) - 1, round(ly) - 2, (255, 210, 200))
    # die Gießkanne steht erst auf dem Boden, dann gießt die Maus
    p = weich(f, GIESST - 10, GIESST - 2) * (1 - weich(f, WAECHST + 10, WAECHST + 18))
    kx, ky = 5 + 9 * p, 13 - 5 * p
    mal(bild, kx, ky, KANNE, {"k": (120, 190, 255), "b": (60, 120, 240)})
    if GIESST <= f < WAECHST + 10:
        for k in range(4):
            u = (f + 3 * k) % 12
            if ky - 3 + u * 0.5 < 9:
                bild.setze(kx + 4 + u // 4, ky - 3 + u * 0.5, (170, 225, 255))
    # die Maus
    hops = huepft(f, 2, 8) if froh else 1 if STECKT - 8 <= f < STECKT else 0
    maus(bild, mx, 13 - hops, f, zu_=froh and (f // 9) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)
