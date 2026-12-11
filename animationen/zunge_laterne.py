"""Ob die Laterne nach Eis schmeckt? Die Zunge klebt fest, Opa hilft mit warmem Wasser – und probiert es dann selbst."""
from basis import ROT, WEISS
from szene import L, P, R, eff, fig, gestalt, szene, zwischen

NAME = "zunge_laterne"
TITEL = "Zunge an der Laterne"
MODELL = "Opus 5.5"

LECKT, GIESST, FREI, OPA = 56, 138, 154, 200
ZUNGE = (255, 60, 110)


def kind_x(f):
    """linke Kante des Kindes; die Nase ist fünf Pixel weiter rechts."""
    if f < LECKT:
        return round(zwischen(f, 6, 44, -8, 23))
    if f < FREI:                                # zieht und zieht, die Zunge gibt nach
        zug = [0, 1, 2, 3, 4, 5, 5, 4, 2, 0][(f - LECKT) // 4 % 10]
        return 23 - zug
    return round(zwischen(f, FREI, FREI + 10, 23, 12))


def extra(bild, f, leer):
    for b in (bild, leer):                      # die Laterne
        b.rechteck(32, 3, 2, 11, (95, 100, 120))
        b.rechteck(32, 3, 1, 11, (140, 145, 165))
        b.rechteck(30, 0, 6, 3, (255, 220, 110))
        b.rechteck(29, 0, 8, 1, (70, 75, 95))
        b.rechteck(31, 13, 4, 1, (70, 75, 95))
    z, farben = gestalt("kind_rot", "jubelt" if f > OPA + 10 and f // 8 % 2 else "steht")
    x = kind_x(f)
    hopp = f // 5 % 2 if f < 44 and f > 6 else 0
    bild.figur(x, 14 - len(z) - hopp, z, farben)
    if LECKT <= f < FREI:
        y = 9
        bild.rechteck(x + 5, y, 32 - x - 5, 1, ZUNGE)
    # Opa mit der Kanne
    z, farben = gestalt("opa")
    if f >= 92:
        ox = round(zwischen(f, 92, 126, 70, 41)) if f < GIESST else 41 if f < 172 else round(zwischen(f, 172, 188, 41, 37))
        zieht = [0, 1, 2, 3, 3, 2, 1, 0][(f - OPA) // 4 % 8] if f >= OPA else 0
        if f >= OPA:
            ox += zieht
        bild.figur(ox, 14 - len(z), z, farben, spiegeln=True)
        if f >= OPA:
            bild.rechteck(34, 6, ox - 34, 1, ZUNGE)
        if f < 172:                             # die Kanne
            kx = ox - 4
            kipp = GIESST <= f < FREI + 6
            bild.rechteck(kx, 7, 3, 3, (220, 60, 60))
            bild.setze(kx - 1, 7 if not kipp else 8, (220, 60, 60))
            if kipp:
                for k in range(3):
                    bild.setze(kx - 2 - k, 8 + (f + k) // 2 % 4, (120, 200, 255))


bilder = szene("schneefeld", [], [eff("ausruf", LECKT + 8, 18, 22, 0), eff("rauch", GIESST, 30, 34, 6), eff("stern", FREI + 2, 16, 20, 1), eff("frage", 174, 20, 38, 0), eff("ausruf", OPA + 4, 24, 40, 0)], wetter="schnee", ende=250, extra=extra)
