"""Das kleine Haus bibbert im Schneesturm, seine Fensteraugen kneifen sich zu. Da ziehen Kind und Hund ihm eine riesige Bommelmütze über das Dach und wickeln ihm einen Schal um, und es strahlt über die ganze Wand."""
import math

from szene import szene
from _buehne import draussen, huepft, weich
from _figurinen import bogen, kind
from _form import mal
from _stell import zu

NAME = "hausmuetze"
TITEL = "Eine Mütze für das Haus"
MODELL = "Opus 5.6"

HIMMEL = (20, 32, 104)
WAND, WAND_K, DACH, DACH_D = (244, 190, 110), (150, 170, 225), (190, 60, 60), (120, 34, 50)
LICHT, ROT, WEISS = (255, 236, 120), (240, 45, 70), (255, 255, 255)
HUND = [".......b.b", "b.....wwww", "b.....wkwn", ".wwwwwwwww", ".wwbbwww..", ".wwwwwww..", ".w.w.w.w.."]
HC = {"w": (252, 240, 220), "b": (200, 120, 60), "k": (20, 15, 30), "n": (40, 25, 40)}
HX = 42                                                 # Mitte des Hauses
KOMMEN, WIRFT, SITZT, SCHAL, FEST, WARM, ENDE = 46, 88, 108, 122, 160, 168, 246


def hinten(bild, f, leer):
    draussen(bild, leer, himmel=HIMMEL)


def haus(bild, f):
    warm = round(weich(f, SITZT, FEST) * 6) / 6
    dx = (f // 2) % 2 if f < SITZT - 6 else 0
    x = HX + dx
    wand = tuple(round(a + (b - a) * warm) for a, b in zip(WAND_K, WAND))
    bild.rechteck(x + 5, 1, 3, 4, (150, 90, 80))        # Schornstein
    for k in range(4):                                  # Dach
        bild.rechteck(x - 5 - 2 * k, 2 + k, 11 + 4 * k, 1, WEISS if k == 0 else DACH)
    bild.rechteck(x - 9, 6, 19, 8, wand)
    bild.rechteck(x - 12, 5, 25, 1, DACH_D)
    # Gesicht: zwei Fenster und die Tür als Mund
    zugekniffen = f < SITZT - 6 and (f // 14) % 3 != 1
    for s in (-1, 1):
        ex = x + s * 5 - 1
        if zugekniffen:
            bild.rechteck(ex - 1, 8, 4, 1, (60, 50, 90))
            bild.setze(ex + (2 if s < 0 else -1), 7, (60, 50, 90))
        elif f > WARM and (f // 12) % 3 == 0:           # lachende Augen
            bild.rechteck(ex, 7, 2, 1, (120, 60, 40))
            bild.setze(ex - 1, 8, (120, 60, 40))
            bild.setze(ex + 2, 8, (120, 60, 40))
        else:
            bild.rechteck(ex - 1, 7, 4, 3, LICHT)
            bild.rechteck(ex + (0 if f < WARM else 1 if s < 0 else 0), 8, 2, 2, (50, 30, 50))
    if f < SITZT:                                       # die Zähne klappern
        for k in range(5):
            bild.rechteck(x - 2 + k, 11 + (k + f // 3) % 2, 1, 1, (70, 40, 70))
    else:
        bild.rechteck(x - 2, 10, 5, 1 if f < WARM else 2, (190, 60, 60))
        if f >= WARM:
            bild.setze(x - 3, 10, (190, 60, 60))
            bild.setze(x + 3, 10, (190, 60, 60))
    return x


def muetze(bild, x, y, gross=1.0):
    """Riesige Mütze mit Bommel: unterer Rand auf Zeile y."""
    x, y = round(x), round(y)
    halb = round(12 * gross)
    bild.rechteck(x - halb, y - 1, 2 * halb + 1, 2, WEISS)
    for k, ein in enumerate((1, 2, 4, 7)):
        h = max(1, halb - ein)
        bild.rechteck(x - h, y - 2 - k, 2 * h + 1, 1, ROT if k != 1 else (255, 205, 70))
    bild.rechteck(x - 1, y - 7, 3, 2, WEISS)


def extra(bild, f, leer):
    x = haus(bild, f)
    # Schneesturm
    staerke = 1 - weich(f, FEST, FEST + 30)
    for k in range(11):
        if k < 3 or k < 11 * staerke:
            sx = (k * 23 + f * (1.5 if staerke > 0.5 else 0.5)) % 72 - 4
            sy = (k * 5.3 + f * 0.3) % 14
            bild.setze(64 - sx, sy, (215, 228, 255))
    # die Mütze: erst auf dem Schlitten, dann im Bogen aufs Dach
    kx = -10 + 26 * weich(f, KOMMEN, WIRFT - 6)
    if f < WIRFT:
        muetze(bild, kx - 1, 7 - (f // 5) % 2 * (1 if f < WIRFT - 6 else 0), 0.75)
    elif f < SITZT:
        p = (f - WIRFT) / (SITZT - WIRFT)
        mx, my = bogen(p, 15, 6, HX, 5, 1.5)
        muetze(bild, mx, max(5, my) if p > 0.7 else my, 0.75 + 0.25 * p)
    else:
        muetze(bild, HX, 5 + (1 if f < SITZT + 5 else 0))
    # Kind und Hund tragen sie herbei
    laeuft = KOMMEN < f < WIRFT - 6
    lx = kx + 3
    if f >= SCHAL:                                      # mit dem Schal einmal außen herum
        lx = 19 + 37 * weich(f, SCHAL, FEST - 8)
        if f > FEST:
            lx = 56
    hoch = 2 if WIRFT <= f < WIRFT + 8 else huepft(f, 2) if f > WARM else 0
    if f >= SCHAL:                                      # der Schal
        bis = min(lx, HX + 10)
        for sx in range(HX - 10, round(bis) + 1):
            if sx >= HX - 10:
                bild.rechteck(sx, 12, 1, 2, (70, 200, 130) if (sx // 3) % 2 else (255, 240, 120))
        if f >= FEST - 4:
            bild.rechteck(HX + 5, 13, 3, 2, (70, 200, 130))
            bild.rechteck(HX + 5, 15, 3, 1, (255, 240, 120))
    kind(bild, lx, 13 - hoch, f, f > FEST, laeuft or SCHAL < f < FEST - 8, f > WARM)
    z = list(HUND)
    if zu(f, 50, 30):
        z[2] = z[2].replace("k", "w")
    if (f // 4) % 2:
        z[1], z[2] = "......wwww", "bb....wkwn"
    if laeuft and (f // 3) % 2:
        z[6] = "w.w.w.w..."
    mal(bild, kx - 7 if f < WIRFT else 8, 13 - (huepft(f, 2, 9) if f > SITZT else 0), z, HC)
    if f >= WARM:                                       # Herzen steigen auf
        for n in range(3):
            u = (f - WARM - 14 * n) % 42
            if f - WARM - 14 * n >= 0 and u < 26:
                hx, hy = 22 + round(1.5 * math.sin(u * 0.2)), 9 - u // 3
                for dx, dy in ((-1, -1), (1, -1), (-1, 0), (0, 0), (1, 0), (0, 1)):
                    bild.setze(hx + dx, hy + dy, (255, 40, 90))


bilder = szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra)
