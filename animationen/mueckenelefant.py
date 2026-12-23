"""Im Zirkus setzt sich eine winzige Mücke der Maus auf die Nase, die Maus im Zylinder nimmt die Luftpumpe und pumpt, und aus der Mücke wird ein Vogel, dann ein Schwein und dann ein richtiger Elefant, der hat noch immer die kleinen Mückenflügel. Summend schwebt er durch die Manege, da springt der Stöpsel heraus, er saust pfeifend im Kreis, und die Mücke sitzt wieder auf der Nase."""
import math

from szene import szene
from _allerlei import SCHWEIN, SCHWEINF
from _beiwerk import ausruf
from _buehne import weich
from _gestalten import maus
from _manege import herzen
from _raffen import gerafft
from _sammelsurium import hut
from _schelme import VOGEL, buehne
from _tiere import ELEFANT, ELEFANTF
from _truhe import gross

NAME = "mueckenelefant"
TITEL = "Aus der Mücke wird ein Elefant"
MODELL = "Opus 5.6"

WAND = (40, 46, 130)
FLUEGEL, FLUEGEL_D = (220, 246, 255), (140, 200, 255)
PUMPE, SCHLAUCH = (255, 90, 80), (255, 214, 110)
LANDET, PUMPT, STUFE1, STUFE2, STUFE3, FERTIG, FLIEGT, PLOPP, LEER, NASE, ENDE = 34, 50, 66, 88, 112, 132, 140, 188, 214, 224, 254
MX, TX = 13, 40                                         # die Maus und das Tier
GROESSE = (0, 1, 1, 0.85)                               # so groß wie auf dem Bild Platz zum Schweben ist
VF = {"b": (90, 170, 255), "r": (255, 150, 60), "k": (16, 14, 40), "o": (255, 215, 60)}


def hinten(bild, f, leer):
    buehne(bild, leer, WAND)


def fluegel(b, x, y, f, gross_=False):
    """Ein Paar Mückenflügel über dem Punkt (x, y), schlagen sehr schnell."""
    x, y = round(x), round(y)
    auf = f % 2
    if gross_:
        for s in (-1, 1):
            b.rechteck(x + (1 if s > 0 else -3), y - 2 + auf, 3, 2, FLUEGEL)
            b.setze(x + s * 3, y - 1 + auf, FLUEGEL_D)
    else:
        b.setze(x - 1, y - 1 - auf, FLUEGEL)
        b.setze(x + 1, y - 1 - auf, FLUEGEL)


def muecke(b, x, y, f):
    """Die Mücke: Leib, Stachel und zwei Flügelchen."""
    x, y = round(x), round(y)
    b.rechteck(x - 1, y, 3, 1, (255, 235, 120))
    b.setze(x - 2, y + 1, (255, 120, 120))
    fluegel(b, x, y, f)


def tier(b, n, x, y, f, p=1.0):
    """Stufe n: 1 = Vogel, 2 = Schwein, 3 = Elefant; schaut zur Maus, y = unterste Zeile."""
    z, fb, hoch = ((VOGEL["rund"], VF, 6), (SCHWEIN, SCHWEINF, 7), (ELEFANT, ELEFANTF, 11))[n - 1]
    gross(b, x, y, z, fb, p, links=True)
    fluegel(b, x + (0, 0, 1, 2)[n], y - round(hoch * p) + (1 if n < 2 else 3), f, gross_=n > 1)


def extra(bild, f, leer):
    # die Maus im Zylinder
    pumpt = PUMPT + 4 <= f < FERTIG
    drueck = pumpt and (f // 5) % 2
    maus(bild, MX, 13, f)
    hut(bild, MX, 8, "zylinder")
    # die Luftpumpe
    if PUMPT <= f < LEER:
        bild.rechteck(18, 9, 3, 5, PUMPE)
        bild.rechteck(19, 6 + (2 if drueck else 0), 1, 3, (230, 236, 255))
        bild.rechteck(18, 6 + (2 if drueck else 0), 3, 1, (230, 236, 255))
        if f < FLIEGT:
            bild.linie(21, 13, TX - 2, 13, SCHLAUCH)
    # die Mücke fliegt heran und setzt sich auf die Nase
    if f < LANDET:
        p = weich(f, 0, LANDET)
        x, y = 60 - (60 - MX - 5) * p, 5 + 3 * math.sin(p * 9) + 4 * p
        muecke(bild, x, y, f)
    elif f < PUMPT:
        muecke(bild, MX + 5, 9, f)
        if f < LANDET + 14:
            ausruf(bild, 22, 1)
    elif f < STUFE1:
        p = weich(f, PUMPT, PUMPT + 8)
        muecke(bild, MX + 5 + (TX - MX - 5) * p, 9 + 1 * p, f)
    elif f < FLIEGT:                                    # sie wird größer und größer
        n = 1 if f < STUFE2 else 2 if f < STUFE3 else 3
        t = (0, STUFE1, STUFE2, STUFE3)[n]
        p = GROESSE[n] * (0.6 + 0.4 * weich(f, t, t + 12))
        tier(bild, n, TX, 12, f, p * (0.95 if drueck else 1))
        if (f - t) < 5:
            for k in range(8):
                w = k * math.pi / 4
                bild.setze(TX + 9 * math.cos(w), 8 + 5 * math.sin(w), (255, 240, 150))
    elif f < PLOPP:                                     # der Elefant summt durch die Manege
        u = (f - FLIEGT) / (PLOPP - FLIEGT)
        x = TX + 7 * math.sin(u * 2 * math.pi)
        tier(bild, 3, x, 12 - round(2 * weich(f, FLIEGT, FLIEGT + 10) + 0.6 * math.sin(f * 0.22)), f, GROESSE[3])
    elif f < LEER:                                      # pffff, die Luft geht heraus
        u = (f - PLOPP) / (LEER - PLOPP)
        w = u * 4 * math.pi
        x, y = TX + 14 * math.sin(w) * (1 - 0.4 * u), 8 - 3 * math.sin(2 * w) * (1 - 0.3 * u)
        n = 3 if u < 0.3 else 2 if u < 0.65 else 1
        p = GROESSE[n]
        for k in range(5):                              # die Luft als Spur
            v = max(0, u - 0.03 * (k + 1)) * 4 * math.pi
            bild.setze(TX + 14 * math.sin(v), 8 - 3 * math.sin(2 * v), (230, 240, 255))
        h = {3: 11, 2: 7, 1: 6}[n] * p
        tier(bild, n, x, max(h + 1, min(12, y + h / 2)), f, p)
    else:
        p = weich(f, LEER, NASE)
        muecke(bild, TX - (TX - MX - 5) * p, 7 + 2 * p - 2 * math.sin(p * math.pi), f)
    if f >= NASE:
        herzen(bild, f, NASE, ((26, 4),), farbe=(255, 110, 160))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
