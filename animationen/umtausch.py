"""Opa hat ein Skateboard bekommen und das Kind eine Schlafmütze. Sie schauen sich an und tauschen – jetzt passt es."""
from basis import GELB, ROT, WEISS
from szene import L, P, R, eff, fig, gestalt, szene, zwischen

NAME = "umtausch"
TITEL = "Der Umtausch"
MODELL = "Opus 5.5"

TAUSCH, FAHRT = 108, 150
BRETT = ["b......b", "bbbbbbbb", ".o....o."]
BF = {"b": (0, 200, 120), "o": (255, 200, 0)}
MUETZE = [".bbb..", "bbbbb.", "bb..bb", ".....w"]
MF = {"b": (90, 60, 230), "w": WEISS}


def paket(bild, x, y, farbe):
    bild.rechteck(x, y, 6, 5, farbe)
    bild.rechteck(x + 2, y, 2, 5, GELB)


def extra(bild, f, leer):
    if f < 58:                                  # die Päckchen
        if f < 50 or f % 2:
            paket(bild, 13, 9, (200, 0, 60))
            paket(bild, 46, 9, (0, 100, 220))
    elif f < TAUSCH:
        bild.figur(13, 11 - (f // 8 % 2), BRETT, BF)
        bild.figur(46, 10 - (f // 8 % 2), MUETZE, MF)
    elif f < TAUSCH + 24:                       # im Bogen hinüber und herüber
        p = (f - TAUSCH) / 24
        bild.figur(round(13 + 33 * p), round(11 - 16 * p * (1 - p)), BRETT, BF)
        bild.figur(round(46 - 37 * p), round(10 - 8 * p - 14 * p * (1 - p)), MUETZE, MF)
    if f >= TAUSCH + 24:                        # Opa mit Mütze im Sessel
        z, farben = gestalt("opa")
        bild.rechteck(4, 7, 2, 7, (120, 30, 60))
        bild.rechteck(4, 10, 11, 2, (120, 30, 60))
        bild.rechteck(13, 10, 2, 4, (120, 30, 60))
        bild.figur(8, 4, z[:7], farben)
        bild.rechteck(10, 10, 4, 1, (90, 90, 100))
        bild.figur(7, 1, MUETZE, MF)
        t = f // 7 % 5
        if f > FAHRT + 10:
            for dx, dy in ((0, 0), (1, 0), (2, 0), (3, 0), (2, 1), (1, 2), (0, 3), (1, 3), (2, 3), (3, 3)):
                bild.setze(14 + t // 2 + dx, 4 - t + dy, (120, 160, 255))
    if TAUSCH + 24 <= f < FAHRT:
        bild.figur(46, 11, BRETT, BF)
    elif f >= FAHRT:                            # das Kind fährt hin und her
        z, farben = gestalt("kind_rot")
        u = f - FAHRT
        x = 40 + 14 * (1 - abs((u / 22) % 2 - 1)) - 4
        hopp = round(5 * max(0, 1 - ((u % 44 - 22) / 8) ** 2))
        links = (u / 22) % 2 > 1
        bild.figur(round(x), 11 - hopp, BRETT, BF)
        bild.figur(round(x) + 2, 12 - len(z) - hopp, z, farben, spiegeln=links)


bilder = szene("kammer", [
    fig("opa", P(0, 6, **R), P(50, 6, **R), P(TAUSCH + 24, 8, **R)),
    fig("kind_rot", P(0, 58, **L), P(50, 58, **L), P(TAUSCH, 58, **L), P(FAHRT - 1, 52, **L))],
    [eff("funken", 48, 18, 16, 8), eff("funken", 48, 18, 49, 8), eff("frage", 62, 22, 8, 0), eff("frage", 66, 22, 58, 0), eff("ausruf", 92, 16, 8, 0), eff("ausruf", 94, 16, 58, 0), eff("herz", FAHRT + 4, 24, 30, 2)], ende=244, extra=extra)
