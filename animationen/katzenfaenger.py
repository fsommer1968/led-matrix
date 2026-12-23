"""Drei Kater sitzen vor dem Mauseloch und lauern, da kommt hinter ihrem Rücken die Maus mit der Feder am Hut aus dem großen Geschenkkarton und spielt auf der Flöte. Die Kater machen große Augen, stehen auf und tanzen einer nach dem anderen hinter ihr her geradewegs in den Karton, die Klappe geht zu, eine Schleife darum, und nun feiern die Mäuse mit ihrem Käse."""
from szene import szene
from _buehne import huepft, weich
from _gestalten import maus
from _manege import herzen, note
from _raffen import gerafft
from _requisiten import kaese
from _stell import zimmer
from _truhe import kater, katersitzt

NAME = "katzenfaenger"
TITEL = "Der Katzenfänger"
MODELL = "Opus 5.6"

WAND = (62, 48, 140)
KARTON, KARTON_D, BAND, INNEN = (232, 44, 86), (170, 24, 70), (255, 220, 80), (60, 14, 50)
FELLE = ({}, {"o": (150, 160, 200), "w": (245, 245, 255)}, {"o": (250, 214, 130), "w": (255, 250, 235)})
KX0, KX1 = 41, 56                                       # der Karton
PLAETZE = (27, 18, 9)                                   # der hinterste Kater sitzt am nächsten am Karton
KOMMT, SPIELT, DREHT, GEHT, DRIN, ZU, RAUS, FEST, ENDE = 22, 34, 44, 72, 160, 168, 172, 194, 254


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, (206, 150, 210), (130, 90, 160))
    for b in (bild, leer):                              # das Mauseloch
        b.rechteck(0, 10, 3, 4, (18, 10, 40))
        b.rechteck(0, 9, 2, 1, (18, 10, 40))


def karton(b, zu):
    """Großer Geschenkkarton; zu = 0 (Klappe offen) bis 1 (zu, mit Schleife)."""
    x0 = KX0 + round(4 * (1 - zu))
    b.rechteck(x0, 4, KX1 - x0 + 1, 10, KARTON)
    b.rechteck(KX0 - 1, 3, KX1 - KX0 + 3, 2, KARTON_D)
    b.rechteck(KX1 - 1, 5, 2, 9, KARTON_D)
    if zu >= 1:
        m = (KX0 + KX1) // 2
        b.rechteck(m, 3, 2, 11, BAND)
        b.rechteck(KX0, 9, KX1 - KX0 + 1, 1, BAND)
        for dx in (-3, 3):
            b.rechteck(m + dx - (1 if dx < 0 else 0), 1, 3, 2, BAND)
        b.rechteck(m, 2, 2, 1, BAND)


def pfeifer(b, x, y, f, links, spielt):
    """Maus mit Hut, Feder und Flöte."""
    x, s = round(x), -1 if links else 1
    maus(b, x, y, f, links=links)
    b.rechteck(x - 2 + (1 if links else 0), y - 5, 4, 1, (40, 170, 90))
    b.rechteck(x - 1, y - 6, 2, 1, (40, 170, 90))
    b.rechteck(x - s * 2, y - 7, 1, 2, (255, 70, 80))
    if spielt:
        for d in range(3, 7):
            b.setze(x + s * d - (1 if links else 0), y - 1 + (d - 3) // 2 - (f // 6) % 2, (255, 224, 150))


def extra(bild, f, leer):
    if f < ZU:                                          # die offene Seite des Kartons
        bild.rechteck(KX0, 4, 5, 10, INNEN)
    # die Pfeifermaus kommt aus dem Karton und geht wieder hinein
    if KOMMT <= f < DRIN:
        x = 47 - 11 * weich(f, KOMMT, SPIELT) + 13 * weich(f, GEHT, GEHT + 22)
        if x < 48:
            pfeifer(bild, x, 13 - (huepft(f, 1, 8) if f > SPIELT else 0), f, f < GEHT, f >= SPIELT - 2)
    # die drei Kater
    for n, (x0, fell) in enumerate(zip(PLAETZE, FELLE)):
        t = GEHT + 8 + 9 * n
        takt = huepft(f + 5 * n, 1, 8)
        if f < t:
            staunt = DREHT + 6 * n <= f < DREHT + 16 + 6 * n
            augen = "links" if f < DREHT + 6 * n else "weit" if staunt else "auf"
            katersitzt(bild, x0, 13 - (takt if f > DREHT + 16 + 6 * n else 0), f + 11 * n, augen=augen, farben=fell)
        else:
            x = x0 + 5 + 0.6 * (f - t)
            if x < 50:
                kater(bild, x, 13 - takt, f + 3 * n, geht=True, augen="zu" if (f // 16 + n) % 3 == 0 else "auf", farben=fell)
    karton(bild, weich(f, DRIN, ZU) if f < ZU else 1)   # er verdeckt, wer drinnen ist
    # Noten
    if SPIELT + 2 <= f < DRIN - 16:
        for k in range(2):
            u = (f + 17 * k) % 34
            if u < 26:
                if f < GEHT:
                    x, y = 33 + 5 * k, 1 - u // 13
                elif k == 0 or f > GEHT + 36:           # wo gerade kein Kater mehr ist
                    x, y = 1 + 12 * k, 3 - u // 9
                else:
                    continue
                note(bild, x + (f // 9) % 2, y, ((255, 235, 110), (130, 240, 255))[k])
    # sie schlüpft hinten heraus, und die anderen kommen aus dem Loch
    if f >= RAUS:
        x = 53 + 7 * weich(f, RAUS, RAUS + 8)
        if x > 58:
            pfeifer(bild, x, 13 - (huepft(f, 2, 9) if FEST < f < 246 else 0), f, True, False)
        for n, ziel in enumerate((32, 12)):
            t = RAUS + 4 + 9 * n
            if f >= t:
                x = -4 + (ziel + 4) * weich(f, t, t + 24)
                h = huepft(f + 6 * n, 3, 9) if t + 26 < f < 246 else 0
                maus(bild, x, 13 - h, f + 9 * n, links=n == 0 and f > t + 24, schal=((80, 220, 255), (255, 210, 70))[n])
        kaese(bild, -5 + 27 * weich(f, RAUS + 8, RAUS + 32), 13)
    if f >= FEST:                                       # im Karton schnurrt es
        herzen(bild, f, FEST, ((37, 5), (20, 4)), farbe=(255, 130, 170))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
