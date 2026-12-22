"""Das Nashorn schläft im Schnee, und die Mäuse werfen bunte Ringe auf sein Horn, einer nach dem anderen sitzt. Da wacht es auf, schielt auf den bunten Turm und schleudert mit einem Nicken alle Ringe zurück, jeder Maus genau einen um den Bauch."""
from szene import eff, schnarchen, szene
from _buehne import draussen, weich
from _form import oval
from _stell import stell, zu

NAME = "nashornringe"
TITEL = "Die Nashornringe"
MODELL = "Opus 5.6"

HIMMEL = (22, 36, 110)
GRAU, GRAU_H, GRAU_D, HORN, HORN_D = (128, 132, 158), (170, 176, 204), (84, 88, 116), (255, 245, 215), (205, 180, 140)
RINGE = [(255, 50, 80), (255, 215, 50), (80, 230, 130)]
MX = [5, 14, 23]                                        # die drei Mäuse
HX = 34                                                 # hier steht das Horn
WURF = (20, 45, 70)
FLUG = 16
WACH, SCHIELT, NICKT, SITZT, FREUT, ENDE = 100, 110, 134, 152, 158, 216


def hinten(bild, f, leer):
    draussen(bild, leer, himmel=HIMMEL)


def hebt(f):
    """Um so viele Zeilen hebt es den Kopf; beim Nicken geht er erst tief, dann hoch."""
    if f < WACH:
        return 0
    h = 2 * weich(f, WACH, WACH + 10)
    if NICKT - 8 <= f < NICKT:
        h -= 2 * weich(f, NICKT - 8, NICKT)
    elif f >= NICKT:
        h = 2 * weich(f, NICKT, NICKT + 4)
    return round(h)


def nashorn(bild, f):
    atmet = (f // 16) % 2 if f < WACH else 0
    oval(bild, 54, 10, 9.5, 4.2 + 0.5 * atmet, GRAU)
    bild.rechteck(44, 14, 20, 1, (225, 232, 250))
    bild.rechteck(46, 13, 18, 1, GRAU_D)
    bild.rechteck(50, 7, 1, 6, GRAU_D)                  # Hautfalten
    bild.rechteck(57, 7, 1, 6, GRAU_D)
    h = hebt(f)
    y = 8 - h
    bild.rechteck(37, y, 10, 5, GRAU)                   # Kopf nach links
    bild.rechteck(32, y + 2, 6, 4, GRAU)
    bild.rechteck(33, y + 5, 9, 1, GRAU_H)
    bild.rechteck(43, y - 2, 2, 2, GRAU)                # Ohren
    bild.rechteck(46, y - 2, 2, 2, GRAU_D)
    bild.setze(33, y + 3, GRAU_D)
    bild.rechteck(38, y - 1, 2, 1, HORN)                # das kleine zweite Horn
    wach = f >= WACH
    if wach and not zu(f, 46):
        bild.rechteck(39, y + 1, 3, 2, (255, 255, 255))
        schielt = SCHIELT <= f < NICKT
        bild.rechteck(39 if schielt or f >= NICKT else 40, y + 1, 1, 2, (15, 15, 30))
    else:
        bild.rechteck(39, y + 2, 3, 1, (40, 42, 60))
    if f >= FREUT:                                      # es lacht
        bild.rechteck(35, y + 4, 4, 1, (230, 70, 100))
    for k in range(7):                                  # das große Horn auf der Nase
        breit = 3 if k < 2 else 2 if k < 5 else 1
        bild.rechteck(HX - breit // 2, y + 1 - k, breit, 1, HORN if k % 2 else HORN_D if k < 1 else HORN)


def ringe(bild, f):
    h = hebt(f)
    for n, farbe in enumerate(RINGE):
        u = f - WURF[n]
        ziel = 8 - 2 * n                                # unterster Ring zuerst
        if u < 0:
            if f > WURF[n] - 14:                        # die Maus hält ihn hoch
                ring(bild, MX[n], 6 - (f // 4) % 2, farbe)
            else:
                ring(bild, MX[n], 13, farbe)
        elif u < FLUG:                                  # im Bogen aufs Horn
            p = u / FLUG
            ring(bild, MX[n] + (HX - MX[n]) * p, 5 - 3 * p - 9 * p * (1 - p), farbe)
        elif u < FLUG + 8:                              # rutscht hinunter
            ring(bild, HX, min(ziel, 1 + (u - FLUG)), farbe)
        elif f < NICKT + 2:
            ring(bild, HX, ziel - h, farbe)
        elif f < SITZT:                                 # zurück zu jeder Maus
            p = min(1, (f - NICKT - 2) / (SITZT - NICKT - 4))
            ring(bild, HX + (MX[n] - HX) * p, 6 - 2 * n + (5 + 2 * n) * p - (12 - 5 * n) * p * (1 - p), farbe)
        else:
            hub = huepf(f, n)
            bild.rechteck(MX[n] - 4, 11 - hub, 8, 2, farbe)
            bild.rechteck(MX[n] - 3, 11 - hub, 3, 1, (255, 255, 255))


def ring(bild, x, y, farbe):
    x, y = round(x), round(y)
    bild.rechteck(x - 3, y - 1, 7, 2, farbe)
    bild.rechteck(x - 2, y - 1, 2, 1, (255, 255, 255))


def huepf(f, n):
    return (f // 6 + n) % 2 if f >= FREUT else 0


def maeuse(bild, f):
    for n in range(3):
        h = "steht"
        y = 13 - huepf(f, n)
        if 0 <= f - WURF[n] < 8:
            y -= 1
        if WACH <= f < NICKT:
            h = "schreck"
        elif NICKT <= f < SITZT and (f // 3) % 2:
            h = "schreck"
        stell(bild, "maeuschen", MX[n], y, h, 0)


def extra(bild, f, leer):
    nashorn(bild, f)
    maeuse(bild, f)
    ringe(bild, f)
    if f < WACH - 4:
        schnarchen(bild, f, 47, 3, (150, 180, 255))


bilder = szene("kammer", [], [eff("ausruf", WACH + 2, 14, 15, 2), eff("frage", SCHIELT + 4, 16, 48, 1), eff("herz", FREUT + 6, 30, 28, 4)], ende=ENDE, hinten=hinten, extra=extra)
