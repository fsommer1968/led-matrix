"""Bei der ersten Rakete duckt sich der große Elefant hinter die kleine Maus, bei der zweiten klappt er sich die Ohren vor die Augen, und beim größten Knall springt er ihr auf den Arm. Sie trägt ihn wie ein Kind, wiegt ihn, und er traut sich zu schauen."""
import math

from szene import szene
from _buehne import draussen, weich
from _figurinen import bogen
from _form import mal
from _gestalten import maus
from _raffen import gerafft
from _stell import zu
from _strahlen import strahlen
from _tiere import ELEFANT, ELEFANTF

NAME = "elefantenangst"
TITEL = "Der Elefant hat Angst"
MODELL = "Opus 5.6"

NACHT = (20, 26, 92)
DUCKT = ["................", "................", "................", "....bbbbbbbb....", "..bbbbbbbbbbbb..", ".bbbbbbeeebbbbb.", "bbbbbbeeeeebbddb", "bbbbbbeeeeebbbbb", "b.bbbbeeeeebzbbb", "ddbbbbbeeebbzzbb", ".bbbbbbbbbb...bb"]
OHREN = ["....bbbbbbbb....", "..bbbbbbbbbbbb..", ".bbbbbbbbeeeeb..", ".bbbbbbbeeeeeeb.", "bbbbbbbbeeeeeeb.", "b.bbbbbbeeeeeebb", "b.bbbbbbbeeeezbb", "d.bbbbbbbbbbzzbb", "..bbbbbbbbbb..bb", "..bbb...bbb..bb.", "..ddd...ddd....."]
# auf dem Arm: zusammengerollt, die Beine nach oben
ARM = ["..dd..dd........", "..bb..bb..bbbb..", ".bbbbbbb.bbbbbb.", "bbbbbbbbbbbbkbb.", "bbbbbbbbeeebbbbb", "bbbbbbbeeeeebbbb", ".bbbbbbeeeeeb.bb", "..bbbbbbeeebb.b."]
EX, MX = 18, 38                                         # Elefant und Maus
R1, R2, R3 = 34, 78, 126                                # die drei Raketen starten
STEIGT = 12
SPRUNG, ARM_T, WIEGT, SCHAUT, ENDE = R3 + STEIGT + 1, R3 + STEIGT + 13, 164, 186, 254
FARBEN = (((255, 215, 70), (255, 80, 120)), ((120, 235, 255), (255, 215, 70)), ((255, 240, 160), (255, 90, 60)), ((255, 130, 220), (255, 240, 200)), ((140, 240, 140), (255, 240, 200)))


def hinten(bild, f, leer):
    draussen(bild, leer, NACHT)


def rakete(bild, f, t, x, y, farben, r):
    u = f - t
    if 0 <= u < STEIGT:
        h = round(13 - (13 - y) * u / STEIGT)
        for k, c in enumerate(((255, 255, 255), (255, 200, 60), (190, 100, 20))):
            if h + k < 14:
                bild.setze(x, h + k, c)
    strahlen(bild, f, t + STEIGT, x, y, farben, r, NACHT, 30)


def extra(bild, f, leer):
    rakete(bild, f, R1, 54, 5, FARBEN[0], 4)
    rakete(bild, f, R2, 53, 5, FARBEN[1], 5)
    rakete(bild, f, R3, 57, 6, FARBEN[2], 6)
    if SPRUNG - 2 <= f < SPRUNG + 1:                    # der größte Knall: alles wird kurz hell
        for y in range(14):
            for x in range(64):
                if bild.px[y][x] == NACHT:
                    bild.px[y][x] = (90, 80, 130)
    for t, x, y, c in ((SCHAUT + 4, 57, 4, 3), (SCHAUT + 20, 8, 4, 4), (SCHAUT + 34, 56, 5, 0)):
        strahlen(bild, f, t, x, y, FARBEN[c], 4, NACHT, 26)
    k1, k2 = R1 + STEIGT, R2 + STEIGT
    ex, ey, z, links = EX, 13, list(ELEFANT), False
    wackelt = 0
    if f < 22:                                          # beide spazieren herein
        ex, mx = -26 + 44 * weich(f, 0, 22), -6 + 44 * weich(f, 0, 22)
        if (f // 5) % 2:
            z[-1] = "...ddd.ddd......"
    else:
        mx = MX
    if k1 <= f < k1 + 26:                               # duckt sich hinter der Maus
        z, ex, wackelt = list(DUCKT), EX + 5 * weich(f, k1, k1 + 4), (f // 2) % 2
        if f >= k1 + 18:
            z[6] = "bbbbbbeeeeebbkbb"
    elif k1 + 26 <= f < k1 + 32:
        ex = EX + 5 - 5 * weich(f, k1 + 26, k1 + 32)
    elif k2 <= f < k2 + 28:                             # klappt die Ohren vor die Augen
        z, wackelt = list(OHREN), (f // 2) % 2
    if f < SPRUNG:
        if zu(f, 54, 12) and z[3].count("k"):
            z[3] = z[3].replace("k", "d")
        mal(bild, ex + wackelt, ey, z, ELEFANTF)
    # die Maus schaut zu ihm auf, dann trägt sie ihn
    schwankt = 0
    if f >= ARM_T:
        schwankt = (f // 2) % 2 if f < ARM_T + 12 else round(1.5 * math.sin((f - WIEGT) * 0.16)) if f > WIEGT else 0
    links = k1 + 6 <= f < k1 + 30 or k2 + 6 <= f < k2 + 30
    hopp = (f // 4) % 2 if f < 22 else 0
    maus(bild, mx, 13 - hopp, f, links=links, schal=(255, 80, 110))
    if f >= SPRUNG:
        z = list(ARM)
        if f < ARM_T:
            x, y = bogen((f - SPRUNG) / (ARM_T - SPRUNG), EX, 11, MX, 8, 1)
        else:
            x, y = MX + schwankt, 8
        if f < SCHAUT or zu(f, 40, 24):
            z[3] = z[3].replace("k", "d")
        zittert = (f // 2) % 2 if f < WIEGT else 0
        mal(bild, x + zittert, y, z, ELEFANTF)
        for s in (-3, 2):                               # die Ärmchen der Maus halten ihn
            bild.rechteck(MX + s, 9, 1, 2, (185, 188, 210))
    if ARM_T + 2 <= f < ARM_T + 30:                     # Schweißtropfen: ganz schön schwer
        u = f % 10
        bild.setze(MX + 5, 9 + u // 3, (150, 220, 255))
        bild.setze(MX - 6, 9 + ((u + 5) % 10) // 3, (150, 220, 255))
    if f >= WIEGT + 4:                                  # ein Herz
        u = min(3, (f - WIEGT - 4) // 6)
        for dx, dy in ((0, 0), (2, 0), (0, 1), (1, 1), (2, 1), (1, 2)):
            bild.setze(24 + dx, 7 - u + dy, (255, 40, 90))
    for t in (k1, k2):                                  # Schreck
        if t <= f < t + 14:
            bild.rechteck(EX + 14 if t == k2 else EX - 4, 0, 1, 3, (255, 215, 0))
            bild.setze(EX + 14 if t == k2 else EX - 4, 4, (255, 215, 0))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 236)
