"""Das Kind streut im Wald Kekskrümel, damit es wieder nach Hause findet, doch hinter ihm picken die Vögel einen nach dem anderen auf. Ratlos steht es da, denn die Spur ist weg, aber die Vögel sind vom vielen Futter kugelrund geworden, sie watscheln in einer Reihe vor ihm her und zeigen ihm den Weg."""
from szene import szene
from _beiwerk import ausruf, frage
from _buehne import draussen, weich
from _figurinen import kind
from _form import tannenbaum
from _manege import herzen
from _raffen import gerafft
from _schelme import vogel

NAME = "kruemelspur"
TITEL = "Die Krümelspur"
MODELL = "Opus 5.6"

HIMMEL = (30, 62, 160)
WAND, DACH, LICHT, TUER = (214, 120, 70), (240, 246, 255), (255, 214, 90), (120, 60, 50)
KRUEMEL = (255, 170, 60)
FARBEN = (((255, 90, 100), (255, 220, 150)), ((110, 220, 255), (255, 240, 200)), ((255, 200, 60), (255, 120, 60)), ((160, 230, 110), (255, 240, 170)))
ORTE = (20, 29, 38, 47)                                 # hier liegt je ein Krümel
AM_ENDE, PICKEN, DREHT, VERSTEHT, ZURUECK, DAHEIM, ENDE = 62, 64, 104, 134, 146, 218, 254


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL)
    for b in (bild, leer):
        tannenbaum(b, 24, 3, 12, (22, 78, 140), (34, 96, 160))


def haus(b, f, hell):
    b.rechteck(0, 5, 12, 9, WAND)
    for k in range(4):
        b.rechteck(0, 4 - k, 13 - 3 * k, 1, DACH)
    b.rechteck(2, 7, 4, 3, LICHT if hell else (120, 96, 110))
    b.rechteck(8, 8, 3, 6, TUER)
    b.setze(10, 11, LICHT)


def hopst(f, versatz):
    return 1 if (f // 4 + versatz) % 2 else 0


def extra(bild, f, leer):
    # die Krümel und die Vögel
    for k, x in enumerate(ORTE):
        faellt = 14 + (x - 14) / 42 * (AM_ENDE - 14) + 5    # so weit ist das Kind dann schon
        frisst = PICKEN + 6 * k + 8
        if faellt <= f < frisst + 4:
            bild.rechteck(x - 1, 13, 3, 1, KRUEMEL)
            bild.rechteck(x - 1, 12, 2, 1, (255, 214, 130))
        links, vx = False, x - 4
        fb, ba = FARBEN[k]
        if frisst - 8 <= f < frisst:                    # angeflogen
            p = (f - frisst + 8) / 8
            vogel(bild, vx, 2 + 11 * p, f, links=links, farbe=fb, bauch=ba)
            bild.rechteck(round(vx) - 1, round(12 * p) - 2 + (f // 2) % 2 * 2, 2, 1, fb)
        elif frisst <= f < ZURUECK - 6:
            u = f - frisst
            art = "duenn" if u < 7 else "dick" if u < 15 else "rund"
            vogel(bild, vx, 13, f, art, links if f < VERSTEHT else False, farbe=fb, bauch=ba, versatz=7 * k)
        elif f >= ZURUECK - 6:                          # in einer Reihe nach Hause
            zx = 16 + 9 * k
            zx += (vx - zx) * (1 - weich(f, ZURUECK - 6, ZURUECK + 4))
            u = max(0, f - ZURUECK - 4)
            hx = zx - 0.62 * u
            if hx > 2:
                vogel(bild, hx, 13 - hopst(f, k), f, "rund", True, geht=True, farbe=fb, bauch=ba, versatz=7 * k)
    # das Kind
    if f < AM_ENDE:
        kx = 14 + 42 * max(0, f - 14) / (AM_ENDE - 14)
        kind(bild, kx, 13, f, geht=f > 14)
        bild.rechteck(round(kx) - 4, 11, 2, 2, (250, 250, 255))    # das Beutelchen
    elif f < ZURUECK + 12:
        kx = 56
        links = f >= DREHT - 6
        kind(bild, kx, 13, f, links=links)
        if DREHT <= f < VERSTEHT:
            frage(bild, 60, 1)
        if VERSTEHT <= f < ZURUECK + 6:
            ausruf(bild, 60, 1)
    else:
        kx = 56 - 0.62 * (f - ZURUECK - 12)
        if kx > 2:
            kind(bild, kx, 13, f, links=True, geht=True, froh=True)
    haus(bild, f, f < 10 or f > DAHEIM + 6)
    if f > DAHEIM + 4:
        herzen(bild, f, DAHEIM + 4, ((16, 6),))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 198)
