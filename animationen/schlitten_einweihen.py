"""Der neue Schlitten wird eingeweiht, und Papa will zuerst. Er saust den Hang hinab, landet kopfüber im Schneehaufen und kommt als Schneemann wieder heraus – die Kinder jubeln."""
from szene import P, R, L, eff, fig, szene
from _winterbild import winterhimmel
from _pfad import pfad

NAME = "schlitten_einweihen"
TITEL = "Papa fährt zuerst"
MODELL = "Opus 5.5"

START, PLUMPS, RAUS = 40, 110, 165
FAHRT = [(START, 4, 4), (80, 28, 12), (PLUMPS, 42, 12)]
WEISS, BRAUN, ROT, HAUT, BLAU = (240, 245, 255), (120, 70, 30), (220, 30, 30), (214, 173, 143), (40, 80, 200)


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=False, boden=13)
        for x in range(0, 32):                          # Hang
            b.rechteck(x, 5 + x // 4, 1, 9, (225, 232, 248))
        for x0, y0, w in ((40, 10, 11), (42, 9, 7), (44, 8, 3)):
            b.rechteck(x0, y0, w, 13 - y0, WEISS)       # Schneehaufen


def extra(bild, f, leer):
    if f < PLUMPS:
        x, y = (pfad(f, FAHRT) if f >= START else FAHRT[0][1:])
        x, y = round(x), round(y)
        bild.rechteck(x - 3, y, 7, 1, BRAUN)            # Schlitten
        bild.setze(x + 4, y - 1, BRAUN)
        bild.rechteck(x - 1, y - 3, 3, 3, BLAU)          # Papa
        bild.rechteck(x - 1, y - 5, 2, 2, HAUT)
        bild.setze(x - 1, y - 6, ROT)
        bild.setze(x, y - 6, ROT)
    elif f < RAUS:
        u = f - PLUMPS
        if u < 14:
            for k in range(7):
                bild.setze(45 + (k * 5) % 11 - 5, 8 - u // 2 + (k * 3) % 4, WEISS)
        wackel = (f // 4) % 2
        bild.rechteck(44 + wackel, 5, 1, 3, BLAU)       # Beine aus dem Haufen
        bild.rechteck(46 - wackel, 5, 1, 3, BLAU)
        bild.rechteck(35, 12, 7, 1, BRAUN)


bilder = szene("kammer", [
    fig("kind_rot", P(0, 55, **L), P(PLUMPS, 55, **L), P(PLUMPS + 4, 55, haltung="jubelt", **L), P(240, 55, haltung="jubelt", **L)),
    fig("kind_pink", P(0, 61, **L), P(PLUMPS, 61, **L), P(PLUMPS + 6, 61, haltung="jubelt", **L), P(240, 61, haltung="jubelt", **L)),
    fig("schneekind", P(RAUS, 45, haltung="verschneit", **R), P(RAUS + 15, 45, haltung="verschneit", **R), P(RAUS + 45, 30, haltung="verschneit_geht", **L), P(240, 30, haltung="verschneit", **R))],
    [eff("ausruf", PLUMPS, 20, 58, 0), eff("frage", RAUS + 5, 25, 45, 0), eff("herz", 215, 25, 58, 0)],
    ende=240, hinten=hinten, extra=extra)
