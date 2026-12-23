"""Die Maus wirft einen Taler in den Kugelautomaten, heraus rollt eine rote Kugel, hüpft einmal, zweimal, springt hoch und zerplatzt als Feuerwerk, und auch die blaue macht es so. Die letzte ist groß und blass und platzt nicht, sie steigt langsam auf, immer höher, macht die Augen auf und ist der Mond."""
from szene import szene
from _buehne import NACHT, draussen, scheibe, weich
from _figurinen import bogen, stern
from _gestalten import huepft, maus
from _raffen import gerafft
from _spielkiste import ball
from _sammelsurium import mond
from _strahlen import strahlen

NAME = "kaugummiautomat"
TITEL = "Der Mond aus dem Automaten"
MODELL = "Opus 5.6"

AX, MX = 20, 7                                          # Automat, Maus
ROT, ROT_H, GLAS = (232, 40, 60), (255, 120, 120), (170, 214, 250)
KUGELN = ((255, 70, 90), (70, 160, 255), (255, 214, 60), (90, 220, 120), (255, 130, 220))
# (Münze, Farbe, wo die Kugel platzt)
WUERFE = ((18, 0, (44, 5)), (72, 1, (56, 5)))
LETZTE, AUGEN, MOND, ENDE = 128, 200, (47, 6), 254


def hinten(bild, f, leer):
    draussen(bild, leer)
    for b in (bild, leer):
        for x, y in ((4, 2), (33, 1), (61, 1)):
            b.setze(x, y, (130, 140, 190))


def automat(b, f, ruettelt, leerer=0):
    x = AX + ruettelt
    b.rechteck(x - 2, 0, 5, 1, ROT_H)
    scheibe(b, x, 5, 4.3, GLAS)
    for dy, halb in ((8, 2), (7, 3), (6, 4), (5, 4), (4, 3)):       # voller bunter Kugeln
        if 8 - dy < 5 - leerer // 2:
            for dx in range(-halb, halb + 1):
                b.setze(x + dx, dy, KUGELN[(dx * 2 + dy * 3) % 5])
    b.setze(x - 2, 3, (255, 255, 255))
    b.rechteck(x - 4, 9, 9, 5, ROT)
    b.rechteck(x - 4, 9, 9, 1, ROT_H)
    b.rechteck(x - 2, 11, 2, 2, (255, 220, 110))        # Drehknopf
    b.rechteck(x + 2, 12, 3, 2, (70, 14, 40))           # Klappe
    b.rechteck(x - 5, 13, 11, 1, ROT)


def extra(bild, f, leer):
    muenzen = [w[0] for w in WUERFE] + [LETZTE]
    ruettelt = 0
    for t in muenzen:
        if t + 14 <= f < t + 24:
            ruettelt = (f // 2) % 2
    raus = sum(f >= t + 24 for t in muenzen)
    automat(bild, f, ruettelt, 2 * raus)
    # Taler
    for t in muenzen:
        if t - 10 <= f < t + 10:
            if f < t:
                x, y = MX + 5, 9
            else:
                x, y = bogen((f - t) / 10, MX + 5, 9, AX - 4, 11, 1.2)
            bild.rechteck(round(x) - 1, round(y) - 1, 2, 2, (255, 205, 50))
            bild.setze(round(x) - 1, round(y) - 1, (255, 246, 190))
    # zwei Kugeln hüpfen und platzen
    for t, c, (zx, zy) in WUERFE:
        u = f - t - 24
        if u < 0:
            continue
        orte = ((AX + 6, 12), (32, 12), (38 if zx < 50 else 44, 12), (zx, zy))
        if u < 27:
            n, v = divmod(u, 9)
            x, y = bogen(v / 9, *orte[n], *orte[n + 1], (0, 1.4, 0.8)[n])
            ball(bild, x, y + 1.5, KUGELN[c])
        strahlen(bild, f, t + 51, zx, zy, ((255, 250, 230), KUGELN[c]), r=5, grund=NACHT, dauer=34)
        strahlen(bild, f, t + 57, zx + (12 if zx < 50 else -13), zy - 1, ((255, 250, 230), KUGELN[c + 3]), r=3.4, grund=NACHT, dauer=30)
    # die letzte ist groß und blass und steigt auf
    u = f - LETZTE - 24
    if u >= 0:
        p, q = weich(u, 0, 14), weich(u, 16, AUGEN - LETZTE - 28)
        x = AX + 7 + 13 * p + (MOND[0] - AX - 20) * q
        n = 1 + round(p) + round(0.7 + 1.3 * q)         # ganze Halbmesser, damit sie rund bleibt
        r = n + 0.3
        y = round(13 - n + (MOND[1] - 13 + n) * q)
        wach = f >= AUGEN
        if q < 1:
            scheibe(bild, round(x), y, r, (232, 224, 196))
            bild.setze(round(x) - n // 2, y - (n + 1) // 2, (255, 255, 255))
        else:
            mond(bild, *MOND, 4.3, f, zu_=not wach or (f // 12) % 5 == 4, mund="froh" if wach else "zu", farbe=(255, 236, 150) if wach else (232, 224, 196), dunkel=(255, 236, 150) if wach else (232, 224, 196))
        if wach:                                        # Sterne gehen neben ihm auf
            for k, (sx, sy) in enumerate(((37, 3), (57, 9), (38, 10), (59, 3))):
                if f >= AUGEN + 5 * k and (f // 7 + k) % 4:
                    stern(bild, sx, sy, gross=False, farbe=(255, 224, 120))
    # die Maus
    jubelt = any(t + 50 <= f < t + 70 for t, _, _ in WUERFE) or f >= AUGEN + 4
    wirft = any(t - 2 <= f < t + 4 for t in muenzen)
    maus(bild, MX, 13 - (huepft(f, 2, 8) if jubelt else 1 if wirft else 0), f, zu_=jubelt and (f // 9) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)
