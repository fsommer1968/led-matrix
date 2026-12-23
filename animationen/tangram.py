"""Der Bär wünscht sich einen Christbaum, doch die Maus hat nur ein paar bunte Legesteine. Sie schiebt sie zusammen, und es wird ein Fisch, er schüttelt den Kopf, dann wird es ein Segelschiff, er schüttelt wieder den Kopf, da setzt sie die drei Dreiecke übereinander, und fertig ist der Christbaum."""
import math

from szene import szene
from _buehne import weich
from _beiwerk import baer, herz
from _form import mal
from _gestalten import huepft, maus
from _kramladen import kreuz
from _manege import blase
from _raffen import gerafft
from _spielkiste import vieleck
from _stell import zimmer

NAME = "tangram"
TITEL = "Vier Steine und ein Wunsch"
MODELL = "Opus 5.6"

WAND = (44, 34, 92)
BX, CX = 7, 47                                          # Bär, Mitte der Legesteine
GROSS, MITTEL, KLEIN, ECK = (0, 170, 84), (60, 205, 110), (150, 235, 120), (255, 160, 60)
# Stein: Grundseite, Höhe (Dreiecke) – das Quadrat hat keine
STEINE = ((15, 4), (11, 4), (7, 4), None)
# Lagen: (x, y, Winkel) der Mitte je Stein
HAUFEN = ((CX - 8, 11.5, 0), (CX + 9, 11.5, math.pi), (CX + 1, 11.5, 0), (CX + 1, 7.5, 0))
FISCH = ((CX - 2, 4.5, 0), (CX - 2, 8.5, math.pi), (CX + 6, 6.5, -math.pi / 2), (CX - 4, 6, 0))
SCHIFF = ((CX, 11.5, math.pi), (CX - 2.5, 4, -math.pi / 2), (CX + 2.5, 5, math.pi / 2), (CX + 5, 8, 0))
BAUM = ((CX, 9.5, 0), (CX, 5.5, 0), (CX, 1.5, 0), (CX, 12, 0))
FLUG1, FISCHT, NEIN1, FLUG2, SCHIFFT, NEIN2, FLUG3, BAUMT, FROH, ENDE = 24, 44, 52, 82, 102, 110, 140, 164, 172, 254


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND)


def lage(f):
    """Wo liegt gerade jeder Stein?"""
    for a, t0, e, t1 in ((HAUFEN, FLUG1, FISCH, FISCHT), (FISCH, FLUG2, SCHIFF, SCHIFFT), (SCHIFF, FLUG3, BAUM, BAUMT)):
        if f < t1:
            orte = []
            for k, (p, q) in enumerate(zip(a, e)):
                w = weich(f, t0 + 2 * k, t1 - 6 + 2 * k)
                d = (q[2] - p[2] + math.pi) % (2 * math.pi) - math.pi
                orte.append((p[0] + (q[0] - p[0]) * w, p[1] + (q[1] - p[1]) * w, p[2] + d * w))
            return orte
    return BAUM


def stein(b, k, x, y, w):
    farbe = (GROSS, MITTEL, KLEIN, ECK)[k]
    if k == 3:
        b.rechteck(round(x) - 1, round(y) - 1, 3, 3, farbe)
        return
    g, h = STEINE[k]
    c, s = math.cos(w), math.sin(w)
    ecken = [(-g / 2, h / 2), (g / 2, h / 2), (0.75, -h / 2), (-0.75, -h / 2)]
    vieleck(b, [(x + 0.5 + c * u - s * v, y + 0.5 + s * u + c * v) for u, v in ecken], farbe)


def extra(bild, f, leer):
    froh = f >= FROH
    nein = NEIN1 <= f < NEIN1 + 24 or NEIN2 <= f < NEIN2 + 24
    # der Bär denkt an seinen Baum
    if 8 <= f < BAUMT + 4:
        blase(bild, 22, 3, 5, 3, (250, 250, 255))
        bild.setze(13, 6, (250, 250, 255))
        bild.rechteck(14, 4, 2, 1, (250, 250, 255))
        mal(bild, 22.5, 6, ["..g..", ".ggg.", "..g..", ".ggg.", "ggggg", "..s.."], {"g": (0, 150, 66), "s": (190, 110, 60)})
        bild.setze(22, 1, (255, 170, 0))
    ruck = (-1, 0, 1, 0)[(f // 3) % 4] if nein else 0
    baer(bild, BX + ruck, 13 - (huepft(f, 2, 9) if froh else 0), f, zu_=nein, froh=froh)
    # die Steine; das Quadrat liegt beim Baum hinter dem großen Dreieck
    orte = lage(f)
    for k in (3, 0, 1, 2) if f >= FLUG3 else (0, 1, 2, 3):
        stein(bild, k, *orte[k])
    for y in (14, 15):                                  # beim Drehen verschwindet nichts im Boden
        bild.px[y] = list(leer.px[y])
    if froh:                                            # Lichter am Baum
        for k, (dx, y, c) in enumerate(((-4, 11, (255, 70, 80)), (0, 10, (255, 220, 70)), (5, 11, (90, 180, 255)), (-2, 7, (90, 180, 255)), (3, 7, (255, 70, 80)), (0, 3, (255, 90, 160)))):
            if f >= FROH + 3 * k:
                bild.setze(CX + dx, y, c)
                if (f // 8 + k) % 2:
                    bild.setze(CX + dx + 1, y, c)
    if nein:
        kreuz(bild, 31, 5)
    # die Maus schiebt
    schiebt = any(a - 6 <= f < e for a, e in ((FLUG1, FISCHT), (FLUG2, SCHIFFT), (FLUG3, BAUMT)))
    vor = max(weich(f, a - 10, a - 2) * (1 - weich(f, e, e + 8)) for a, e in ((FLUG1, FISCHT), (FLUG2, SCHIFFT), (FLUG3, BAUMT)))
    mx = 28 + 5 * vor
    my = 13 - (huepft(f, 2, 7) if schiebt and vor > 0.9 or froh else 0)
    maus(bild, mx, my, f, zu_=froh and (f // 9) % 2, links=vor < 1 and any(e <= f < e + 8 for e in (FISCHT, SCHIFFT, BAUMT)))
    if f >= FROH + 14:
        herz(bild, 28, 2 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)
