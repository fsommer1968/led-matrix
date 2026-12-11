"""Der Wichtel kurbelt am Fleischwolf, und der Keksteig kommt und kommt. Am Ende reitet die Maus ganz oben auf der Teigschlange."""
from szene import L, P, R, eff, fig, gestalt, szene, zwischen

NAME = "spritzgebaeck"
TITEL = "Spritzgebäck"
MODELL = "Opus 5.5"

TEIG, KANTE = (255, 215, 130), (215, 150, 60)
START, ENDE = 34, 206
LINKS, RECHTS = 22, 60


def schlange():
    """Alle Punkte der Teigschlange der Reihe nach, von unten nach oben in Bahnen."""
    punkte = [(18 + k, 10) for k in range(4)] + [(21, 11), (22, 12)]
    for lage in range(3):
        y = 12 - 3 * lage
        xs = range(LINKS, RECHTS + 1) if lage % 2 == 0 else range(RECHTS, LINKS + 3, -1)
        punkte += [(x, y) for x in xs]
        if lage < 2:
            ende = RECHTS if lage % 2 == 0 else LINKS + 4
            punkte += [(ende, y - 1), (ende, y - 2)]
    return punkte


WEG = schlange()


def extra(bild, f, leer):
    for b in (bild, leer):                      # der Fleischwolf
        b.rechteck(9, 4, 8, 1, (190, 195, 215))
        b.rechteck(10, 5, 6, 2, (150, 155, 180))
        b.rechteck(11, 7, 7, 5, (190, 195, 215))
        b.rechteck(17, 8, 2, 4, (120, 125, 150))
        b.rechteck(13, 12, 2, 2, (120, 125, 150))
    if START <= f < ENDE:                       # die Kurbel
        kx, ky = ((8, 7), (7, 9), (8, 11), (10, 9))[f // 4 % 4]
        bild.linie(10, 9, kx, ky, (230, 60, 30))
    else:
        bild.linie(10, 9, 8, 11, (230, 60, 30))
    n = round(zwischen(f, START, ENDE, 0, len(WEG)))
    for k in range(n):
        x, y = WEG[k]
        bild.rechteck(x, y, 2, 2, TEIG if k % 4 else KANTE)
    if n > 46:                                  # die Maus reitet auf der Schlange
        x, y = WEG[n - 1]
        z, farben = gestalt("maeuschen")
        z = z[-6:]
        mx = min(54, max(26, x))
        bild.figur(mx - 3, y - len(z), z, farben, spiegeln=47 + 41 < n < 47 + 78)


bilder = szene("kammer", [
    fig("wichtel", P(4, -6, **R), P(28, 4, **R), P(START, 4, bewegung="wackeln", **R), P(ENDE, 4, **R), P(ENDE + 8, 4, bewegung="huepfen", **R), P(250, 4))],
    [eff("ausruf", 96, 16, 5, 0), eff("frage", 150, 20, 5, 0), eff("ausruf", ENDE, 16, 5, 0), eff("herz", ENDE + 14, 26, 14, 0)], ende=250, extra=extra)
