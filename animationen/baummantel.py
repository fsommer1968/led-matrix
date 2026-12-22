"""Neben dem warmen Ofen schwitzt der Christbaum, dass die Tropfen fliegen, da zieht er sein grünes Kleid aus, hängt es an den Haken und steht in gepunkteter Unterhose da. Doch als die Maus hereinkommt, schlüpft er hastig wieder hinein, und nun sitzt es verkehrt herum."""
import math

from szene import szene
from _beiwerk import ausruf, frage, herz, tropfen
from _buehne import huepft, weich
from _figurinen import bogen
from _form import STUFEN, strich
from _gestalten import maus
from _raffen import gerafft
from _stell import zimmer, zu

NAME = "baummantel"
TITEL = "Dem Christbaum ist zu warm"
MODELL = "Opus 5.6"

WAND = (52, 44, 128)
GRUEN, GRUEN_H, HOLZ, HOLZ_D = (0, 135, 55), (40, 180, 85), (214, 142, 84), (150, 90, 50)
KACHEL, KACHEL_H, GLUT, GELB = (70, 120, 200), (130, 180, 245), (255, 120, 30), (255, 215, 60)
KUGELN = ((-1, 3, (240, 40, 60)), (2, 5, GELB), (-3, 7, (90, 170, 255)), (4, 8, (240, 40, 60)), (0, 9, GELB), (-6, 10, (240, 40, 60)), (6, 10, (90, 170, 255)))
BX, HAKEN = 23, 46                                      # Baum, Kleiderhaken
ZIEHT, HAENGT, KOMMT, SCHLUEPFT, AN, ENDE = 66, 84, 140, 158, 176, 254


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND)
    for b in (bild, leer):                              # Kachelofen mit Glutfenster
        b.rechteck(0, 2, 11, 12, KACHEL)
        b.rechteck(0, 1, 12, 1, KACHEL_H)
        for y in (5, 9):
            b.rechteck(0, y, 11, 1, (48, 86, 160))
        b.rechteck(3, 6, 6, 7, (30, 20, 50))
        b.rechteck(HAKEN - 1, 0, 3, 1, GELB)            # Haken
        b.setze(HAKEN, 1, GELB)
    h = (f // 5) % 3
    for x, y in ((4, 10 - h % 2), (5, 9 - (h == 1)), (6, 8 + (h == 2)), (7, 10 - (h == 2))):
        bild.rechteck(x, y, 1, 13 - y, GLUT)
    bild.rechteck(5, 11, 2, 2, GELB)
    for k in range(3):                                  # warme Luft wabert herüber
        u = (f + 12 * k) % 36
        if u < 26:
            bild.setze(12 + u // 6, 4 + 3 * k + round(math.sin(u * 0.6)), (190, 110, 120))


def kleid(bild, x, oben, kopfueber=False, wackelt=0):
    """Das grüne Kleid mit den Kugeln: 11 Zeilen, unten breit – oder verkehrt herum."""
    x, oben = round(x), round(oben)
    for k in range(11):
        halb = STUFEN[min(11, k + 1)]
        y = oben + (10 - k if kopfueber else k)
        dx = wackelt if k > 5 else 0
        bild.rechteck(x - halb + dx, y, 2 * halb + 1, 1, GRUEN)
        if halb > STUFEN[min(11, k + 2)] or k == 10:
            bild.setze(x - halb + dx, y, GRUEN_H)
            bild.setze(x + halb + dx, y, GRUEN_H)
    for a, b, c in KUGELN:
        y = oben + (11 - b if kopfueber else b - 1)
        bild.setze(x + a + (wackelt if b > 6 else 0), y, c)


def stern(bild, x, y):
    for dx, dy in ((0, -1), (-1, 0), (0, 0), (1, 0), (0, 1)):
        bild.setze(x + dx, y + dy, GELB)


def gesicht(bild, x, y, f, art, schmal=False):
    """art: matt, froh, schreck, verlegen; schmal = auf dem Stamm sitzen die Augen enger."""
    k, w = (16, 12, 30), (255, 255, 255)
    if art == "schreck":
        for s in (-2, 1):
            bild.rechteck(x + s, y - 1, 2, 2, w)
            bild.setze(x + s + (1 if s < 0 else 0), y, k)
        bild.rechteck(x, y + 2, 1, 2, k)
        return
    if art == "matt" or zu(f, 48, 8):
        for s in (-2, 1):
            bild.rechteck(x + (s if not schmal else (-1 if s < 0 else 1)), y, 2 - schmal, 1, k)
    else:
        a = 1 if schmal else 2
        bild.rechteck(x - a, y - 1, 1, 2, k)
        bild.rechteck(x + a, y - 1, 1, 2, k)
    if art == "matt":
        bild.rechteck(x - 1, y + 2, 3, 1, (240, 90, 110))
        bild.setze(x + 1, y + 3, (240, 90, 110))        # die Zunge hängt heraus
    elif schmal:
        bild.rechteck(x - 1, y + 2, 3, 1, (150, 40, 50))
    else:
        bild.setze(x - 1, y + 1, k)
        bild.setze(x + 1, y + 1, k)
        bild.setze(x, y + 2, k)
    if art == "verlegen":
        bild.setze(x - 3, y + 1, (255, 110, 140))
        bild.setze(x + 3, y + 1, (255, 110, 140))


def stamm(bild, x, f, froh, arme):
    """Der Baum ohne Kleid: heller Stamm, Zweigarme, Stern auf dem Kopf und gepunktete Unterhose."""
    y = -(huepft(f, 1, 8)) if froh else 0
    bild.rechteck(x - 2, 2 + y, 5, 9, HOLZ)
    bild.rechteck(x + 2, 3 + y, 1, 8, HOLZ_D)
    stern(bild, x, 1 + y)
    for dx in range(-3, 4):                             # Unterhose
        for dy in range(3):
            if dy < 2 or dx:
                bild.setze(x + dx, 9 + dy + y, (240, 40, 70) if (dx + dy) % 3 == 0 else (255, 255, 255))
    for s in (-1, 1):
        bild.rechteck(x + (1 if s > 0 else -2), 12 + y, 2, 2 - (1 if y else 0), HOLZ)
        ax, ay = arme[0 if s < 0 else 1]
        strich(bild, [(x + 3 * s, 7 + y), (x + ax, ay + y)], HOLZ)
        bild.setze(x + ax + s, ay - 1 + y, GRUEN_H)


def extra(bild, f, leer):
    x = BX
    if f < ZIEHT:                                       # ihm ist heiß
        wackelt = round(math.sin(f * 0.25))
        bild.rechteck(x - 1, 13, 3, 1, HOLZ_D)
        kleid(bild, x, 2, wackelt=wackelt if f > 20 else 0)
        stern(bild, x, 1)
        gesicht(bild, x, 6, f, "matt" if f > 14 else "froh")
        if f > 14:
            tropfen(bild, f, x + 5, 4)
            tropfen(bild, f + 4, x - 5, 5, weit=-1)
            tropfen(bild, f + 6, x + 7, 8)
    elif f < HAENGT:                                    # zieht es aus und wirft es an den Haken
        p = weich(f, ZIEHT + 4, HAENGT)
        stamm(bild, x, f, False, ((-5, 5), (6 + 6 * min(1, p * 2) * (1 - p), 4)))
        gesicht(bild, x, 4, f, "froh", True)
        kx, ky = bogen(p, BX, 2, HAKEN, 2, 1)
        kleid(bild, kx, ky)
    elif f < SCHLUEPFT + 6:                             # endlich angenehm kühl
        schreck = f >= KOMMT + 8
        kleid(bild, HAKEN, 2, wackelt=1 if f < HAENGT + 12 and (f // 3) % 2 else 0)
        w = round(1.5 * math.sin(f * 0.4))
        arme = ((-6, 4), (6, 4)) if schreck else ((-6, 5 + w), (6, 5 - w))
        stamm(bild, x + ((f // 2) % 2 if schreck else 0), f, not schreck, arme)
        gesicht(bild, x, 4 - (huepft(f, 1, 8) if not schreck else 0), f, "schreck" if schreck else "froh", True)
        if schreck:
            ausruf(bild, x - 9, 1)
    elif f < AN:                                        # hastig wieder hinein
        p = weich(f, SCHLUEPFT + 6, AN)
        stamm(bild, x, f, False, ((-5, 4), (6, 4)))
        gesicht(bild, x, 4, f, "schreck")
        kx, ky = bogen(p, HAKEN, 2, BX, 2, 1)
        kleid(bild, kx, ky, kopfueber=p > 0.45)
    else:                                               # verkehrt herum
        w = 0
        for s in (-2, 1):
            bild.rechteck(x + s, 12, 2, 2, HOLZ)
        kleid(bild, x, 2, kopfueber=True)
        stern(bild, x, 1)
        gesicht(bild, x, 5, f, "verlegen")
    if f >= KOMMT:                                      # die Maus kommt herein
        mx = 70 - 10 * weich(f, KOMMT, KOMMT + 18)
        if AN + 6 <= f:
            mx = 60 - 20 * weich(f, AN + 8, AN + 26)
        lacht = f > AN + 44
        geht = (f < KOMMT + 18 or AN + 8 <= f < AN + 26) and (f // 4) % 2
        maus(bild, mx, 13 - (1 if geht else 0) - (huepft(f, 2, 8) if lacht else 0), f, links=True, schal=(255, 210, 70), zu_=lacht and (f // 8) % 2 == 1)
        if AN + 26 <= f < AN + 44:
            frage(bild, round(mx) - 1, 2)
        if f >= AN + 48:
            herz(bild, 50, 5 - min(3, (f - AN - 48) // 5))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 226)
