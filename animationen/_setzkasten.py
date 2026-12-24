"""Figuren und Kniffe der neunundfünfzigsten Welle in hellen Farben: Nachthimmel mit Sternen, Türchen, Zylinder, Möhre, Tanne, Pinguin mit Schal, dicker Stern, Feuerwerksblumen, Lupe für Kamerafahrten und Muster, die Zeile für Zeile zu etwas anderem werden."""
import math

from _form import mal

NACHT, SCHNEE, SCHATTEN = (14, 22, 84), (238, 242, 255), (150, 168, 226)
STERNE = ((5, 3), (18, 1), (30, 6), (41, 2), (52, 5), (61, 1))
HUT = [".hhh.", ".ooo.", "hhhhh"]
HUTF = {"h": (120, 76, 214), "o": (255, 190, 60)}


def nacht(bild, leer, sterne=STERNE, himmel=NACHT, boden=14):
    """Himmel mit ein paar ruhigen Sternen und Schneeboden auf beide Ebenen."""
    for b in (bild, leer):
        b.rechteck(0, 0, 64, boden, himmel)
        for x, y in sterne:
            b.setze(x, y, (190, 200, 250))
        b.rechteck(0, boden, 64, 1, SCHNEE)
        b.rechteck(0, boden + 1, 64, 15 - boden, SCHATTEN)


def tuerchen(b, x0, x1, y0=1, y1=13):
    """Rotes Kalendertürchen mit goldenem Rahmen und Knauf."""
    x0, x1 = round(x0), round(x1)
    b.rechteck(x0, y0, x1 - x0 + 1, y1 - y0 + 1, (255, 190, 80))
    b.rechteck(x0 + 1, y0 + 1, x1 - x0 - 1, y1 - y0, (206, 36, 62))
    b.rechteck(x1 - 2, (y0 + y1) // 2, 1, 2, (255, 214, 60))


def wird(b, x, y, alt, neu, farben, p, licht=(255, 255, 255), von_unten=False):
    """Zeile für Zeile wird aus dem Muster alt das Muster neu (gleich viele Zeilen); Mitte bei x, unterste Zeile y."""
    n, breit = len(alt), max(map(len, list(alt) + list(neu)))
    x0, y0 = round(x - breit / 2), round(y) - n + 1
    k = round(min(1, max(0, p)) * n)
    for r in range(n):
        fertig = r >= n - k if von_unten else r < k
        b.figur(x0, y0 + r, [(neu if fertig else alt)[r].ljust(breit, ".")], farben)
        if 0 < p < 1 and licht and r == (n - k if von_unten else k):
            for c, z in enumerate(neu[r]):
                if z != ".":
                    b.setze(x0 + c, y0 + r, licht)


def zylinder(b, x, y):
    """Lila Zylinder mit goldenem Band, 5 breit und 3 hoch."""
    mal(b, x + 0.5, y, HUT, HUTF)


def tanne(b, x, y, farbe=(0, 130, 90), schnee=True):
    """Tanne am Weg, 7 breit und 8 hoch, mit Schnee auf den Zweigen."""
    mal(b, x + 0.5, y, ["...w...", "..www..", "..ggg..", ".wgggw.", "..ggg..", ".wgggw.", "ggggggg", "...s..."] if schnee else
        ["...g...", "..ggg..", "..ggg..", ".ggggg.", "..ggg..", ".ggggg.", "ggggggg", "...s..."], {"w": (240, 246, 255), "g": farbe, "s": (170, 110, 90)})


def feuerblume(b, u, x, y, farbe, r=5, dauer=30, kern=(255, 250, 210), grund=None):
    """Feuerwerksblume mit acht geraden Strahlen um (x, y): u = Bilder seit dem Platzen; sie wächst und löst sich von innen her auf."""
    if not 0 <= u < dauer:
        return
    aussen = min(r, 1 + u * 0.7)
    innen = 0 if u < dauer * 0.55 else (r + 1) * (u - dauer * 0.55) / (dauer * 0.45)
    for k in range(8):
        sx, sy = round(math.cos(k * math.pi / 4)), round(math.sin(k * math.pi / 4))
        for q in range(1, r + 1):
            if innen <= q <= aussen:
                d = q if k % 2 == 0 else q * 0.75
                b.setze(x + round(d) * sx, y + round(d) * sy, farbe)
    if u < dauer * 0.5:
        for dx, dy in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)):
            b.setze(x + dx, y + dy, kern)


