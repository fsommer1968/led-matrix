"""Ein kleiner grüner Außerirdischer landet auf dem Tisch, hält den Adventskranz mit den vier Lichtern für ein Raumschiff und grüßt höflich. Als er wieder abfliegt, leuchten auf seiner Untertasse auch vier Kerzen."""
import math

from szene import eff, szene
from _buehne import weich

NAME = "kranzufo"
TITEL = "Das Kranz-Ufo"
MODELL = "Opus 5.6"

WAND, TISCH, KANTE = (40, 16, 52), (170, 96, 34), (100, 50, 14)
KRANZ, KRANZ_D, ROT, KERZE, KERZE_H, FEUER, KERN = (0, 135, 55), (0, 90, 40), (235, 25, 50), (235, 40, 50), (255, 120, 110), (255, 170, 0), (255, 240, 150)
BLECH, BLECH_H, BLECH_D, KUPPEL = (150, 166, 200), (215, 226, 250), (90, 104, 144), (120, 220, 255)
AF = {"g": (110, 235, 70), "d": (50, 160, 40), "k": (10, 14, 20), "w": (255, 255, 255), "y": (255, 220, 60), "m": (30, 90, 30)}
ALIEN = [".y...y.", "..g.g..", ".ggggg.", "gkkgkkg", "gkkgkkg", ".ggmgg.", "..ggg..", ".ggggg.", "..g.g.."]
FX, KX = 14, 46                                         # Landeplatz und Mitte des Kranzes
LANDET, STEHT, AUS, SCHAUT, GRUESST, BLINKT, FREUT, EIN, KERZEN, STARTET, ENDE = 6, 40, 54, 72, 90, 116, 134, 158, 172, 196, 250


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, WAND)
        b.rechteck(0, 14, 64, 1, TISCH)
        b.rechteck(0, 15, 64, 1, KANTE)


def kerze(bild, x, oben, hoch, f, k):
    bild.rechteck(x - 1, oben, 3, hoch, KERZE)
    bild.rechteck(x - 1, oben, 1, hoch, KERZE_H)
    antwort = BLINKT <= f < FREUT and (f // 5) % 2      # sie flackern, als wollten sie antworten
    if not antwort:
        bild.rechteck(x, oben - 2, 1, 2, KERN)
        bild.setze(x + (1 if (f // 6 + k) % 2 else -1), oben - 1, FEUER)
        if (f // 4 + k) % 3:
            bild.setze(x, oben - 3, FEUER)
    else:
        bild.rechteck(x, oben - 1, 1, 1, FEUER)


def kranz(bild, f):
    for k, x in enumerate((KX - 10, KX - 3, KX + 4, KX + 11)):
        kerze(bild, x, 6, 5, f, k)
    bild.rechteck(KX - 13, 10, 28, 4, KRANZ)
    bild.rechteck(KX - 14, 11, 30, 2, KRANZ)
    bild.rechteck(KX - 12, 13, 26, 1, KRANZ_D)
    for k in range(7):
        bild.rechteck(KX - 12 + 4 * k, 11 + k % 2, 2, 1, ROT if k % 2 else KRANZ_D)
    bild.rechteck(KX - 1, 11, 3, 2, (255, 210, 0))


def ufo(bild, x, y, f, kerzen=0, offen=False, drin=True):
    """Untertasse, 21 breit; y ist ihre unterste Zeile."""
    x, y = round(x), round(y)
    if not offen:
        bild.rechteck(x - 4, y - 7, 9, 3, KUPPEL)
        bild.rechteck(x - 3, y - 8, 7, 1, KUPPEL)
        if drin:                                        # hinter Glas der kleine Pilot
            bild.rechteck(x - 2, y - 7, 5, 3, AF["g"])
            bild.rechteck(x - 2, y - 6, 2, 1, AF["k"])
            bild.rechteck(x + 1, y - 6, 2, 1, AF["k"])
    bild.rechteck(x - 7, y - 4, 15, 1, BLECH_H)
    bild.rechteck(x - 10, y - 3, 21, 2, BLECH)
    bild.rechteck(x - 7, y - 1, 15, 1, BLECH_D)
    for k in range(5):                                  # die Lämpchen am Rand laufen reihum
        bild.setze(x - 8 + 4 * k, y - 2, ((255, 220, 0), (255, 60, 200), (90, 255, 120))[(k + f // 6) % 3])
    for k in range(kerzen):
        kx = x + (-9, -6, 6, 9)[k]
        bild.rechteck(kx, y - 6, 1, 3 if abs(kx - x) > 7 else 2, KERZE)
        if (f // 4 + k) % 4:
            bild.setze(kx, y - 7, KERN)


def alien(bild, f):
    if not AUS <= f < EIN:
        return
    x = FX + 15 * weich(f, AUS + 6, SCHAUT) - 15 * weich(f, FREUT + 8, EIN - 6)
    hoch = 6 * weich(f, AUS, AUS + 6) if f < AUS + 6 else 6
    y = 13
    if f < AUS + 14:                                    # hops, heraus aus der Kuppel
        y = 9 - 4 * math.sin(math.pi * (f - AUS) / 14) + 4 * (f - AUS) / 14
    if f >= EIN - 12:
        p = (f - EIN + 12) / 12
        y = 13 - 5 * p - 5 * math.sin(math.pi * p)
    froh = FREUT - 6 <= f < EIN - 12
    if froh:
        y -= round(1.8 * abs(math.sin(f * 0.3)))
    verbeugt = GRUESST <= f < BLINKT and (f - GRUESST) % 13 < 7
    x, y = round(x), round(y)
    top = y - 8 + (1 if verbeugt else 0)
    z = ALIEN if not verbeugt else ALIEN[:7] + ALIEN[8:]
    bild.figur(x - 3, top, z, AF)
    if verbeugt:
        bild.rechteck(x - 3, top + 3, 7, 2, AF["g"])
        bild.rechteck(x - 2, top + 4, 2, 1, AF["k"])
        bild.rechteck(x + 1, top + 4, 2, 1, AF["k"])
    elif f % 50 > 3:
        bild.setze(x - 2, top + 3, AF["w"])
        bild.setze(x + 1, top + 3, AF["w"])
    if froh or BLINKT <= f < FREUT:                     # er winkt
        w = (f // 4) % 2
        bild.linie(x + 3, top + 6, x + 5, top + 4 - w, AF["g"])


def extra(bild, f, leer):
    kranz(bild, f)
    if f < STEHT:
        p = weich(f, LANDET, STEHT)
        x, y = FX + 24 * (1 - p) * math.cos(p * 5), -1 + 14 * p
        ufo(bild, x, y, f)
    elif f < STARTET:
        ufo(bild, FX, 13, f, kerzen=min(4, max(0, (f - KERZEN) // 5 + 1)) if f >= KERZEN else 0, offen=AUS - 2 <= f < EIN, drin=True)
    else:
        u = f - STARTET
        x = FX + 2 * math.sin(u * 0.2) - 30 * weich(f, STARTET + 30, ENDE - 6)          # zum Abschied schaukelt er, dann fliegt er nach links davon
        ufo(bild, x, 13 - 4 * weich(f, STARTET, STARTET + 14) - 0.8 * math.sin(u * 0.25), f, kerzen=4)
    alien(bild, f)


bilder = szene("kammer", [], [eff("ausruf", SCHAUT + 2, 12, 24, 1), eff("herz", FREUT, 22, 12, 4)], ende=ENDE, hinten=hinten, extra=extra)
