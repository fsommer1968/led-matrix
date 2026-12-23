"""Der Bär sieht zum ersten Mal ein Feuerwerk und staunt mit offenem Mund, und plopp, fällt ihm ein Bauklotz heraus, bei jeder Rakete einer, rot, blau und gelb. Die Maus stapelt sie aufeinander, und als der ganze Himmel leuchtet, purzelt noch ein letzter, und fertig ist ein Schloss, von dem herunter sie ihm zuwinkt."""
from szene import szene
from _beiwerk import BAER, BAERF
from _buehne import draussen, huepft, weich
from _figurinen import bogen
from _form import mal
from _gestalten import maus
from _kabinett import wenig_farben
from _raffen import gerafft
from _stell import bluete, zu
from _truhe import mausvorn

NAME = "bauklotz_staunen"
TITEL = "Bauklötze staunen"
MODELL = "Opus 5.6"

HIMMEL = (24, 24, 96)
FARBEN = ((255, 70, 80), (80, 160, 255), (255, 214, 60), (90, 220, 120), (255, 130, 220), (255, 150, 50), (120, 220, 255), (190, 110, 255))
PLATZ = ((36, 13), (41, 13), (46, 13), (51, 13), (36, 10), (51, 10), (36, 7), (51, 7))    # Mitte unten, Klötze 5 breit und 3 hoch
START, TAKT, GROSS, FERTIG, WINKT, ENDE = 12, 21, 184, 204, 214, 254
BX, MX = 9, 25


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL, (240, 240, 255), (120, 120, 192))
    for k in range(8):
        bluete(bild, f, START + TAKT * k - 4, 44 if k % 2 == 0 else 59, 3, FARBEN[k], HIMMEL, 4)
    for n, (x, c) in enumerate(((21, 0), (59, 1), (28, 2), (22, 4), (60, 3), (27, 5))):
        bluete(bild, f, GROSS - 4 + 10 * n, x, 3, FARBEN[c], HIMMEL, 4)


def klotz(b, x, y, farbe):
    x, y = round(x), round(y)
    b.rechteck(x - 2, y - 2, 5, 3, farbe)
    b.rechteck(x - 2, y - 2, 5, 1, tuple(min(255, c + 90) for c in farbe))
    b.rechteck(x + 2, y - 1, 1, 2, tuple(c * 2 // 3 for c in farbe))


def extra(bild, f, leer):
    staunt = GROSS <= f < GROSS + 22
    # die Klötze fallen aus dem Mund, die Maus wirft sie an ihren Platz
    fertig = 0
    traegt = None
    for k in range(8):
        u = f - START - TAKT * k
        if u < 0:
            break
        if u < 7:
            staunt = True
        if 2 <= u < 9:
            x, y = bogen((u - 2) / 7, BX + 1, 9, 18, 13, 2)
            klotz(bild, x, y, FARBEN[k])
        elif 9 <= u < 12:
            klotz(bild, 18, 13, FARBEN[k])
        elif 12 <= u < 20:
            x, y = bogen((u - 12) / 8, 19, 13, *PLATZ[k], 5 if k < 6 else 3)
            klotz(bild, x, y, FARBEN[k])
            traegt = k
        elif u >= 20:
            klotz(bild, *PLATZ[k], FARBEN[k])
            fertig += 1
    # der letzte Klotz ist das Tor in der Mitte
    if f >= GROSS + 4:
        u = f - GROSS - 4
        x, y = bogen(u / 14, BX + 1, 9, 43.5, 10, 6)
        if u >= 14:
            bild.rechteck(39, 8, 10, 3, (255, 176, 90))
            bild.rechteck(39, 8, 10, 1, (255, 226, 170))
            for dx in (36, 51):                         # Fähnchen auf den Türmen
                bild.rechteck(dx, 1, 1, 4, (240, 240, 255))
                bild.rechteck(dx + 1, 1 + (f // 6) % 2, 2, 2, (255, 70, 90))
        else:
            klotz(bild, x, max(2, y), (255, 176, 90))
    # der Bär
    z = list(BAER)
    if staunt:
        z[1], z[2] = "bbwbbbbwbb", "bbkbbbbkbb"
        z[4], z[5] = ".bbnkknbb.", ".bbkkkkbb."
        z[6] = "bbbbkkbbbb"
    elif zu(f, 50, 26) or f > WINKT and (f // 10) % 2:
        z[2] = "bbnbbbbnbb"
    mal(bild, BX, 13 - (huepft(f, 1, 8) if f > WINKT else 0), z, {**BAERF, "w": (255, 255, 255)})
    # die Maus stapelt, zuletzt schaut sie aus dem Schloss
    if f < FERTIG:
        u = (f - START) % TAKT if f >= START else 0
        wirft = f >= START and 11 <= u < 16 and f < START + 8 * TAKT
        maus(bild, MX, 13 - (2 if wirft else 0), f, links=f < START or u < 11 or f > GROSS)
    else:
        p = weich(f, FERTIG, WINKT)
        if p < 1:
            x, y = bogen(p, MX, 13, 43.5, 7, 5)
            maus(bild, x, max(4, y), f)
        else:
            mausvorn(bild, 43, 7 - (f // 8) % 2, f, froh=True)
            s = (f // 5) % 2
            bild.setze(47, 3 + s, (196, 200, 226))
            bild.setze(47 + 1 - s, 2 + s, (196, 200, 226))


bilder = wenig_farben(gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208), 24)
