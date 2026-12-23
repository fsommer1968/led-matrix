"""Die Maus hat den längsten Wunschzettel der Welt geschrieben, oben auf dem Berg gibt sie der Rolle einen Schubs, und sie rollt sich den ganzen Hang hinunter ab bis vor die Füße des Weihnachtsmanns. Der staunt noch, da saust die Maus selbst auf dem Zettel herunter und plumpst mitten in seinen Sack, denn mitfahren war ihr größter Wunsch."""
import math

from szene import szene
from _beiwerk import ausruf, herz
from _buehne import NACHT, SCHATTEN, SCHNEE, scheibe, weich
from _figurinen import bogen
from _form import mal
from _gestalten import MAUS, MF, huepft, maus
from _klimperkasten import schlitten
from _raffen import gerafft
from _requisiten import SANTA, SANTAF
from _stell import zu

NAME = "wunschzettelrutsche"
TITEL = "Die Wunschzettelrutsche"
MODELL = "Opus 5.6"

ROLLT, UNTEN, RUTSCHT, SPRUNG, DRIN, FAHRT, ENDE = 34, 96, 122, 148, 160, 200, 246
OBEN, KANTE, FUSS, SX = 8, 15, 42, 55                   # Zeile der Kuppe, Hang von Spalte KANTE bis FUSS
PAPIER, PAPIER_D = (255, 238, 170), (214, 180, 110)
TINTE = ((255, 60, 90), (60, 150, 255), (60, 190, 90), (190, 80, 230))


def boden(x):
    """Zeile der Schneekante in Spalte x."""
    if x <= KANTE:
        return OBEN
    return 14 if x >= FUSS else round(OBEN + (14 - OBEN) * weich(x, KANTE - 4, FUSS + 2))


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, NACHT)
        for x in range(64):
            y = boden(x)
            b.rechteck(x, y, 1, 1, SCHNEE)
            b.rechteck(x, y + 1, 1, 15 - y, SCHATTEN)
    for x, y in ((22, 2), (29, 5)):
        bild.setze(x, y, (150, 150, 190) if (f // 18 + x) % 3 else (230, 230, 255))


def extra(bild, f, leer):
    # der Zettel: so weit ist er schon abgerollt
    px = 13 + (FUSS - 14) * weich(f, ROLLT, UNTEN) ** 1.3 if f >= ROLLT else 13
    if f >= ROLLT:
        for x in range(10, round(px) + 1):
            y = boden(x)
            bild.setze(x, y - 1, PAPIER)
            bild.setze(x, y, TINTE[(x // 4) % 4] if x % 4 in (0, 1) else PAPIER)
    r = 3.0 - 2.0 * (px - 13) / (FUSS - 14)
    ry = boden(px) - 1 - r - (0.6 if f >= ROLLT else 0)
    scheibe(bild, px, ry, r, PAPIER)                    # die Rolle
    if r > 1.4:
        scheibe(bild, px, ry, r - 1.7, PAPIER_D)
        w = (px - 13) / max(1, r)
        bild.setze(px + (r - 0.6) * math.cos(w), ry + (r - 0.6) * math.sin(w), TINTE[0])
    else:
        bild.setze(px, ry, PAPIER_D)
    # der Schlitten mit dem Weihnachtsmann und dem Sack
    weg = 34 * weich(f, FAHRT, FAHRT + 44) ** 1.4
    sx = SX + weg
    staunt = UNTEN - 4 <= f < DRIN

    def fahrgast(b):
        z = list(SANTA[:9])
        if zu(f, 50, 20) or f > DRIN + 6 and (f // 9) % 2:
            z[4] = z[4].replace("k", "h")
        mal(b, sx + 2, 10, z, SANTAF, f < DRIN + 14)
        kopf = f >= DRIN                                # die Maus schaut aus dem Sack
        if kopf:
            hebt = (f // 6) % 2
            m = list(MAUS[:4])
            if (f // 9) % 2:
                m[2] = m[2].replace("k", "b")
            mal(b, sx - 5, 4 - hebt + (2 if f < DRIN + 3 else 0), m, MF)
        q = round(sx)                                   # der pralle Sack mit offenem Rand
        b.rechteck(q - 8, 4, 7, 1, (255, 224, 150))
        b.rechteck(q - 7, 5, 5, 1, (240, 70, 90))
        b.rechteck(q - 9, 6, 8, 4, (222, 146, 88))
        b.setze(q - 9, 6, NACHT)
        b.rechteck(q - 7, 7, 1, 2, (160, 92, 60))
        b.rechteck(q - 4, 6, 1, 2, (255, 190, 130))

    if sx < 76:
        schlitten(bild, sx, 13, fahrgast)
    if staunt and f < RUTSCHT + 10:
        ausruf(bild, 42, 0)
    # die Maus
    if f < ROLLT:
        maus(bild, 5 + (2 if 26 <= f < ROLLT else 0), OBEN - 1 - (huepft(f, 1, 7) if f < 24 else 0), f)
    elif f < RUTSCHT:
        maus(bild, 7, OBEN - 1 - huepft(f, 2, 9), f, zu_=(f // 9) % 2)
    elif f < SPRUNG:
        x = 7 + (FUSS - 4 - 7) * weich(f, RUTSCHT, SPRUNG + 6) / weich(SPRUNG, RUTSCHT, SPRUNG + 6)
        maus(bild, x, boden(x) - 2, f)
        for k in range(3):                              # Fahrtwind
            q = round(x) - 5 - 2 * k - f % 2
            if q > 8:
                bild.setze(q, boden(q) - 4 - k % 2, (200, 220, 255))
    elif f < DRIN:
        x, y = bogen((f - SPRUNG) / (DRIN - SPRUNG), FUSS - 4, 11, SX - 5, 5, 1.2)
        maus(bild, x, y, f)
    if DRIN + 4 <= f < FAHRT + 20:
        herz(bild, 38 + round(weg), 3 - (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 194)
