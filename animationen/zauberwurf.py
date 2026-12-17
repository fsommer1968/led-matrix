"""Jedes Mal, wenn das Kind in der Silvesternacht einen Schneeball in den Himmel wirft, platzt dort oben eine Rakete, und es wirft immer stolzer. Doch beim letzten Wurf ist das Feuerwerk vorbei, und der Schneeball fällt ihm mitten auf die Mütze."""
from basis import WEISS
from szene import blume, eff, gestalt, szene
from _winterbild import winterhimmel

NAME = "zauberwurf"
TITEL = "Der Zauberwurf"
MODELL = "Opus 5.5"

KX, KY = 3, 4                                       # linke obere Ecke des Kindes
HALTUNG = {h: gestalt("knirps_rot", h) for h in ("steht", "ausholen", "wurf", "getroffen", "jubelt")}
FLUG = 14
# Würfe: Beginn des Ausholens, Ziel x, Ziel y, Blüten (Versatz, x, y, Farbe, Radius)
WUERFE = [(16, 28, 3, [(0, 28, 3, (0, 220, 90), 3)]),
          (58, 41, 3, [(0, 41, 3, (255, 0, 160), 4)]),
          (108, 52, 4, [(0, 52, 4, (255, 210, 0), 5), (5, 38, 2, (0, 200, 255), 4), (10, 59, 2, (170, 0, 255), 3)])]
LETZT = 168                                         # letzter Wurf: senkrecht hoch
OBEN, TRIFFT = LETZT + 8 + FLUG, LETZT + 8 + FLUG + 16      # Ball oben aus dem Bild, trifft die Mütze


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=True, boden=13)


def ball(bild, x, y):
    bild.rechteck(round(x), round(y), 2, 2, WEISS)


def haltung(f):
    for t, *_ in WUERFE + [(LETZT,)]:
        if t <= f < t + 8:
            return "ausholen"
        if t + 8 <= f < t + 14:
            return "wurf"
    if f >= TRIFFT:
        return "getroffen" if f < TRIFFT + 24 or (f // 6) % 2 else "steht"
    for t, *_ in WUERFE:                            # nach jedem Wurf etwas länger und wilder jubeln
        dauer = {16: 10, 58: 24, 108: 34}[t]
        if t + 8 + FLUG + 4 <= f < t + 8 + FLUG + 4 + dauer and (f // 5) % 2:
            return "jubelt"
    return "steht"


def extra(bild, f, leer):
    for t, zx, zy, blueten in WUERFE:
        u = f - t - 8
        if 0 <= u < FLUG:                           # Schneeball steigt und wird langsamer
            p = u / FLUG
            q = 1 - (1 - p) ** 2
            ball(bild, KX + 8 + (zx - KX - 8) * p, KY + 3 + (zy - KY - 3) * q)
        for d, x, y, farbe, r in blueten:
            if f >= t + 8 + FLUG + d:
                blume(bild, f, t + 8 + FLUG + d - 2, x, y, farbe, r)
    u = f - LETZT - 8
    if 0 <= u < FLUG:                               # letzter Wurf: steil nach oben aus dem Bild
        q = 1 - (1 - u / FLUG) ** 2
        ball(bild, KX + 8 - 2 * q, KY + 3 - 10 * q)
    elif OBEN + 10 <= f < TRIFFT:                   # nichts passiert, er fällt senkrecht zurück
        p = (f - OBEN - 10) / (TRIFFT - OBEN - 10)
        ball(bild, KX + 4, -3 + 5 * p * p)
    h = haltung(f)
    hops = 1 if h == "jubelt" and f > 80 else 0
    bild.figur(KX, KY - hops, *HALTUNG[h])
    if TRIFFT <= f < TRIFFT + 6:                    # Schnee spritzt von der Mütze
        for dx, dy in ((-1, -1), (2, -2), (6, -1), (7, 0)):
            bild.setze(KX + 2 + dx, KY + dy + (f - TRIFFT) // 2, WEISS)


bilder = szene("kammer", [],
    [eff("ausruf", WUERFE[0][0] + 26, 12, KX + 9, 0), eff("frage", OBEN + 2, 18, KX + 2, 0),
     eff("stern", TRIFFT, 10, KX + 5, 1), eff("frage", TRIFFT + 12, 20, KX + 10, 1)],
    ende=240, hinten=hinten, extra=extra)
