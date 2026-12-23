"""Der Christbaum hat Durst, da holt er heimlich einen langen Strohhalm heraus und trinkt dem schlafenden Kater die Milch weg, dann schlürft er das ganze Goldfischglas leer, der Fisch sitzt verdutzt auf dem Trockenen, und der Baum ist dick und rund geworden. Da bekommt er Schluckauf, dass alle Kugeln hüpfen, und beim dritten Hicks sprudelt alles in hohem Bogen zurück."""
import math

from szene import szene
from _buehne import huepft, scheibe, weich
from _form import mal
from _manege import herzen
from _raffen import gerafft
from _stell import zimmer
from _truhe import LAMPEN, katersitzt
from _zutaten import schlafkater, zett

NAME = "baumdurst"
TITEL = "Der durstige Christbaum"
MODELL = "Opus 5.6"

WAND = (112, 46, 84)
GRUEN, HELL, STAMM = (0, 140, 60), (60, 200, 90), (130, 76, 50)
HALM = ((255, 60, 80), (255, 255, 255))
WASSER, WASSER_H, GLAS, MILCH, NAPF = (60, 150, 255), (170, 220, 255), (190, 225, 255), (255, 255, 255), (70, 120, 240)
FISCH = [".oo.o", "okooo", ".oo.o"]
BX, NX, GX = 32, 19, 52                                 # Baum, Napf, Glas
RAUS1, TRINKT1, REIN1, RAUS2, TRINKT2, REIN2, DICK, HICKS, SPRUDEL, LEER, ENDE = 18, 32, 58, 66, 80, 114, 122, (134, 154, 174), 176, 202, 254


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, (216, 140, 84), (146, 88, 64))
    for b in (bild, leer):                              # das Tischchen
        b.rechteck(GX - 6, 11, 13, 1, (255, 215, 150))
        b.rechteck(GX - 4, 12, 1, 2, (200, 140, 90))
        b.rechteck(GX + 4, 12, 1, 2, (200, 140, 90))


def baum(b, f, dick, hoch, kugelhoch, laune):
    halb = (0, 1, 2, 3, 3, 4, 5, 4, 6, 7, 8)
    for k, h in enumerate(halb):
        w = round(h * (1 + 0.5 * dick * math.sin(math.pi * min(1, k / 8))) if k < 9 else h * (1 + 0.12 * dick))
        y = 2 + k - hoch
        b.rechteck(BX - w, y, 2 * w + 1, 1, GRUEN)
        if k in (3, 6, 10):
            b.setze(BX - w, y, HELL)
            b.setze(BX + w, y, HELL)
    b.rechteck(BX - 1, 13 - hoch, 3, 1, STAMM)
    if hoch:
        b.rechteck(BX - 1, 13, 3, 1, STAMM)
    for dx, y in ((0, 0), (-1, 1), (1, 1), (0, 1), (0, 2)):  # der Stern
        b.setze(BX + dx, y - hoch, (255, 225, 80))
    for n, (dx, y) in enumerate(((-6, 11), (-2, 12), (3, 11), (7, 12), (-3, 4), (3, 4))):
        q = 1 + 0.4 * dick if y < 12 else 1
        b.setze(BX + round(dx * q), y - hoch - kugelhoch, LAMPEN[n % 5])
    # das Gesicht
    ey = 6 - hoch
    for s in (-3, 2):
        if laune in ("zu", "sprudel") or f % 52 in (30, 31, 32):
            b.rechteck(BX + s, ey + 1, 2, 1, (10, 40, 30))
        else:
            b.rechteck(BX + s, ey, 2, 2, (255, 255, 255))
            px = {"links": 0, "rechts": 1}.get(laune, 0 if s > 0 else 1)
            b.setze(BX + s + px, ey + (0 if laune == "weit" else 1), (10, 20, 40))
    if laune in ("weit", "sprudel"):
        b.rechteck(BX - 1, ey + 3, 3, 2, (130, 20, 50))
    elif laune == "froh":
        b.setze(BX - 2, ey + 3, (10, 40, 30))
        b.setze(BX + 2, ey + 3, (10, 40, 30))
        b.rechteck(BX - 1, ey + 4, 3, 1, (10, 40, 30))
    else:
        b.rechteck(BX - 1, ey + 3, 2, 1, (10, 40, 30))
    if dick > 0.5:                                      # rote Backen
        b.setze(BX - 5, ey + 3, (255, 120, 120))
        b.setze(BX + 5, ey + 3, (255, 120, 120))


