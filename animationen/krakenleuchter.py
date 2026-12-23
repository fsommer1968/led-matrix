"""Beim Festessen geht das Licht aus, da hängt sich der Krake an die Decke und hält in jedem Arm eine Kerze wie ein prächtiger Leuchter. Doch der Braten duftet so gut, dass ein Arm nach dem anderen seine Kerze weglegt, im Dunkeln schmatzt es, und als das Licht wieder angeht, sind alle Teller leer, und der Krake hat dicke Backen."""
import math

from szene import szene
from _beiwerk import baer
from _buehne import scheibe, weich
from _figurinen import kind
from _form import strich
from _kabinett import daemmer, wenig_farben
from _manege import herzen
from _raffen import gerafft
from _stell import zimmer, zu

NAME = "krakenleuchter"
TITEL = "Der hungrige Kronleuchter"
MODELL = "Opus 5.6"

WAND = (122, 46, 66)
KRAKE, KRAKE_D, AUGE, PUPILLE = (255, 120, 200), (206, 66, 160), (255, 255, 255), (30, 16, 60)
TUCH, TUCH_D, TELLER = (240, 244, 255), (170, 184, 230), (150, 210, 255)
ARME = ((-21, 7), (-11, 8), (11, 8), (21, 7))       # Spitzen der vier Arme mit Kerzen
AUS, KOMMT, LEUCHTET, DUFTET, ALLE_AUS, LICHT, SCHAUT, ENDE = 20, 30, 56, 92, 146, 186, 198, 254
CX = 32


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, (190, 116, 70), (126, 74, 50))


def gelegt(k):
    """Wann der Arm k seine Kerze weglegt."""
    return DUFTET + 8 + 12 * (1, 2, 0, 3)[k]


def hell(f):
    """0 = stockdunkel, 1 = hell."""
    if f < AUS or f >= LICHT:
        return 1.0
    if f < LEUCHTET:
        return 0.12
    return 0.12 + 0.88 * sum(f < gelegt(k) for k in range(4)) / 4


def tisch(b, f):
    b.rechteck(13, 11, 38, 1, TUCH)
    b.rechteck(13, 12, 38, 2, TUCH_D)
    leer = f >= ALLE_AUS + 14
    for x in (20, 32, 44):
        b.rechteck(x - 4, 10, 9, 1, TELLER)
    if not leer:
        b.rechteck(18, 8, 5, 2, (226, 130, 60))          # Braten
        b.rechteck(19, 7, 3, 1, (250, 170, 90))
        b.rechteck(23, 8, 2, 1, (255, 245, 220))
        b.rechteck(30, 8, 5, 2, (255, 170, 200))         # Kuchen
        b.rechteck(30, 7, 5, 1, (255, 250, 250))
        b.setze(32, 6, (240, 40, 60))
        b.rechteck(42, 8, 5, 2, (255, 215, 60))          # Käse
        b.rechteck(44, 7, 3, 1, (255, 215, 60))
        b.setze(43, 9, (220, 150, 30))
        b.setze(45, 8, (220, 150, 30))
    else:
        b.rechteck(19, 9, 3, 1, (255, 255, 240))         # nur noch Knochen und Krümel
        b.setze(32, 9, (240, 40, 60))
        b.setze(43, 9, (255, 215, 60))
        b.setze(46, 9, (255, 215, 60))


def krake(b, f, oben):
    """Der Krake hängt mit dem Kopf unter der Decke; liefert die Orte der Kerzen."""
    satt = f >= LICHT
    oben = round(oben)
    orte = []
    for k, (dx, y) in enumerate(ARME):
        greift = f >= gelegt(k) and f < LICHT
        if greift:                                      # der Arm langt auf den Tisch und zurück zum Maul
            u = (f + 5 * k) % 16 / 16
            zx, zy = CX + dx * 0.75 * (1 - 0.5 * math.sin(math.pi * u)), 4 + 5 * math.sin(math.pi * u)
            punkte = [(CX + (3 if dx > 0 else -3), oben + 4), (zx, zy + oben)]
        elif satt:
            zx, zy = CX + dx * 0.7, 6 + k % 2
            punkte = [(CX + (3 if dx > 0 else -3), oben + 4), (CX + dx * 0.5, oben + 7), (zx, zy + oben)]
        else:
            zx, zy = CX + dx, y - 2
            punkte = [(CX + (3 if dx > 0 else -3), oben + 4), (CX + dx * 0.6, oben + y - 1), (zx, oben + y - 1), (zx, oben + zy)]
            orte.append((k, zx, oben + zy - 1))
        strich(b, punkte, KRAKE if k % 2 else KRAKE_D, 1)
    scheibe(b, CX, oben + 2, 3.5, KRAKE)
    b.rechteck(CX - 3, oben, 7, 2, KRAKE)
    if satt:                                            # dicke Backen
        for s in (-1, 1):
            scheibe(b, CX + 4 * s, oben + 4, 1.6, KRAKE)
            b.setze(CX + 4 * s, oben + 4, (255, 70, 130))
    return orte


