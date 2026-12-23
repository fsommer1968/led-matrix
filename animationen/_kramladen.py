"""Figuren und Kniffe der siebenundvierzigsten Welle in hellen Farben: rotes Kreuz, Sterne um den Kopf, Speichenrad und Goldstück."""
import math


def kreuz(b, x, y, farbe=(255, 60, 70)):
    """Rotes Kreuz als Nein, 5 breit und 5 hoch, Mitte bei (x, y)."""
    for k in range(-2, 3):
        b.setze(x + k, y + k, farbe)
        b.setze(x + k, y - k, farbe)


def benommen(b, f, x, y, n=3, weit=5, farbe=(255, 225, 90)):
    """Sterne kreisen über einem Kopf, der sich gestoßen hat."""
    for k in range(n):
        w = f * 0.35 + 2 * math.pi * k / n
        px, py = round(x + weit * math.cos(w)), round(y + 1.4 * math.sin(w))
        for dx, dy in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)):
            b.setze(px + dx, py + dy, farbe)


def rad(b, x, y, w, reifen, speiche, nabe=(255, 235, 170), augen=False):
    """Rad 5×5 um (x, y), um den Winkel w gedreht; augen = es hat ein Gesicht und dreht nur den Reifen."""
    x, y = round(x), round(y)
    b.rechteck(x - 1, y - 2, 3, 5, reifen)
    b.rechteck(x - 2, y - 1, 5, 3, reifen)
    b.rechteck(x - 1, y - 1, 3, 3, nabe)
    if augen:
        b.setze(x - 1, y - 1, (30, 16, 40))
        b.setze(x + 1, y - 1, (30, 16, 40))
        b.setze(x, y + 1, (200, 40, 70))
    else:
        b.setze(x, y, speiche)
        schraeg = round(w / (math.pi / 4)) % 2
        for dx, dy in ((1, 1), (-1, -1), (1, -1), (-1, 1)) if schraeg else ((1, 0), (-1, 0), (0, 1), (0, -1)):
            b.setze(x + dx, y + dy, speiche)
    k = round(w / (math.pi / 4)) % 8                    # ein heller Fleck läuft im Reifen mit
    dx, dy = ((2, 0), (2, 1), (0, 2), (-1, 2), (-2, 0), (-2, -1), (0, -2), (1, -2))[k]
    b.setze(x + dx, y + dy, nabe)


def goldstueck(b, x, y, f=0):
    """Goldstück 3×3 mit Glanzpunkt, Mitte bei (x, y)."""
    x, y = round(x), round(y)
    b.rechteck(x - 1, y - 1, 3, 3, (255, 200, 40))
    b.setze(x, y, (210, 120, 20))
    b.setze(x - 1, y - 1, (255, 250, 200))
