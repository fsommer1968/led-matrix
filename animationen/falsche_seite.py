"""Das Kind wartet auf das Feuerwerk und schaut angestrengt nach links in den leeren Himmel, dabei platzt hinter seinem Rücken eine bunte Rakete nach der anderen. Der Hund bellt vergeblich, bis er es an der Jacke packt und einfach umdreht, gerade rechtzeitig zum allergrößten Feuerwerk."""
from szene import szene
from _brotdose import himmelsfeuer
from _form import zeichen
from _gestalten import huepft
from _krimskrams import wegpunkt
from _neubau import hund, kind
from _setzkasten import herzchen, nacht

NAME = "falsche_seite"
TITEL = "Dreh dich um!"
MODELL = "Opus 5.6"

HIMMEL = (18, 28, 96)
BELLT, PACKT, ZIEHT, DREHT, GROSS, ENDE = 64, 96, 104, 120, 128, 210
KLEIN = ((18, 52, 5, 4, (255, 90, 110)), (36, 58, 6, 4, (110, 210, 255)), (54, 50, 5, 4, (255, 214, 60)), (78, 57, 5, 4, (130, 240, 130)), (100, 58, 6, 4, (255, 130, 220)))
RIESIG = ((GROSS, 50, 7, 6, (255, 214, 60)), (GROSS + 16, 43, 4, 3, (255, 90, 110)), (GROSS + 20, 59, 4, 3, (110, 210, 255)), (GROSS + 34, 50, 7, 6, (255, 130, 220)), (GROSS + 50, 43, 4, 3, (130, 240, 130)), (GROSS + 54, 59, 4, 3, (255, 170, 60)))


def extra(bild, f, leer):
    nacht(bild, leer, ((4, 5), (2, 11), (9, 2)), HIMMEL)
    # Funken steigen auf und platzen: erst alle hinter seinem Rücken
    for t, x, y, r, c in KLEIN + RIESIG:
        u = f - t + 10
        if 0 <= u < 10:
            h = round(13 - (13 - y) * u / 10)
            bild.setze(x, h, (255, 240, 190))
            bild.setze(x, h + 1, c)
    himmelsfeuer(bild, f, KLEIN + RIESIG, HIMMEL)
    gedreht = f >= DREHT
    # das Kind schaut nach links, ungeduldig und verwundert
    kx = 15 if f < ZIEHT else wegpunkt(f, ((ZIEHT, 15), (DREHT, 18)))
    tritt = 1 if not gedreht and f < PACKT and (f // 5) % 6 == 0 else 0
    if gedreht:
        kind(bild, kx, 13 - huepft(f, 1, 7), f, arme="hoch", froh=f > DREHT + 12, mund="lacht" if f > DREHT + 12 else "o")
    else:
        kind(bild, kx, 13 - tritt, f, links=True, profil=True)
        if 20 <= f < PACKT:                             # die Hand über den Augen: es sucht den Himmel ab
            bild.rechteck(kx - 6, 5, 3, 1, (250, 206, 170))
            bild.rechteck(kx - 5, 6, 1, 3, (40, 110, 240))
        if f < BELLT + 26:
            zeichen(bild, f, "frage", 26, 60, 4, 1, (255, 226, 80))
    # der Hund bellt, packt die Jacke und zieht
    if f < PACKT:
        bellt = BELLT <= f and (f // 6) % 2
        hund(bild, 33, 13 - (1 if bellt else 0), f, links=True, zunge=bool(bellt))
        if bellt:                                       # wuff, wuff
            for dy in (-2, 0, 2):
                bild.rechteck(24, 8 + dy, 2, 1, (255, 240, 170))
    elif f < DREHT + 6:
        hx = wegpunkt(f, ((PACKT, 33), (ZIEHT - 2, 28), (DREHT, 32)))
        ruck = (f // 2) % 2 if ZIEHT <= f < DREHT else 0
        hund(bild, hx + ruck, 13, f, links=True, laeuft=(f // 3) % 2 == 0)
        if f >= ZIEHT - 4:                              # der Jackenzipfel spannt sich bis zur Schnauze
            x0, x1 = round(kx) + 3, round(hx + ruck) - 7
            bild.rechteck(x0, 10, max(1, x1 - x0), 2, (40, 110, 240))
    else:
        hund(bild, 31, 13, f, links=False, froh=True)
    if f > GROSS + 30:
        herzchen(bild, 25, 0 + (f // 10) % 2)


bilder = szene("kammer", [], [], ende=ENDE, extra=extra)
