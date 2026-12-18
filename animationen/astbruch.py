"""Der Luchs lauert auf dem verschneiten Ast über dem Weg, als das Reh daherkommt, doch da bricht der Ast. Der Luchs plumpst genau vor dem Reh in den Schnee, und beide rennen erschrocken in entgegengesetzte Richtungen davon."""
from szene import P, R, L, eff, fig, gestalt, szene
from _winterbild import winterhimmel
from _pfad import pfad

NAME = "astbruch"
TITEL = "Der Ast bricht"
MODELL = "Opus 5.5"

KNACK, KIPPT, LANDET, FLUCHT = 128, 136, 146, 180
STAMM, HOLZ, KANTE = (49, 19, 0), (60, 25, 0), (240, 245, 255)
LUCHS = {"f": (205, 150, 65), "p": (110, 65, 15), "t": (150, 150, 175), "a": (0, 0, 0), "k": (220, 90, 100),
         "w": (235, 235, 225)}
LAUERT = [".......t.t.", ".......fff.", "tfpffpffafk", ".fffffffww."]
STEHT = [".......t.t.", ".......fff.", "t......fafk", "fffffffffw.", "fpffpffff..", ".f.f...f.f."]
RENNT = STEHT[:5] + ["f..f..f...f"]
KOMMT, DA = 60, 110
REH = [(0, 70), (KOMMT, 70), (DA, 37), (240, 37)]
# Ast: Bruchstück (Bild, x links, y links, x rechts, y rechts)
AST = [(KNACK, 16, 4, 34, 4), (KIPPT, 16, 4, 31, 11), (LANDET, 7, 13, 23, 13)]


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=False, boden=13)
        b.rechteck(4, 0, 3, 14, STAMM)                  # Baumstamm mit Aststummel
        b.rechteck(7, 4, 9, 1, HOLZ)
        b.rechteck(7, 3, 9, 1, KANTE)


def ast(bild, f):
    if f < KNACK:
        x0, y0, x1, y1 = AST[0][1:]
    else:
        punkte = [(t, a, b) for t, a, b, _, _ in AST], [(t, c, d) for t, _, _, c, d in AST]
        (x0, y0), (x1, y1) = pfad(f, punkte[0]), pfad(f, punkte[1])
    bild.linie(round(x0), round(y0), round(x1), round(y1), HOLZ)
    if f < KNACK or f >= LANDET:                        # Schnee liegt obenauf
        bild.linie(round(x0), round(y0) - 1, round(x1), round(y1) - 1, KANTE)


def luchs(bild, f):
    if f < KNACK:                                       # lauert, zuckt kurz vorher mit dem Hinterteil
        zeilen = LAUERT
        if KNACK - 20 <= f < KNACK and (f // 4) % 2:
            zeilen = [".......t.t.", "..f....fff.", "tpffpfffafk", ".fffffffww."]
        bild.figur(19, 0, zeilen, LUCHS)
    elif f < KIPPT:                                     # rutscht den kippenden Ast hinab
        p = (f - KNACK) / (KIPPT - KNACK)
        bild.figur(round(19 + 2 * p), round(3 * p), LAUERT, LUCHS)
    elif f < LANDET:                                    # plumpst, alle viere in der Luft
        p = (f - KIPPT) / (LANDET - KIPPT)
        zeilen = STEHT[::-1] if p < 0.7 else STEHT
        bild.figur(round(21 + 4 * p), round(3 + 5 * p * p), zeilen, LUCHS)
    elif f < FLUCHT:                                    # sitzt verdutzt vor dem Reh
        bild.figur(25, 8, STEHT, LUCHS)
    else:                                               # und rennt nach links davon
        x = round(25 - (f - FLUCHT) * 1.4)
        if x > -12:
            bild.figur(x, 8, RENNT if (f // 3) % 2 else STEHT, LUCHS, spiegeln=True)


def reh(bild, f):
    if f < FLUCHT:
        x = round(pfad(f, [(t, x, 0) for t, x in REH])[0])
        if x < 64:
            laeuft = KOMMT <= f < DA
            haltung = "frisst" if DA + 6 <= f < KNACK - 2 else "geht" if laeuft else "steht"
            zeilen, farben = gestalt("reh", haltung, (f // 5) % 2 if laeuft else 0)
            bild.figur(x if haltung != "frisst" else x - 1, 14 - len(zeilen), zeilen, farben, spiegeln=True)
    else:                                               # flieht in großen Sätzen nach rechts
        u = f - FLUCHT
        x = 36 + round(u * 1.3)
        if x < 64:
            zeilen, farben = gestalt("reh", "springt" if (u // 6) % 2 else "geht")
            bild.figur(x, 14 - len(zeilen) - (2 if (u // 6) % 2 else 0), zeilen, farben)


def extra(bild, f, leer):
    ast(bild, f)
    reh(bild, f)
    luchs(bild, f)
    u = f - LANDET
    if 0 <= u < 10:                                     # Schnee stiebt auf
        for k, (dx, dy) in enumerate(((-2, -1), (0, -3), (5, -4), (10, -3), (12, -1))):
            bild.setze(25 + dx - (u // 3 if k < 2 else -(u // 3)), 12 + dy - u // 4, KANTE)


bilder = szene("kammer", [],
    [eff("stern", KNACK, 8, 16, 2), eff("ausruf", LANDET + 2, 24, 34, 1), eff("ausruf", LANDET + 4, 22, 40, 0),
     eff("stern", LANDET, 10, 24, 6)],
    ende=240, extra=extra, hinten=hinten)
