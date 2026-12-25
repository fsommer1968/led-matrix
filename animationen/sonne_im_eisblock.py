"""Es ist dunkel und kalt, und Maus und Bär finden einen riesigen Eisblock, in dem etwas Goldenes schimmert. Sie hauchen dagegen, sie von links und er von rechts, und der Block wird kleiner und kleiner. Da springt die Sonne heraus, steigt hinauf, und der Himmel wird blau, und aus dem Schnee wird eine grüne Wiese."""
import math

from szene import szene
from _buehne import scheibe
from _gestalten import huepft, maus
from _krimskrams import himmelsfarbe, wegpunkt
from _raffen import gerafft
from _rappelkiste import lachsonne, splitter
from _wunderkammer import schaubaer

NAME = "sonne_im_eisblock"
TITEL = "Die Sonne im Eisblock"
MODELL = "Opus 5.6"

NACHT, TAG, SCHNEE, WIESE = (12, 18, 66), (90, 180, 250), (196, 210, 246), (70, 190, 80)
EIS, EIS_H, EIS_D = (110, 180, 240), (214, 242, 255), (70, 130, 214)
CX = 32
HAUCHT, KNACK, OBEN, HELL, FROH, ENDE = 40, 160, 192, 204, 206, 300
ATEM = 24


def block(b, f, p):
    """Eisblock, der um die Sonne herum schmilzt; p = 0 groß bis 1 klein."""
    halb, oben = round(11 - 5 * p), round(1 + 3 * p)
    b.rechteck(CX - halb, oben, 2 * halb + 1, 14 - oben, EIS)
    b.rechteck(CX - halb, oben, 2 * halb + 1, 1, EIS_H)
    b.rechteck(CX - halb, oben, 1, 14 - oben, EIS_H)
    b.rechteck(CX + halb, oben, 1, 14 - oben, EIS_D)
    for x, y in ((-halb, oben), (halb, oben)):
        b.setze(CX + x, y, NACHT)
    puls = 0.4 * math.sin(f * 0.12)
    scheibe(b, CX, 9, min(halb - 1, 3.7 + 1.4 * (1 - p) + puls), (170, 210, 220) if p < 0.5 else (220, 220, 170))
    scheibe(b, CX, 9, 3.3, himmelsfarbe(((230, 214, 140), (255, 214, 60)), p))
    for s in (-1, 1):                                   # sie schläft
        b.rechteck(CX + 2 * s - (s > 0), 9, 2, 1, (150, 100, 50))
    if p < 0.8:
        for k in range(3):
            b.setze(CX - halb + 2 + k, oben + 4 - k, EIS_H)
    b.rechteck(CX - halb - round(3 * p), 13, 2 * halb + 1 + 2 * round(3 * p), 1, EIS_H if p > 0.15 else EIS)


def hauch(b, x, y, u, s):
    """Atemwölkchen vom Mund zum Eis."""
    if 0 <= u < 16:
        px = x + s * u * 0.6
        r = 1 if u < 6 else 2
        b.rechteck(round(px) - (r > 1), round(y - u * 0.05), r + 1, r, (230, 236, 255) if u < 12 else (150, 170, 226))


def extra(bild, f, leer):
    p_tag = wegpunkt(f, ((KNACK + 6, 0), (HELL, 1))) * (1 - wegpunkt(f, ((ENDE - 34, 0), (ENDE - 9, 1))))
    himmel, boden = himmelsfarbe((NACHT, (70, 70, 160), (230, 130, 160), TAG), p_tag), himmelsfarbe((SCHNEE, WIESE), p_tag)
    for b, h, g in ((bild, himmel, boden), (leer, NACHT, SCHNEE)):
        b.rechteck(0, 0, 64, 14, h)
        b.rechteck(0, 14, 64, 2, g)
        if b is leer or p_tag < 0.3:
            for x, y in ((5, 2), (17, 4), (47, 2), (60, 5)):
                b.setze(x, y, (170, 180, 236))
    p = 0
    for k in range(4):                                  # jeder Atemzug schmilzt ein Stück
        p += 0.25 * min(1, max(0, (f - HAUCHT - ATEM * k - 14) / 10))
    froh = f >= FROH and f < ENDE - 30
    if f < KNACK:
        zuckt = (f // 2) % 2 if f >= KNACK - 12 else 0
        if zuckt:
            p = 1
        block(bild, f, p)
        bild.rechteck(0, 14, 64, 2, SCHNEE)
    else:
        y = wegpunkt(f, ((KNACK, 9), (OBEN, 5), (ENDE - 34, 5), (ENDE - 8, 22)))
        lachsonne(bild, CX, y, f)
        splitter(bild, f, KNACK, CX, 9, EIS_H, r=11, dauer=14)
        splitter(bild, f, KNACK + 3, CX, 8, EIS, r=8, dauer=12)
    if p_tag > 0.7:                                     # Blumen auf der Wiese
        for k, (x, c) in enumerate(((3, (255, 90, 110)), (20, (255, 220, 70)), (26, (255, 140, 220)), (39, (255, 90, 110)), (44, (255, 255, 255)), (60, (255, 220, 70)))):
            if f >= HELL + 6 * k:
                bild.setze(x, 13, (40, 150, 60))
                bild.setze(x, 12, c)
                bild.setze(x - 1, 12, c)
                bild.setze(x + 1, 12, c)
                bild.setze(x, 11, c)
                bild.setze(x, 12, (255, 240, 140) if c[2] < 200 or c[1] < 200 else (255, 200, 60))
    haucht = HAUCHT <= f < HAUCHT + 4 * ATEM
    u = (f - HAUCHT) % ATEM
    nah = wegpunkt(f, ((HAUCHT, 0), (HAUCHT + 4 * ATEM, 1), (KNACK, 1), (KNACK + 10, -0.5))) if f >= HAUCHT else 0
    mx, bx = 13 + 3 * nah, 51 - 3 * nah
    maus(bild, mx, 13 - (huepft(f, 3, 11) if froh else 0), f, schal=(255, 80, 120))
    schaubaer(bild, bx, 13 - (huepft(f + 5, 2, 11) if froh else 0), f, blick=-1 if not froh else 0, staunt=haucht and u < 12, froh=froh)
    if haucht:
        hauch(bild, mx + 4, 10, u - 2, 1)
        hauch(bild, bx - 5, 9, u - 2, -1)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 206)
