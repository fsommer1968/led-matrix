"""An der Dachrinne hängen Eiszapfen, lang und kurz. Ein Kind spielt mit einem Stöckchen eine Melodie darauf – beim Schlussakkord fällt der längste in den Schnee."""
from basis import WEISS
from szene import P, R, eff, fig, szene

NAME = "eiszapfen_xylophon"
TITEL = "Das Eiszapfen-Xylophon"
MODELL = "Opus 5.5"

ZAPFEN = [(8, 6), (13, 4), (18, 7), (23, 3), (28, 5), (33, 8), (38, 4), (43, 6), (48, 5), (53, 3)]
TOENE = [0, 2, 4, 2, 0, 5, 7, 9, 7, 5, 4, 2, 0]
START, TAKT = 30, 12
ENDE_LIED = START + len(TOENE) * TAKT
FALL = ENDE_LIED + 10


def ton(f):
    u = f - START
    if 0 <= u < len(TOENE) * TAKT:
        return TOENE[u // TAKT], u % TAKT
    return None, 0


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 2, (120, 40, 40))          # Dach und Rinne
        b.rechteck(0, 2, 64, 1, (160, 160, 170))


def extra(bild, f, leer):
    t, u = ton(f)
    for i, (x, laenge) in enumerate(ZAPFEN):
        hell = (i == t and u < 6) or (ENDE_LIED <= f < FALL and f % 4 < 2)
        if i == 5 and f >= FALL:                        # der Längste fällt
            y = 3 + min(10 - laenge, (f - FALL) ** 2 // 6)
            if f < FALL + 30:
                bild.linie(x, y, x, y + laenge - 1, (200, 230, 255))
            continue
        bild.linie(x, 3, x, 2 + laenge, WEISS if hell else (170, 210, 245))
        bild.setze(x, 3, WEISS)


def kind_x(f):
    t, _ = ton(f)
    return ZAPFEN[t][0] if t is not None else 4 if f < START else 33


BAHN = [P(0, -6, y=13, **R), P(START - 6, 8, **R)] + [P(START + k * TAKT - 2, ZAPFEN[t][0], **R) for k, t in enumerate(TOENE)] + [P(FALL, 30, **R), P(FALL + 6, 30, haltung="jubelt"), P(244, 30, haltung="jubelt")]
NOTEN = [eff("note", START + k * TAKT, 20, ZAPFEN[t][0] - 1, 4) for k, t in enumerate(TOENE) if k % 2 == 0]
bilder = szene("schneefeld", [fig("kind_gelb", *BAHN)], NOTEN + [eff("ausruf", FALL + 2, 14, 30, 0), eff("stern", FALL + 14, 24, 33, 8)],
               ende=244, hinten=hinten, extra=extra)
