"""Der Schneemann ohne Schal zittert in der Kälte, da bringen ihm zwei Kinder ein Geschenk. Heraus fliegt ein roter Schal, wickelt sich um seinen Hals, und der Schneemann strahlt vor Freude."""
from szene import P, R, L, eff, fig, gestalt, szene
from _winterbild import winterhimmel
from _pfad import pfad

NAME = "schneemann_geschenk"
TITEL = "Ein Schal für den Schneemann"
MODELL = "Opus 5.5"

SX, AB, AUF, WARM = 46, 90, 120, 140
ROT, GOLD = (255, 0, 30), (255, 210, 0)
KIND = [(30, -6, 8), (AB, 30, 8)]
SCHAL = [(AUF, 36, 7), (130, 40, 2), (WARM, 44, 7)]


def paket(bild, x, y, deckel=True):
    bild.rechteck(x, y + 1, 5, 4, ROT)
    bild.rechteck(x + 2, y + 1, 1, 4, GOLD)
    bild.rechteck(x, y + 2, 5, 1, GOLD)
    if deckel:
        bild.rechteck(x, y, 5, 1, ROT)
        bild.setze(x + 2, y, GOLD)


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=False, boden=13)
    zeilen, farben = gestalt("schneemann")
    if f < WARM:
        farben = dict(farben, r=farben["w"])
    zittert = (f // 3) % 2 if f < WARM else 0
    bild.figur(SX - 5 + zittert, 2, zeilen, farben)


def extra(bild, f, leer):
    if 30 <= f < AB:
        x, y = pfad(f, KIND)
        paket(bild, round(x), round(y))
    elif f >= AB:
        paket(bild, 31, 8 if f < AUF else 9, deckel=f < AUF)
        if AUF <= f < AUF + 8:
            bild.rechteck(31, 6 - (f - AUF) // 2, 5, 1, ROT)  # Deckel springt auf
    if AUF <= f < WARM:
        x, y = pfad(f, SCHAL)
        bild.rechteck(round(x), round(y), 4, 1, ROT)


bilder = szene("kammer", [
    fig("kind_gelb", P(30, -8, **R), P(AB, 27, **R), P(AUF, 27, **R), P(WARM + 6, 27, **R),
        P(WARM + 8, 27, haltung="jubelt", **R), P(240, 27, haltung="jubelt", **R)),
    fig("kind_pink", P(40, -10, **R), P(100, 18, **R), P(WARM + 10, 18, **R),
        P(WARM + 12, 18, haltung="jubelt", **R), P(240, 18, haltung="jubelt", **R))],
    [eff("frage", 20, 24, 53, 1), eff("ausruf", AUF, 14, 27, 1), eff("funken", WARM, 20, 46, 6),
     eff("herz", WARM + 18, 40, 49, 1), eff("herz", 196, 34, 22, 2)],
    ende=240, hinten=hinten, extra=extra)
