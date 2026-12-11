"""Der Lawinenhund gräbt und gräbt: eine Möhre, ein Stiefel, und endlich der Skifahrer."""
from basis import GELB, ROT, WEISS
from szene import L, P, R, eff, fig, gestalt, szene, zwischen

NAME = "lawinenhund"
TITEL = "Der Lawinenhund"
MODELL = "Opus 5.5"

GRABEN = [(30, 64, 14), (84, 118, 32), (138, 182, 50)]
HUEGEL = [14, 32, 50]


def extra(bild, f, leer):
    for n, ((t0, t1, x), hx) in enumerate(zip(GRABEN, HUEGEL)):
        hoch = round(zwischen(f, t0, t1, 5, 0))
        for k in range(hoch):
            breit = 5 - k
            bild.rechteck(hx - breit, 13 - k, 2 * breit + 1, 1, WEISS if k == hoch - 1 else (185, 198, 235))
        if f >= t1:
            u = f - t1
            hopp = max(0, 6 - abs(u - 6)) if u < 12 else 0
            if n == 0:                          # die Möhre
                bild.rechteck(hx - 3, 11 - hopp, 6, 2, (255, 130, 0))
                bild.setze(hx + 3, 11 - hopp, (255, 130, 0))
                bild.rechteck(hx - 5, 11 - hopp, 2, 1, (0, 210, 60))
                bild.setze(hx - 4, 12 - hopp, (0, 210, 60))
            elif n == 1:                        # der Stiefel
                bild.rechteck(hx - 2, 8 - hopp, 3, 5, (0, 130, 255))
                bild.rechteck(hx - 2, 11 - hopp, 6, 2, (0, 130, 255))
                bild.rechteck(hx - 2, 13 - hopp, 6, 1, (150, 160, 180))
            else:                               # der Skifahrer
                z, farben = gestalt("wanderer", "jubelt" if u > 10 else "steht")
                bild.figur(hx - 3, 14 - len(z) - hopp - (f // 6 % 2 if u > 14 else 0), z, farben)
        if t0 <= f < t1:                        # der Schnee fliegt
            for k in range(6):
                u = (f + k * 4) % 14
                bild.setze(hx - 6 - u * 0.8, 12 - u * 0.9 + u * u * 0.06, WEISS)
    # der Hund
    wege = [(0, -14), (20, -2), (GRABEN[0][1], -2), (GRABEN[1][0], 16), (GRABEN[1][1], 16), (GRABEN[2][0], 34), (250, 34)]
    for (t0, a), (t1, b) in zip(wege, wege[1:]):
        if t0 <= f <= t1:
            x = round(zwischen(f, t0, t1, a, b))
            laeuft = a != b
            break
    graebt = any(t0 <= f < t1 for t0, t1, _ in GRABEN)
    z, farben = gestalt("hund", "geht" if laeuft or graebt else "sitzt" if f > 190 else "steht", f // 4 % 2 if laeuft or graebt else 0)
    y = 14 - len(z) + (1 if graebt and f // 3 % 2 else 0)
    bild.figur(x, y - (f // 5 % 2 if f > 196 else 0), z, farben)
    if not (f > 190):
        bild.rechteck(x + 4, y + 2, 3, 3, ROT)  # das Geschirr mit dem weißen Kreuz
        bild.setze(x + 5, y + 3, WEISS)
    else:
        bild.rechteck(x + 5, y + 4, 2, 3, ROT)


bilder = szene("schneefeld", [],
    [eff("frage", 66, 16, 8, 2), eff("frage", 120, 16, 26, 2), eff("ausruf", 182, 18, 58, 0), eff("herz", 200, 24, 44, 1), eff("stern", 212, 18, 60, 2)], ende=250, extra=extra)
