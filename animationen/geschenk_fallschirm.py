"""In der Heiligen Nacht schweben die Geschenke an kleinen Fallschirmen vom Himmel und verschwinden in den Schornsteinen. Nur das letzte verfehlt sein Ziel und bleibt in der Tanne hängen."""
from szene import eff, szene
from _winterbild import winterhimmel
from _baum_klein import baum

NAME = "geschenk_fallschirm"
TITEL = "Geschenke am Fallschirm"
MODELL = "Opus 5.5"

HAEUSER = (4, 22, 40)
SCHIRME = [(10, 12, (230, 40, 50)), (50, 30, (40, 120, 220)), (90, 48, (40, 170, 70)), (130, 59, (240, 190, 0))]
DAUER = 50


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=True, boden=16)
        for x in HAEUSER:
            b.rechteck(x, 11, 12, 5, (120, 60, 45))
            b.rechteck(x - 1, 10, 14, 1, (235, 240, 255))
            b.rechteck(x + 8, 7, 2, 3, (100, 50, 40))
            b.rechteck(x + 3, 12, 2, 2, (255, 210, 90))
        baum(b, 59, 6)


def extra(bild, f, leer):
    for t, x, farbe in SCHIRME:
        u = f - t
        if u < 0:
            continue
        letzter = x == 59
        y = min(6 if not letzter else 7, u * 8 // DAUER)
        if not letzter and u > DAUER:
            continue
        dx = round(2 * __import__("math").sin(u / 6)) if u < DAUER - 8 else 0
        cx = x + 1 + dx
        bild.rechteck(cx - 2, y - 4, 5, 1, farbe)
        bild.rechteck(cx - 1, y - 5, 3, 1, farbe)
        bild.setze(cx - 2, y - 3, (200, 200, 210))
        bild.setze(cx + 2, y - 3, (200, 200, 210))
        bild.rechteck(cx - 1, y - 2, 2, 2, (255, 255, 255))


bilder = szene("kammer", [], [eff("frage", 190, 30, 52, 2), eff("stern", 61, 10, 14, 5), eff("stern", 101, 10, 32, 5)],
               ende=240, hinten=hinten, extra=extra)
