"""In der Sonne schmilzt der Schneemann und läuft genau in die Kuchenform, die der Hase daneben hingestellt hat, und in der kalten Nacht friert er wieder fest. Als der Hase die Form umdreht und daran klopft, steht da ein Schneemann als Gugelhupf und schaut verdutzt an sich herunter."""
import math

from basis import mischen
from szene import szene
from _beiwerk import ausruf, herz
from _buehne import huepft, scheibe, weich
from _figurinen import hase
from _form import glanz
from _raffen import gerafft

NAME = "gugelhupfmann"
TITEL = "Der Gugelhupf-Schneemann"
MODELL = "Opus 5.6"

TAG, NACHT, HUEGEL, HUEGEL_D = (110, 185, 250), (18, 24, 86), (120, 200, 110), (80, 156, 86)
WEISS, BLAU, WASSER = (252, 253, 255), (150, 180, 244), (60, 140, 250)
KUPFER, KUPFER_H, KUPFER_D = (226, 120, 60), (255, 190, 124), (150, 70, 44)
MX, FX = 10, 31                                         # Schneemann auf dem Hügel, Kuchenform
KANTE = 22                                              # hier endet der Hügel, darunter steht die Form
RIPPEN = (5, 6, 7, 8, 8)                                # halbe Breite der Form, von der engen zur weiten Seite
BRINGT, SCHMILZT, VOLL, FROST, DREHT, KLOPFT, HEBT, SCHAUT, ENDE = 26, 38, 98, 114, 146, 162, 182, 200, 254


def nacht(f):
    return weich(f, VOLL + 4, FROST) - weich(f, DREHT - 14, DREHT)