def krakengesicht(b, f, oben):
    oben = round(oben)
    satt = f >= LICHT
    blick = 0
    if DUFTET - 10 <= f < ALLE_AUS:
        blick = 1
    for s in (-2, 1):
        if zu(f, 48, 8) or satt and (f // 16) % 3 == 0:
            b.rechteck(CX + s, oben + 2, 2, 1, PUPILLE)
        else:
            b.rechteck(CX + s, oben + 1, 2, 2, AUGE)
            b.setze(CX + s + (0 if satt and (f // 24) % 2 else 1), oben + 1 + blick, PUPILLE)
    if satt:
        b.rechteck(CX - 1 + (f // 5) % 2, oben + 4, 2, 1, PUPILLE)
    else:
        b.rechteck(CX - 1, oben + 4, 2, 1, PUPILLE)


def extra(bild, f, leer):
    p = hell(f)
    staunt = f >= LICHT
    # die Lampe an der Decke: brennt am Anfang und am Ende
    oben = -12 + 12 * weich(f, KOMMT, LEUCHTET - 6)
    if f < KOMMT:
        an = f < AUS - 6 or (f // 2) % 2 and f < AUS
    else:
        an = f >= LICHT
    if f < KOMMT or an:
        for x in (15, 49):                              # zwei Lampen an der Decke
            bild.rechteck(x - 1, 0, 3, 1, (255, 255, 255))
            bild.rechteck(x - 2, 1, 5, 2, (255, 230, 110) if an else (120, 110, 130))
    # die Gäste
    baer(bild, 6, 13, f, schreck=staunt or AUS <= f < KOMMT + 6, froh=LEUCHTET + 6 < f < DUFTET)
    kind(bild, 58, 13, f, links=True, froh=LEUCHTET + 6 < f < DUFTET, versatz=9)
    tisch(bild, f)
    orte = krake(bild, f, oben) if f >= KOMMT else []
    daemmer(bild, round(4 * (1 - p)) * 0.2)
    if f >= KOMMT:
        krakengesicht(bild, f, oben)
    if AUS <= f and p < 0.5:                            # im Dunkeln leuchten die Augen der Gäste
        for x, y in ((3, 5), (8, 5), (57, 9), (59, 9)):
            if not zu(f, 40, 12):
                bild.setze(x, y, (255, 255, 255))
    for k, x, y in orte:                                # die Kerzen
        x, y = round(x), round(y)
        bild.rechteck(x, y - 1, 1, 2, (255, 250, 230))
        if f >= LEUCHTET:
            bild.setze(x, y - 2, (255, 150, 30))
            bild.setze(x, y - 3 + (f // 5 + k) % 2, (255, 225, 90))
    if DUFTET - 16 <= f < DUFTET + 40:                  # es duftet bis zu ihm hinauf
        for k in range(3):
            u = (f + 7 * k) % 21
            bild.setze(20 + 12 * k + round(math.sin(u / 3)), 6 - u // 5, (255, 225, 190))
    if ALLE_AUS - 6 <= f < LICHT:                       # schmatz, schmatz
        for s in (-1, 1):
            if (f // 5) % 2:
                bild.linie(CX + 7 * s, 3, CX + 9 * s, 2, (255, 230, 120))
                bild.linie(CX + 7 * s, 6, CX + 9 * s, 7, (255, 230, 120))
    if f >= SCHAUT + 16:
        herzen(bild, f, SCHAUT + 16, ((60, 3),))


bilder = wenig_farben(gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 188))
