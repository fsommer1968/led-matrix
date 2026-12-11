"""Bis Mitternacht wach bleiben, das ist der Plan. Eine Minute vorher fallen die Augen zu, und draußen geht das Feuerwerk los."""
from basis import GELB, ROT, WEISS, klein_text
from szene import L, P, R, blume, eff, fig, gestalt, schnarchen, szene, zwischen

NAME = "fast_geschafft"
TITEL = "Fast geschafft"
MODELL = "Opus 5.5"

ZEITEN = [(0, "57"), (50, "58"), (95, "59"), (150, "00")]
EIN, MITTER = 112, 150


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(45, 0, 17, 11, (120, 70, 25))  # das Fenster
        b.rechteck(46, 1, 15, 9, (5, 8, 40))
        b.rechteck(4, 5, 4, 9, (150, 20, 60))   # das Sofa
        b.rechteck(4, 9, 24, 5, (190, 30, 80))
        b.rechteck(24, 7, 4, 7, (150, 20, 60))
    for k, (x, y, c) in enumerate(((53, 5, (255, 80, 80)), (50, 4, (255, 210, 60)), (57, 5, (80, 200, 255)), (53, 6, (120, 255, 80)), (56, 3, (255, 90, 255)), (50, 6, (255, 160, 40)), (54, 4, (80, 255, 200)))):
        blume(bild, f, MITTER + 4 + 12 * k, x, y, c, 3)
    for b in (bild, leer):
        b.rechteck(45, 0, 1, 11, (120, 70, 25))
        b.rechteck(61, 0, 1, 11, (120, 70, 25))
        b.rechteck(45, 10, 17, 1, (120, 70, 25))
        b.rechteck(53, 1, 1, 9, (120, 70, 25))


def extra(bild, f, leer):
    text = [z for t, z in ZEITEN if f >= t][-1]
    rot = f >= MITTER
    if not rot or f // 8 % 2 == 0 or f > MITTER + 50:
        stunde = "00" if rot else "23"
        klein_text(bild, 30 - 16, 0, "", GELB)
        klein_text(bild, 12, 0, stunde, GELB if rot else (0, 220, 120))
        klein_text(bild, 22, 0, text, GELB if rot else (0, 220, 120))
        if f // 5 % 2 or rot:
            bild.setze(20, 1, GELB if rot else (0, 220, 120))
            bild.setze(20, 3, GELB if rot else (0, 220, 120))
    if f < EIN:                                 # wach, aber der Kopf sackt immer wieder weg
        z, farben = gestalt("kind_pink")
        nick = any(t <= f < t + 12 for t in (38, 62, 80, 98))
        bild.figur(13, 13 - len(z) - 1 + (1 if nick else 0), z, farben)
        bild.rechteck(12, 11, 9, 3, (190, 30, 80))
        bild.rechteck(13, 11, 7, 1, (220, 60, 110))
        if nick:
            bild.setze(17, 9, (214, 173, 143))
    else:
        z, farben = gestalt("kind_pink", liegend=True)
        bild.figur(10, 10 - len(z) + 1, z, farben, spiegeln=True)
        bild.rechteck(8, 11, 16, 3, (190, 30, 80))
        if f >= MITTER + 34:                    # Opa deckt zu
            bild.rechteck(10, 7 if f // 14 % 2 else 8, 11, 4, (60, 120, 220))
            bild.rechteck(10, 11, 11, 1, (60, 120, 220))
            for k in (12, 16):
                bild.rechteck(k, 8, 1, 4, (140, 190, 255))
        schnarchen(bild, f, 26, 6)


bilder = szene("kammer", [
    fig("opa", P(MITTER + 4, 74, **L), P(MITTER + 34, 33, **L), P(MITTER + 50, 33, **L), P(MITTER + 60, 33, **R), P(MITTER + 84, 48, **R), P(250, 48))],
    [eff("stern", 10, 16, 33, 6), eff("herz", MITTER + 42, 24, 33, 2)], ende=250, hinten=hinten, extra=extra)
