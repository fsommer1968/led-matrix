"""Das Karussell dreht seine letzte Runde im alten Jahr, um Mitternacht springt das weiße Pferd von seiner Stange und galoppiert über die Dächer mitten durch das Feuerwerk. Beim letzten Funken steht es wieder an seinem Platz, nur ein Stern steckt noch in seiner Mähne."""
import math

from szene import eff, gestalt, szene
from _buehne import weich
from _stell import bluete

NAME = "karussellpferd"
TITEL = "Das Karussellpferd"
MODELL = "Opus 5.6"

HIMMEL, SCHNEE, SCHATTEN, HAUS, FENSTER = (14, 20, 86), (225, 232, 250), (120, 136, 192), (60, 40, 96), (255, 205, 80)
ROT, GOLD, STANGE = (230, 35, 60), (255, 205, 70), (225, 180, 80)
KX = 30                                                 # Mitte des Karussells
SPRINGT, LAEUFT, HEIM, SITZT, ZWINKERT, ENDE = 50, 64, 138, 152, 157, 191
WEITE = 288                                             # so weit galoppiert es


def kamera(f):
    """Verschiebung der Landschaft: hinaus und rundherum wieder heim."""
    return WEITE * weich(f, LAEUFT - 6, HEIM)


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, HIMMEL)
        b.rechteck(0, 14, 64, 1, SCHNEE)
        b.rechteck(0, 15, 64, 1, SCHATTEN)
    w = kamera(f)
    for n, x0 in enumerate(range(86, 260, 32)):         # die Dächer ziehen unten vorbei
        x = round(x0 - w)
        if -20 < x < 64:
            bild.rechteck(x, 12, 16, 2, HAUS)
            bild.rechteck(x + 1, 11, 14, 1, SCHNEE)
            bild.rechteck(x + 3, 10, 10, 1, SCHNEE)
            bild.rechteck(x + 4, 12, 2, 1, FENSTER)
            bild.rechteck(x + 10, 12, 2, 1, FENSTER)


def ross(bild, x, y, farbe, f, galopp=False):
    """Pferd mit der Mitte bei x, Hufe auf y; farbe ersetzt das Weiß."""
    d = gestalt("schimmel")[1]
    c = dict(d)
    if farbe:
        for k, v in d.items():
            if min(v) > 80:                             # auch Mähne, Schweif und Hufe
                c[k] = farbe
    z = gestalt("schimmel", "geht", (f // 3) % 4)[0] if galopp else gestalt("schimmel")[0]
    bild.figur(round(x) - 7, round(y) - len(z) + 1, z, c)


def karussell(bild, f, mitte, vorn):
    """Dach, Boden, Mittelsäule; dazu zwei bunte Pferde, die im Kreis laufen."""
    if not -40 < mitte < 104:
        return
    m = round(mitte)
    dreht = f < SPRINGT - 12 or f >= SITZT + 4
    if not vorn:
        bild.rechteck(m - 2, 2, 5, 11, (110, 34, 84))   # Säule
    else:
        for k in range(-22, 23):                        # gestreiftes Dach
            streifen = ((k + 22 + (f // 6 if dreht else 0)) // 9) % 2
            if abs(k) < 17:
                bild.setze(m + k, 0, ROT if streifen else GOLD)
            bild.setze(m + k, 1, ROT if streifen else GOLD)
        bild.rechteck(m - 22, 13, 45, 1, ROT)


def pferde(bild, f, mitte):
    m = round(mitte)
    if not -40 < m < 104:
        return
    for dx, farbe, takt in ((-14, (255, 150, 190), 0), (14, (130, 190, 255), 9)):
        auf = round(1.0 * math.sin((f + takt) * 0.18))
        bild.rechteck(m + dx, 2, 1, 11, STANGE)
        ross(bild, m + dx, 12 + min(0, auf), farbe, f)


FEUER = [(LAEUFT + 4, 50, 4, (255, 90, 120)), (LAEUFT + 14, 14, 4, (255, 225, 80)), (LAEUFT + 26, 54, 5, (90, 230, 255)), (LAEUFT + 38, 10, 4, (190, 130, 255)), (LAEUFT + 50, 52, 4, (110, 240, 130))]


def extra(bild, f, leer):
    w = kamera(f)
    for t, x, y, c in FEUER:
        bluete(bild, f, t, x, y, c, HIMMEL, 5)
    for mitte in (KX - w, KX + WEITE - w):              # dasselbe Karussell: hinaus links, heim von rechts
        karussell(bild, f, mitte, False)
        pferde(bild, f, mitte)
        if -40 < mitte < 104:
            bild.rechteck(round(mitte), 2, 1, 11, GOLD) # die Stange des weißen Pferds
        karussell(bild, f, mitte, True)
    y = 12 + min(0, round(1.0 * math.sin((f + 4) * 0.18)))
    if SPRINGT <= f < SITZT:
        a = weich(f, SPRINGT, LAEUFT) * (1 - weich(f, HEIM, SITZT))
        y = 12 - 3 * a + 1.2 * math.sin(f * 0.35) * a
        if f < LAEUFT:
            y -= 1.5 * math.sin(math.pi * (f - SPRINGT) / (LAEUFT - SPRINGT))
    ross(bild, KX, y, None, f, SPRINGT <= f < SITZT)
    if LAEUFT <= f < HEIM:                              # Sternenstaub unter den Hufen
        for k in range(3):
            u = (f * 2 + 6 * k) % 18
            bild.setze(KX - 9 - u, y - 2 * k + u // 6, (255, 240, 150))
    if f >= HEIM - 10:                                  # ein Stern bleibt in der Mähne
        sx, sy = KX + 1, round(y) - 9
        hell = (f // 6) % 3 == 0
        for dx, dy in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)):
            bild.setze(sx + dx, sy + dy, (255, 255, 200) if hell else (255, 215, 40))


bilder = szene("kammer", [], [eff("ausruf", SPRINGT - 12, 12, 56, 5), eff("herz", ZWINKERT, 30, 58, 6)], ende=ENDE, hinten=hinten, extra=extra)
