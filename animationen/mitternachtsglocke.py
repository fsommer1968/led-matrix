"""Mitternachtsglocke: Silvesternacht am Kirchturm. Links der Turm über Eck gesehen – auf der hellen
Seite das große, dunkelblaue Zifferblatt mit goldenem Ring, auf der Schattenseite das Schallfenster
mit der goldenen Glocke. Der große Zeiger springt von zehn vor über fünf vor auf zwölf (der Ring
blitzt auf), dann schwingt die Glocke weit aus, der Klöppel pendelt, der Rand blitzt beim Anschlag.
Unten auf dem verschneiten Platz gehen ein Mann und eine Frau mit ausgestrecktem Arm aufeinander
zu, umarmen und wiegen sich; danach stehen sie Hand in Hand, links und rechts steigen drei Raketen
auf und platzen rot, türkis und golden, und beide winken hinauf. Zum Schluss schwingt die Glocke
aus, die zwei gehen an ihren Platz zurück, und der große Zeiger läuft im Zeitraffer einmal herum
bis zehn vor zwölf – 255 Bilder, die Runde geht ohne Sprung in sich über.

Sparsam gezeichnet: Die Matrix speichert nur 80 KB je Animation, jedes Bild wird einzeln und
spaltenweise komprimiert. Darum einfarbige Mauerflächen, ein Zifferblatt aus nur vier verschiedenen
Spalten, ein glatter Himmel mit einem Stern, zwei Figuren ohne Gesicht (die drei Spalten des
Rumpfs sind gleich), immer nur eine Rakete zur Zeit und je Rakete höchstens achtzehn Funken.
"""
import math

from basis import (GELB, GOLD, HAUT, HELLBLAU, HELLBRAUN, NACHTBLAU, PINK, ROT, TUERKIS, WEISS,
                   Bild, dimmen)

NAME = "mitternachtsglocke"
TITEL = "Mitternachtsglocke"
MODELL = "Fable xhigh"

WAND = (56, 54, 92)                            # helle Turmseite mit der Uhr (große Fläche, gedämpft)
SCHATTEN = (26, 25, 46)                        # Turmseite im Schatten mit dem Schallfenster
SIMS = (190, 200, 235)                         # Schnee auf dem Gesims
BODEN = (110, 120, 165)                        # Schnee auf dem Platz
FENSTER = (0, 0, 0)                            # Schallfenster, innen dunkel
BLATT = (0, 6, 58)                             # Zifferblatt
RING = (215, 140, 0)
KLOEPPEL = (200, 200, 225)
HOSE = (55, 55, 90)
STERN = (255, 240, 200)
STERNE = [(61, 1, 0, 40)]                                            # x, y, Phase, Periode

UX, UY = 7, 8                                  # Mitte der Uhr
# Kreis mit Halbmesser 6: je Abstand von der Mitte die halbe Höhe des Rings und des Blatts darin
# (nur vier verschiedene Spalten, zwei davon doppelt)
RAND = [(6, 5), (6, 5), (6, 5), (5, 4), (5, 4), (4, 2), (2, -1)]
# Spitze des großen Zeigers in zwölf Stellungen (0 = auf zwölf, im Uhrzeigersinn)
SPITZEN = [(0, -5), (2, -4), (4, -2), (5, 0), (4, 2), (2, 4), (0, 5), (-2, 4), (-4, 2), (-5, 0),
           (-4, -2), (-2, -4)]
FUENF_VOR, ZWOELF = 14, 40                     # Sprünge des großen Zeigers
ZEITRAFFER = 222                               # ab hier läuft er einmal herum bis zehn vor

GX, GY = 21, 3                                 # Aufhängung der Glocke (Joch)
LAEUTEN, STILL = 42, 216
GLOCKE = [1, 3, 3, 5, 5, 5, 7]                 # Breite der Glocke je Zeile, unten der Rand

# Das Paar: er (zehn Zeilen hoch) und sie (neun, langer Mantel, Bommel); Mütze und Jacke
ER, SIE = (GELB, ROT), (PINK, HELLBLAU)
ER_X, SIE_X = 35, 52                           # Plätze vor Mitternacht (linke Spalte der Figur)
MITTE = 42                                     # hier umarmen sie sich
GEHEN, UMARMEN, LOESEN, JUBELN, SENKEN, HEIM, STEHEN = 46, 60, 112, 116, 204, 208, 220
WIEGEN = [0, 0, 1, 1, 0, 0, -1, -1]

