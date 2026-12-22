"""Der kleine Hirtenhund treibt bellend die Schafe zum Stall, dann bleiben die drei Könige viel zu früh unter dem Stern stehen, und er treibt sie genauso dorthin. Zuletzt bellt er den Stern an, denn der steht noch an der falschen Stelle, und der saust erschrocken hinüber, bis er genau über dem Stall steht."""
from szene import szene
from _beiwerk import herz
from _buehne import huepft, weich
from _form import mal
from _raffen import gerafft
from _stell import zu
from _tiere import koenig
from _truhe import hund

NAME = "huetehund"
TITEL = "Der Hirtenhund treibt alle zusammen"
MODELL = "Opus 5.6"

NACHT, WIESE, WIESE_D = (22, 26, 92), (96, 150, 90), (50, 90, 60)
SCHAF = [".www...", "wwwwwhh", "wwwwwkh", "wwwwwhh", ".w.w..."]
SF = {"w": (250, 250, 255), "h": (236, 190, 160), "k": (24, 16, 44)}
STALL = 57                                              # Mitte des Stalls
PLATZ_S, PLATZ_K = (46, 38), (31, 25, 19)
TREIBT1, DA1, KOMMEN, DREHT, DA2, SIEHT, SAUST, UEBER, ENDE = 6, 62, 82, 120, 152, 160, 176, 202, 254
SX = 15                                                 # hier hängt der Stern zuerst


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, NACHT)
        b.rechteck(0, 14, 64, 1, WIESE)
        b.rechteck(0, 15, 64, 1, WIESE_D)
        for x, y in ((3, 3), (30, 2), (42, 5)):
            b.setze(x, y, (150, 160, 220))
        for k in range(3):                              # der Stall mit offenem Tor
            b.rechteck(STALL - 3 - 2 * k, 4 + k, 7 + 4 * k, 1, (206, 130, 70))
        b.rechteck(STALL - 5, 7, 11, 7, (116, 60, 66))
        b.rechteck(STALL - 6, 7, 1, 7, (206, 130, 70))
        b.rechteck(STALL + 6, 7, 1, 7, (206, 130, 70))
        b.rechteck(STALL - 3, 11, 7, 1, (255, 205, 90))  # die Krippe
        b.rechteck(STALL - 2, 12, 5, 1, (206, 130, 70))
        b.setze(STALL - 3, 13, (206, 130, 70))
        b.setze(STALL + 3, 13, (206, 130, 70))
        b.rechteck(STALL - 2, 10, 2, 1, (250, 208, 175))
        b.rechteck(STALL, 10, 3, 1, (245, 248, 255))


def stern(b, x, y, f, angst=False):
    x, y = round(x) + (1 if angst and (f // 2) % 2 else 0), round(y)
    for dx, dy, w in ((0, -1, 1), (-1, 0, 3), (0, 1, 1)):
        b.rechteck(x + dx, y + dy, w, 1, (255, 225, 70))
    b.setze(x, y, (255, 252, 220))
    if angst:
        b.setze(x, y, (120, 60, 20))


def bellt(b, x, y, f, links=False):
    """Zwei kleine Striche vor der Schnauze."""
    if (f // 5) % 2:
        s = -1 if links else 1
        b.setze(x + s, y - 1, (255, 235, 130))
        b.setze(x + 2 * s, y - 2, (255, 235, 130))
        b.rechteck(min(x + s, x + 2 * s), y + 1, 2, 1, (255, 235, 130))


def schaf(b, x, y, f, versatz, geht, links=False):
    z = list(SCHAF)
    if zu(f, 48, 6 + versatz):
        z[2] = "wwwwwhh"
    if geht and (f // 4 + versatz) % 2:
        z[-1] = "..w.w.."
    mal(b, x, y, z, SF, links)


def extra(bild, f, leer):
    # der Stern hängt links am falschen Fleck
    if f < SAUST:
        stern(bild, SX, 2, f, angst=f > SIEHT + 4)
    else:
        p = weich(f, SAUST, UEBER)
        x, y = SX + (STALL - SX) * p, 2 - 1 * p
        if p < 1:
            for k in range(1, 7):
                bild.setze(round(x) - 1 - k, round(y) + (k // 3), (255, 200, 60) if k < 4 else (190, 110, 60))
        stern(bild, x, y, f)
        if f >= UEBER:                                  # Lichtstrahl auf den Stall
            for y2 in (3,):
                bild.setze(STALL, y2, (255, 240, 170))
    froh = f >= UEBER + 6
    # die Schafe trotten vor dem Hund her
    for k, ziel in enumerate(PLATZ_S):
        weg_ = weich(f, TREIBT1, DA1)
        x = (12 - 9 * k) + (ziel - 12 + 9 * k) * weg_
        geht = 0 < weg_ < 1
        schaf(bild, x, 13 - (huepft(f + 5 * k, 1, 5) if geht else 0), f, 7 * k, geht)
    # die drei Könige kommen von links und bleiben unter dem Stern stehen
    if f >= KOMMEN:
        for k, ziel in enumerate(PLATZ_K):
            halt = SX + 7 - 7 * k
            if f < DREHT:
                p = weich(f, KOMMEN, DREHT - 14)
                x = halt - 26 * (1 - p)
            else:
                p = weich(f, DREHT + 5, DA2 - 6)
                x = halt + (ziel - halt) * p
            y = 13 - (huepft(f, 2, 6) if DREHT <= f < DREHT + 6 else huepft(f + 4 * k, 1, 9) if froh else 0)
            koenig(bild, x, y, f, k, geht=0 < p < 1)
    # der Hund
    if f < DA1 + 4:
        hx, geht, links = -16 + 43 * weich(f, TREIBT1 - 4, DA1 + 4), True, False
    elif f < DREHT - 10:                                # er läuft zurück und holt die Nächsten
        hx, geht, links = 27 - 45 * weich(f, DA1 + 4, KOMMEN + 4), True, True
    elif f < DA2:
        hx, geht, links = -16 + 22 * weich(f, DREHT - 10, DA2), True, False
    else:
        hx, geht, links = 6, False, False
    hy = 13 - (huepft(f, 1, 5) if geht and DREHT < f < DA2 or 20 < f < DA1 else 0)
    sitzt = f >= DA2 + 4
    if hx > -8 and not sitzt:
        hund(bild, hx, hy, f, links=links, geht=geht)
        if 16 < f < DA1 - 6 or DREHT - 8 < f < DA2 - 8:
            bellt(bild, round(hx) + 6, 7, f)
    if sitzt:
        bei = SIEHT + 4 <= f < SAUST
        hund(bild, 7, 13 - (huepft(f, 2, 6) if bei else huepft(f, 1, 9) if froh else 0), f, sitzt=True, froh=froh)
        if bei:                                         # er bellt hinauf
            if (f // 5) % 2:
                for dx, dy in ((11, 6), (12, 5), (13, 7), (14, 6)):
                    bild.setze(dx, dy, (255, 235, 130))
    if froh:
        herz(bild, 47, 2 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 216)
