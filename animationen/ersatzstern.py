"""An der Lichterkette bleibt ein Lämpchen dunkel, und der Wichtel dreht und dreht vergeblich daran. Da klettert ein kleiner Stern vom Himmel, setzt sich in die Lücke und leuchtet heller als alle anderen."""
import math

from szene import eff, szene
from _buehne import draussen, weich

NAME = "ersatzstern"
TITEL = "Der Ersatzstern"
MODELL = "Opus 5.6"

KABEL, FASSUNG, AUS = (0, 120, 70), (150, 160, 180), (52, 54, 74)
FARBEN = ((255, 40, 60), (60, 150, 255), (70, 230, 90), None, (255, 70, 200))
LX = (4, 16, 28, 46, 59)                            # Mitten der Lämpchen
LUECKE, OBEN = 46, 6                                    # die dunkle Stelle, Zeile des Kabels
WF = {"w": (250, 250, 255), "r": (228, 20, 40), "h": (236, 190, 156), "k": (20, 12, 10), "g": (0, 150, 60), "b": (150, 80, 30)}
WICHTEL = ["...w..", "..rr..", ".rrrr.", "rrrrrr", ".hkhk.", ".wwww.", ".gwwg.", ".gggg.", ".b..b."]
TRAURIG = ["......", "..rrw.", ".rrrr.", "rrrrrr", ".hhhh.", ".wwww.", ".gwwg.", ".gggg.", ".b..b."]
STERN, KERN, AUGE = (255, 210, 30), (255, 245, 170), (60, 30, 0)
DREHT, KNIPST, TRAURIG_T, SIEHT, KLETTERT, KABEL_T, RUTSCHT, SITZT, JUBELT, ENDE = 14, 40, 66, 84, 94, 112, 134, 142, 152, 236


def hinten(bild, f, leer):
    draussen(bild, leer)


def helligkeit(f, k):
    if f >= SITZT + 4:
        return 1 if (f // 9 + k) % 4 or f < JUBELT else 0.55
    return 1


def lampe(bild, x, farbe, oben=OBEN):
    """Ein rundliches Lämpchen, 5 breit und 5 hoch, unter der Fassung."""
    bild.rechteck(x - 1, oben + 1, 3, 1, FASSUNG)
    bild.rechteck(x - 1, oben + 2, 3, 4, farbe)
    bild.rechteck(x - 2, oben + 3, 5, 2, farbe)
    if farbe != AUS:
        bild.setze(x - 1, oben + 3, (255, 255, 255))


def stern(bild, x, y, f, gross=False, froh=False):
    """Kleiner Stern mit Gesicht, 7 breit und 6 hoch, Mitte (x, y)."""
    x, y = round(x), round(y)
    for dy, h in ((-3, 0), (-2, 0), (-1, 3), (0, 2), (1, 2), (2, 2)):
        bild.rechteck(x - h, y + dy, 2 * h + 1, 1, STERN)
    bild.rechteck(x - 1, y - 1, 3, 1, KERN)
    for s in (-1, 1):
        bild.setze(x + s, y, AUGE)
        bild.setze(x + (3 if gross else 2) * s, y + 3, STERN)
    if froh:
        bild.setze(x, y + 1, (200, 40, 40))


def extra(bild, f, leer):
    bild.rechteck(0, OBEN, 64, 1, KABEL)
    for k, x in enumerate(LX):
        if FARBEN[k] is None:
            continue
        h = helligkeit(f, k)
        lampe(bild, x, tuple(round(c * h) for c in FARBEN[k]))
    # das dunkle Lämpchen
    rausgefallen = f >= KABEL_T
    if not rausgefallen:
        wackelt = 1 if DREHT + 6 <= f < TRAURIG_T - 6 and (f // 3) % 2 else 0
        flackert = KNIPST <= f < KNIPST + 9 and f % 4 < 2
        lampe(bild, LUECKE + wackelt, (255, 120, 40) if flackert else AUS)
    else:
        u = f - KABEL_T                                 # es fällt heraus, dem Wichtel in die Hand
        bild.rechteck(LUECKE - 1, OBEN + 1, 3, 1, FASSUNG)
        if u < 10:
            lampe(bild, LUECKE - round(0.5 * u), AUS, OBEN + round(0.05 * u * u))
    # der Wichtel
    jubelt = f >= JUBELT
    x = 32 + 4 * weich(f, 0, DREHT) if f < KABEL_T - 8 else 36 - 3 * weich(f, KABEL_T - 8, KABEL_T + 2)
    hopp = round(2 * abs(math.sin((f - JUBELT) * 0.28))) if jubelt else 0
    dreht = DREHT + 4 <= f < TRAURIG_T - 4
    streckt = 1 if dreht else 0
    x = round(x)
    traurig = TRAURIG_T <= f < SIEHT
    bild.figur(x, 5 - streckt - hopp, TRAURIG if traurig else WICHTEL, WF)
    if dreht:                                           # er reckt sich zum Lämpchen hinauf
        bild.linie(x + 5, 10, x + 6, 10, WF["g"])
        bild.rechteck(x + 7, 9 + (f // 3) % 2, 1, 1, WF["h"])
    elif jubelt:
        for s in (-1, 6):
            bild.linie(x + (0 if s < 0 else 5), 11 - hopp, x + s, 9 - hopp, WF["g"])
            bild.setze(x + s, 8 - hopp, WF["h"])
    # der kleine Stern: blinkt oben, klettert auf das Kabel, trippelt zur Lücke und setzt sich hinein
    froh = f >= SITZT
    if f < KLETTERT:
        wach = f >= TRAURIG_T + 6                       # er wird neugierig und blinkt heller
        bild.setze(57, 1, STERN)
        if (f // (4 if wach else 8)) % 3:
            for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                bild.setze(57 + a, 1 + b, STERN if wach else (150, 110, 10))
        return
    if f < KABEL_T:
        p = (f - KLETTERT) / (KABEL_T - KLETTERT)
        sx, sy = 57 - p, 3 + round(0.6 * math.sin(p * 9))
    elif f < RUTSCHT:
        p = (f - KABEL_T) / (RUTSCHT - KABEL_T)
        sx, sy = 56 - 10 * p, 3 + (f // 3) % 2
    else:
        p = min(1, (f - RUTSCHT) / (SITZT - RUTSCHT))
        sx, sy = LUECKE, 3 + 7 * p
    if froh:
        sy = 10
        for i in range(8):                              # er strahlt nach allen Seiten
            if (f // 5 + i) % 3:
                w = i * math.pi / 4 + 0.39
                r = 5.4 + (f // 5) % 2
                if 10 + r * math.sin(w) < 13.4:
                    bild.setze(LUECKE + r * math.cos(w), 10 + r * math.sin(w), STERN)
        bild.rechteck(LUECKE - 1, OBEN + 1, 3, 1, FASSUNG)
    stern(bild, sx, sy, f, froh, froh)


bilder = szene("kammer", [], [eff("ausruf", SIEHT + 2, 10, 31, 1), eff("herz", JUBELT + 8, 24, 24, 3)], ende=ENDE, hinten=hinten, extra=extra)
