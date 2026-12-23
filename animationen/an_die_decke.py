"""Die Maus schnappt dem Kater den letzten Keks weg, da wird er rot vor Wut und geht an die Decke, und dort sitzt er nun kopfüber und will nicht mehr herunter. Da dreht sich einfach das ganze Zimmer, bis er wieder unten sitzt und der Christbaum von der Decke hängt, und die Maus plumpst ihm mit dem Keks genau vor die Pfoten."""
import math

from szene import szene
from _beiwerk import ausruf, frage, herz
from _buehne import weich
from _fundgrube import kleinkeks
from _fundus import ebene
from _gestalten import huepft, maus
from _raffen import gerafft
from _requisiten import rahmen
from _truhe import Ausschnitt, katersitzt
from _wundertuete import gedrehte_ebene
from _zutaten import lichterbaum
from basis import mischen

NAME = "an_die_decke"
TITEL = "Der Kater geht an die Decke"
MODELL = "Opus 5.6"

WAND, BODEN, BODEN_D, DECKE = (70, 56, 150), (232, 160, 116), (156, 90, 96), (190, 200, 240)
NIMMT, ROT, HOCH, OBEN, DREHT, UNTEN, FAELLT, TEILT, ZURUECK, FERTIG, ENDE = 22, 40, 64, 76, 104, 140, 156, 172, 200, 232, 254
KX = 40


def raum(b):
    b.rechteck(0, 0, 64, 16, WAND)
    b.rechteck(0, 0, 64, 2, DECKE)
    b.rechteck(0, 14, 64, 1, BODEN)
    b.rechteck(0, 15, 64, 1, BODEN_D)
    lichterbaum(b, 10, 3, 12, 0, hell=True)
    rahmen(b, 53, 4, 8, 7, (255, 214, 150), (30, 40, 110))
    b.setze(56, 6, (255, 240, 170))
    b.setze(58, 8, (255, 240, 170))


def hinten(bild, f, leer):
    raum(leer)


def gestuerzt(ziel, zeichne):
    """Zeichnet eine Figur kopfüber: Zeile 13 wird zu Zeile 2."""
    e = ebene()
    zeichne(e)
    for y, z in enumerate(e.px):
        for x, c in enumerate(z):
            if c is not None:
                ziel.setze(x, 15 - y, c)


def extra(bild, f, leer):
    wut = weich(f, ROT, ROT + 16) * (1 - weich(f, FAELLT, TEILT))
    wut = round(wut * 5) / 5
    farben = {"o": mischen((255, 140, 40), (255, 30, 40), wut)}
    # Winkel des Zimmers: erst eine halbe Drehung, am Schluss die zweite
    w = math.pi * weich(f, DREHT, UNTEN) + math.pi * weich(f, ZURUECK, FERTIG)
    e = ebene()
    raum(e)
    if f < UNTEN:                                       # Kater und Maus gehören noch zum Zimmer
        if f < HOCH:
            zittert = f % 2 if ROT + 10 <= f else 0
            katersitzt(e, KX + zittert, 13, f, augen="auf" if f < NIMMT else "links" if f < ROT else "zu", farben=farben, maul="auf" if f >= ROT + 10 else "zu")
        elif f < OBEN:                                  # er schießt hoch und überschlägt sich
            u = (f - HOCH) / (OBEN - HOCH)
            q = ebene()
            katersitzt(q, KX, 13, f, augen="weit", farben=farben, maul="auf")
            gedrehte_ebene(Ausschnitt(e, 0, 2, 63, 13), q, KX, 8, math.pi * u, 0, -0.5 * u)
        else:
            gestuerzt(e, lambda b: katersitzt(b, KX, 13, f, augen="zu" if (f // 20) % 2 else "auf", farben=farben))
        x = 27 if f < 8 else 27 + 3 * weich(f, 8, NIMMT) - 3 * weich(f, NIMMT + 2, NIMMT + 14)
        maus(e, x, 13 - ((f // 3) % 2 if 8 <= f < NIMMT + 14 else 0) - (huepft(f, 2, 9) if OBEN + 6 <= f < DREHT else 0), f, links=NIMMT + 2 <= f < NIMMT + 18)
        kleinkeks(e, *((34, 12) if f < NIMMT else (x, 7 - (huepft(f, 2, 9) if OBEN + 6 <= f < DREHT else 0))))
    if w % (2 * math.pi) > 0.01:
        bild.rechteck(0, 0, 64, 16, WAND)
    gedrehte_ebene(bild, e, 31.5, 7.5, w)
    if f < UNTEN:
        if ROT + 8 <= f < HOCH:                         # Dampf aus den Ohren
            for s in (-1, 1):
                for k in range(2):
                    u = (f + 5 * k) % 10
                    bild.rechteck(round(KX + s * (5 + u * 0.4)), 5 - u // 3, 2, 1, (235, 240, 255))
        if OBEN + 6 <= f < DREHT - 6:
            frage(bild, 20, 2)
        return
    # jetzt sitzt der Kater unten bei Spalte 23, die Maus hängt noch oben bei Spalte 36
    kx, x = 63 - KX, 63 - 27
    lauf = ZURUECK <= f < FERTIG
    katersitzt(bild, kx, 13 - (huepft(f, 1, 6) if lauf else 0), f, augen="links" if f < FAELLT else "zu" if f > TEILT and (f // 13) % 2 else "auf", farben=farben, maul="zunge" if TEILT <= f < ZURUECK else "zu")
    if f < FAELLT - 8:
        gestuerzt(bild, lambda b: maus(b, x, 13, f))
        gestuerzt(bild, lambda b: kleinkeks(b, x, 7))
    elif f < FAELLT:
        u = (f - FAELLT + 8) / 8
        maus(bild, x - 3 * u, round(6 + 7 * u * u), f, links=True)
        kleinkeks(bild, x - 3 * u - 4, round(5 + 7 * u * u))
    else:
        maus(bild, x - 3, 13 - (huepft(f, 1, 6) if lauf else huepft(f, 2, 10) if TEILT < f else 0), f, links=True)
        if f < TEILT:
            kleinkeks(bild, x - 7, 12)
        if TEILT + 6 <= f < ZURUECK - 2:
            herz(bild, 29, 3 + (f // 12) % 2)
        if FAELLT <= f < FAELLT + 10:
            ausruf(bild, x - 3, 3)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 190)
