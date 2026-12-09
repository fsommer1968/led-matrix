"""Berliner mit Senf: Silvesternacht, Nahaufnahme am Tisch. Links steht ein Teller mit drei großen
Berlinern (Zuckerhaube, heller Ring), rechts sitzt einer mit Partyhütchen und schaut sie an. Er
greift den ersten, beißt hinein – rote Marmelade, die Augen lachen, die Backen sind voll. Dann der
zweite: Aus dem Biss quillt gelber Senf. Das Kauen stockt, die Augen werden groß, das Gesicht läuft
grün an und verzieht sich, die Zunge hängt heraus, Tränen fliegen, der Kopf schüttelt sich, der
Berliner fällt aus der Hand. Der Teller wird weggezogen, ein frischer mit drei Berlinern kommt
herein, das Lächeln kehrt zurück – die Runde geht ohne Sprung in sich über. Über dem Teller hängt
eine Schnur mit drei Lampions. 255 Bilder.

Sparsam gezeichnet (09.12.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum einfarbige Wand, Tischtuch in zwei Zeilen, alle
Berliner aus derselben Form mit vier gleichen Mittelspalten, ein einziges großes Gesicht statt
einer Tischrunde, Arm als eine Linie, nur drei Lampions (eine Wimpelkette mit neun Wimpeln kostete
36000 Bytes, fünf Lampions lagen über der Grenze). Der Teig ist goldorange statt braun (Braun
leuchtet auf den LEDs ohnehin orange), das Tischtuch dunkelrot, damit der helle Teller davorsteht.
"""
import math

from basis import GELB, HAUT, HELLBLAU, PINK, SCHWARZ, WEISS, Bild, dimmen

NAME = "berliner_senf"
TITEL = "Berliner mit Senf"
MODELL = "Fable xhigh"

WAND = (8, 6, 30)                              # Zimmer bei Nacht (große Fläche, fast schwarz)
TISCH_KANTE = (120, 0, 30)                     # Tischtuch, obere Zeile
TISCH = (60, 0, 18)
TELLER = (190, 200, 235)
TELLER_FUSS = (95, 100, 135)
TEIG = (190, 85, 0)
RING = (245, 205, 115)                         # heller Ring um die Mitte des Berliners
MARMELADE = (235, 0, 45)
SENF = (255, 225, 0)
HAAR = (125, 30, 0)
HEMD = (0, 70, 235)
HUT = (0, 200, 255)
MUND = (130, 0, 25)                            # offener Mund
ZUNGE = (255, 45, 95)
WANGE = (240, 110, 120)
GRUEN1 = (165, 195, 105)                       # das Gesicht läuft in zwei deutlichen Stufen grün an
GRUEN2 = (80, 200, 55)
SCHNUR = (70, 70, 85)
SCHNUR_BIS = 46
# drei Lampions an der Schnur, gedämpft; jeder kostet rund 11 Bytes je Bild, darum nicht mehr
LAMPIONS = [(5 + 18 * k, dimmen(c, 0.55)) for k, c in enumerate((PINK, HELLBLAU, GELB))]

BERLINER = ["..zzzz..", ".tttttt.", "tttttttt", "rrrrrrrr", "tttttttt", ".tttttt."]
ANGEBISSEN = ["..zzz", ".tttt", "tttff", "rrrff", "tttff", ".tttt"]          # rechts fehlt der Biss, f Füllung
KOPF = ["..hhhhhhhhh..", "hhhHHHHHHHhhh", "hHHHHHHHHHHHh", "hHHHHHHHHHHHh", ".HHHHHHHHHHH.",
        ".HHHHHHHHHHH.", ".HHHHHHHHHHH.", ".HHHHHHHHHHH.", "..HHHHHHHHH..", "...HHHHHHH..."]   # ab Zeile 2
HUETCHEN = ["..p..", ".kkk.", "qqqqq"]

