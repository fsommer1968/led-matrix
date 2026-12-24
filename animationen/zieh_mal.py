"""Links am Schneehügel zieht die Maus an einem grauen Schlauch, und rechts zieht der kleine Kater an einer dünnen Schnur. Zieht die eine, rutscht der andere heran, und so geht es hin und her. Da schüttelt sich der ganze Hügel, der Schnee fällt herunter, und es ist ein Elefant, der vorn und hinten gekitzelt wurde, und er prustet beide mit Schnee voll."""
import math

from szene import szene
from _beiwerk import ausruf
from _buehne import weich
from _figurinen import zittern
from _form import strich
from _fundus import elefant
from _gestalten import huepft, maus
from _raffen import gerafft
from _schatulle import minikater
from _setzkasten import SCHNEE, herzchen, nacht

NAME = "zieh_mal"
TITEL = "Was hängt denn da am Hügel?"
MODELL = "Opus 5.6"

STERNE = ((3, 3), (61, 1))
GRAU, HAAR = (150, 170, 222), (104, 122, 184)
EX = 32                                                 # der Elefant steht in der Mitte und schaut nach links
SCHUETTELT, FREI, BLAEST, PRUSTET, LACHT, ENDE = 114, 134, 150, 160, 186, 246


def hinten(bild, f, leer):
    nacht(bild, leer, STERNE)


def zug(f):
    """Wohin es gerade geht: negativ zieht die Maus, positiv der Kater."""
    if f < 20:
        return 0
    if f < 104:
        return -3.4 * math.sin((f - 20) * 2 * math.pi / 56)
    return 0


def extra(bild, f, leer):
    z = zug(f)
    frei = f >= FREI
    # Maus, Schlauch, Schnur und Kater hängen zusammen
    ruckt = zittern(f) if 20 <= f < 104 and abs(z) > 2.4 else 0
    mx, kx = 9 + z, 56 + 0.9 * z
    hop = 3 if PRUSTET <= f < PRUSTET + 6 else huepft(f, 2, 9) if f >= LACHT else 0
    schuettel = ((f // 2) % 2 * 2 - 1) if SCHUETTELT <= f < FREI else 0
    if not frei:
        strich(bild, [(round(mx) + 3, 11), (22, 11)], GRAU, 2)                 # der Rüssel
        strich(bild, [(41, 9), (round(kx) - 6, 10)], HAAR)                     # der Schwanz
        bild.rechteck(round(kx) - 7, 10, 2, 2, HAAR)
        # der Hügel, und beim Schütteln rutscht der Schnee ab
        weg = weich(f, SCHUETTELT + 4, FREI)
        elefant(bild, EX + schuettel, 13, f, None, links=True)
        h = 7.4 * (1 - weg)
        for x in range(18, 47):
            q = 1 - ((x - EX) / 14.6) ** 2
            if q > 0 and h > 0.5:
                hoch = round(12.6 * math.sqrt(q) * (1 - weg))
                bild.rechteck(x + schuettel, 14 - hoch, 1, hoch, SCHNEE)
                if hoch > 3:
                    bild.rechteck(x + schuettel, 13, 1, 1, (196, 208, 244))
        if SCHUETTELT <= f < FREI:                      # Schnee fliegt weg
            for k in range(8):
                u = (f - SCHUETTELT + 3 * k) % 14
                s = -1 if k % 2 else 1
                bild.rechteck(EX + s * (10 + k + u), 4 + k % 3 + (u * u) // 14, 2, 1, SCHNEE)
    else:
        # der Elefant holt Luft und prustet Schnee nach links und nach rechts
        heb = weich(f, FREI + 4, BLAEST)
        p = [(0, 0), (3, 4 - 4 * heb), (5, 5 - 11 * heb)] if heb < 1 else [(0, 0), (3, -1), (4, -5)]
        elefant(bild, EX + (zittern(f) if BLAEST <= f < PRUSTET else 0), 13, f, [(a, round(c)) for a, c in p], links=True, froh=f >= LACHT, zu_=BLAEST <= f < PRUSTET)
        w = (f // 5) % 2                                # sein dünner Schwanz wedelt
        strich(bild, [(40, 9), (43, 10 - 2 * w)], HAAR)
        bild.rechteck(43, 10 - 2 * w, 2, 2, HAAR)
        if PRUSTET <= f < LACHT + 6:                    # zwei Fontänen
            for s, ziel in ((-1, 9), (1, 55)):
                for k in range(14):
                    q = ((f - PRUSTET) / 14 + k / 14) % 1
                    x = 22 + (ziel - 22) * q
                    y = 1 + (6 if s < 0 else 5) * q * q - (1 if s > 0 else 0) * math.sin(math.pi * q)
                    if f - PRUSTET >= 14 * q:
                        bild.rechteck(round(x), round(y) + k % 2, 2 - k % 2, 2 - k % 2, SCHNEE if k % 3 else (190, 206, 250))
    # die beiden bekommen Schneehauben
    maus(bild, mx, 13 - hop, f, schal=(255, 90, 150), zu_=PRUSTET + 6 <= f < LACHT)
    minikater(bild, kx, 13 - hop, f, links=True)
    if f >= PRUSTET + 10:
        bild.rechteck(round(mx) - 3, 13 - hop - 5, 5, 1, SCHNEE)
        bild.rechteck(round(mx) - 2, 13 - hop - 6, 3, 1, SCHNEE)
        bild.rechteck(round(kx) - 5, 13 - hop - 6, 5, 1, SCHNEE)
        bild.rechteck(round(kx) - 4, 13 - hop - 7, 3, 1, SCHNEE)
    if SCHUETTELT <= f < FREI:
        ausruf(bild, 8, 2)
        ausruf(bild, 55, 1)
    if f >= LACHT + 6:
        herzchen(bild, 47, 2 + (f // 10) % 2)
        herzchen(bild, 10, 1 - (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 205)
