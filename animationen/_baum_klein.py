"""Kleiner geschmückter Weihnachtsbaum zum Hineinzeichnen, Spitze oben bei (x, oben)."""

GRUEN, STAMM = (0, 120, 45), (100, 60, 30)
KUGELN = ((230, 30, 40), (255, 200, 0), (60, 120, 230), (230, 30, 40), (255, 200, 0))


def baum(b, x, oben, unten=12, wackeln=0):
    for i, y in enumerate(range(oben, unten + 1)):
        b.rechteck(x - i, y, 2 * i + 1, 1, GRUEN)
    b.rechteck(x - 1, unten + 1, 3, 13 - unten, STAMM)


def kugeln(b, x, oben, unten=12, dx=0):
    """Kugeln an festen Stellen; dx verschiebt sie zum Wackeln."""
    h = unten - oben
    for k, (fy, fx) in enumerate(((0.35, -1), (0.55, 2), (0.75, -3), (0.9, 4), (0.95, -1))):
        y = oben + round(h * fy)
        b.setze(x + fx + dx * (1 if k % 2 else -1), y, KUGELN[k])
