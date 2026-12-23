"""Hinter dem Schneehügel sitzt das Krokodil und weint dicke Tränen, die gefrieren sofort zu Eisperlen und kullern Hase und Maus vor die Füße, und der Hase hält ihm mitleidig sein Taschentuch hin. Da klettert die Maus auf den Hügel und schaut, was dahinter ist, das Krokodil schält Zwiebeln für die Suppe, und nun lachen und weinen sie alle miteinander."""
import math

from szene import szene
from _beiwerk import ausruf
from _buehne import SCHNEE, draussen, huepft, weich
from _figurinen import bogen, hase
from _form import mal
from _gestalten import maus
from _raffen import gerafft
from _stell import zu

NAME = "krokodilstraenen"
TITEL = "Krokodilstränen"
MODELL = "Opus 5.6"

HIMMEL = (84, 150, 238)
KROKO = ["..........www..", ".........gwkgg.", "nn.ggggggggggg.", "ggggggggggggggg", "wgwgwgwgggggggg", ".gggggggggggggg", "........eeggggg", "........eeggggg", ".....gggeeggggg", "........eeggggg", "........eeggggg", ".......ggg.gggg"]
KF = {"g": (46, 190, 80), "w": (255, 255, 255), "k": (16, 20, 44), "n": (26, 120, 60), "e": (214, 246, 150), "r": (220, 50, 90)}
KX = 53
TRAENE = (120, 220, 255)
HASE, OBEN, SINKT, KOCHT, ENDE = 40, 122, 142, 160, 254
PERLEN = ((23, 12), (20, 12), (17, 12), (22, 10), (19, 10), (21, 8))
HM, HB = 36, 10                                         # Mitte und halbe Breite des Hügels


def huegel(x, f):
    """Höhe des Schneehügels in Spalte x."""
    u = abs(x - HM) / HB
    if u >= 1:
        return 0
    voll = 1 - weich(f, SINKT, SINKT + 14)
    return 7.4 * (0.5 + 0.5 * math.cos(u * math.pi)) ** 0.8 * voll


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL)


def traene(b, x, y, gefroren=False):
    x, y = round(x), round(y)
    b.rechteck(x, y, 2, 2, (225, 246, 255) if gefroren else TRAENE)
    if not gefroren:
        b.setze(x, y - 1, TRAENE)
    else:
        b.setze(x + 1, y + 1, (120, 200, 250))


def tuch(b, x, y):
    b.rechteck(round(x), round(y), 3, 3, (255, 255, 255))
    b.setze(round(x) + 1, round(y) + 1, (255, 110, 160))


def extra(bild, f, leer):
    offen = f >= SINKT + 6
    # Tisch, Zwiebel und Suppentopf hinter dem Hügel
    if f >= SINKT:
        bild.rechteck(37, 11, 10, 1, (214, 140, 80))
        bild.rechteck(38, 12, 1, 2, (150, 90, 60))
        bild.rechteck(45, 12, 1, 2, (150, 90, 60))
        bild.rechteck(27, 9, 7, 5, (235, 70, 70))        # der Topf
        bild.rechteck(26, 9, 9, 1, (255, 150, 130))
        if f >= SINKT + 14:
            for k in range(2):
                u = (f + 9 * k) % 18
                if u < 14:
                    bild.rechteck(28 + 3 * k + (u // 5) % 2, 7 - u // 4, 1, 2, (235, 245, 255))
        p = 0 if f < KOCHT + 20 else (f - KOCHT - 20) % 34 / 12
        zx, zy = (42, 10) if p >= 1 or p == 0 else bogen(p, 42, 10, 30.5, 8, 4)
        if p < 1 or f % 34 > 0:
            mal(bild, zx, zy, ["..t..", ".vwv.", "vwvwv", ".vwv."], {"t": (150, 220, 90), "v": (214, 120, 230), "w": (255, 236, 255)})
    # das Krokodil
    z = list(KROKO)
    wackelt = (f // 5) % 2
    if zu(f, 40, 12) or f % 40 > 32 and not offen:
        z[0], z[1] = "..........ggg..", ".........gkkgg."
    if offen:
        z[4] = "wgwgwgwggggrrgg"
        z[5] = ".rrrrrrrrrrgggg"
    mal(bild, KX, 13 + (wackelt if not offen else 0), z, KF)
    # die Tränen: im Bogen über den Hügel, dann als Perlen hinunter
    for k in range(8):
        u = f - 8 - 14 * k
        if u < 0 or k > 5 and f >= SINKT:
            continue
        if u < 10:
            traene(bild, *bogen(u / 10, KX + 1, 3, HM + 1, 13 - huegel(HM, 0), 1.5))
        elif k < 6:
            zx, zy = PERLEN[k]
            x = max(zx, HM - (u - 10) * 0.9)
            traene(bild, x, zy if x <= zx + 1 else min(zy, 12 - huegel(x, 0)), True)
    if offen:                                           # nun weinen und lachen alle
        for x, y, t0 in ((KX - 2, 2, 0), (KX + 7, 2, 5), (0, 8, 4), (7, 8, 9), (9, 9, 2), (15, 9, 7)):
            u = (f + t0) % 11
            if u < 8 and f > SINKT + 16:
                bild.rechteck(x, y + u // 2, 1, 2, (200, 245, 255))
    # der Hügel
    for x in range(HM - HB, HM + HB + 1):
        h = round(huegel(x, f))
        if h > 0:
            bild.rechteck(x, 14 - h, 1, h, SCHNEE)
            if h > 2 and (x - HM) > 3:
                bild.rechteck(x, 14 - h + 1, 1, h - 1, (186, 200, 238))
    # der Hase mit dem Taschentuch
    hase(bild, 4, 13 - (huepft(f, 1, 8) if offen else 0), f, froh=offen)
    if HASE <= f < SINKT:
        tuch(bild, 8, 5 + (f // 8) % 2)
    # die Maus klettert hinauf und springt später wieder herunter
    if f < OBEN - 14:
        x, y = 12, 13
    elif f < OBEN:
        x, y = bogen((f - OBEN + 14) / 14, 12, 13, HM - 1, 13 - round(huegel(HM - 1, 0)), 2)
    elif f < SINKT:
        x, y = HM - 1, 13 - round(huegel(HM - 1, 0))
    else:
        x, y = bogen((f - SINKT) / 10, HM - 1, 6, 12, 13, 1)
    maus(bild, x, y, f, zu_=offen and (f // 7) % 2 == 0)
    if OBEN <= f < SINKT:
        ausruf(bild, HM - 6, 0)

bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 198)
