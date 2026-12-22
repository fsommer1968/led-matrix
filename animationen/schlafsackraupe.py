"""Die kleine grüne Raupe friert ganz allein im Schnee, da kriecht das Kind im grünen Schlafsack vorbei, und die Raupe hält es für eine große Raupe und macht sich im gleichen Takt hinterher. Als das Kind sie bemerkt, macht es den Schlafsack auf, und nun schauen oben zwei Köpfe heraus."""
import math

from szene import szene
from _beiwerk import ausruf, herz, zzz
from _buehne import draussen
from _figurinen import bogen
from _form import mal
from _raffen import gerafft
from _stell import zu

NAME = "schlafsackraupe"
TITEL = "Die große Raupe"
MODELL = "Opus 5.6"

HIMMEL, SCHNEE, SCH_D = (36, 58, 150), (232, 240, 255), (150, 170, 226)
SACK, SACK_H, SACK_D = (70, 200, 80), (150, 240, 110), (30, 140, 70)
KOPF = [".w....", ".rrrr.", "rrrrrr", "hhkhk.", "hhhhh.", ".hhh.."]
KF = {"w": (255, 255, 255), "r": (235, 45, 60), "h": (245, 200, 165), "k": (20, 15, 40)}
ZELT, ZELT_H = (255, 140, 30), (255, 196, 90)
TAKT = 22                                               # ein Kriechschritt
KOMMT, FOLGT, HAELT, SIEHT, AUF, SPRINGT, DRIN, ENDE = 30, 58, 118, 148, 168, 178, 194, 254
RX = 10                                                 # hier friert die kleine Raupe
ZX = 21                                                 # Mitte des Zeltes


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL, SCHNEE, SCH_D)
    for b in (bild, leer):
        zelt(b)
    for k in range(5):
        y = (f // 3 + 7 * k) % 18 - 2
        if y < 14:
            bild.setze((k * 13 + 14 + (f // 12 + k) % 2) % 64, y, (190, 208, 250))


def zelt(b):
    for k in range(9):
        b.rechteck(ZX - 8 + k * 8 // 9, 13 - k, 17 - 2 * (k * 8 // 9), 1, ZELT)
        b.setze(ZX - 8 + k * 8 // 9, 13 - k, ZELT_H)
        b.setze(ZX + 8 - k * 8 // 9, 13 - k, ZELT_H)
    for k in range(5):                                  # der Eingang rechts
        b.rechteck(ZX + 2, 13 - k, 5 - k, 1, (110, 40, 60))


def schritt(f, start):
    """(Weg, Buckel) beim Kriechen: erst zieht sich der Leib zusammen, dann schiebt sich der Kopf vor."""
    u = max(0, f - start)
    n, q = divmod(u, TAKT)
    q /= TAKT
    vorn = max(0, (q - 0.5) * 2)
    hinten_ = min(1, q * 2)
    return n + vorn, n + hinten_, math.sin(math.pi * q)


def sack(bild, x, hinten_, buckel, f, zu_=False, froh=False, links=False, offen=False):
    """Kind im Schlafsack, liegend: x = Halsansatz, hinten_ = Fußende, buckel hebt die Mitte."""
    n = 7
    for k in range(n):
        q = k / (n - 1)
        sx = hinten_ + (x - hinten_) * q
        hoch = round(4 * buckel * math.sin(math.pi * q))
        h = 5 if 0 < k < n - 1 else 4
        b = max(2, math.ceil((x - hinten_) / (n - 1)) + 1)
        bild.rechteck(round(sx) - b // 2, 14 - h - hoch, b, h, SACK if k % 2 else SACK_H)
        bild.rechteck(round(sx) - b // 2, 13 - hoch, b, 1, SACK_D)
    z = list(KOPF)
    if zu_ or zu(f, 48, 12) or froh and (f // 9) % 2:
        z[3] = "hhhhh."
    mal(bild, x + 3, 13, z, KF, links)
    if offen:                                           # der Reißverschluss ist offen, innen ist es warm
        bild.rechteck(round(x) - 3, 9, 4, 1, (255, 215, 120))


def raupe(bild, x, hinten_, buckel, f, blau=False, hoch=0, zu_=False):
    """Winzige Raupe: vier Glieder und ein Kopf mit Fühlern."""
    c, h = ((110, 190, 170), (150, 220, 210)) if blau else (SACK, SACK_H)
    for k in range(4):
        q = k / 4
        sx = hinten_ + (x - hinten_) * q
        dy = round(2 * buckel * math.sin(math.pi * q))
        bild.rechteck(round(sx), round(12 - dy - hoch), 2, 2, c if k % 2 else h)
    kx, ky = round(x), round(11 - hoch)
    bild.rechteck(kx, ky, 3, 3, h)
    bild.setze(kx, ky - 1, SACK_D)
    bild.setze(kx + 2, ky - 1, SACK_D)
    if not (zu_ or zu(f, 40, 20)):
        bild.setze(kx + 1, ky + 1, (20, 15, 40))
        bild.setze(kx + 2, ky + 1, (20, 15, 40) if zu_ else h)


def extra(bild, f, leer):
    # das Kind im Schlafsack
    steps = 4                                           # so viele Schritte bis zum Halt
    if f >= KOMMT:
        g = min(f, KOMMT + steps * TAKT - 0.01)
        v, h, b = schritt(g, KOMMT)
        if f >= HAELT + 4:
            v, h, b = steps, steps, 0
        x = 16 + 9 * v
        fuss = x - 17 + 9 * (h - v) if f < HAELT + 4 else x - 17
        links = SIEHT <= f < DRIN
        vorher = [z[:] for z in bild.px] if fuss < ZX + 6 else None
        sack(bild, x, fuss, b, f, zu_=f > DRIN + 24, froh=AUF <= f < DRIN + 24, links=links, offen=AUF <= f < DRIN)
        if vorher:                                      # was noch im Zelt steckt, sieht man nicht
            for y in range(14):
                bild.px[y][:ZX + 4] = vorher[y][:ZX + 4]
        if SIEHT <= f < AUF:
            ausruf(bild, round(x) + 3, 2)
    # die kleine Raupe
    if f < FOLGT:
        kalt = f < KOMMT + 24
        raupe(bild, RX - 2 + ((f // 2) % 2 if kalt and (f // 12) % 2 == 0 else 0), RX - 9, 0, f, blau=kalt)
        if f >= KOMMT + 30:                             # sie staunt der großen nach
            herz(bild, RX, 5 - (f - KOMMT - 30) // 8)
    elif f < SPRINGT:
        g = min(f, FOLGT + 4 * TAKT - 0.01)
        v, h, b = schritt(g, FOLGT)
        raupe(bild, RX - 2 + 5.2 * v, RX - 9 + 5.2 * h, b, f)
    elif f < DRIN:                                      # ein Satz in den warmen Schlafsack
        p = (f - SPRINGT) / (DRIN - SPRINGT)
        x, y = bogen(p, RX + 19, 0, 46, -4, 6)
        raupe(bild, x, x - 6, 0, f, hoch=max(0, -y))
    else:                                               # zwei Köpfe schauen heraus
        schlaeft = f > DRIN + 24
        bild.rechteck(47, 6, 4, 3, SACK_H)
        bild.setze(47, 5, SACK_D)
        bild.setze(50, 5, SACK_D)
        if not schlaeft and not zu(f, 40, 20):
            bild.setze(48, 7, (20, 15, 40))
            bild.setze(50, 7, (20, 15, 40))
        else:
            bild.rechteck(48, 7, 1, 1, SACK_D)
            bild.rechteck(50, 7, 1, 1, SACK_D)
        if not schlaeft:
            herz(bild, 43, 3 - (f // 8) % 2)
        else:
            zzz(bild, f, 56, 4)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 232)
