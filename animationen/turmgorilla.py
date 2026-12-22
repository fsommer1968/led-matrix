"""Ein riesiger Gorilla klettert in der Silvesternacht am höchsten Turm der Stadt hinauf, und alle Lichter gehen vor Schreck aus. Doch er will nur das Feuerwerk aus der Nähe sehen, greift nach der gelben Rakete, und es regnet Bananen."""
import math

from szene import eff, szene
from _buehne import weich
from _form import mal, strich
from _stell import bluete, platzer, zu

NAME = "turmgorilla"
TITEL = "Der Gorilla auf dem Turm"
MODELL = "Opus 5.6"

HIMMEL = (22, 28, 110)
HAUS, HAUS_H, FENSTER, AUS, STRASSE = (58, 66, 128), (235, 242, 255), (255, 210, 80), (34, 40, 88), (120, 128, 170)
FELL, FELL_D, HAUT = (166, 150, 178), (112, 98, 130), (250, 205, 175)
KOPF = [".fffff.", "ffffffd", "fhhhhhf", "fhkhkhf", ".hnnnh.", ".hhhhh."]
KC = {"f": FELL, "d": FELL, "h": HAUT, "k": (20, 12, 24), "n": (150, 90, 90), "r": (190, 40, 60)}
HAEUSER = [(0, 9, 9), (9, 8, 6), (49, 7, 9), (56, 8, 6)]     # linke Kante, Breite, oberste Zeile
TX, TB, TO = 22, 8, 3                                   # der Turm
KOMMT, KLETTERT, OBEN, BUNT, GREIFT, REGNET, LICHT, ENDE = 6, 44, 78, 86, 132, 146, 168, 232


def dunkel(f, x):
    """Gehen die Lichter bei x gerade aus? Er kommt von rechts, also dort zuerst."""
    return f >= KOMMT + 8 + (63 - x) * 0.55 and f < LICHT + x * 0.2


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, HIMMEL)
        b.rechteck(0, 14, 64, 1, HAUS_H)
        b.rechteck(0, 15, 64, 1, STRASSE)
    for t, x, y, c in ((BUNT, 44, 5, (255, 90, 130)), (BUNT + 18, 10, 4, (90, 220, 255)), (BUNT + 32, 52, 4, (120, 240, 130)), (LICHT + 8, 10, 4, (255, 110, 200))):
        bluete(bild, f, t, x, y, c, HIMMEL, 4)
    for b in (bild, leer):
        for x, w, o in HAEUSER:
            b.rechteck(x, o, w, 14 - o, HAUS)
            b.rechteck(x, o, w, 1, HAUS_H)
            for k in range(2):
                an = b is leer or not dunkel(f, x + 4)
                b.rechteck(x + 1 + 3 * k + k, o + 2, 2, 2, FENSTER if an else AUS)
        b.rechteck(TX, TO, TB, 14 - TO, HAUS)           # der höchste Turm mit Spitze
        b.rechteck(TX, TO, TB, 1, HAUS_H)
        b.rechteck(TX + 3, 0, 2, 3, HAUS_H)
        for r in range(3):
            an = b is leer or not dunkel(f, TX)
            for k in range(2):
                b.rechteck(TX + 1 + 4 * k, 5 + 3 * r, 2, 2, FENSTER if an else AUS)