# Raketen: Start, Abschuss-x, Ziel, Farbe, Kern, Halbmesser
RAKETEN = [(106, 31, 35, 4, ROT, GELB, 5), (134, 61, 57, 4, TUERKIS, WEISS, 5),
           (160, 31, 46, 2, GOLD, PINK, 6)]
STEIGEN, FUNKELN = 12, 28


def zeiger(f):
    """Stellung des großen Zeigers (0–11) und ob er gerade gesprungen ist."""
    if f >= ZEITRAFFER:
        return min(10, (f - ZEITRAFFER) // 3 + 1), False
    if f >= ZWOELF:
        return 0, f < ZWOELF + 6
    if f >= FUENF_VOR:
        return 11, f < FUENF_VOR + 2
    return 10, False


def uhr(bild, f):
    k, sprung = zeiger(f)
    for dx in range(-6, 7):                                          # Ring und Blatt spaltenweise
        aussen, innen = RAND[abs(dx)]
        bild.rechteck(UX + dx, UY - aussen, 1, 2 * aussen + 1, WEISS if sprung else RING)
        if innen >= 0:
            bild.rechteck(UX + dx, UY - innen, 1, 2 * innen + 1, BLATT)
    bild.setze(UX, UY - 6, WEISS)                                    # Marke bei zwölf
    bild.linie(UX, UY - 1, UX, UY - 3, GOLD)                         # kleiner Zeiger steht auf zwölf
    dx, dy = SPITZEN[k]
    bild.linie(UX, UY, UX + dx, UY + dy, WEISS)
    bild.setze(UX, UY, GELB)


def schwung(f):
    """Ausschlag von Glocke und Klöppel (der Klöppel hinkt nach)."""
    if not LAEUTEN <= f < STILL:
        return 0.0, 0.0
    a = 2.4 * min(1.0, (f - LAEUTEN + 6) / 22, (STILL - f) / 22)
    phase = 2 * math.pi * (f - LAEUTEN) / 16
    return a * math.sin(phase), 1.2 * a * math.sin(phase - 0.9)


def turm(bild, f):
    bild.rechteck(0, 0, 15, 15, WAND)
    bild.rechteck(15, 0, 14, 15, SCHATTEN)
    bild.rechteck(0, 0, 29, 1, SIMS)
    for y in range(2, 14):                                           # Schallfenster mit Bogen
        halb = 4 if y == 2 else 5
        bild.rechteck(GX - halb, y, 2 * halb + 1, 1, FENSTER)
    bild.rechteck(GX - 4, GY, 9, 1, HELLBRAUN)                       # Joch
    s, sk = schwung(f)
    anschlag = LAEUTEN + 4 <= f < STILL - 16 and (f - LAEUTEN) % 8 in (4, 5)
    for i, breite in enumerate(GLOCKE, start=1):
        x = GX - breite // 2 + round(s * i / 7)
        farbe = WEISS if anschlag and i == 7 else GOLD
        bild.rechteck(x, GY + i, breite, 1, farbe)
    for i in (8, 9):
        bild.setze(GX + round(sk * i / 7), GY + i, KLOEPPEL)


def figur(bild, x, oben, kleid, mantel, schritt=0):
    """Figur ohne Arme: Rumpf in den Spalten x+1 bis x+3, Mütze ab Zeile oben, Füße in Zeile 14."""
    hut, jacke = kleid
    bild.rechteck(x + 1, oben, 3, 2, hut)
    bild.rechteck(x + 1, oben + 2, 3, 2, HAUT)
    bild.rechteck(x + 1, oben + 4, 3, mantel, jacke)
    bild.rechteck(x + 1, oben + 4 + mantel, 3, 11 - oben - mantel, HOSE)
    if schritt:                                                      # Schritt: Beine auseinander
        bild.rechteck(x + 2, 13 if mantel == 3 else 14, 1, 2, NACHTBLAU)
        bild.setze(x + 2, 15, BODEN)


def arm(bild, x, schulter, art, seite, farbe):
    """Arm in Spalte x: ab hängt, vor reicht zur Seite, hoch und schraeg winken."""
    if art == "ab":
        bild.rechteck(x, schulter, 1, 3, farbe)
    elif art == "vor":
        bild.rechteck(min(x, x + seite), schulter, 2, 1, farbe)
    elif art == "hoch":
        bild.rechteck(x, schulter - 3, 1, 4, farbe)
    elif art == "schraeg":
        bild.rechteck(x, schulter - 1, 1, 2, farbe)
        bild.rechteck(x + seite, schulter - 3, 1, 2, farbe)


def er(bild, x, schritt=0, links="ab", rechts="ab"):
    figur(bild, x, 5, ER, 3, schritt)
    arm(bild, x, 9, links, -1, ER[1])
    arm(bild, x + 4, 9, rechts, 1, ER[1])


def sie(bild, x, schritt=0, links="ab", rechts="ab"):
    figur(bild, x, 6, SIE, 4, schritt)
    bild.setze(x + 2, 5, WEISS)                                      # Bommel
    arm(bild, x, 10, links, -1, SIE[1])
    arm(bild, x + 4, 10, rechts, 1, SIE[1])


def paar(bild, f):
    if f < GEHEN or f >= STEHEN:
        er(bild, ER_X)
        sie(bild, SIE_X)
    elif f < UMARMEN:                                                # aufeinander zu, Arme offen
        d = (f - GEHEN) // 2 + 1
        er(bild, ER_X + d, f // 2 % 2, "", "vor")
        sie(bild, SIE_X - d, f // 2 % 2, "vor", "")
    elif f < LOESEN:                                                 # Umarmung, sie wiegen sich
        x = MITTE + WIEGEN[(f - UMARMEN) // 3 % 8]
        figur(bild, x, 5, ER, 3)
        sie(bild, x + 3, 0, "", "")
        bild.rechteck(x, 10, 7, 1, ER[1])                            # sein Arm um ihre Schulter
        bild.rechteck(x + 1, 11, 7, 1, SIE[1])                       # ihr Arm um seinen Rücken
    elif f < HEIM:                                                   # Hand in Hand, winken den Raketen
        winken = JUBELN <= f < SENKEN
        er(bild, MITTE - 1, 0, ("hoch", "schraeg")[f // 4 % 2] if winken else "ab")
        sie(bild, MITTE + 4, 0, "ab", ("schraeg", "hoch")[f // 4 % 2] if winken else "ab")
    else:                                                            # zurück an ihren Platz
        d = 5 - (f - HEIM) // 2
        er(bild, ER_X + d, f // 2 % 2)
        sie(bild, SIE_X - d, f // 2 % 2)


def rakete(bild, f, start, x0, zx, zy, farbe, kern, gross):
    t = f - start
    if 0 <= t < STEIGEN:                                             # steigt mit kurzem Schweif
        for k, hell in enumerate((1.0, 0.6, 0.3)):
            a = (t - k) / STEIGEN
            if a >= 0:
                bild.setze(x0 + (zx - x0) * a, 14 + (zy - 14) * a, dimmen(GELB if k == 0 else GOLD, hell))
        return
    t -= STEIGEN
    if not 0 <= t < FUNKELN:
        return
    if t < 2:                                                        # Blitz
        for dx, dy in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)):
            bild.setze(zx + dx, zy + dy, WEISS)
    r = gross * (1 - math.exp(-(t + 1) / 3.5))
    hell = 1.0 if t < 10 else 0.7 if t < 16 else 0.45 if t < 22 else 0.25
    for i in range(12):
        if t >= 20 and i % 3 == 0:
            continue
        w = math.radians(i * 30 + 15)
        bild.setze(zx + r * math.cos(w), zy + 0.8 * r * math.sin(w) + 0.006 * t * t, dimmen(farbe, hell))
    if 1 <= t < 12:                                                  # innerer Kranz
        for i in range(6):
            w = math.radians(i * 60)
            bild.setze(zx + 0.5 * r * math.cos(w), zy + 0.4 * r * math.sin(w),
                       dimmen(kern, 1.0 if t < 7 else 0.5))


def bilder():
    liste = []
    for f in range(255):
        bild = Bild(NACHTBLAU)
        for x, y, phase, periode in STERNE:
            bild.setze(x, y, dimmen(STERN, 1.0 if (f + phase) % periode < periode * 0.6 else 0.5))
        bild.rechteck(0, 15, 64, 1, BODEN)
        turm(bild, f)
        uhr(bild, f)
        for r in RAKETEN:
            rakete(bild, f, *r)
        paar(bild, f)
        liste.append(bild)
    return liste
