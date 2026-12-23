"""Die verschneite Wiese ist voller Buckel, da holt die Maus das große Bügeleisen und bügelt sie glatt, dass es nur so dampft. Zufrieden schaut sie zurück, da macht es plopp, und ein neuer Buckel ist da, und heraus schaut der Maulwurf mit einem ganz zerknitterten Schal, und den bügelt sie ihm auch gleich glatt."""
import math

from szene import szene
from _beiwerk import ausruf, herz
from _buehne import weich
from _form import mal
from _gestalten import huepft, maus
from _raffen import gerafft
from _sammelkiste import huegel
from _truhe import Ausschnitt

NAME = "buegeleisen"
TITEL = "Glatt gebügelt"
MODELL = "Opus 5.6"

HIMMEL, SCHNEE, KANTE, TIEF = (60, 130, 222), (206, 220, 250), (255, 255, 255), (130, 150, 205)
BUCKEL = ((25, 32, 4), (32, 42, 6), (42, 49, 3), (48, 57, 5))
EISEN = ["...bbbbbb.....", "..bb....bb....", "..bb.....bb...", ".rrrrrrrrrrr..", ".rrwwrrrrrrrr.", "rrrrrrrrrrrrrr", "sssssssssssssss", "ddddddddddddddd"]
EF = {"b": (40, 50, 130), "r": (240, 50, 72), "w": (255, 190, 200), "s": (226, 234, 255), "d": (120, 136, 190)}
MAUL = [".mmmmm.", "mmmmmmm", "mkmmmkm", "mmmpmmm", "mmwwwmm", "pmmmmmp"]
MF = {"m": (110, 92, 160), "k": (16, 12, 34), "p": (255, 130, 160), "w": (255, 255, 255)}
ROT, GELB = (255, 60, 90), (255, 220, 80)
LOS, FERTIG, PLOPP, KOPF, ZURUECK, KOMMT, GLATT, UM, ENDE = 18, 104, 118, 130, 146, 166, 200, 210, 254
HX = 16                                                 # hier schaut der Maulwurf heraus


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, HIMMEL)
        b.rechteck(0, 14, 64, 1, KANTE)
        b.rechteck(0, 15, 64, 1, TIEF)


def dampf(b, f, x, y, n=3):
    for k in range(n):
        u = (f + 9 * k) % 27
        if u < 24:
            q, r = x + (k - 1) * 3 + math.sin(u * 0.3 + k), y - u * 0.3
            b.rechteck(round(q), round(r), 2, 2 if u < 14 else 1, (236, 244, 255))


def extra(bild, f, leer):
    # wo das Eisen steht (Mitte), nach links oder rechts
    ex = 16 + 34 * weich(f, LOS, FERTIG)
    links = f >= ZURUECK
    if links:
        ex = 50 - 13 * weich(f, ZURUECK, KOMMT) - 8 * (weich(f, KOMMT + 4, KOMMT + 16) - weich(f, KOMMT + 20, GLATT))
    faehrt = LOS <= f < FERTIG or ZURUECK <= f < GLATT
    spitze = ex + 7
    # die Buckel vor dem Eisen; dahinter ist alles glatt
    if f < FERTIG:
        for x0, x1, h in BUCKEL:
            n = Hilfsbild(bild, spitze)
            huegel(n, x0, x1, h, SCHNEE, KANTE)
    # der neue Buckel mit dem Maulwurf
    if f >= PLOPP:
        h = 5 * weich(f, PLOPP, PLOPP + 6)
        if f >= KOPF:
            heraus = weich(f, KOPF, KOPF + 8)
            z = list(MAUL)
            if f % 48 < 3 or f >= UM + 6 and (f // 9) % 2:
                z[2] = "mmmmmmm"
            mal(Ausschnitt(bild, 0, 0, 63, 13), HX + 0.5, 15 - 6 * heraus, z, MF)
        for x in range(HX - 7, HX + 8):
            q = round(h * math.cos((x - HX) / 7.6 * math.pi / 2) ** 0.8)
            if q > 0:
                bild.rechteck(x, 14 - q, 1, q, SCHNEE)
                bild.setze(x, 14 - q, KANTE)
        if f < PLOPP + 10:                              # Schneespritzer
            for k in range(5):
                u = f - PLOPP
                bild.setze(HX + (k - 2) * (1 + u * 0.5), 9 - u * 0.8 + 0.09 * u * u, KANTE)
    # der Schal: erst ganz zerknittert, dann glatt, dann um den Hals
    if f >= KOPF + 6 and f < UM:
        raus = weich(f, KOPF + 6, KOPF + 14)
        glatt = f >= KOMMT + 16
        n = round((10 if not glatt else 14) * raus)
        for k in range(n):
            x = HX + 7 + k
            y = 13 if glatt else (13, 12, 11, 10, 11, 12, 13, 12, 11, 10)[k % 10]
            c = ROT if (k // 2) % 2 else GELB
            bild.setze(x, y, c)
            if not glatt:
                bild.setze(x, y - 1, c)
            else:
                bild.setze(x, 12, c)
    elif f >= UM:
        for k in range(9):
            bild.setze(HX - 4 + k, 9, ROT if (k // 2) % 2 else GELB)
        for k in range(4):
            bild.rechteck(HX + 4, 9 + k, 2, 1, ROT if k % 2 else GELB)
    # das Bügeleisen
    mal(bild, ex, 13, EISEN, EF, links)
    if faehrt:
        dampf(bild, f, ex - (12 if not links else -11), 6)
    # die Maus schiebt
    s = 1 if links else -1
    mx = ex + s * 11
    freut = FERTIG + 2 <= f < PLOPP or f >= UM
    maus(bild, mx, 13 - (huepft(f, 2, 8) if freut else 0), f, links=links, zu_=freut and (f // 8) % 2)
    if PLOPP + 2 <= f < ZURUECK - 2:
        ausruf(bild, 31, 2)
    if f >= UM + 6:
        herz(bild, 27, 4 - (f // 10) % 2)


class Hilfsbild:
    """Zeichnet nur rechts von der Spitze des Eisens."""

    def __init__(self, bild, ab):
        self.b, self.ab = bild, round(ab)

    def setze(self, x, y, farbe):
        if x >= self.ab:
            self.b.setze(x, y, farbe)

    def rechteck(self, x, y, b, h, farbe):
        if x >= self.ab:
            self.b.rechteck(x, y, b, h, farbe)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)
