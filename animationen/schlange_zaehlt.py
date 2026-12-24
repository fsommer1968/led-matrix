"""Durch den Nachthimmel kriecht eine lange grüne Schlange, und die Maus schaut hinauf. Da ringelt sie sich zu einer 3 und dann zu einer 2 und dann zu einer 1, und die Maus hüpft bei jeder Zahl. Zuletzt beißt sie sich in den eigenen Schwanz und ist eine große runde 0, und mitten darin platzt das Feuerwerk."""
import math

from szene import szene
from _gestalten import huepft, maus
from _kramkiste import abgetastet
from _krimskrams import wegpunkt
from _raffen import gerafft
from _setzkasten import feuerblume, herzchen, nacht

NAME = "schlange_zaehlt"
TITEL = "Die Schlange, die rückwärts zählt"
MODELL = "Opus 5.6"

GRUEN, HELL, DUNKEL, ROSA = (60, 210, 90), (210, 255, 110), (20, 16, 40), (255, 80, 120)
N = 46                                                  # so viele Tupfer ist sie lang
KRIECHT, DREI, ZWEI, EINS, NULL, KNALL, ENDE = 0, 52, 92, 132, 172, 188, 262
CX = 36
BUNT = ((255, 90, 150), (255, 214, 60), (110, 220, 255), (255, 150, 60))


def kreis(cx, cy, rx, ry, a, e, n=14):
    return [(cx + rx * math.cos(math.radians(a + (e - a) * k / n)), cy + ry * math.sin(math.radians(a + (e - a) * k / n))) for k in range(n + 1)]


# Schwanz zuerst, Kopf zuletzt; jede Form reicht von Zeile 1 bis 12
FORM3 = kreis(CX, 9.5, 4.5, 2.8, 150, -85) + kreis(CX, 4, 4.2, 2.8, 85, -150)
FORM2 = [(CX + 5, 12), (CX - 4, 12)] + [(CX - 4, 11.4), (CX + 1, 8)] + kreis(CX, 4.4, 4.2, 3.4, 40, -160)
FORM1 = [(CX - 4, 12), (CX + 5, 12), (CX + 1, 12), (CX + 1, 1.5), (CX - 3, 4.5)]
FORM0 = kreis(CX, 7, 6, 5.1, -75, 262, 40)


def welle(f):
    """Sie kriecht von rechts herein, der Kopf voran."""
    kopf_x = wegpunkt(f, ((KRIECHT, 66), (DREI - 14, 22)))
    return [(kopf_x + 0.9 * (N - 1 - k), 7 + 2.4 * math.sin((kopf_x + 0.9 * (N - 1 - k)) * 0.33)) for k in range(N)]


def lage(f):
    formen = ((DREI, abgetastet(FORM3, N)), (ZWEI, abgetastet(FORM2, N)), (EINS, abgetastet(FORM1, N)), (NULL, abgetastet(FORM0, N)))
    vorher = welle(min(f, DREI - 12))
    for t, form in formen:
        if f < t - 12:
            return vorher
        if f < t:
            p = (f - t + 12) / 12
            p = p * p * (3 - 2 * p)
            return [(x0 + (x1 - x0) * p, y0 + (y1 - y0) * p) for (x0, y0), (x1, y1) in zip(vorher, form)]
        vorher = form
    return vorher


def hinten(bild, f, leer):
    nacht(bild, leer, ((3, 2), (20, 4), (55, 2), (61, 7), (12, 6)))


def extra(bild, f, leer):
    punkte = lage(f)
    for t, x, y, c, r in ((KNALL, CX, 6, 0, 4), (KNALL + 22, CX, 6, 1, 4), (KNALL + 44, CX, 6, 2, 4), (KNALL + 10, 56, 5, 3, 4), (KNALL + 34, 57, 6, 0, 4), (KNALL + 16, 17, 4, 2, 3), (KNALL + 42, 18, 4, 1, 3)):
        feuerblume(bild, f - t, x, y, BUNT[c], r, 26)
    for k, (x, y) in enumerate(punkte):
        c = HELL if (k // 3) % 3 == 0 else GRUEN
        if k < 3:                                       # der Schwanz wird dünn
            bild.setze(x, y, c)
        else:
            bild.rechteck(math.floor(x + 0.5), math.floor(y + 0.5), 2, 2, c)
    # der Kopf
    hx, hy = punkte[-1]
    hx, hy = round(hx), round(hy)
    bild.rechteck(hx - 2, hy - 1, 5, 3, GRUEN)
    bild.rechteck(hx - 1, hy + 2, 3, 1, GRUEN)
    if f % 46 in (4, 5, 6):
        bild.rechteck(hx - 1, hy, 1, 1, DUNKEL)
        bild.rechteck(hx + 1, hy, 1, 1, DUNKEL)
    else:
        for e in (hx - 1, hx + 1):
            bild.setze(e, hy - 1, (255, 255, 255))
            bild.setze(e, hy, DUNKEL)
    if f < NULL - 12 and (f // 6) % 4 == 0:
        bild.rechteck(hx - 4, hy + 1, 2, 1, ROSA)
    # die Maus zählt mit
    zahl = any(t <= f < t + 12 for t in (DREI, ZWEI, EINS))
    hop = huepft(f, 3, 12) if zahl else huepft(f, 2, 9) if f >= KNALL else 0
    maus(bild, 9, 13 - hop, f, schal=(90, 210, 255))
    if f >= KNALL + 20:
        herzchen(bild, 9, 1 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