def aufstieg(b, u, x, y, y0=13, steigt=14, farbe=(255, 255, 255)):
    """Kleine Rakete steigt in steigt Bildern von Zeile y0 nach (x, y); u = Bilder seit dem Start."""
    if 0 <= u < steigt:
        h = round(y0 - (y0 - y) * u / steigt)
        for k, c in enumerate((farbe, (255, 206, 70), (230, 110, 40))):
            if h + k < y0:
                b.setze(x, h + k, c)


def herzchen(b, x, y, farbe=(255, 60, 110)):
    """Kleines Herz 5×4, Mitte bei x, oberste Zeile y."""
    mal(b, x + 0.5, y + 3, [".r.r.", "rrrrr", ".rrr.", "..r.."], {"r": farbe})


def moehre_steil(b, x, y):
    """Möhre mit Grün, die Spitze nach unten, 3 breit und 6 hoch; unterste Zeile y."""
    mal(b, x + 0.5, y, ["g.g", ".g.", "ooo", "ooo", ".o.", ".o."], {"g": (90, 230, 100), "o": (255, 130, 30)})


def lupe(ziel, nah, mx, my, s, grund=None):
    """Zeigt das Bild (oder die Welt) nah um den Punkt (mx, my) s-fach vergrößert; was außerhalb liegt, bekommt die Farbe grund."""
    for py in range(16):
        for px in range(64):
            c = nah.hole(math.floor(mx + (px - 31.5) / s + 0.5), math.floor(my + (py - 7.5) / s + 0.5))
            if c is not None:
                ziel.px[py][px] = c
            elif grund:
                ziel.px[py][px] = grund


def sternenfeld(anzahl, y0, y1, saat=59):
    """Zufällig verstreute, aber immer gleiche Sterne für hohe Bühnen; liefert Orte mit Abstand zueinander."""
    import random
    z, orte = random.Random(saat), []
    for _ in range(anzahl * 20):
        x, y = z.randrange(1, 63), z.randrange(y0, y1)
        if len(orte) < anzahl and all(abs(x - a) + abs(y - c) > 6 for a, c in orte):
            orte.append((x, y))
    return orte


PINGU = ["..kkkk.", ".kkkkk.", ".kwewoo", "kkwwwk.", "kwwwwwk", "kwwwwwk", ".wwwww.", ".oo.oo."]


def pingu(b, x, y, f, links=False, froh=False, versatz=0, schal=None, staunt=False):
    """Pinguin in hellerem Blau mit dunklem Auge, 7 breit und 8 hoch; schal = Farbe des Halstuchs."""
    z = list(PINGU)
    if not staunt and (froh and (f // 10) % 2 or (f + versatz) % 52 in (10, 11, 12)):
        z[2] = ".kwwwoo"
    if schal:
        z[3] = "ksssssk"
    mal(b, x, y, z, {"k": (84, 104, 196), "w": (255, 255, 255), "e": (16, 14, 44), "o": (255, 150, 30), "s": schal or (0, 0, 0)}, links)


FERNE = (40, 92, 150)                                   # ferne Tannen: heller als der Himmel, dunkler als jede Figur


def grosser_stern(b, x, y, farbe=(255, 214, 60), kern=None):
    """Dicker Stern mit fünf Zacken, 7 breit und 7 hoch, um (x, y)."""
    z = ["...s...", "..sss..", "sssssss", ".sskss.", ".sssss.", ".ss.ss.", "ss...ss"]
    b.figur(round(x) - 3, round(y) - 3, z, {"s": farbe, "k": kern or farbe})