def halm(b, f, weg, lang, saft=None):
    """Der Strohhalm wächst vom Mund aus den Weg entlang; saft = Farbe der Tropfen, die zum Mund wandern."""
    n = 0
    for (x0, y0), (x1, y1) in zip(weg, weg[1:]):
        m = max(abs(x1 - x0), abs(y1 - y0))
        for k in range(m):
            if n > lang * 40:
                return
            c = HALM[(n // 2) % 2]
            if saft and (n + f) % 6 < 3:
                c = saft
            b.setze(x0 + (x1 - x0) * k / m, y0 + (y1 - y0) * k / m, c)
            n += 1


def extra(bild, f, leer):
    milch = 1 - weich(f, TRINKT1, REIN1 - 2) + weich(f, SPRUDEL + 8, LEER)
    wasser = 1 - weich(f, TRINKT2, REIN2 - 2) + weich(f, SPRUDEL + 8, LEER)
    dick = 0.35 * weich(f, TRINKT1, REIN1) + 0.65 * weich(f, TRINKT2, REIN2) - weich(f, SPRUDEL, LEER)
    # der Kater mit dem Napf
    if f < LEER:
        schlafkater(bild, 7, 13, f, links=True)
        if f < SPRUDEL - 6:
            zett(bild, f - f % 7, 7, 4)
    else:
        katersitzt(bild, 7, 13, f, maul="zunge" if (f // 8) % 2 else "zu")
    bild.rechteck(NX - 3, 12, 7, 1, NAPF)
    bild.rechteck(NX - 2, 13, 5, 1, NAPF)
    if milch > 0.15:
        bild.rechteck(NX - 2, 11, 5, 1, MILCH)
    # das Goldfischglas
    scheibe(bild, GX, 7, 4, GLAS)
    scheibe(bild, GX, 7, 3, (44, 40, 90))
    stand = round(5 + 5 * (1 - wasser))
    for y in range(stand, 11):
        for x in range(GX - 3, GX + 4):
            if math.hypot(x - GX, y - 7) <= 3.2:
                bild.setze(x, y, WASSER)
    bild.rechteck(GX - 4, 3, 9, 1, WAND)                # oben offen, mit breitem Rand
    bild.rechteck(GX - 3, 4, 7, 1, (44, 40, 90))
    bild.rechteck(GX - 4, 3, 2, 1, GLAS)
    bild.rechteck(GX + 3, 3, 2, 1, GLAS)
    fy = 8 + (1 if (f // 12) % 2 and wasser > 0.7 else 0)
    if wasser < 0.35:                                   # der Fisch liegt auf dem Trockenen
        fy = 10
    fz = list(FISCH)
    if wasser < 0.35 and (f // 6) % 2:
        fz[1] = ".kooo"
    if f >= LEER:
        fy = 8 - huepft(f, 1, 8)
    mal(bild, GX + 0.5, fy, fz, {"o": (255, 140, 30), "k": (30, 16, 40)}, links=f < SPRUDEL and (f // 40) % 2 == 1 and wasser > 0.7)
    # der Baum
    hoch = kh = 0
    hickst = False
    for t in HICKS:
        if t <= f < t + 8:
            hickst = True
            hoch = 0
            kh = 2 if f < t + 4 else 1
    laune = "links" if f < REIN1 else "rechts" if f < REIN2 else "froh"
    if TRINKT1 <= f < REIN1 or TRINKT2 <= f < REIN2:
        laune = "zu" if (f // 10) % 3 == 0 else laune
    if hickst:
        laune = "weit"
    elif SPRUDEL <= f < LEER:
        laune = "sprudel"
    wackelt = 1 if hickst and f % 4 < 2 else 0
    baum(bild, f, max(0, dick), wackelt, kh, laune)
    # die Strohhalme
    if RAUS1 <= f < REIN1 + 8:
        p = weich(f, RAUS1, TRINKT1) - weich(f, REIN1, REIN1 + 8)
        halm(bild, f, ((BX - 2, 9), (24, 7), (22, 4), (NX + 1, 4), (NX, 12)), p, MILCH if TRINKT1 <= f < REIN1 else None)
    elif RAUS2 <= f < REIN2 + 8:
        p = weich(f, RAUS2, TRINKT2) - weich(f, REIN2, REIN2 + 8)
        halm(bild, f, ((BX + 1, 9), (39, 7), (44, 1), (GX - 1, 1), (GX - 1, 9)), p, WASSER_H if TRINKT2 <= f < REIN2 else None)
    # alles sprudelt zurück
    if SPRUDEL <= f < LEER:
        if f < LEER - 6:                                # aus dem Mund nach beiden Seiten
            bild.rechteck(BX - 4, 9, 3, 2, MILCH)
            bild.rechteck(BX + 2, 9, 3, 2, WASSER)
        for q in range(34):
            p = q / 33
            if p > (f - SPRUDEL) / 9 or p < (f - LEER + 8) / 8:
                continue
            for zx, zy, c, ch, s in ((GX, 5, WASSER, WASSER_H, 1), (NX, 11, MILCH, (220, 230, 255), -1)):
                x = BX + 4 * s + (zx - BX - 4 * s) * p
                y = 9 + (zy - 9) * p - 6.5 * 4 * p * (1 - p)
                bild.rechteck(round(x), max(0, round(y)), 1, 2, ch if (q + f) % 4 == 0 else c)
    if f >= LEER + 6:
        herzen(bild, f, LEER + 6, ((43, 5), (21, 5)))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 188)
