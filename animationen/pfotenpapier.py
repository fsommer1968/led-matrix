"""Der Wichtel rollt weißes Geschenkpapier aus, da tappt der Kater durch die rote Farbe und quer darüber, und die Maus trippelt mit Grün hinterher. Der Wichtel erschrickt, doch das eingepackte Geschenk ist das schönste von allen."""
from szene import eff, szene
from _buehne import huepft, weich
from _figurinen import wichtel
from _form import glanz
from _gestalten import maus
from _stell import stell

NAME = "pfotenpapier"
TITEL = "Das Pfotenpapier"
MODELL = "Opus 5.6"

DIELE, FUGE = (88, 50, 96), (66, 34, 78)
PAPIER, KANTE = (246, 248, 255), (190, 200, 235)
ROT, GRUEN = (240, 40, 60), (30, 175, 80)
PX, PB, PY, PH = 12, 32, 4, 11                          # das Papier auf dem Boden
AUS, KATER, MAUS, SCHRECK, PACKT, FERTIG, ENDE = 24, 32, 86, 138, 152, 176, 232
ROTE = [(14 + 7 * k, 5 if k % 2 else 11) for k in range(5)]
GRUENE = [(13 + 4 * k, 9 if k % 2 else 8) for k in range(8)]


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, DIELE)
        for y in (3, 9, 15):
            b.rechteck(0, y, 64, 1, FUGE)


def pfote(bild, x, y, farbe):
    """Katzenpfote: zwei Zehen und ein Ballen – fast ein Herz."""
    for dy, z in enumerate(("x.x", "xxx", ".x.")):
        for dx, c in enumerate(z):
            if c == "x":
                bild.setze(x + dx, y + dy, farbe)


def muster(bild, f, rahmen, dx=0, dy=0):
    x0, y0, b, h = rahmen
    def drin(x, y):
        return x0 <= x < x0 + b and y0 <= y < y0 + h
    class Fenster:                                      # malt nur innerhalb des Papiers
        @staticmethod
        def setze(x, y, c):
            if drin(x, y):
                bild.setze(x, y, c)
    kx = kater_x(f)
    for x, y in ROTE:
        if kx > x + 4:
            pfote(Fenster, x + dx, y + dy, ROT)
    mx = maus_x(f)
    for x, y in GRUENE:
        if mx > x + 2:
            Fenster.setze(x + dx, y + dy, GRUEN)
            Fenster.setze(x + dx + 1, y + dy + 1, GRUEN)


def kater_x(f):
    return -8 + 58 * min(1, max(0, (f - KATER) / 48))


def maus_x(f):
    return -5 + 48 * min(1, max(0, (f - MAUS) / 40))


def extra(bild, f, leer):
    # zwei Farbeimer, und davor eine Pfütze
    for y, c in ((7, GRUEN), (13, ROT)):
        bild.rechteck(1, y - 3, 5, 2, (200, 206, 225))
        bild.rechteck(2, y - 1, 3, 2, (165, 172, 200))
        bild.rechteck(1, y - 4, 5, 1, c)
        bild.rechteck(4, y - 3, 1, 2, c)
        bild.rechteck(7, y - 1, 3, 2, c)
        bild.setze(6, y, c)
    if f < PACKT:                                       # das Papier rollt sich aus
        breit = round(PB * weich(f, 4, AUS))
        if breit:
            bild.rechteck(PX, PY, breit, PH, PAPIER)
            muster(bild, f, (PX, PY, breit, PH))
        if f < AUS + 6:
            bild.rechteck(PX + breit, PY - 1, 3, PH + 1, KANTE)
            bild.rechteck(PX + breit, PY - 1, 1, PH + 1, PAPIER)
    else:                                               # und schlägt sich um das Geschenk
        p = weich(f, PACKT, FERTIG - 6)
        x0, b = round(PX + 8 * p), round(PB - 16 * p)
        y0, h = PY + round(1 * p), PH - round(1 * p)
        bild.rechteck(x0, y0, b, h, PAPIER)
        muster(bild, f, (x0, y0, b, h))
        if f >= FERTIG - 6:                             # Band und Schleife
            q = weich(f, FERTIG - 6, FERTIG + 6)
            m = x0 + b // 2 - 1
            bild.rechteck(m, y0, 2, round(h * q), (255, 200, 40))
            if q >= 1:
                for s in (-1, 1):
                    bild.rechteck(m + (-3 if s < 0 else 2), y0 - 3, 3, 2, (255, 200, 40))
                    bild.setze(m + (-2 if s < 0 else 3), y0 - 1, (255, 200, 40))
                bild.rechteck(m, y0 - 2, 2, 2, (255, 240, 150))
                for x, y in ((x0 + 1, y0 + 1), (x0 + b - 2, y0 + 6)):
                    glanz(bild, f, x, y, (255, 235, 120))
    # der Kater setzt sich ans Ende, die Maus springt ihm auf den Kopf
    kx, sitzt = kater_x(f), f >= KATER + 48
    hopst = huepft(f, 1, 8) if f >= FERTIG else 0
    stell(bild, "kater", kx, 13 - hopst if sitzt else 12, "sitzt" if sitzt else "geht", f // 6 if sitzt else f // 4, links=sitzt)
    if f >= MAUS:
        x, y = maus_x(f), 10 - (f // 3) % 2
        p = min(1, max(0, (f - MAUS - 40) / 12))
        if p > 0:
            x, y = x + 7 * p, 10 - 4 * p - 14 * p * (1 - p) - (hopst if p == 1 else 0)
        maus(bild, x, max(4, y), f, p == 1)
    y = 13
    if KATER + 24 <= f < KATER + 44 or SCHRECK <= f < PACKT:
        y -= (f // 2) % 2
    elif f >= FERTIG + 8:
        y -= huepft(f, 2)
    wichtel(bild, 60, y, f, True, froh=f > FERTIG)


bilder = szene("kammer", [], [eff("ausruf", KATER + 24, 16, 60, 0), eff("herz", FERTIG + 22, 24, 41, 4)], ende=ENDE, hinten=hinten, extra=extra)
