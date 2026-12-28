"""Das Kind schiebt den Christbaum in die Stube, doch er ist viel zu hoch, und die Spitze biegt sich an der Decke um. Kaum lässt es los, schnellt sie wie eine Peitsche hoch, der Stern fliegt in hohem Bogen davon und landet genau auf dem Kopf des Katers, der nun selbst wie ein Christbaum leuchtet."""
from szene import szene
from _form import STUFEN, zeichen
from _gestalten import huepft
from _krimskrams import wegpunkt
from _neubau import kater, kind
from _rappelkiste import stube
from _rumpelkammer import lampen, spitzenstern
from _schublade import funkenkranz

NAME = "deckenbaum"
TITEL = "Der Baum ist zu hoch"
MODELL = "Opus 5.6"

WAND, BALKEN = (74, 92, 176), (150, 88, 64)
GRUEN, GRUEN_H, STAMM = (0, 150, 70), (50, 200, 100), (190, 116, 76)
DA, LOS, FLIEGT, LANDET, LEUCHTET, ENDE = 62, 78, 82, 102, 116, 206
BX, KX = 30, 54


def extra(bild, f, leer):
    stube(bild, leer, WAND)
    for e in (bild, leer):
        e.rechteck(0, 0, 64, 1, BALKEN)
    x = wegpunkt(f, ((6, -12), (DA, BX)))
    x = round(x)
    zieht = 6 <= f < DA
    ruck = (f // 4) % 2 if zieht else 0
    # der Baum: unten breit, oben an der Decke umgebogen
    halb = (3, 4, 3, 5, 6, 4, 6, 8, 9)
    for k, h in enumerate(halb):
        y = 4 + k
        bild.rechteck(x - h, y, 2 * h + 1, 1, GRUEN)
        if k + 1 == len(halb) or halb[k + 1] < h:
            bild.setze(x - h, y, GRUEN_H)
            bild.setze(x + h, y, GRUEN_H)
    bild.rechteck(x - 1, 13, 3, 1, STAMM)
    # die Spitze schleift nach links hinterher und schnellt dann nach rechts hinüber
    u = f - LOS
    if f < LOS:
        seite, s = 1.0, -1
    else:
        s = 1 if u < 4 or (u // 5) % 2 == 0 else -1
        seite = 1.0 if u < 30 else 0.8
        s = -s if u < 2 else s if u < 26 else 1
    for dx, y, hoch in ((0, 3, 2), (1, 2, 2), (3, 1, 2), (5, 1, 1)):
        px = round(x + s * dx * seite)
        bild.rechteck(px - 1, y, 3, hoch, GRUEN)
    if f < FLIEGT:
        spitzenstern(bild, x + s * 9, 1 + ruck, (255, 220, 60))
    if zieht and f % 6 < 3:                             # sie kratzt an der Decke, es rieselt
        for k in range(3):
            bild.setze(x - 5 + 5 * k, 1 + (f + 5 * k) % 4, (226, 210, 200))
    if f >= LEUCHTET:
        lampen(bild, [(x - 2, 6), (x + 3, 7), (x - 5, 8), (x + 1, 9), (x + 6, 11), (x - 3, 11), (x - 7, 12), (x + 2, 12)], f)
    # das Kind schiebt den Baum herein, tritt zurück und staunt
    froh = f >= LEUCHTET
    kx = x - 15 if f < LOS - 6 else wegpunkt(f, ((LOS - 6, BX - 15), (LOS + 8, 9)))
    kind(bild, kx, 13 - (huepft(f, 1, 7) if froh else 0), f, geht=zieht, versatz=6, froh=froh,
         arme="vor" if f < LOS - 6 else "hoch" if froh else "", mund="lacht" if froh else "o" if f >= LOS else "")
    # der Kater schläft, bis der Stern auf ihm landet
    if f < DA - 14:
        kater(bild, KX, 13, f, augen="zu")
    else:
        kater(bild, KX, 13 + (1 if LANDET <= f < LANDET + 4 else 0), f, augen="auf" if f < FLIEGT else "weit" if f < LEUCHTET else "froh", blick=-1)
    if FLIEGT <= f:                                     # der Stern fliegt im Bogen auf seinen Kopf
        p = min(1, (f - FLIEGT) / (LANDET - FLIEGT))
        sx = x + 9 + (KX - x - 10) * p
        sy = 1 - p if p < 1 else 1 if f < LANDET + 4 else 0
        spitzenstern(bild, sx, sy, (255, 220, 60))
    if f >= LEUCHTET:
        funkenkranz(bild, (f - LEUCHTET) % 30, KX - 1, 3, (255, 246, 170), 5, 9, 14)
    zeichen(bild, f, "ausruf", LANDET, 14, 43, 2, (255, 236, 90))


bilder = szene("kammer", [], [], ende=ENDE, extra=extra)
