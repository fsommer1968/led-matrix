"""Das Geschenk ist eingepackt, nur oben fehlt ein Stück Papier. Auch quer gelegt reicht es nicht, also wird ein grüner Flicken draufgeklebt."""
from basis import GOLD, WEISS
from szene import L, P, R, eff, fig, szene, zwischen

NAME = "geschenkpapier_zu_kurz"
TITEL = "Das Geschenkpapier ist zu kurz"
MODELL = "Opus 5.5"

ROLLE, KISTE, EIN1, AUF, QUER, EIN2, FLICK, BAND = 24, 54, 66, 100, 110, 116, 182, 194
BLAU, PAPIER, TUPF, GRUEN = (0, 70, 220), (220, 20, 40), (255, 230, 230), (0, 170, 60)


def papier(bild, x, y, b, h, farbe=PAPIER, tupf=TUPF):
    for py in range(y, y + h):
        for px in range(x, x + b):
            bild.setze(px, py, tupf if (px + py * 2) % 4 == 0 else farbe)


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(20, 10, 33, 1, (150, 96, 50))
        b.rechteck(22, 11, 2, 2, (110, 70, 34))
        b.rechteck(49, 11, 2, 2, (110, 70, 34))


def extra(bild, f, leer):
    if f < AUF + 8 and f >= ROLLE:                      # erster Versuch: hochkant
        rx = round(zwischen(f, ROLLE, ROLLE + 26, 22, 50))
        if f < EIN1:
            papier(bild, 22, 9, rx - 22, 1)
            if f < ROLLE + 28:
                bild.rechteck(rx, 7, 2, 3, (240, 200, 210))
        ky = round(zwischen(f, KISTE, KISTE + 8, -7, 2))
        if f >= KISTE:
            bild.rechteck(31, ky, 10, 7, BLAU)
        if f >= EIN1:
            h = round(zwischen(f, EIN1, EIN1 + 12, 0, 4)) if f < AUF else round(zwischen(f, AUF, AUF + 8, 4, 0))
            breit = round(zwischen(f, EIN1, EIN1 + 12, 14, 0)) if f < AUF else 0
            papier(bild, 31 - breit, 9, 10 + 2 * breit, 1)
            papier(bild, 31, 9 - h, 10, h)
    elif f >= AUF + 8:                                  # zweiter Versuch: quer
        ky = round(zwischen(f, AUF + 8, QUER, 1, 4))
        bild.rechteck(29, ky, 14, 5, BLAU)
        papier(bild, 22, 9, 29, 1) if f < EIN2 else None
        if f >= EIN2:
            seite = round(zwischen(f, EIN2, EIN2 + 12, 0, 6))
            papier(bild, 29, ky, seite, 5)
            papier(bild, 43 - seite, ky, seite, 5)
            papier(bild, 29, 9, 14, 1)
        if f >= FLICK:                                  # der grüne Flicken
            fx = round(zwischen(f, FLICK, FLICK + 8, 18, 35))
            fy = round(zwischen(f, FLICK, FLICK + 8, 7, 4))
            papier(bild, fx, fy, 2, 5, GRUEN, (255, 220, 0))
        elif f >= FLICK - 22:
            papier(bild, 16, 7, 2, 3, GRUEN, (255, 220, 0))
        if f >= BAND:                                   # Band und Schleife
            bild.rechteck(29, 6, 14, 1, GOLD)
            bild.rechteck(35, 4, 2, 5, GOLD)
            if f >= BAND + 6:
                for x, y in ((33, 2), (34, 3), (33, 3), (38, 2), (37, 3), (38, 3)):
                    bild.setze(x, y, GOLD)


bilder = szene("kammer", [
    fig("kind_pink", P(0, -6, **R), P(20, 14, **R), P(EIN1 + 14, 14, **R), P(EIN1 + 30, 14, bewegung="wackeln", **R), P(FLICK - 46, 14, **R), P(FLICK - 34, 5, **L), P(FLICK - 26, 5, **R), P(FLICK - 12, 14, **R), P(BAND + 12, 14, haltung="jubelt", bewegung="huepfen"), P(240, 14, haltung="jubelt"))],
    [eff("frage", EIN1 + 16, 26, 36, 0), eff("frage", EIN2 + 16, 26, 36, 0), eff("ausruf", FLICK - 50, 16, 14, 2), eff("herz", BAND + 12, 24, 36, 0), eff("funken", BAND + 8, 22, 36, 3)], ende=240, hinten=hinten, extra=extra)
