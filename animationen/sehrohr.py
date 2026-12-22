"""Unter dem Eis fährt die Maus im gelben Unterseeboot und streckt ihr Sehrohr hinaus, um das Feuerwerk zu sehen, und der Pinguin wundert sich. Es verschwindet, taucht hinter ihm wieder auf, und beim dritten Mal hebt es ihn hoch in die Luft, und er hat den besten Platz von allen."""
import math

from szene import eff, szene
from _buehne import weich
from _form import mal
from _pfad import pfad
from _stell import bluete, platzer, zu

NAME = "sehrohr"
TITEL = "Das Sehrohr"
MODELL = "Opus 5.6"

HIMMEL, EIS, EIS_D, WASSER = (14, 22, 88), (240, 247, 255), (150, 195, 240), (0, 74, 150)
GELB, GELB_H, GELB_D, ROHR, ROHR_D = (255, 200, 30), (255, 235, 130), (205, 130, 10), (255, 120, 40), (190, 70, 20)
PINGUIN = [".sss..", ".swkoo", "ssssss", "swwws.", "swwws.", ".o.o.."]
PC = {"s": (48, 66, 160), "w": (255, 255, 255), "k": (10, 10, 25), "o": (255, 170, 20)}
FEUER = [(16, 52, 0), (46, 8, 1), (78, 30, 2), (110, 58, 3), (142, 10, 4), (176, 18, 0), (190, 50, 1), (206, 12, 2), (218, 56, 3)]
BUNT = [(255, 90, 130), (90, 220, 255), (255, 215, 80), (190, 130, 255), (120, 240, 130)]
# Weg des Bootes (Mitte) und Höhe des Sehrohrs (oberste Zeile, 10 = eingefahren)
BOOT = [(0, -12, 0), (22, 14, 0), (62, 14, 0), (84, 50, 0), (120, 50, 0), (142, 32, 0), (300, 32, 0)]
HOCH = [(0, 10, 0), (24, 10, 0), (32, 5, 0), (56, 5, 0), (60, 10, 0), (86, 10, 0), (94, 5, 0), (114, 5, 0), (118, 10, 0), (148, 10, 0), (158, 6, 0), (300, 6, 0)]
HEBT, OBEN, ENDE = 148, 158, 240


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 10, HIMMEL)
        b.rechteck(0, 10, 64, 1, EIS)
        b.rechteck(0, 11, 64, 1, EIS_D)
        b.rechteck(0, 12, 64, 4, WASSER)
    for t, x, c in FEUER:
        bluete(bild, f, t, x, 4, BUNT[c], HIMMEL, 4)


def boot(bild, f):
    x = round(pfad(f, BOOT)[0])
    y = 13
    bild.rechteck(x - 8, y - 1, 17, 4, GELB)
    bild.rechteck(x - 7, y - 2, 15, 1, GELB_H)
    bild.rechteck(x + 9, y, 1, 2, GELB)
    bild.rechteck(x - 8, y + 2, 17, 1, GELB_D)
    dreht = (f // 3) % 2                                # die Schraube
    bild.rechteck(x - 10, y - 1 + dreht, 1, 3 - dreht, (235, 240, 255))
    for px in (x - 5, x + 4):                           # zwei Bullaugen, vorn sitzt die Maus
        bild.rechteck(px - 1, y - 1, 4, 3, (150, 225, 255))
    bild.rechteck(x + 4, y - 1, 3, 3, (188, 190, 212))
    bild.setze(x + 3, y - 1, (255, 120, 160))
    bild.setze(x + 6, y, (255, 120, 160))
    if not zu(f, 40):
        bild.setze(x + 5, y, (10, 10, 20))
    for k in range(3):                                  # Luftblasen
        u = (f + 9 * k) % 27
        if any(a <= f < b for a, b in ((0, 22), (62, 84), (120, 142))):
            bild.setze(x - 12 - u * 0.5, 14 - u * 0.1, (190, 230, 255))


def sehrohr(bild, f):
    x = round(pfad(f, BOOT)[0])
    o = round(pfad(f, HOCH)[0])
    if o >= 10:
        return
    bild.rechteck(x - 1, 10, 3, 2, WASSER)              # das Loch im Eis
    bild.rechteck(x, o, 1, 12 - o, ROHR)
    # der Kopf mit der Linse dreht sich hin und her
    if f < HEBT:
        nach = 1 if (f // 9) % 2 else -1
        if 94 <= f:
            nach = -1                                   # es schaut den Pinguin von hinten an
        bild.rechteck(x - 1, o, 3, 2, ROHR)
        bild.rechteck(x - 1, o - 1, 3, 1, ROHR_D)
        bild.rechteck(x + 2 * nach, o, 1, 2, (150, 235, 255))
    else:
        bild.rechteck(x - 2, o, 5, 1, ROHR)
        bild.rechteck(x - 1, o + 1, 3, 1, ROHR_D)


def pinguin(bild, f):
    y, links, geht, x = 9, True, False, 38
    if f < 34:
        x = 38
    elif f < 58:                                        # was ist das denn? er watschelt hin
        x, geht = 38 - 16 * weich(f, 38, 54), 38 <= f < 54
    elif f < 98:                                        # weg! er schaut in das Loch
        x = 22 - 4 * weich(f, 62, 70)
        geht = 62 <= f < 70
    elif f < 116:                                       # huch, hinter ihm!
        x, links, geht = 18 + 24 * weich(f, 100, 114), False, True
        if f < 102:
            x, y = 18, 9 - round(3 * math.sin(math.pi * (f - 98) / 4))
    elif f < HEBT:
        x, links = 42 - 10 * weich(f, 124, 138), 124 <= f
        geht = 124 <= f < 138
    else:                                               # und hinauf mit ihm
        x = 32
        y = min(9, round(pfad(f, HOCH)[0]) - 1)
        links = (f // 24) % 2 == 0
    z = list(PINGUIN)
    if zu(f, 44, 14) or f >= OBEN + 10 and (f // 10) % 3 == 0:
        z[1] = z[1].replace("k", "w")
    if f >= HEBT and (f // 5) % 2:                      # er schlägt mit den Flügeln
        z[2], z[3] = "ssssss", "swwwss"
        z[4] = ".wwws."
    hub = (f // 4) % 2 if geht else 0
    mal(bild, x, y - hub, z, PC, links)


def extra(bild, f, leer):
    boot(bild, f)
    sehrohr(bild, f)
    pinguin(bild, f)
    for t, x in ((25, 14), (87, 50), (149, 32)):
        platzer(bild, f, t, x, 9, (255, 255, 255), 5, 8)


bilder = szene("kammer", [], [eff("frage", 30, 14, 45, 1), eff("frage", 72, 16, 27, 1), eff("ausruf", 98, 12, 11, 1), eff("ausruf", HEBT + 2, 12, 42, 1), eff("herz", OBEN + 12, 30, 42, 3)], ende=ENDE, hinten=hinten, extra=extra)
