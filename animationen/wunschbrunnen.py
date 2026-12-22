"""Die Maus wirft einen Taler in den Brunnen und wünscht sich ein Feuerwerk, doch nichts geschieht. Sie wirft noch einen und ihren allerletzten, da gluckst es tief unten, und der Brunnen sprüht eine goldene Fontäne voller Sterne in den Himmel."""
from szene import eff, szene
from _buehne import draussen, huepft, weich
from _figurinen import bogen, stern, zittern
from _gestalten import maus
from _stell import bluete

NAME = "wunschbrunnen"
TITEL = "Der Wunschbrunnen"
MODELL = "Opus 5.6"

HIMMEL = (16, 24, 92)
STEIN, STEIN_D, STEIN_H = (134, 142, 186), (92, 98, 146), (232, 240, 255)
GOLD, GOLD_H, GOLD_D = (255, 200, 40), (255, 245, 170), (215, 135, 20)
BX = 38                                                 # Mitte des Brunnens
WURF = (28, 66, 104)
GEHT, RUMPELT, SPRUEHT, ENDE = 128, 142, 158, 254


def hinten(bild, f, leer):
    draussen(bild, leer, himmel=HIMMEL)
    for b in (bild, leer):
        for x, y in ((6, 2), (25, 4), (55, 1), (61, 6)):
            b.setze(x, y, (180, 190, 235))
    for n, (x, y, c) in enumerate(((10, 4, (255, 90, 130)), (58, 4, (110, 230, 255)), (22, 3, (140, 250, 130)), (52, 5, (220, 140, 255)))):
        bluete(bild, f, SPRUEHT + 14 + 16 * n, x, y, c, HIMMEL, 5)


def brunnen(bild, f):
    dx = zittern(f) if RUMPELT <= f < SPRUEHT else 0
    x = BX + dx
    bild.rechteck(x - 7, 8, 15, 1, STEIN_H)             # Rand mit Schnee
    bild.rechteck(x - 6, 9, 13, 5, STEIN)
    for r in range(5):                                  # Fugen
        if r % 2:
            bild.rechteck(x - 6, 9 + r, 13, 1, STEIN_D)
        else:
            for k in range(3):
                bild.setze(x - 4 + 4 * k + (r // 2) % 2 * 2, 9 + r, STEIN_D)
    bild.rechteck(x - 5, 7, 11, 1, (18, 40, 110) if f < SPRUEHT else GOLD)


def taler(bild, x, y, f):
    if (f // 4) % 3 == 2:
        bild.rechteck(round(x), round(y) - 1, 1, 3, GOLD)
    else:
        bild.rechteck(round(x) - 1, round(y) - 1, 3, 3, GOLD)
        bild.setze(x, y, GOLD_H)


def extra(bild, f, leer):
    # die Fontäne
    if f >= SPRUEHT:
        kraft = weich(f, SPRUEHT, SPRUEHT + 10) * (1 - 0.75 * weich(f, ENDE - 30, ENDE - 6))
        hoch = 6.5 * kraft
        for k in range(26):                             # Bögen nach beiden Seiten
            u = ((f + k * 7) % 28) / 28
            weite = ((k * 5) % 11 - 5) * 2.2
            x = BX + weite * u * 1.4
            y = 7 - 4 * hoch * u * (1 - u) * (1.05 - abs(weite) / 40) + 6 * u * u
            if y < 13.4 and not (abs(x - BX) < 7.5 and y > 7):
                bild.setze(x, max(0, y), (GOLD, GOLD_H, GOLD_D, (255, 160, 60))[k % 4])
        bild.rechteck(BX - 1, round(7 - hoch * 0.9), 3, round(hoch * 0.9) + 1, GOLD_H)
        for n in range(4):                              # Sterne und Taler dazwischen
            u = ((f - SPRUEHT + 13 * n) % 52) / 52
            s = -1 if n % 2 else 1
            x, y = bogen(u, BX, 6, BX + s * (14 + 3 * n), 13, 6)
            if f - SPRUEHT > 13 * n * 0.5 and u < 0.95:
                if n < 2:
                    stern(bild, x, max(1, y), (255, 235, 120), gross=False)
                else:
                    taler(bild, x, max(1, y), f)
    brunnen(bild, f)
    # die Maus: wirft, horcht, wirft, geht traurig – und kommt zurück
    x, links, y = 14, False, 13
    if f < 20:
        x = -4 + 18 * weich(f, 0, 18)
        y -= (f // 4) % 2 if f < 16 else 0
    for n, t in enumerate(WURF):
        if t - 6 <= f < t:
            y = 13
            x = 13
        elif t <= f < t + 6:
            y = 11
        elif t + 16 <= f < t + 26 and n < 2:            # horcht am Rand
            x = 14 + 10 * weich(f, t + 16, t + 22)
        elif t + 26 <= f < t + 32 and n < 2:
            x, links = 24 - 10 * weich(f, t + 26, t + 32), f < t + 31
    if GEHT <= f < RUMPELT + 4:                         # enttäuscht
        x, links = 14 - 7 * weich(f, GEHT, RUMPELT + 4), True
    elif RUMPELT + 4 <= f < SPRUEHT + 12:
        x = 7
    elif f >= SPRUEHT + 12:
        x = 7 + 5 * weich(f, SPRUEHT + 12, SPRUEHT + 22)
        y = 13 - huepft(f, 2)
    maus(bild, x, y, f, links)
    for n, t in enumerate(WURF):                        # der Taler
        if t - 6 <= f < t:
            taler(bild, x + 4, 7 - (1 if f > t - 4 else 0), 0)
        elif t <= f < t + 18:
            tx, ty = bogen((f - t) / 18, 17, 6, BX, 7, 5)
            if ty < 7:
                taler(bild, tx, max(1, ty), f)
        elif t + 18 <= f < t + 24:                      # platsch
            u = f - t - 18
            for s in (-1, 1):
                bild.setze(BX + s * (1 + u // 2), 6 - u // 2, (150, 210, 255))
    if RUMPELT <= f < SPRUEHT:                          # es gluckst
        for k in range(3):
            u = (f + 5 * k) % 14
            bild.setze(BX - 3 + 3 * k, 6 - u // 5, (150, 210, 255))


bilder = szene("kammer", [], [eff("frage", WURF[0] + 21, 13, 27, 1), eff("frage", WURF[1] + 21, 13, 27, 1), eff("ausruf", RUMPELT + 4, 14, 13, 2), eff("herz", SPRUEHT + 40, 26, 7, 4)], ende=ENDE, hinten=hinten, extra=extra)
