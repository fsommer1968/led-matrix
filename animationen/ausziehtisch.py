"""Am Heiligabend kommen immer mehr Verwandte. Bei jedem Klingeln wird der Tisch ein Stück weiter ausgezogen, bis er aus dem Bild hinausragt."""
from szene import L, P, eff, fig, szene

NAME = "ausziehtisch"
TITEL = "Der Ausziehtisch"
MODELL = "Opus 5.5"

GAESTE = [("opa", 0), ("mama", 0), ("kind_rot", 26), ("kind_gelb", 50), ("wanderer", 74), ("laeufer", 98), ("kind_pink", 122)]
TELLER = [(255, 255, 255)]


def breite(f):
    n = sum(1 for _, t in GAESTE if f >= t + 14)
    return 10 + 8 * n


def extra(bild, f, leer):
    b = breite(f)
    bild.rechteck(4, 9, b, 1, (235, 235, 245))
    bild.rechteck(4, 10, b, 1, (120, 72, 36))
    for x in range(6, 4 + b - 2, 14):
        bild.rechteck(x, 11, 1, 3, (120, 72, 36))
    for k in range(1, len(GAESTE) + 1):
        x = 4 + 8 * k
        if x + 2 < 4 + b:
            bild.rechteck(x, 8, 3, 1, (200, 200, 215))
    bild.rechteck(5, 6, 5, 3, (190, 110, 40))          # der Braten
    bild.setze(7, 5, (255, 255, 255))


FIG = []
for i, (name, t) in enumerate(GAESTE):
    x = 12 + 8 * i
    FIG.append(fig(name, P(0 if t == 0 else t, x if t == 0 else 72, **L), P(t + 14, x, **L), P(166, x, **L), P(170, x, haltung="jubelt" if name.startswith("kind") or name in ("wanderer", "laeufer") else "steht"), P(200, x, haltung="jubelt" if name.startswith("kind") or name in ("wanderer", "laeufer") else "steht")))
bilder = szene("kammer", FIG, [eff("ausruf", t + 2, 10, 60, 0) for _, t in GAESTE[2:]] + [eff("herz", 172, 26, 30, 0), eff("note", 174, 26, 50, 0)],
               ende=200, extra=extra)
