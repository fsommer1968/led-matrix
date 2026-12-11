"""Das Thermometer hat Schüttelfrost, die Nase ist schon blau. Erst Mütze, Schal und heißer Tee bringen es wieder auf Temperatur."""
from basis import GELB, ROT, WEISS
from szene import L, P, R, eff, fig, szene, zwischen

NAME = "thermometer"
TITEL = "Das Thermometer friert"
MODELL = "Opus 5.5"

FROST, MUETZE, TEE, WARM = 80, 128, 152, 214
X = 30


def extra(bild, f, leer):
    if f < FROST:
        grad = zwischen(f, 10, FROST, 1, 0)
    elif f < TEE:
        grad = 0
    else:
        grad = zwischen(f, TEE, WARM, 0, 1)
    grad = round(grad * 8) / 8
    kalt = 1 - grad
    bebt = 50 < f < TEE + 12
    x = X + (f // 2 % 2 if bebt else 0)
    glas, farbe = (215, 225, 245), (round(60 + 195 * grad), 40, round(60 + 195 * kalt))
    # Röhre oben, Gesicht in der Kugel unten
    bild.rechteck(x + 2, 0, 5, 9, glas)
    bild.rechteck(x + 3, 1, 3, 8, (20, 25, 50))
    bild.kreis(x + 4, 10, 4, glas)
    bild.kreis(x + 4, 10, 3, farbe)
    h = round(1 + 6 * grad)
    bild.rechteck(x + 3, 8 - h, 3, h, farbe)
    for y in (2, 4, 6):
        bild.setze(x + 7, y, (150, 160, 190))
    bild.rechteck(x + 2, 9, 1, 2, WEISS)        # Augen und Mund
    bild.rechteck(x + 5, 9, 1, 2, WEISS)
    if grad > 0.55:
        bild.rechteck(x + 2, 12, 4, 1, WEISS)
    elif bebt and f // 3 % 2:
        bild.setze(x + 2, 12, WEISS)
        bild.setze(x + 4, 12, WEISS)
    else:
        bild.setze(x + 3, 12, WEISS)
        bild.setze(x + 5, 12, WEISS)
    if f >= MUETZE:                             # Mütze und Schal
        bild.rechteck(x + 1, 0, 7, 2, (255, 0, 160))
        bild.rechteck(x + 1, 2, 7, 1, WEISS)
        bild.rechteck(x, 7, 9, 1, (255, 190, 0))
        bild.rechteck(x + 8, 7, 1, 4, (255, 190, 0))
    if f >= TEE:                                # die Teetasse
        tx = x - 5
        bild.rechteck(tx, 9, 4, 4, (255, 120, 0))
        bild.setze(tx - 1, 10, (255, 120, 0))
        for k in range(2):
            bild.setze(tx + 1 + (f // 5 + k) % 2, 8 - (f // 4 + k * 3) % 5, (170, 170, 180))


bilder = szene("schneefeld", [
    fig("kind_rot", P(FROST - 12, 72, **L), P(MUETZE - 6, 45, **L), P(MUETZE + 2, 45, **L), P(WARM, 45, haltung="jubelt", bewegung="huepfen", **L), P(250, 45)),
    fig("mama", P(FROST + 20, -8, **R), P(TEE - 4, 18, **R), P(WARM + 6, 18, bewegung="huepfen", **R), P(250, 18))],
    [eff("ausruf", FROST + 18, 18, 48, 0), eff("stern", MUETZE, 14, 43, 2), eff("herz", WARM, 24, 24, 1), eff("herz", WARM + 10, 22, 44, 1)], wetter="schnee", ende=250, extra=extra)
