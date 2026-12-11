"""Der Weihnachtsmann stapft durch den Schnee und ruft Hohoho. Hinter ihm kommt das Rentier und klaut ihm die Mütze."""
from basis import GELB, ROT, WEISS, klein_text
from szene import L, P, R, eff, fig, gestalt, szene, zwischen

NAME = "weihnachtsmann_rentier"
TITEL = "Weihnachtsmann und Rentier"
MODELL = "Opus 5.5"

KLAUT, MERKT, LACHT, LOS = 116, 142, 170, 200
MUETZE = ["...rrw", "..rrrr", "wwwwww"]


def ho(bild, x, y, farbe):
    for dx in (0, 2):
        bild.rechteck(x + dx, y, 1, 5, farbe)
    bild.setze(x + 1, y + 2, farbe)
    for dx, dy in ((4, 1), (4, 2), (4, 3), (6, 1), (6, 2), (6, 3), (5, 0), (5, 4)):
        bild.setze(x + dx, y + dy, farbe)


def extra(bild, f, leer):
    # der Weihnachtsmann
    x = round(zwischen(f, 4, 62, -10, 28)) if f < LOS else 28 + round((f - LOS) * 1.0)
    geht = 4 < f < 62 or f >= LOS
    hopp = f // 5 % 2 if geht else f // 4 % 2 if LACHT <= f < LOS else 0
    z, farben = gestalt("weihnachtsmann")
    if f >= KLAUT:                              # ohne Mütze: eine Glatze
        z = ["........", "........", "..hhhhh."] + z[3:]
    links = MERKT <= f < LOS
    bild.figur(x, 1 - hopp, z, farben, spiegeln=links)
    for k, t in enumerate((66, 80, 94)):
        if t <= f < t + 12:
            ho(bild, 37, 2 - (f - t) // 8, (ROT, GELB, (0, 230, 90))[k])
    # das Rentier
    rx = round(zwischen(f, 70, KLAUT - 4, -14, 15)) if f < KLAUT + 2 else round(zwischen(f, KLAUT + 2, KLAUT + 14, 15, 9)) if f < LOS else 9 + round((f - LOS) * 1.0)
    z, farben = gestalt("rentier")
    rhopp = f // 5 % 2 if 70 < f < KLAUT - 4 or f >= LOS else f // 4 % 2 if LACHT <= f < LOS else 0
    ry = 4 - rhopp
    bild.figur(rx, ry, z, farben)
    if f >= KLAUT:
        bild.figur(rx + 5, ry - 1, MUETZE, {"r": ROT, "w": WEISS})


bilder = szene("schneefeld", [], [eff("ausruf", MERKT, 20, 32, 0), eff("herz", LACHT + 4, 22, 24, 0), eff("stern", LACHT + 10, 18, 42, 2)], ende=250, extra=extra)
