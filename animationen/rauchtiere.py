"""Aus dem Schornstein steigt der Rauch in den klaren Winterhimmel. Er formt sich erst zu einem Hasen, dann zu einem Fisch und zuletzt zu einem Vogel, der davonfliegt."""
from szene import P, L, eff, fig, szene
from _winterbild import winterhimmel

NAME = "rauchtiere"
TITEL = "Tiere aus Rauch"
MODELL = "Opus 5.5"

RAUCH = (190, 195, 210)
FORMEN = [
    (20, [".x.x...", ".x.x...", "xxxx...", "xxxxxx.", ".xxxxxx", "..x..x."]),   # Hase
    (90, ["..xxx..x", ".xxxxxxx", "xxxxxx.x", ".xxxxxxx", "..xxx..x"]),          # Fisch
    (160, ["x.....x", ".x...x.", "..xxx..", "...x..."]),                         # Vogel
]


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=False, boden=13)
        b.rechteck(4, 9, 14, 5, (120, 60, 45))          # Haus
        for i in range(4):
            b.rechteck(3 + i, 8 - i, 16 - 2 * i, 1, (230, 235, 250))
        b.rechteck(14, 4, 2, 4, (100, 50, 40))          # Schornstein
        b.rechteck(8, 10, 3, 2, (255, 210, 90))


def extra(bild, f, leer):
    for k in range(3):                                  # normale Rauchwölkchen
        u = (f + k * 7) % 21
        bild.setze(15 + u // 5, 3 - u // 6, RAUCH)
    for t, zeilen in FORMEN:
        u = f - t
        if not 0 <= u < 60:
            continue
        x0 = 15 + u // 2 if zeilen is not FORMEN[2][1] else 15 + u
        y0 = max(-6, 0 - u // 12) if zeilen is not FORMEN[2][1] else -u // 8
        sichtbar = u < 50 or f % 2
        if not sichtbar:
            continue
        for dy, z in enumerate(zeilen):
            for dx, c in enumerate(z):
                if c == "x":
                    bild.setze(x0 + dx, y0 + dy, RAUCH)


bilder = szene("kammer", [
    fig("kind_pink", P(0, 70, **L), P(30, 50, **L), P(45, 50, haltung="jubelt", **L), P(80, 50, **L), P(110, 50, haltung="jubelt", **L), P(150, 50, **L), P(180, 50, haltung="winkt", **L), P(240, 50, haltung="winkt", **L))],
    [eff("ausruf", 35, 15, 50, 0), eff("ausruf", 105, 15, 50, 0), eff("herz", 200, 30, 50, 0)],
    ende=240, hinten=hinten, extra=extra)
