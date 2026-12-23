"""In der Höhle ist es stockdunkel, und der kleine Bär bibbert, nur seine Augen leuchten. Da hält die Maus draußen einen Sack in die Sonne, bis er ganz voll Licht ist, bindet ihn zu und trägt ihn hinein, sie macht ihn auf, und heraus schwebt eine kleine Sonne, und in der ganzen Höhle ist es hell und warm."""
import math

from szene import szene
from _allerlei import sonne
from _buehne import SCHATTEN, SCHNEE, weich
from _form import mal
from _gestalten import huepft, maus
from _kabinett import stufen
from _raffen import gerafft
from _sammelsurium import BAERCHEN, BCF
from _stell import mischen, zu

NAME = "sonne_im_sack"
TITEL = "Die Sonne im Sack"
MODELL = "Opus 5.6"

HIMMEL, FELS, FELS_H = (84, 156, 232), (112, 104, 150), (160, 152, 196)
DUNKEL, WARM = (12, 10, 34), (112, 66, 112)
SACK, SACK_H, LICHT = (190, 116, 66), (232, 160, 100), (255, 226, 110)
HOEHLE = 37                                             # ab hier ist man drinnen
FUELLT, VOLL, ZU, GEHT, DRIN, AUF, OBEN, ENDE = 22, 88, 98, 104, 150, 162, 186, 254
SX0, SX1, BX = 25, 43, 57


def hinten(bild, f, leer):
    hell = weich(f, AUF + 4, OBEN)
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, HIMMEL)
        b.rechteck(0, 14, 64, 1, SCHNEE)
        b.rechteck(0, 15, 64, 1, SCHATTEN)
        for y in range(14):                             # der Berg mit der Höhle
            x0 = 33 - round(1.5 * math.sqrt(y)) + (2 if y < 2 else 0)
            b.rechteck(x0, y, 64 - x0, 1, FELS)
            b.setze(x0, y, FELS_H)
        b.rechteck(35, 0, 29, 1, SCHNEE)
        innen = mischen(DUNKEL, WARM, stufen(hell, 6)) if b is bild else DUNKEL
        for y in range(3, 14):
            x0 = HOEHLE if y < 5 else 28
            b.rechteck(x0 if y > 4 else HOEHLE + 2 - (y - 3), y, 64, 1, innen)
        b.rechteck(28, 14, 36, 1, mischen((70, 66, 110), SCHNEE, stufen(hell, 4)) if b is bild else (70, 66, 110))


def sack(b, x, y, voll, zu_, leer=False):
    """Sack, der mit voll (0 bis 1) dicker wird und zu leuchten beginnt; y = unterste Zeile."""
    farbe, rand = mischen(SACK, (255, 190, 70), 0.8 * stufen(voll, 5)), mischen(SACK_H, LICHT, stufen(voll, 5))
    halb = 2 + round(2 * voll)
    hoch = 4 + round(2 * voll) - (1 if leer else 0)
    for k in range(hoch):
        h = halb - (1 if k in (0, hoch - 1) and voll > 0.3 else 0)
        b.rechteck(round(x) - h, y - k, 2 * h + 1, 1, farbe)
    b.setze(round(x) - halb + 1, y - hoch // 2, rand)
    if zu_:
        b.rechteck(round(x) - 1, y - hoch, 3, 1, (240, 50, 72))
        b.rechteck(round(x) - 2, y - hoch - 1, 5, 1, rand)
    else:
        b.rechteck(round(x) - halb, y - hoch, 2 * halb + 1, 1, rand)


def extra(bild, f, leer):
    hell = weich(f, AUF + 4, OBEN)
    # die Sonne scheint schräg in den Sack
    sonne(bild, 7, 5, f)
    if FUELLT <= f < VOLL:
        for k in range(8):
            u = ((f - FUELLT) * 0.045 + k / 8) % 1
            x, y = 13 + (SX0 - 13) * u, 4 + 4.4 * u * u
            if (f - FUELLT) * 0.045 > u:
                bild.rechteck(round(x), round(y), 2, 1, LICHT if k % 2 else (255, 250, 200))
    # der kleine Bär in der Höhle: im Dunkeln sieht man nur die Augen
    zittert = (f // 2) % 2 if f < AUF and f % 26 < 14 else 0
    froh = f >= OBEN + 4
    z = list(BAERCHEN)
    z[3] = "bbnqnbb"                                    # die Nase leuchtet nicht mit
    if zu(f, 50, 14) or froh and (f // 9) % 2:
        z[2] = "bobbbob" if froh else "bbbbbbb"
    nah = 0.35 * weich(f, GEHT + 26, DRIN) if f < AUF else 0
    p = stufen(max(hell, nah), 6)
    farben = {k: mischen((34, 28, 62), c, p) for k, c in BCF.items()}
    farben["k"] = mischen((255, 250, 200), BCF["k"], stufen(hell, 3))
    farben["q"] = mischen((34, 28, 62), BCF["k"], p)
    mal(bild, BX + 0.5 + zittert, 13 - (huepft(f, 2, 9) if froh else 0), z, farben)
    # der Sack
    voll = weich(f, FUELLT + 8, VOLL)
    sx = SX0 + (SX1 - SX0) * weich(f, GEHT, DRIN)
    if f >= AUF:
        voll = 1 - weich(f, AUF, AUF + 14)
    if GEHT + 10 <= f < AUF + 4:                        # er leuchtet in der Dunkelheit
        for y in range(3, 14):
            for x in range(28, 60):
                d = math.hypot(x - sx, (y - 10) * 1.1)
                if d < 7.5 and bild.hole(x, y) == DUNKEL:
                    bild.setze(x, y, (70, 40, 74) if d > 5.4 else (110, 62, 84))
    sack(bild, sx, 13, voll, ZU <= f < AUF, f >= AUF + 10)
    # die kleine Sonne schwebt heraus
    if f >= AUF + 2:
        q = weich(f, AUF + 2, OBEN)
        x, y = round(sx + 4 * q), round(9 - 3 * q)
        for dy, w in ((-2, 1), (-1, 2), (0, 2), (1, 2), (2, 1)):
            bild.rechteck(x - w, y + dy, 2 * w + 1, 1, (255, 214, 60))
        for dx in (-1, 1):
            bild.setze(x + dx, y - 1 if f % 50 > 3 else y, (170, 60, 10))
        bild.setze(x, y + 1, (170, 60, 10))
        if q > 0.9:                                     # kurze Strahlen im Wechsel
            for dx, dy in ((4, 0), (-4, 0), (3, 3), (-3, 3)) if (f // 8) % 2 else ((3, -2), (-3, -2), (0, 4), (4, 1)):
                bild.setze(x + dx, y + dy, (255, 160, 40))
    # die Maus hält den Sack und trägt ihn dann hinein
    mx = sx - 8 + (1 if voll < 0.5 and f < VOLL else 0)
    freut = f >= OBEN
    maus(bild, mx, 13 - (huepft(f, 2, 8) if freut else 0), f, zu_=freut and (f // 8) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)