KOPF_X = 47                                    # linke Spalte des Kopfes (13 breit)
SCHULTER = (45, 11)
PLAETZE = (3, 12, 21)                          # linke Spalten der drei Berliner auf dem Teller
AM_MUND, ABSTAND = 45, 38                      # Berliner beim Biss und danach vor dem Gesicht gehalten
ERSTER, ZWEITER = 10, 88                       # Griff nach dem Marmeladen- und nach dem Senfberliner
STOCKT, GRUEN, ERHOLT = 130, 142, 190          # Kauen stockt, Gesicht verzieht sich, es lässt nach
RAUS, REIN, DA = 200, 220, 237                 # Teller fährt hinaus, frischer herein, steht wieder


def berliner(bild, x, y, fuell=None):
    """Berliner 8×6 mit der linken oberen Ecke (x, y); mit fuell angebissen (Füllung im Biss)."""
    farben = {"z": WEISS, "t": TEIG, "r": RING, "f": fuell}
    bild.figur(x, y, ANGEBISSEN if fuell else BERLINER, farben)


def augen(bild, x, art):
    """Beide Augen (je 3 breit, Zeilen 4–5; groß und zugekniffen ab Zeile 3)."""
    for ax, rechts in ((x + 2, False), (x + 8, True)):
        if art in ("links", "mitte"):
            bild.rechteck(ax, 4, 3, 2, WEISS)
            bild.rechteck(ax + (0 if art == "links" else 1), 4, 1, 2, SCHWARZ)
        elif art == "zu":
            bild.rechteck(ax, 5, 3, 1, SCHWARZ)
        elif art == "froh":                                          # lachende Bögen
            for dx, dy in ((0, 5), (1, 4), (2, 5)):
                bild.setze(ax + dx, dy, SCHWARZ)
        elif art == "gross":
            bild.rechteck(ax, 3, 3, 3, WEISS)
            bild.setze(ax + 1, 4, SCHWARZ)
        elif art == "kneif":                                         # > <
            for dx, dy in ((0, 3), (1, 3), (2, 4), (0, 5), (1, 5)):
                bild.setze(ax + (2 - dx if rechts else dx), dy, SCHWARZ)
        elif art == "matt":                                          # schweres Lid
            bild.rechteck(ax, 4, 3, 1, SCHWARZ)
            bild.rechteck(ax, 5, 3, 1, WEISS)
            bild.setze(ax, 5, SCHWARZ)


def mund(bild, x, art, zunge=0):
    """Mund in den Spalten 4–8 des Kopfes, Zeilen 8–10."""
    if art == "lacheln":
        for dx, dy in ((4, 8), (5, 9), (6, 9), (7, 9), (8, 8)):
            bild.setze(x + dx, dy, SCHWARZ)
    elif art == "offen":
        bild.rechteck(x + 5, 8, 3, 3, MUND)
    elif art == "kau1":
        bild.rechteck(x + 5, 9, 3, 1, SCHWARZ)
    elif art == "kau2":
        bild.rechteck(x + 4, 8, 5, 1, SCHWARZ)
    elif art == "o":
        bild.rechteck(x + 5, 8, 3, 2, MUND)
    elif art == "wellig":
        for dx in range(5):
            bild.setze(x + 4 + dx, 8 + dx % 2, SCHWARZ)
    elif art == "baeh":
        bild.rechteck(x + 4, 8, 5, 1, SCHWARZ)
        bild.rechteck(x + 5, 9, 3, zunge, ZUNGE)


def kopf(bild, x, haut, auge, mundart, hut=0, wangen=False, dick=False, zunge=0, senf=False):
    """Kopf mit Partyhütchen; x linke Spalte, hut = Versatz des Hütchens beim Schütteln."""
    bild.figur(x, 2, KOPF, {"h": HAAR, "H": haut})
    bild.figur(x + 4 + hut, 0, HUETCHEN, {"p": PINK, "k": HUT, "q": PINK})
    if dick:                                                         # volle Backen
        bild.rechteck(x, 7, 1, 2, haut)
        bild.rechteck(x + 12, 7, 1, 2, haut)
    if wangen:
        bild.rechteck(x + 1, 7, 2, 1, WANGE)
        bild.rechteck(x + 10, 7, 2, 1, WANGE)
    augen(bild, x, auge)
    mund(bild, x, mundart, zunge)
    if senf:
        bild.setze(x + 4, 9, SENF)


