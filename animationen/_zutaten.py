"""Zutaten der siebenunddreißigsten Welle: Puffwolken, Tanne mit Lämpchen, Noten auf Reisen, schlafender Kater und ein paar Figuren in hellen Farben."""
import math

from _buehne import scheibe
from _form import mal, tannenbaum

ORANGE = {"a": (255, 140, 40), "b": (20, 12, 36)}       # Farben für stell("kater", …)
SCHLAFKATER = [".o..o......", ".oooooooo..", "ookkoooooo.", "oooooooooo.", ".ooooooooo."]
LICHTER = ((255, 70, 80), (255, 215, 60), (90, 170, 255), (255, 120, 220), (110, 240, 130))


def puff(bild, x, y, u, dauer=12, farbe=(240, 235, 255), r=6):
    """Rauchwölkchen: sechs Kugeln laufen auseinander und werden kleiner; u = Bilder seit dem Puff."""
    if 0 <= u < dauer:
        p = u / dauer
        for k in range(6):
            w = k * math.pi / 3 + 0.4
            scheibe(bild, x + r * p * math.cos(w), y + 0.7 * r * p * math.sin(w), 2.4 * (1 - p) + 0.4, farbe)


def lichterbaum(bild, x, oben, unten, f, an=True, hell=False):
    """Christbaum mit Lämpchen; an = leuchten sie? hell = alle zugleich und mit Schein."""
    tannenbaum(bild, x, oben, unten)
    k = 0
    for y in range(oben + 2, unten + 1, 2):
        breit = (0, 0, 1, 2, 1, 3, 4, 5, 3, 5, 7, 8)[min(11, y - oben)]
        for dx in range(-breit, breit + 1, 4):
            c = LICHTER[k % 5]
            if not an:
                c = (40, 60, 60)
            elif not hell and (f // 12 + k) % 3 == 0:
                c = tuple(v // 2 for v in c)
            bild.setze(x + dx, y, c)
            k += 1
    c = (255, 225, 90) if an else (110, 100, 70)
    for dx, dy in ((0, 0), (1, 0), (-1, 0), (0, -1)) + (((0, 1),) if hell else ()):
        bild.setze(x + dx, oben + dy, c)


def notenflug(bild, u, x0, y0, x1, farbe, hoch=3):
    """Eine Note schwebt in Wellen von x0 nach x1; u von 0 bis 1."""
    if 0 <= u <= 1:
        x, y = round(x0 + (x1 - x0) * u), round(y0 - hoch * u + 1.2 * math.sin(u * 14))
        bild.rechteck(x + 1, y, 1, 4, farbe)
        bild.setze(x + 2, y, farbe)
        bild.setze(x, y + 3, farbe)


def schlafkater(bild, x, y, f, links=True, farben=None):
    """Zusammengerollter Kater, 11 breit und 5 hoch; der Rücken hebt sich beim Atmen."""
    z = list(SCHLAFKATER)
    if (f // 14) % 2:
        z[0] = ".o..oooooo."
    mal(bild, x, y, z, {"o": (255, 140, 40), "k": (120, 50, 20), **(farben or {})}, links=not links)


def zett(bild, f, x, y, farbe=(170, 185, 250), takt=44):
    """Ein deutliches Schlaf-Z (4×4) steigt von Zeile y zwei Zeilen hinauf und beginnt von vorn."""
    u = f % takt
    if u < takt * 0.8:
        x, y = round(x) + u // 14, round(y) - u // 14
        bild.rechteck(x, y, 4, 1, farbe)
        bild.setze(x + 2, y + 1, farbe)
        bild.setze(x + 1, y + 2, farbe)
        bild.rechteck(x, y + 3, 4, 1, farbe)
