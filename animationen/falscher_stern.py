"""Die drei Könige folgen einem hellen Licht über die Dünen, hinauf und hinab, bis es stehen bleibt, doch es ist nur die Maus mit ihrer Laterne auf dem Weg zum Häuschen mit dem Herz in der Tür. Verlegen stehen die drei davor, da geht hinter ihnen der richtige Stern auf."""
import math

from basis import Bild, mischen
from szene import szene
from _buehne import weich
from _gestalten import maus
from _raffen import gerafft
from _schwenk import Blick
from _tiere import koenig

NAME = "falscher_stern"
TITEL = "Der falsche Stern"
MODELL = "Opus 5.6"

NACHT = (14, 18, 74)
SAND, SAND_H, SAND_D = (214, 160, 84), (244, 200, 120), (150, 104, 56)
LICHT, LICHT_H = (255, 215, 80), (255, 250, 215)
HAUS, HAUS_D, DACHF = (190, 112, 66), (120, 66, 40), (235, 80, 80)
HX = 154                                                # Mitte des Häuschens
EBENE = 112                                             # ab hier ist der Sand flach
AN, HAELT, REIN, ROT_T, STERN_T, DREHT, SCHAUT, ENDE = 14, 132, 160, 152, 182, 198, 218, 254
BLICK = 102                                             # Endstand der Kamera


def kamm(x):
    """Zeile des Dünenkamms an der Bühnenspalte x; die Ebene am Schluss liegt auf Zeile 13."""
    y = 10.4 + 1.3 * math.sin(x * 0.13) + 0.5 * math.sin(x * 0.31)
    p = min(1, max(0, (x - EBENE + 10) / 14))
    return round(y + (13 - y) * p)


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, NACHT)
    for x, y in ((5, 2), (19, 1), (33, 3), (47, 1), (60, 4)):
        bild.setze(x, y, (150, 160, 215))


def sternlicht(bild, f, x, y):
    """Helles Licht, sieht von Weitem aus wie ein Stern."""
    x, y = round(x), round(y)
    lang = 2 + (f // 6) % 2
    for k in range(1, lang + 1):
        for dx, dy in ((k, 0), (-k, 0), (0, k), (0, -k)):
            bild.setze(x + dx, y + dy, LICHT)
    bild.rechteck(x - 1, y - 1, 3, 3, LICHT)
    bild.setze(x, y, LICHT_H)


def extra(bild, f, leer):
    blick = BLICK * min(1, max(0, (f - AN) / (HAELT - AN)))
    b = Blick(bild, blick)
    # die Maus läuft hinter dem Kamm, nur ihr Licht schaut darüber
    ziel = HX - 11
    mx = min(blick + 54, ziel)
    if f >= REIN:
        mx = ziel + 11 * weich(f, REIN, REIN + 12)
    if f >= SCHAUT:                                     # zum Schluss schaut sie noch einmal heraus
        mx = HX - 11 * weich(f, SCHAUT + 4, SCHAUT + 14)
    hopp = (f // 3) % 2 if f < HAELT or REIN <= f < REIN + 12 else 0
    drin = REIN + 10 <= f < SCHAUT + 4
    # das Häuschen mit dem Herz
    for k, h in enumerate((2, 4, 6)):
        b.rechteck(HX - h, 2 + k, 2 * h + 1, 1, DACHF)
    b.rechteck(HX - 5, 5, 11, 9, HAUS)
    offen = REIN - 4 <= f < REIN + 12 or SCHAUT <= f < SCHAUT + 12
    b.rechteck(HX - 3, 6, 7, 8, (30, 16, 30) if offen else HAUS_D)
    if not offen:
        c = (255, 230, 90) if drin else (255, 90, 110)
        for dx, dy in ((-1, 0), (1, 0), (-1, 1), (0, 1), (1, 1), (0, 2)):
            b.setze(HX + dx, 7 + dy, c)
        b.setze(HX + 2, 11, (255, 215, 90))
    else:
        b.rechteck(HX - 5, 6, 2, 8, HAUS_D)
    if not drin:
        sieht = weich(f, HAELT - 16, HAELT - 4)         # im Dunkeln sieht man von ihr nichts als das Licht
        if sieht > 0:
            nacht = Bild(NACHT)
            maus(nacht, mx - blick, 13 - hopp, f, links=f >= SCHAUT)
            nacht.rechteck(round(mx) - round(blick) + 2, 5 - hopp, 1, 7, (200, 150, 100))
            for y in range(4, 14):
                for x in range(64):
                    if nacht.px[y][x] != NACHT:
                        bild.setze(x, y, mischen(NACHT, nacht.px[y][x], sieht))
        sternlicht(b, f, mx + 2, 4 - hopp)
    # Dünen: vor der Maus, unter den Königen
    for sx in range(64):
        x = sx + round(blick)
        k = kamm(x)
        bild.rechteck(sx, k, 1, 1, SAND_H)
        bild.rechteck(sx, k + 1, 1, 15 - k, SAND)
        if k < 13 and (x // 3) % 7 == 0:
            bild.setze(sx, k + 2, SAND_D)
    # der richtige Stern
    if f >= STERN_T:
        p = weich(f, STERN_T, STERN_T + 14)
        sx, sy = 6, 10 - 6.5 * p
        gross = f > STERN_T + 8
        for k in range(1, 5 if gross and (f // 6) % 2 else 4):
            for dx, dy in ((k, 0), (-k, 0), (0, k), (0, -k)):
                if sy + dy < kamm(sx + dx + BLICK):
                    bild.setze(sx + dx, sy + dy, LICHT)
        for dx, dy in ((-2, -2), (2, -2), (-2, 2), (2, 2)):
            if gross:
                bild.setze(sx + dx, sy + dy, (255, 190, 70))
        bild.rechteck(sx - 1, round(sy) - 1, 3, 3, LICHT_H)
    # die drei Könige: hinterher, warten verlegen, drehen sich um und freuen sich
    for n in range(3):
        ziel = BLICK + 18 + 8 * n
        x = blick + 6 + 8 * n if f < HAELT else min(ziel, BLICK + 6 + 8 * n + 0.6 * (f - HAELT))
        links = f >= DREHT + 3 * n
        geht = AN < f < HAELT + 20
        wippt = 1 if geht and (f // 4 + n) % 2 else 0
        if f < AN:
            x = 6 + 8 * n - 26 + 26 * f / AN
        if f > DREHT + 18:
            wippt = round(2 * abs(math.sin((f + 4 * n) * math.pi / 10)))
        koenig(b, x, kamm(round(x)) - 1 - wippt, f, n, links=links, geht=geht, rot=ROT_T + 14 < f < DREHT)
        if DREHT + 2 < f < DREHT + 16:                  # staunen
            b.rechteck(ziel, 1, 1, 2, (255, 210, 0))
            b.setze(ziel, 4, (255, 210, 0))

bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 226)