def arm(bild, ax, ay):
    """Ärmel von der Schulter bis (ax, ay), zwei Zeilen dick."""
    if ax < SCHULTER[0]:
        bild.linie(ax, ay, SCHULTER[0], SCHULTER[1], HEMD)
        bild.linie(ax, ay + 1, SCHULTER[0], SCHULTER[1] + 1, HEMD)


def hand(bild, x, y):
    bild.rechteck(x, y, 3, 2, HAUT)


def essen(bild, t, platz, senf):
    """Hand und Berliner ab dem Griff (t Bilder seit Beginn). Liefert True, solange der Berliner
    noch auf dem Teller liegt."""
    fuell = SENF if senf else MARMELADE
    if t < 0:
        return True
    if t < 10:                                                       # Hand fährt zum Berliner
        hx = round(43 + (platz + 1 - 43) * (t + 1) / 10)
        arm(bild, hx + 2, 11)
        hand(bild, hx, 11)
        return True
    weg = False                                                      # Berliner ganz gegessen oder gefallen
    if t < 26:                                                       # zum Mund heben
        p = (t - 10) / 15
        q = p * p * (3 - 2 * p)
        bx, by, biss = round(platz + (AM_MUND - platz) * q), round(7 - p - 3 * math.sin(math.pi * p)), False
    elif t < 30:                                                     # Biss
        bx, by, biss = AM_MUND, 6, t >= 28
    elif t < 34:                                                     # zurück, Füllung zeigt sich
        bx, by, biss = AM_MUND - round((AM_MUND - ABSTAND) * (t - 29) / 4), 6, True
    elif not senf:
        if t < 46:
            bx, by, biss = ABSTAND, 6, True
        elif t < 52:                                                 # der Rest verschwindet im Mund
            bx, by, biss = ABSTAND + round((AM_MUND + 2 - ABSTAND) * (t - 45) / 6), 6, True
        else:
            weg = True
            bx, by = max(40, AM_MUND + 2 - 2 * (t - 51)), 6 + min(1, t - 52)
            if t >= 58:
                return False
    else:
        zittern = (t // 2) % 2 if t >= STOCKT - ZWEITER + 4 else 0
        if t < GRUEN - ZWEITER:
            bx, by, biss = ABSTAND, 6 + zittern, True
            if t >= 37:                                              # Senf tropft
                k = (t - 37) % 9
                bild.setze(bx + 5, by + 3 + k, SENF)
        else:                                                        # fällt aus der Hand
            k = t - (GRUEN - ZWEITER)
            if k < 7:
                berliner(bild, ABSTAND, 6 + round(0.45 * (k + 1) ** 2), fuell)
            weg = True
            bx, by = ABSTAND + min(4, k), 6 + min(1, k)
            if k >= 6:
                return False
    if weg:                                                          # leere Hand geht zurück
        arm(bild, bx + 3, min(by + 5, 11))
        hand(bild, bx + 1, by + 4)
        return False
    arm(bild, bx + 3, min(by + 5, 11))
    berliner(bild, bx, by, fuell if biss else None)
    hand(bild, bx + 1, by + 4)
    return False


def gesicht(f):
    """Ausdruck im Bild f: Hautfarbe, Augen, Mund und Zusätze."""
    z = dict(haut=HAUT, auge="links", mundart="lacheln")
    kau = "kau1" if (f // 3) % 2 else "kau2"
    for start, senf in ((ERSTER, False), (ZWEITER, True)):
        t = f - start
        if 20 <= t < 28:                                             # Mund geht auf
            z.update(mundart="offen")
        elif 28 <= t < 34 + (12 if not senf else 8):                 # kauen, schmeckt
            z.update(auge="froh", mundart=kau, wangen=True)
        if not senf and 46 <= t < 52:
            z.update(auge="links", mundart="offen", wangen=True)
        elif not senf and 52 <= t < 70:                              # volle Backen
            z.update(auge="froh", mundart=kau, wangen=True, dick=True)
    if 5 <= f < 7 or 82 <= f < 84:
        z.update(auge="zu")
    if STOCKT - 4 <= f < STOCKT:                                     # da stimmt was nicht
        z.update(auge="mitte", mundart="kau1", senf=True)
    elif STOCKT <= f < GRUEN:                                        # erstarrt
        z.update(auge="gross", mundart="o", senf=True, haut=GRUEN1 if f >= STOCKT + 6 else HAUT)
    elif GRUEN <= f < ERHOLT:                                        # das Gesicht verzieht sich
        z.update(haut=GRUEN2, auge="kneif", mundart="wellig" if f < GRUEN + 8 else "baeh",
                 zunge=2 + (f // 4) % 2, senf=f < GRUEN + 8)
    elif ERHOLT <= f < RAUS + 6:                                     # erschöpft, Farbe kehrt zurück
        z.update(haut=GRUEN1 if f < ERHOLT + 7 else HAUT, auge="matt", mundart="baeh", zunge=2)
    elif RAUS + 6 <= f < DA + 9:                                     # schaut dem Teller nach, misstrauisch
        z.update(auge="links" if f < REIN else ("gross" if f < DA else "links"), mundart="kau1")
    return z


def bilder():
    liste = []
    for f in range(255):
        bild = Bild(WAND)
        bild.rechteck(0, 0, SCHNUR_BIS, 1, SCHNUR)                   # Lampionkette über dem Teller
        for x, farbe in LAMPIONS:
            bild.rechteck(x, 1, 4, 2, farbe)
        # Kopf und Hemd
        schuetteln = (0, 1, 0, -1)[(f // 2) % 4] if GRUEN + 2 <= f < ERHOLT - 3 else 0
        bild.rechteck(KOPF_X - 2, 12, 17, 1, HEMD)
        bild.rechteck(KOPF_X - 3, 13, 19, 1, HEMD)
        z = gesicht(f)
        kopf(bild, KOPF_X + schuetteln, hut=-schuetteln, **z)
        if GRUEN + 6 <= f < ERHOLT:                                  # Tränen fliegen nach beiden Seiten
            for seite in (-1, 1):
                k = (f + (0 if seite < 0 else 4)) % 8
                bild.rechteck(KOPF_X + 6 + seite * (6 + round(k * 0.6)), 6 + round(k * k * 0.1), 1, 2, HELLBLAU)
        # Teller: fährt mit dem Rest hinaus und kommt voll wieder herein
        if f < RAUS:
            tx = 0
        elif f < REIN:
            tx = -min(34, 2 * (f - RAUS + 1))
        else:
            tx = -max(0, 34 - 2 * (f - REIN + 1))
        bild.rechteck(1 + tx, 13, 30, 1, TELLER)
        bild.setze(tx, 12, TELLER)
        bild.setze(31 + tx, 12, TELLER)
        voll = f >= REIN
        liegt = [True, voll or f < ZWEITER + 10, voll or f < ERSTER + 10]
        for x, da in zip(PLAETZE, liegt):
            if da:
                berliner(bild, x + tx, 7)
        essen(bild, f - ERSTER, PLAETZE[2], False)
        essen(bild, f - ZWEITER, PLAETZE[1], True)
        # Tisch zuletzt: der fallende Berliner verschwindet dahinter
        bild.rechteck(0, 14, 64, 1, TISCH_KANTE)
        bild.rechteck(0, 15, 64, 1, TISCH)
        bild.rechteck(5 + tx, 14, 22, 1, TELLER_FUSS)
        liste.append(bild)
    return liste
