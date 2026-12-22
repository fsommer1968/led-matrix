"""Die Maus zieht ihr Brot aus dem Fonduetopf, doch der Käsefaden reißt nicht ab, sie läuft und läuft damit durch die Stube, wickelt den schlafenden Kater ein und dann den kahlen Christbaum. Bis er rundum eine goldene Girlande trägt, und als der Faden endlich reißt, schleckt sich der Kater vergnügt wieder frei."""
import math

from szene import szene
from _beiwerk import herz, zzz
from _buehne import huepft, weich
from _form import mal, tannenbaum
from _gestalten import maus
from _raffen import gerafft
from _stell import zimmer
from _truhe import katersitzt
from _zutaten import SCHLAFKATER

NAME = "kaesefaden"
TITEL = "Der längste Käsefaden der Welt"
MODELL = "Opus 5.6"

WAND = (52, 40, 112)
KAESE = (255, 220, 70)
GRAU = (140, 158, 226)
TOPF = (9, 9)                                           # hier beginnt der Faden
KX, BX = 30, 51                                         # Kater und Christbaum
SPITZE = 1
TUNKT, ZIEHT, WICKELT, FREI, BAUM, OBEN, REISST, WACH, SCHLECKT, ENDE = 14, 30, 58, 104, 116, 178, 186, 194, 204, 254
STUFE = (11, 8, 5)                                      # Zeilen der Girlande, von unten
BREIT = (9, 5, 3)


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, (150, 84, 60), (92, 48, 44), 14)
    for b in (bild, leer):
        tannenbaum(b, BX, SPITZE + 1, 12)
        # der Fonduetopf auf dem Rechaud
        b.rechteck(5, 9, 9, 3, (235, 60, 60))
        b.rechteck(4, 8, 11, 1, (255, 120, 110))
        b.rechteck(6, 8, 7, 1, KAESE)
        b.rechteck(6, 12, 7, 1, (170, 40, 60))
        b.rechteck(5, 13, 1, 1, (170, 170, 210))
        b.rechteck(13, 13, 1, 1, (170, 170, 210))


def lage(f):
    """Ort der Maus und ob sie gerade hinter etwas herumläuft."""
    if f < TUNKT:
        return 17, 13, False
    if f < WICKELT:
        return 17 + (KX + 10 - 17) * weich(f, ZIEHT, WICKELT), 13, False
    if f < FREI:                                        # zweimal um den Kater herum
        w = (f - WICKELT) / (FREI - WICKELT) * 4 * math.pi
        return KX + 10 * math.cos(w), 13 - (1 if math.sin(w) > 0 else 0), math.sin(w) > 0
    if f < BAUM:
        return KX + 10 + (BX - 9 - KX - 10) * weich(f, FREI, BAUM), 13, False
    # in Schleifen um den Baum hinauf
    u = (f - BAUM) / (OBEN - BAUM)
    if u < 1:
        w = math.pi + u * 6 * math.pi
        hoch = 13 - 9 * u
        b = 11 - 7 * u
        return BX + b * math.cos(w), hoch, math.sin(w) < 0
    return BX - 1, 4, False


def faden(b, x0, y0, x1, y1, durch=2):
    """Durchhängender Faden zwischen zwei Punkten."""
    n = max(1, round(abs(x1 - x0)))
    for k in range(n + 1):
        p = k / n
        b.setze(x0 + (x1 - x0) * p, y0 + (y1 - y0) * p + 4 * durch * p * (1 - p), KAESE)


def extra(bild, f, leer):
    x, y, hinter = lage(f)
    links = f > 0 and lage(f - 1)[0] > x + 0.01
    runden = (f - WICKELT) / (FREI - WICKELT) * 2 if f < FREI else 2
    baum = 0 if f < BAUM else min(3, (f - BAUM) / (OBEN - BAUM) * 3)

    def die_maus():
        h = 0
        if f > REISST:
            h = huepft(f, 1, 9)
        if f >= REISST:
            maus(bild, x + 0.5, y - h, f)
            return
        maus(bild, x, y, f, links=links)
        gx = x + (4 if not links else -4)               # die Gabel mit dem Brot
        bild.rechteck(round(gx) - 1, round(y) - 4, 2, 2, (250, 200, 130))
        bild.setze(round(gx) - 1, round(y) - 4, KAESE)

    if hinter:
        die_maus()
    # der Kater
    if f < WACH:
        z = list(SCHLAFKATER)
        if (f // 14) % 2:
            z[0] = ".o..oooooo."
        mal(bild, KX, 13, z, {"o": GRAU, "k": (60, 60, 120)}, links=True)
        if f < WICKELT + 10:
            zzz(bild, f, KX + 1, 5)
        for k in range(4):                              # umwickelt
            if runden * 2 > k + 0.6:
                n = min(1, runden * 2 - k - 0.6)
                xx = KX - 4 + 2.4 * k
                for yy in range(4):
                    if yy / 4 <= n:
                        bild.setze(xx + 0.5 * yy, 9 + yy, KAESE)
    else:
        rest = max(0, 4 - (f - SCHLECKT) // 7) if f >= SCHLECKT else 4
        hopst = huepft(f, 1, 8) if rest == 0 else 0
        katersitzt(bild, KX, 13 - hopst, f, augen="auf" if f < SCHLECKT else "zu" if (f // 6) % 2 else "auf", maul="zunge" if f >= SCHLECKT and (f // 4) % 2 or rest == 0 else "zu", farben={"o": GRAU})
        for k in range(rest):
            bild.rechteck(KX - 3 + (k % 2), 13 - 2 * k - (1 if k > 1 else 0), 6, 1, KAESE)
        if f < SCHLECKT:
            bild.setze(KX + 6, 2, (255, 215, 0))
            bild.rechteck(KX + 6, 0, 1, 2, (255, 215, 0))
            bild.setze(KX + 6, 4, (255, 215, 0))
    # der Faden
    if f < REISST + 4 and f > TUNKT + 6:
        gx, gy = x + (4 if not links else -4), y - 3
        if f < WICKELT:
            faden(bild, TOPF[0], TOPF[1] - 1, gx, gy, 1.5)
        else:
            faden(bild, TOPF[0], TOPF[1] - 1, KX - 5, 11, 1.5)
            if f < FREI:
                if not hinter:
                    faden(bild, KX + (4 if x > KX else -4), 10, gx, gy, 0.5)
            elif f < BAUM:
                faden(bild, KX + 5, 10, gx, gy, 1)
            else:
                faden(bild, KX + 5, 10, BX - 9, 11, 1)
    # die Girlande am Baum
    for k in range(3):
        voll = min(1, max(0, (baum - k) * 1.7))
        if voll > 0:
            b = BREIT[k]
            for n in range(round((2 * b + 1) * voll)):
                xx = -b + n
                bild.setze(BX + xx, STUFE[k] - 1 + round(1.4 * (1 - (xx / b) ** 2)), KAESE if (n + f // 9) % 4 else (255, 250, 190))
    if f > OBEN + 4:
        for k in range(3):
            if (f // 7 + k) % 3 == 0:
                gx, gy = ((-6, 9), (4, 6), (1, 11))[k]
                bild.setze(BX + gx, gy, (255, 255, 230))
    if not hinter:
        die_maus()
    if REISST <= f < REISST + 10:                       # peng – der Faden reißt
        for k in range(4):
            bild.setze(40 + 2 * k, 11 + (f - REISST) // 4 + (k % 2), KAESE)
    if f > SCHLECKT + 28:
        herz(bild, 40, 3 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
