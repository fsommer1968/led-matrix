"""Auf dem Band im Kaufladen fahren ein Päckchen, eine Kugel und eine Zuckerstange vorbei, und bei jedem macht das rote Licht piep. Da kommt das Zebra gefahren, und mit seinen vielen Streifen piept und blinkt es, bis die ganze Kasse verrückt spielt und lauter Sterne ausspuckt."""
from szene import szene
from _beiwerk import herz
from _figurinen import bogen, paket, stern, zittern
from _raffen import gerafft
from _schelme import zuckerstange
from _schmuckkasten import zebra
from _spielkiste import ball

NAME = "kassenzebra"
TITEL = "Das Zebra auf dem Kassenband"
MODELL = "Opus 5.6"

WAND = (60, 112, 190)
LX, ZX = 34, 9                                          # Lichtstrahl, Zebra
TEMPO = 0.62
WAREN = (16, 42, 68)
STEIGT, FAEHRT, STEHT, KNALL, ENDE = 100, 112, 170, 178, 254
BUNT = ((255, 70, 80), (255, 214, 60), (90, 230, 120), (90, 170, 255), (255, 120, 220))


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, WAND)
        b.rechteck(0, 14, 64, 1, (48, 40, 90))
        b.rechteck(0, 15, 64, 1, (30, 24, 60))


def warenort(t, f):
    return 18 + TEMPO * (f - t - 6)


def zebraort(f):
    if f < STEIGT:
        return ZX
    if f < FAEHRT:
        return ZX + 7 * (f - STEIGT) / (FAEHRT - STEIGT)
    return 16 + 18 * min(1, (f - FAEHRT) / (STEHT - FAEHRT))


def kasse(b, f, piept, verrueckt, ruck):
    x = LX + ruck
    c = (255, 150, 50) if not piept else (110, 240, 120)
    if verrueckt:
        c = BUNT[(f // 3) % 5]
    b.rechteck(x - 7, 0, 15, 3, c)
    b.rechteck(x - 6, 2, 13, 1, tuple(v * 3 // 4 for v in c))
    if verrueckt:                                       # die Augen verdrehen sich
        k = (f // 2) % 4
        for s in (-4, 3):
            b.rechteck(x + s, 0, 2, 2, (255, 255, 255))
            b.setze(x + s + (k in (1, 2)), k // 2, (30, 16, 50))
    else:
        for s in (-3, 3):
            b.setze(x + s, 0 if piept else 1, (255, 255, 255))
            b.setze(x + s, 1, (30, 16, 50))
        b.rechteck(x - 1, 2, 3, 1, (120, 30, 40))


def extra(bild, f, leer):
    # das Band läuft
    laeuft = f < STEHT
    weg = round(TEMPO * min(f, STEHT))
    for x in range(16, 54):
        if (x - weg) % 6 == 0:
            bild.setze(x, 14, (150, 150, 210))
    zx = zebraort(f)
    piept = False
    for k, t in enumerate(WAREN):
        if f >= t + 6 and abs(warenort(t, f) - LX) < 3:
            piept = True
    # Zebrastreifen im Licht
    im_licht = abs(zx - LX) < 7 and f >= FAEHRT
    if im_licht and f < KNALL:
        piept = (f // 3) % 2 == 0
    verrueckt = f >= STEHT - 14
    ruck = zittern(f) if verrueckt and f < KNALL + 24 else 0
    # der Lichtstrahl (geht hinter den Waren vorbei)
    if f < KNALL + 24 or (f // 8) % 2:
        strahl = (255, 50, 60) if not piept else (120, 255, 130)
        if verrueckt:
            strahl = BUNT[(f // 2) % 5]
        bild.rechteck(LX, 3, 1, 11, strahl)
    kasse(bild, f, piept, verrueckt, ruck)
    if piept and not verrueckt:                         # piep
        for s in (-1, 1):
            bild.setze(LX + 10 * s, 1, (255, 255, 160))
            bild.setze(LX + 12 * s, 0, (255, 255, 160))
            bild.setze(LX + 12 * s, 2, (255, 255, 160))
    # die Waren fahren in die Tüte
    for k, t in enumerate(WAREN):
        u = f - t
        if u < 0:
            continue
        if u < 6:
            x, y = bogen(u / 6, ZX + 9, 11, 18, 13, 1.5)
        else:
            x, y = warenort(t, f), 13
        if x > 59:
            continue
        if k == 0:
            paket(bild, x, y, 5, 5, (235, 60, 80), (255, 224, 110))
        elif k == 1:
            ball(bild, x, y, (255, 206, 60))
        else:
            zuckerstange(bild, x - 2, y - 7, 8)
    # die Tüte
    bild.rechteck(55, 7, 9, 7, (226, 176, 116))
    bild.rechteck(55, 7, 9, 1, (255, 220, 160))
    herz(bild, 59, 9, (235, 60, 90))
    # das Zebra
    geht = STEIGT <= f < FAEHRT
    hopp = any(0 <= f - t < 6 for t in WAREN)
    tanzt = f >= KNALL + 24
    zebra(bild, zx, 13 - (1 if hopp else 0), f, geht=geht or tanzt and (f // 8) % 4 < 2)
    if im_licht and f < KNALL + 24:                     # ein Streifen leuchtet im Licht
        for yy in range(6, 11):
            if bild.hole(LX, yy) not in (WAND,):
                bild.setze(LX, yy, (120, 255, 130) if piept else (255, 90, 90))
    # Sterne sprühen heraus
    if f >= KNALL:
        for k in range(14):
            u = f - KNALL - 4 * k
            if 0 <= u:
                u %= 44
                if u < 26:
                    s = -1 if k % 2 else 1
                    ziel = LX + s * (13 + (k * 7) % (7 if s > 0 else 17))
                    x, yy = bogen(u / 25, LX + 7 * s, 2, ziel, 12, 1.2)
                    if yy < 12:
                        stern(bild, x, max(1, yy), BUNT[k % 5], gross=False)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 190)
