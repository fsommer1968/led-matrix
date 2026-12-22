"""Auf den fünf Leitungsdrähten sitzen kleine Vögel wie Noten auf den Linien, und die Maus spielt auf der Flöte nach, was sie sieht. Da landet die dicke Eule, die Drähte hängen durch, und als sie wieder abfliegt, hüpfen alle Vögel auf einmal in die Luft."""
import math

from szene import eff, szene
from _buehne import draussen, huepft, weich
from _form import mal
from _gestalten import maus
from _raffen import gerafft
from _stell import zu

NAME = "drahtnoten"
TITEL = "Die Notenvögel"
MODELL = "Opus 5.6"

HIMMEL, MAST, DRAHT = (24, 40, 128), (150, 96, 60), (150, 170, 225)
VOGEL = ["...b", "...b", "okbb", ".bbb"]                 # Leib auf der Linie, der Schwanz ist der Notenhals
FLIEGT = [["b..b", ".bb.", "okbb", ".bb."], ["....", "okbb", ".bbb", "b..b"]]
FARBEN = ((255, 90, 100), (255, 200, 60), (110, 230, 140), (255, 130, 210), (120, 210, 255), (255, 160, 70))
EULE = ["e.....e", "eeeeeee", "ewkekwe", "eweoewe", "feeeeef", "efefefe", ".eeeee.", "..o.o.."]
EF = {"e": (210, 130, 66), "f": (255, 205, 140), "w": (255, 255, 255), "k": (20, 14, 34), "o": (255, 190, 50)}
DRAEHTE = (2, 4, 6, 8, 10)                              # Zeilen der fünf Drähte
LINKS, RECHTS = 15, 62
ORTE = (20, 27, 34, 41, 48, 55)                         # Spalten der sechs Vögel
MELODIE = (3, 2, 1, 2, 3, 1)                            # auf welchem Draht jeder sitzt
NEU = (1, 3, 2, 4, 1, 2)
TON, EULE_T, SITZT, WEG, OBEN, LANDEN, ENDE = 11, 100, 118, 154, 168, 188, 254
START, ZWEITE = 24, 196                                 # erstes und zweites Lied


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL)


def durchhang(f):
    if f < SITZT:
        return 0
    if f < WEG:
        return 3.4 * min(1, (f - SITZT) / 5) + 0.5 * math.sin((f - SITZT) * 0.9) * max(0, 1 - (f - SITZT) / 16)
    u = f - WEG                                         # die Drähte schnellen zurück und schwingen aus
    return 3.0 * math.cos(u * 0.9) * max(0, 1 - u / 16)


def zeile(n, x, h):
    """Zeile des n-ten Drahts in Spalte x bei Durchhang h."""
    p = (x - LINKS) / (RECHTS - LINKS)
    return DRAEHTE[n] + round(h * 4 * p * (1 - p) * (1 if n >= 1 else 0.7))


def extra(bild, f, leer):
    h = durchhang(f)
    bild.rechteck(LINKS - 1, 0, 1, 14, MAST)
    bild.rechteck(RECHTS, 0, 1, 14, MAST)
    for n in range(5):
        for x in range(LINKS, RECHTS):
            y = zeile(n, x, h)
            if y < 14:
                bild.setze(x, y, DRAHT)
    # welcher Ton klingt gerade?
    ton = -1
    for t0, lied in ((START, 0), (ZWEITE, 1)):
        if t0 <= f < t0 + 6 * TON:
            ton = (f - t0) // TON
    # die Vögel
    for n, x in enumerate(ORTE):
        c = {"b": FARBEN[n], "o": (255, 240, 200), "k": (20, 14, 34)}
        rutscht = 0
        if SITZT <= f < WEG:                            # alle rutschen zur Mitte
            rutscht = (38.5 - x) * 0.22 * weich(f, SITZT, SITZT + 12)
        if f < WEG:
            px = x + rutscht
            y = zeile(MELODIE[n], px, h)
            hopp = 2 if n == ton else 0
            mal(bild, px, y - hopp, VOGEL, c)
        elif f < LANDEN:                                # hui, hoch in die Luft
            p = weich(f, WEG, OBEN)
            q = weich(f, OBEN, LANDEN)
            y0, y1 = zeile(MELODIE[n], x, 3.4), DRAEHTE[NEU[n]]
            oben = 4 + (n % 2) * 2 - (n % 3)
            y = y0 + (oben - y0) * p if f < OBEN else oben + (y1 - oben) * q
            mal(bild, x + 1.6 * math.sin(f * 0.5 + n), max(4, y), FLIEGT[(f // 3 + n) % 2], c)
        else:
            hopp = 2 if n == ton else 0
            mal(bild, x, DRAEHTE[NEU[n]] - hopp, VOGEL, c)
        if n == ton:                                    # der Ton leuchtet auf
            y = (DRAEHTE[NEU[n]] if f > LANDEN else DRAEHTE[MELODIE[n]]) - 3
            bild.setze(x - 3, y - 1, (255, 255, 220))
            bild.setze(x - 4, y + 1, (255, 255, 220))
    # die dicke Eule
    if EULE_T <= f < WEG + 14:
        z = list(EULE)
        if f < SITZT:
            p = weich(f, EULE_T, SITZT)
            ex, ey = 74 - 35.5 * p, 3 + 2 * p + 1.5 * math.sin(f * 0.6) * (1 - p)
        elif f < WEG:
            ex, ey = 38.5, zeile(2, 38, h) - 1
        else:
            p = (f - WEG) / 14
            ex, ey = 38.5 + 34 * p, 9 - 9 * p
        fliegt = f < SITZT or f >= WEG
        if fliegt and (f // 3) % 2:
            z[4], z[3] = ".eeeee.", "fweoewf"
        if not fliegt and zu(f, 18, 8):
            z[2] = "eeeeeee"
        mal(bild, ex, ey, z, EF, links=True)
    # die Maus mit der Flöte
    spielt = ton >= 0
    kommt = weich(f, 2, 16)
    x = -5 + 11 * kommt
    erschrocken = SITZT <= f < SITZT + 14
    maus(bild, x, 13 - (1 if spielt and (f // 5) % 2 else 0) - (huepft(f, 2, 7) if erschrocken else 0), f, zu_=spielt and (f // 6) % 3 > 0)
    y = 11 - (1 if spielt and (f // 5) % 2 else 0)
    bild.rechteck(round(x) + 3, y, 4, 1, (255, 215, 90))
    if spielt:
        u = (f - (START if f < 120 else ZWEITE)) % TON
        bild.rechteck(9 + u // 4, 7 - u // 2, 1, 2, (90, 255, 190))
        bild.setze(8 + u // 4, 8 - u // 2, (90, 255, 190))


bilder = gerafft(szene("kammer", [], [eff("ausruf", SITZT, 14, 6, 1), eff("herz", ENDE - 28, 22, 6, 4)], ende=ENDE, hinten=hinten, extra=extra), 236)
