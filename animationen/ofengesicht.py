"""In der dunklen Küche glüht ein unheimliches Gesicht mit zwei runden Augen und einem breiten Mund, und die Maus zittert. Sie nimmt all ihren Mut zusammen und macht das Licht an, da ist es nur der gute alte Herd mit seinem Kochtopf. In seinem Fenster backen die Kekse, und der kleine Bär bringt ihr schon einen Teller voll."""
from szene import szene
from _beiwerk import ausruf
from _buehne import scheibe, weich
from _figurinen import zittern
from _fundus import ebene
from _gestalten import huepft, maus
from _krimskrams import wegpunkt
from _raffen import gerafft
from _sammelsurium import baerchen
from _setzkasten import herzchen
from _stell import mischen
from _wunderkammer import keks4, schaubaer

NAME = "ofengesicht"
TITEL = "Wer glüht da im Dunkeln?"
MODELL = "Opus 5.6"

WAND, BODEN, BODEN_D, NACHT = (84, 60, 110), (206, 128, 76), (134, 80, 60), (8, 6, 26)
WEISS, GRAU, SCHWARZ, TOPF, TOPF_H = (236, 240, 255), (160, 172, 214), (40, 30, 60), (240, 60, 80), (255, 150, 150)
GLUT, GLUT_H = (255, 120, 30), (255, 200, 70)
OX = 45                                                 # Mitte des Herds
SIEHT, ZITTERT, MUT, ZIEHT, HELL, KOMMT, DA, GIBT, ENDE = 26, 32, 70, 92, 100, 126, 172, 182, 260


def dunkelheit(f):
    return round((1 - weich(f, ZIEHT, HELL)) * 4) / 4 * 0.875


def hinten(bild, f, leer):
    for b, p in ((leer, 0.875), (bild, 0)):
        b.rechteck(0, 0, 64, 14, mischen(WAND, NACHT, p))
        b.rechteck(0, 14, 64, 1, mischen(BODEN, NACHT, p))
        b.rechteck(0, 15, 64, 1, mischen(BODEN_D, NACHT, p))


def herd(b, f):
    """Weißer Küchenherd, 23 breit, mit zwei Drehknöpfen, Backfenster und rotem Kochtopf obendrauf."""
    b.rechteck(OX - 11, 4, 23, 10, WEISS)
    b.rechteck(OX - 12, 4, 25, 1, GRAU)
    b.rechteck(OX - 11, 13, 23, 1, GRAU)
    b.rechteck(OX - 4, 1, 9, 3, TOPF)                   # der Topf mit Deckel und Griffen
    b.rechteck(OX - 5, 2, 11, 1, TOPF)
    b.rechteck(OX - 4, 1, 9, 1, TOPF_H)
    b.setze(OX, 0, TOPF_H)
    for s in (-1, 1):                                   # die Knöpfe
        b.rechteck(OX + 7 * s - 1, 5, 3, 3, GRAU)
        b.rechteck(OX + 7 * s, 5, 1, 2, SCHWARZ)
    b.rechteck(OX - 5, 7, 11, 1, SCHWARZ)               # der Griff der Klappe
    b.rechteck(OX - 8, 9, 17, 4, SCHWARZ)               # das Fenster, darin backen die Kekse
    b.rechteck(OX - 7, 12, 15, 1, GLUT)
    for x in (OX - 5, OX, OX + 5):
        b.rechteck(x - 1, 10, 3, 2, (250, 190, 96))
        b.setze(x, 10, (150, 80, 40))


def glut(b, f):
    """Im Dunkeln leuchten nur die Knöpfe und das Fenster: zwei Augen und ein breiter Mund."""
    for s in (-1, 1):
        scheibe(b, OX + s * 7, 6, 1.4, GLUT)
        b.setze(OX + s * 7, 6 - ((f // 5) % 3 == 0), GLUT_H)
    b.rechteck(OX - 8, 9, 17, 1, GLUT)
    b.rechteck(OX - 7, 10, 15, 1, GLUT_H if (f // 6) % 3 else GLUT)
    b.rechteck(OX - 6, 11, 13, 1, GLUT)


def dampf(b, f):
    for k in range(2):
        u = (f + 14 * k) % 28
        if u < 20:
            b.rechteck(OX + 7 + k * 2 + (u // 5) % 2, 3 - u // 6, 1, 1, (210, 216, 246))


def teller(b, x, y):
    """Teller mit zwei Keksen, 10 breit."""
    x, y = round(x), round(y)
    b.rechteck(x - 5, y, 10, 1, WEISS)
    for dx in (-2, 3):
        keks4(b, x + dx, y - 2)


def extra(bild, f, leer):
    p = dunkelheit(f)
    herd(bild, f)
    froh = f >= GIBT + 14
    # die Lampe mit der Schnur
    zug = 2 if ZIEHT - 2 <= f < ZIEHT + 5 else 0
    bild.rechteck(9, 0, 1, 5 + zug, (170, 160, 210))
    bild.rechteck(8, 5 + zug, 3, 2, (255, 90, 120))
    x = wegpunkt(f, ((0, -5), (SIEHT, 15), (ZITTERT, 15), (ZITTERT + 6, 11), (MUT, 11), (MUT + 14, 9), (ENDE, 9)))
    hop = huepft(f - ZIEHT + 6, 3, 10) if ZIEHT - 6 <= f < ZIEHT + 4 else huepft(f, 1, 9) if froh else 2 if SIEHT <= f < SIEHT + 5 else 0
    tier = ebene()
    maus(tier, x + (zittern(f) if ZITTERT + 6 <= f < MUT else 0), 13 - hop, f, links=MUT + 2 <= f < MUT + 12, schal=(90, 210, 255))
    for y in range(16):
        for xx in range(64):
            c = tier.px[y][xx]
            if c is not None:                           # die Maus bleibt auch im Dunkeln zu sehen
                bild.px[y][xx] = mischen(c, NACHT, p * 0.45)
            elif p > 0:
                bild.px[y][xx] = mischen(bild.px[y][xx], NACHT, p)
    if p > 0:
        bild.rechteck(8, 5 + zug, 3, 2, mischen((255, 90, 120), NACHT, p * 0.6))
    if f < HELL - 4:
        glut(bild, f)
    else:
        dampf(bild, f)
    # der Bär kommt von rechts am Herd vorbei und stellt den Teller hin
    if f >= KOMMT:
        bx = wegpunkt(f, ((KOMMT, 74), (DA, 27)))
        if froh:
            baerchen(bild, bx, 13 - huepft(f, 1, 9), f, froh=True)
        else:
            schaubaer(bild, bx, 13, f, blick=-1)
        teller(bild, bx - 8, 9 + 4 * weich(f, GIBT - 6, GIBT + 4))
    if SIEHT <= f < SIEHT + 22:
        ausruf(bild, 15, 1, (255, 226, 110))
    if froh:
        herzchen(bild, 18, 2 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 205)
