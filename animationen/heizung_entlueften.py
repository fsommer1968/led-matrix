"""Die Heizung bleibt kalt, also entlüftet Opa den Heizkörper. Erst zischt es, dann spritzt eine Fontäne – aber danach wird der Heizkörper endlich warm."""
from szene import L, P, R, eff, fig, mischen, szene, zwischen

NAME = "heizung_entlueften"
TITEL = "Heizung entlüften"
MODELL = "Opus 5.5"

DREH, ZISCH, FONTAENE, ZU = 40, 50, 96, 140
KALT, WARM = (215, 215, 225), (255, 120, 90)


def extra(bild, f, leer):
    farbe = mischen(KALT, WARM, zwischen(f, ZU + 10, ZU + 60, 0, 1))
    for x in range(20, 38, 3):                          # der Heizkörper
        bild.rechteck(x, 6, 2, 7, farbe)
    bild.rechteck(20, 6, 18, 1, farbe)
    bild.rechteck(20, 12, 18, 1, farbe)
    bild.rechteck(38, 6, 2, 1, (180, 180, 190))         # das Ventil
    if DREH <= f < ZU:
        bild.setze(40, 6, (214, 173, 143))
    if ZISCH <= f < FONTAENE and f % 4 < 2:             # es zischt
        for k in range(3):
            bild.setze(41 + k, 5 - k, (230, 230, 240))
    if FONTAENE <= f < ZU:                              # die Fontäne
        u = f - FONTAENE
        for k in range(12):
            p = ((k * 3 + u) % 12) / 12
            bild.setze(round(40 + 14 * p), round(6 - 10 * p * (1 - p) * 2.5), (80, 160, 255))
    if f >= FONTAENE + 10:                              # die Pfütze
        breite = min(8, (f - FONTAENE) // 6)
        bild.rechteck(54 - breite // 2, 13, breite, 1, (80, 160, 255))
    if f >= ZU + 60 and f % 20 < 10:                    # Wärme steigt
        for x in (24, 30, 36):
            bild.setze(x, 3 + (f // 5) % 2, (255, 150, 120))


bilder = szene("kammer", [
    fig("opa", P(0, 70, **L), P(DREH - 6, 43, **L), P(FONTAENE, 43, **L), P(FONTAENE + 2, 43, bewegung="wackeln", **L), P(ZU, 43, **L), P(240, 43, **L)),
    fig("katze", P(FONTAENE + 6, 72, **L), P(FONTAENE + 20, 58, **L), P(FONTAENE + 24, 58, haltung="springt", bogen=5, **R), P(FONTAENE + 34, 72, **R), P(ZU + 40, 72, **L), P(ZU + 60, 30, **L), P(ZU + 64, 30, haltung="sitzt", **L), P(240, 30, haltung="sitzt", **L))],
    [eff("frage", 14, 24, 43, 0), eff("ausruf", FONTAENE + 2, 14, 43, 0), eff("ausruf", FONTAENE + 24, 12, 58, 2), eff("herz", ZU + 70, 30, 30, 3), eff("stern", ZU + 20, 20, 43, 0)],
    ende=240, extra=extra)
