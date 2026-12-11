"""Zwei Steinböcke wollen wissen, wer der Stärkere ist. Es kracht, und vom Felsen rutscht der Schnee auf beide."""
from basis import GELB, WEISS
from szene import L, P, R, eff, fig, szene, zwischen

NAME = "steinboecke"
TITEL = "Die Steinböcke"
MODELL = "Opus 5.5"

BOCK = ["....hhhh.....", "...hh..hh....", "...h....h....", "...h...hbb...", "......hbbxbb.", "bbbbbbbbbbbb.", "bbbbbbbbbb.d.", "bbbbbbbbbb...", ".b.b...b.b...", ".d.d...d.d..."]
STOSS = [".............", ".............", "......hhhhh..", ".....hh...hh.", "....hh..bb.hh", "bbbbbbbbbbbh.", "bbbbbbbbbxb..", "bbbbbbbbb....", ".b.b...b.b...", ".d.d...d.d..."]
F = {"h": (225, 190, 120), "b": (150, 95, 50), "x": (10, 10, 10), "d": (75, 42, 18)}
PRALL = [72, 128]
LAWINE = 140


def fels(b, f):
    for y in range(0, 8):
        breit = 7 - y // 2
        b.rechteck(32 - breit, y - 3, 2 * breit, 1, (88, 84, 100) if y % 3 else (66, 62, 78))


def extra(bild, f, leer):
    # Abstand der beiden vom Treffpunkt
    if f < 40:
        d = round(zwischen(f, 4, 40, 40, 14))
    elif f < PRALL[0]:
        d = round(zwischen(f, 56, PRALL[0], 14, 0))
    elif f < 88:
        d = round(zwischen(f, PRALL[0], 82, 0, 10))
    elif f < PRALL[1]:
        d = round(zwischen(f, 104, PRALL[1], 18, 0) if f >= 104 else zwischen(f, 88, 104, 10, 18))
    else:
        d = round(zwischen(f, PRALL[1], PRALL[1] + 8, 0, 4))
    if f >= 216:
        d = 4 + round((f - 216) * 1.3)
    stoss = 50 <= f < 80 or 100 <= f < 134
    for b in (bild, leer):                      # der Felsüberhang mit Schnee
        b.rechteck(22, 0, 20, 2, (88, 84, 100))
        b.rechteck(25, 2, 14, 1, (66, 62, 78))
    faellt = f - LAWINE
    if faellt < 0:
        bild.rechteck(21, 0, 22, 1, WEISS)
    z = STOSS if stoss else BOCK
    weg = f >= 216
    hopp = f // 4 % 2 if (f < 40 or weg or stoss) else 0
    y = 4
    bild.figur(32 - 13 - d, y - hopp, z, F, spiegeln=weg)
    bild.figur(32 + d, y - hopp, z, F, spiegeln=not weg)
    for t in PRALL:
        u = f - t
        if 0 <= u < 10:
            for k, (dx, dy) in enumerate(((-1, -1), (0, -1.3), (1, -1), (-1.3, 0), (1.3, 0))):
                bild.rechteck(round(31 + dx * u * 0.8), round(7 + dy * u * 0.7), 2, 1, GELB if k % 2 else WEISS)
    if 0 <= faellt < 12:                        # der Schnee fällt
        bild.rechteck(18, min(8, faellt), 28, 4, WEISS)
    elif 12 <= faellt and f < 206:              # beide stecken im Schnee, nur die Hörner schauen heraus
        for x in range(8, 56):
            h = max(0, 8 - abs(x - 32) ** 2 // 60)
            for k in range(h):
                bild.setze(x, 13 - k, WEISS if k == h - 1 else (188, 200, 235))
    elif 206 <= f < 216:
        for k in range(12):
            u = f - 206
            bild.setze(32 + (k - 5.5) * (2 + u * 0.5), 10 - u + u * u * 0.12 + k % 3, WEISS)


bilder = szene("schneefeld", [], [eff("ausruf", 42, 14, 18, 0), eff("ausruf", 44, 14, 46, 0), eff("stern", PRALL[1] + 2, 14, 20, 3), eff("stern", PRALL[1] + 4, 14, 44, 3), eff("frage", 170, 22, 20, 0), eff("frage", 178, 22, 44, 0)], ende=244, extra=extra)