def gorilla(bild, f):
    if f < KOMMT:
        return
    if f < KLETTERT:                                    # auf allen vieren durch die Straße
        x = 72 - 36 * weich(f, KOMMT, KLETTERT - 4)
        stampft = (f // 7) % 2
        y = 13
        bild.rechteck(round(x) - 2, y - 7, 10, 5, FELL)
        bild.rechteck(round(x) - 1, y - 8, 7, 1, FELL)
        bild.rechteck(round(x) - 3 - stampft, y - 4, 3, 5, FELL_D)
        bild.rechteck(round(x) + 5 + stampft, y - 3, 3, 4, FELL_D)
        bild.rechteck(round(x) + 1 + stampft, y - 3, 3, 4, FELL)
        kopf(bild, f, x - 4, y - 4)
        return
    p = weich(f, KLETTERT, OBEN)
    x, fuss = TX + TB + 3, 14 - 3.4 * p                 # er hält sich seitlich am Turm fest
    if p < 1:
        fuss += 0.8 * math.sin(f * 0.5)
    froh = f >= REGNET + 6
    wippt = 1 if froh and (f // 9) % 2 else 0
    y = round(fuss) - wippt
    bild.rechteck(x - 3, y - 6, 8, 6, FELL)             # Rumpf und Beine
    bild.rechteck(x - 5, y - 2, 4, 2, FELL_D)
    bild.rechteck(x + 1, y, 3, 1, FELL_D)
    greift = 1.2 * math.sin(f * 0.5) if p < 1 else 0
    strich(bild, [(x - 2, y - 5), (x - 6, y - 7 + greift)], FELL_D, 2)      # linker Arm am Turm
    kopf(bild, f, x + 1, y - 5, froh)
    # der freie Arm: er zeigt, greift und fängt Bananen
    if f < OBEN:
        ziel = (x + 6, y - 2 - greift)
    elif f < GREIFT:
        ziel = (x + 7, y - 6 + round(math.sin(f * 0.3)))
    elif f < REGNET + 4:
        q = weich(f, GREIFT, REGNET - 2)
        ziel = (x + 7 + 3 * q, y - 6 - 2 * q)
    else:
        ziel = (x + 8, y - 3 - 2 * ((f // 8) % 2))
    strich(bild, [(x + 4, y - 4), ziel], FELL_D, 2)
    if froh:                                            # eine Banane hat er schon
        banane(bild, ziel[0] + 1, ziel[1] - 1, 0)


def kopf(bild, f, x, y, froh=False):
    """Mitte bei x, Kinn auf Zeile y."""
    z = list(KOPF)
    if zu(f, 50, 20) or froh and (f // 9) % 2:
        z[3] = z[3].replace("k", "n")
    if froh or OBEN <= f < REGNET and (f // 24) % 2:
        z[5] = ".hrrrh."
    mal(bild, x, y, z, KC)


def banane(bild, x, y, dreh):
    x, y = round(x), round(y)
    z = (["y...y", "yy.yy", ".yyy."], [".yy", "yy.", "yy.", ".yy"], [".yyy.", "yy.yy", "y...y"], ["yy.", ".yy", ".yy", "yy."])[dreh % 4]
    bild.figur(x - 2, y - 1, z, {"y": (255, 225, 40)})


def bananen(bild, f):
    # die gelbe Rakete steigt neben ihm auf, er greift nach ihr
    if GREIFT - 14 <= f < REGNET:
        p = min(1, (f - GREIFT + 14) / (REGNET - GREIFT + 8))
        y = 13 - 10 * p
        bild.rechteck(45, round(y), 2, 3, (255, 225, 40))
        bild.rechteck(45, round(y) - 1, 1, 1, (255, 255, 255))
        if (f // 2) % 2:
            bild.rechteck(45, round(y) + 3, 1, 2, (255, 120, 30))
    if f < REGNET:
        return
    platzer(bild, f, REGNET, 45, 4, (255, 235, 100), 9, 12)
    for n, x in enumerate((44, 13, 59, 4, 50)):
        t = REGNET + 2 + 9 * n
        u = f - t
        if u < 0:
            continue
        ziel = {4: 8, 13: 5, 44: 13, 59: 5, 50: 8}[x]   # sie bleiben auf Dächern und im Schnee liegen
        y = min(ziel - 1, -2 + 0.42 * u)
        banane(bild, x, y, (u // 5 if y < ziel - 1 else 0))


def extra(bild, f, leer):
    gorilla(bild, f)
    bananen(bild, f)


bilder = szene("kammer", [], [eff("ausruf", KOMMT + 14, 14, 13, 0), eff("ausruf", KOMMT + 18, 14, 4, 2), eff("herz", LICHT + 22, 28, 17, 3)], ende=ENDE, hinten=hinten, extra=extra)