def hinten(bild, f, leer):
    c = mischen(TAG, NACHT, round(6 * nacht(f)) / 6)
    for b, h in ((bild, c), (leer, TAG)):
        b.rechteck(0, 0, 64, 14, h)
        b.rechteck(0, 14, 64, 1, HUEGEL)
        b.rechteck(0, 15, 64, 1, HUEGEL_D)
        b.rechteck(0, 9, KANTE, 5, HUEGEL)              # der Hügel
        b.rechteck(KANTE - 1, 10, 1, 4, HUEGEL_D)
    scheibe(leer, 22, 2, 3.2, (255, 232, 90))
    if nacht(f) > 0.5:
        scheibe(bild, 54, 3, 2.4, (255, 245, 190))
        for x, y in ((6, 2), (24, 4), (40, 1)):
            bild.setze(x, y, (200, 210, 250))
    else:
        scheibe(bild, 22, 2, 3.8 if (f // 8) % 2 else 3.2, (255, 232, 90))


def form(bild, x, y, gestuerzt, voll=0):
    """Gugelhupfform aus Kupfer, unterste Zeile y; gestürzt steht die weite Öffnung unten."""
    x, y = round(x), round(y)
    for k, halb in enumerate(RIPPEN if gestuerzt else RIPPEN[::-1]):
        for dx in range(-halb, halb + 1):
            c = (KUPFER_D, KUPFER, KUPFER_H, KUPFER)[(dx + 8) % 4]
            if gestuerzt and k == 0 and abs(dx) < 2:    # oben das Loch
                continue
            bild.setze(x + dx, y - 4 + k, c)
    if voll:
        bild.rechteck(x - 7, y - 4, 15, 1, WASSER if voll < 2 else WEISS)


def gesicht(bild, x, y, f, unten=False, froh=False):
    """Augen, Möhre und Mund; (x, y) = Mitte zwischen den Augen."""
    x, y = round(x), round(y)
    if not (f % 44 < 3 or froh and (f // 9) % 2):
        for s in (-2, 2):
            bild.setze(x + s, y + unten, (24, 20, 50))
    bild.rechteck(x, y + 1, 4, 1, (255, 140, 30))
    if froh:
        bild.rechteck(x - 1, y + 3, 3, 1, (90, 60, 140))


def hut(bild, x, y):
    x, y = round(x), round(y)
    bild.rechteck(x - 3, y, 7, 1, (90, 60, 160))
    bild.rechteck(x - 2, y - 1, 5, 1, (255, 90, 120))
    bild.rechteck(x - 2, y - 2, 5, 1, (90, 60, 160))


def extra(bild, f, leer):
    p = weich(f, SCHMILZT, VOLL)
    if f < VOLL:                                        # der Schneemann auf dem Hügel wird kleiner und breiter
        r1, r2 = 2.2 - 1.3 * p, 1.6 - 0.7 * p
        my = 8 - r1 + 0.3
        ky = my - r1 - r2 + 1.2
        scheibe(bild, MX, my, r1 + 0.6 * p, WEISS)
        scheibe(bild, MX, ky, r2, WEISS)
        gesicht(bild, MX, ky - 0.4, f)
        hut(bild, MX, max(2, ky - r2 - 0.2))
        halb = 3 + round(2 * p)
        bild.rechteck(MX - halb, 8, 2 * halb + 1, 1, WEISS)
    laeuft = SCHMILZT + 6 <= f < VOLL + 4
    if laeuft:                                          # das Schmelzwasser rinnt den Hügel entlang in die Form
        for x in range(MX + 4, KANTE + 1):
            bild.setze(x, 9, (150, 205, 255) if (x - f // 2) % 4 == 0 else WASSER)
        for y in range(9, 11):
            bild.setze(KANTE + 1, y, WASSER)
    # Form: wird gebracht, umgedreht, abgehoben
    if f < BRINGT:
        fx, fy, sturz = 80 + (FX - 80) * weich(f, 0, BRINGT), 13 - (f // 4) % 2, False
    elif f < DREHT:
        fx, fy, sturz = FX, 13, False
    elif f < DREHT + 14:
        q = (f - DREHT) / 14
        fx, fy, sturz = FX, 13 - 5 * math.sin(math.pi * q), q > 0.5
    elif f < HEBT:
        fx, fy, sturz = FX + ((f // 2) % 2 if KLOPFT <= f < KLOPFT + 16 and (f // 4) % 2 else 0), 13, True
    else:
        q = weich(f, HEBT, HEBT + 16)
        fx, fy, sturz = FX + 24 * q, 13 - 6 * q - 5 * math.sin(math.pi * q), True
    voll = 0 if f < SCHMILZT + 14 or f >= DREHT else 1 if f < FROST else 2
    froh = f >= SCHAUT + 22
    if f >= HEBT:                                       # der neue Schneemann: gerippt, mit Loch in der Mitte
        hopp = huepft(f, 1, 8) if froh else 0
        for k, halb in enumerate((5, 6, 7, 8, 8, 8)):
            for dx in range(-halb, halb + 1):
                if k == 0 and abs(dx) < 2:
                    continue
                bild.setze(FX + dx, 8 + k - hopp, BLAU if (dx + 8) % 4 == 0 and (k > 3 or abs(dx) > 3) else WEISS)
        gesicht(bild, FX, 9 - hopp, f, SCHAUT - 2 <= f < SCHAUT + 14, froh)
        if f >= SCHAUT + 14:                            # der Hut sitzt genau im Loch
            hut(bild, FX, 7 - hopp - 8 * (1 - weich(f, SCHAUT + 14, SCHAUT + 22)))
        elif f >= SCHAUT:
            ausruf(bild, FX - 10, 3, (230, 40, 80))
        glanz(bild, f + 11, FX + 11, 5)
    if not sturz and VOLL - 8 <= f < DREHT:             # Hut und Möhre schwimmen obenauf
        hut(bild, FX + 2, 8)
        bild.rechteck(FX - 5, 8, 4, 1, (255, 140, 30))
    # der Hase
    if f < BRINGT:
        hx = fx + 12
    elif f < DREHT - 6:
        hx = FX + 12 + 6 * weich(f, BRINGT, BRINGT + 16)
    elif f < HEBT:
        hx = FX + 18 - 6 * weich(f, DREHT - 6, DREHT)
    else:
        hx = FX + 12 + 12 * weich(f, HEBT, HEBT + 16)
    klopft = KLOPFT <= f < KLOPFT + 16 and (f // 4) % 2
    hopp = huepft(f, 2, 8) if froh or f < BRINGT else 1 if klopft else 0
    hase(bild, hx, 13 - hopp, f, links=f < DREHT, froh=froh or FROST <= f < DREHT - 10)
    form(bild, fx, fy - (hopp if froh else 0), sturz, voll)     # am Ende trägt er sie als Hut
    if klopft:                                          # poch, poch
        for y in (8, 10, 12):
            bild.rechteck(FX - 12, y, 2, 1, (255, 90, 80))
    if FROST - 4 <= f < DREHT - 8:                      # es knistert vor Kälte
        glanz(bild, f, FX - 7, 5)
        glanz(bild, f + 9, FX + 9, 6)
    if f >= SCHAUT + 26:
        herz(bild, 43, 9 - (f // 10) % 2, farbe=(240, 30, 90))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 232)
