"""Das Kind wirft einen Schneeball über den Schneehügel, und sofort kommt ein größerer zurück. Nach dem dritten steckt es bis zur Mütze im Schnee, und hinter dem Hügel schaut ein winziges Bärchen hervor und winkt."""
from szene import eff, gestalt, szene
from _winterbild import winterhimmel

NAME = "schneeball_zurueck"
TITEL = "Der Schneeball kommt zurück"
MODELL = "Opus 5.6"

SCHNEE, HANG, KANTE, BLAU = (200, 215, 240), (170, 188, 225), (250, 252, 255), (120, 140, 195)
HALTUNG = {h: gestalt("knirps_rot", h)[0] for h in ("steht", "ausholen", "wurf", "getroffen", "jubelt")}
KF = dict(gestalt("knirps_rot")[1], g=(70, 45, 30))
BAER = [gestalt("baerchen", "sitzt", k)[0] for k in range(2)]
BF = gestalt("baerchen")[1]
KX = 5                                              # linke Kante des Kindes, Mitte bei 10
# der Hügel: je Zeile von oben (5) nach unten (12) die linke Kante, rechts läuft er aus dem Bild
HUEGEL = (45, 42, 40, 38, 36, 34, 32, 30)
# Würfe: Abwurf, Rückkehr, Treffer, Durchmesser des großen Balls, danach liegt der Schnee so hoch
WUERFE = ((20, 42, 58, 5, 2), (78, 100, 116, 7, 5), (136, 158, 174, 9, 7))
BAER_DA, AUFTAUCHEN = 188, 212


def kugel(bild, x, y, d):
    """Schneeball mit Durchmesser d und Schatten unten, Mitte (x, y)."""
    r = d / 2
    x, y = round(x), round(y)
    for dy in range(-(d // 2), d // 2 + 1):
        halb = int((r * r - dy * dy) ** 0.5 + 0.25) if abs(dy) <= r else 0
        if y + dy < 13:
            bild.rechteck(x - halb, y + dy, 2 * halb + 1, 1, KANTE if dy < d // 2 - d // 5 else BLAU)


def huegel(b):
    for k, x in enumerate(HUEGEL):
        b.rechteck(x, 5 + k, 64 - x, 1, HANG)
        b.rechteck(x, 5 + k, 3, 1, KANTE)
    b.rechteck(HUEGEL[0], 5, 64 - HUEGEL[0], 1, KANTE)


def haufen(bild, hoch):
    """Der Schnee, in dem das Kind steckt: hoch Zeilen über dem Boden, unten am breitesten."""
    for k in range(hoch):
        halb = min(9, 4 + k)
        y = 13 - hoch + k
        bild.rechteck(KX + 5 - halb, y, 2 * halb, 1, KANTE if k < 2 else SCHNEE)
        bild.rechteck(KX + 5 - halb, y, 1, 1, KANTE)
        bild.rechteck(KX + 4 + halb, y, 1, 1, KANTE)


def hinten(bild, f, leer):
    winterhimmel(bild, nacht=False, boden=13)
    winterhimmel(leer, nacht=False, boden=13)
    huegel(leer)


def extra(bild, f, leer):
    hoch, haltung = 0, "steht"
    for wurf, zurueck, treffer, gross, danach in WUERFE:
        if wurf - 10 <= f < wurf:
            haltung = "ausholen"
        elif wurf <= f < wurf + 10:
            haltung = "wurf"
        elif treffer <= f < treffer + 8:
            haltung = "getroffen"
        if f >= treffer:
            hoch = danach
    # die Bälle fliegen hinter den Hügel, also zuerst zeichnen
    for wurf, zurueck, treffer, gross, danach in WUERFE:
        if wurf <= f < wurf + 16:
            p = (f - wurf) / 15
            kugel(bild, 15 + 38 * p, 5 + 4 * p - 4 * 5.5 * p * (1 - p), 3)
        elif zurueck <= f < treffer:
            p = (f - zurueck) / (treffer - zurueck)
            kugel(bild, 53 - 40 * p, 9 - 3 * p - 4 * (4.5 - gross / 7) * p * (1 - p), gross)
    if f >= BAER_DA:                                # das Bärchen klettert hinter dem Hügel hoch
        by = max(1, 6 - (f - BAER_DA) // 4)
        kugel(bild, 60, by + 2, 5)                  # der nächste Ball liegt schon bereit
        bild.figur(48, by, BAER[(f // 5) % 2 if by == 1 else 0], BF, spiegeln=True)
    huegel(bild)
    # das Kind im Schnee
    if f >= AUFTAUCHEN:                             # es strampelt sich frei und lacht mit
        hoch, haltung = 5, "jubelt"
    y = 3 - (1 if haltung == "jubelt" and (f // 5) % 2 else 0)
    bild.figur(KX, y, HALTUNG[haltung], KF)
    if hoch:
        haufen(bild, hoch)
    for wurf, zurueck, treffer, gross, danach in WUERFE:    # der Ball zerplatzt am Kind
        u = f - treffer
        if 0 <= u < 9:
            for k in range(8):
                x = KX + 5 + (k - 3.5) * (1 + u * (0.3 + gross * 0.04))
                sy = 7 - (2 + k % 3) * u * 0.7 + u * u * 0.16
                bild.rechteck(round(x), round(sy), 1 + (gross > 5), 1, KANTE)


bilder = szene("kammer", [],
    [eff("ausruf", 64, 12, 18, 0), eff("frage", 122, 13, 20, 0), eff("ausruf", BAER_DA + 6, 18, 20, 2), eff("herz", AUFTAUCHEN + 6, 20, 32, 4)],
    ende=240, hinten=hinten, extra=extra)
