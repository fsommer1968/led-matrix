"""Lebkuchenhaus bauen: Zwei Kinderhände stellen auf dem Küchentisch die beiden Wandhälften
zusammen, die Fuge wird mit dickem Zuckerguss geklebt, dann kommen die Dachplatten. Die rechte
rutscht ab, wird zurückgeschoben und mit Guss am First und unter der Kante gerettet. Danach
fallen bunte Bonbons aufs Dach, ein Schneedach aus Guss mit Tropfen wird gespritzt, im Fenster
geht ein Kerzchen an – zum Schluss heben die Hände das fertige Haus hoch und davon. 255 Bilder,
die Runde beginnt und endet mit dem leeren Tisch.

Sparsam gezeichnet (29.11.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum ist alles im Zweierraster gebaut (Dachstufen, Fuge,
Bonbons je zwei Spalten breit), Wand und Tisch sind einfarbig, es gibt keinen Schneefall.
Lebkuchen ist auf den LEDs nur als sehr dunkles Braun richtig (BRAUN/HELLBRAUN), darum steht es
vor einer helleren, blaugrauen Küchenwand; Blickfang sind der weiße Guss und die Bonbons.
"""
from basis import BRAUN, GELB, HAUT, HELLBRAUN, PINK, ROT, Bild, dimmen

NAME = "lebkuchenhaus_bauen"
TITEL = "Kinder bauen ein Lebkuchenhaus"
MODELL = "Opus 5.5 hoch"

WANDFARBE = (40, 52, 100)                      # Küchenwand, gedämpft, heller als der Lebkuchen
TISCH = (120, 0, 25)                           # Tischdecke
TISCHKANTE = (175, 20, 45)
LEBKUCHEN = BRAUN                              # Wände
DACHPLATTE = HELLBRAUN
GUSS = (250, 250, 255)
FENSTER = (0, 0, 0)
TUER = (12, 4, 0)
ARMEL_L = (230, 0, 40)                         # Kind links: roter Pulli
ARMEL_R = (0, 110, 255)                        # Kind rechts: blauer Pulli
TUETE = (110, 180, 255)                        # Spritztüte
KERZE = (255, 120, 0)
FLAMME = (255, 230, 90)
RAHMEN = (120, 130, 170)                       # Küchenfenster hinten links
NACHT = (0, 0, 30)
STERN = (255, 220, 120)
BONBONS = [(24, ROT, "l", 152), (28, GELB, "l", 160), (38, PINK, "r", 158), (34, (0, 220, 40), "r", 166)]

# Zeitplan (Bildnummern)
WAND_KOMMT, WAND_DA, WAND_LOS = 0, 22, 28
FUGE_VON, FUGE_BIS = 44, 60                    # Fuge spritzen
DACH_KOMMT, DACH_DA = 64, 84
RUTSCH_VON, RUTSCH_BIS = 94, 104               # rechte Platte rutscht ab
RETTEN_VON, RETTEN_BIS = 108, 116              # zurückschieben
FIRST_VON, KANTE_VON, KANTE_BIS = 114, 120, 134
SCHNEE_VON, SCHNEE_BIS = 180, 204
KERZE_AN = 206
HEBEN_GREIFT, HEBEN_VON, HEBEN_BIS = 226, 238, 252


def anteil(f, a, b):
    return 0.0 if f <= a else 1.0 if f >= b else (f - a) / (b - a)


def weich(t):
    return t * t * (3 - 2 * t)


def bahn(f, punkte):
    """Weg aus Stützpunkten (bild, x, y), weich dazwischen; außerhalb None."""
    if f < punkte[0][0] or f > punkte[-1][0]:
        return None
    for (f0, x0, y0), (f1, x1, y1) in zip(punkte, punkte[1:]):
        if f <= f1:
            t = weich(anteil(f, f0, f1))
            return round(x0 + (x1 - x0) * t), round(y0 + (y1 - y0) * t)
    return punkte[-1][1:]


def dach_oben(x):
    """Oberkante der Dachplatten: links 22–31, rechts 32–41, Stufen je zwei Spalten."""
    return 8 - (x - 22) // 2 if x < 32 else 8 - (41 - x) // 2


def wand_oben(x):
    return min(8, dach_oben(x) + 2)


# ── Hände ──────────────────────────────────────────────────────────
def hand_seite(bild, seite, x, y, armel, oy=0):
    """Hand 3×2 mit Arm von der Bildkante (links oder rechts)."""
    y += oy
    if seite == "l":
        bild.rechteck(0, y, max(0, x), 2, armel)
    else:
        bild.rechteck(x + 3, y, 64 - x - 3, 2, armel)
    bild.rechteck(x, y, 3, 2, HAUT)


def spritztuete(bild, tx, ty, armel):
    """Spritztüte mit Spitze bei (tx, ty), von oben gehalten (Arm senkrecht vom oberen Rand)."""
    bild.rechteck(tx - 1, 0, 3, max(0, ty - 4), armel)
    bild.rechteck(tx - 1, ty - 4, 3, 2, HAUT)
    bild.rechteck(tx - 1, ty - 2, 3, 1, TUETE)
    bild.setze(tx, ty - 1, TUETE)
    bild.setze(tx, ty, GUSS)


# ── Haus ───────────────────────────────────────────────────────────
def wandhaelfte(bild, seite, dx, oy, licht):
    xs = range(24, 32) if seite == "l" else range(32, 40)
    for x in xs:
        bild.rechteck(x + dx, wand_oben(x) + oy, 1, 14 - wand_oben(x), LEBKUCHEN)
    if seite == "l":                                               # Fenster mit Guss-Sturz und -Sims
        bild.rechteck(25 + dx, 8 + oy, 5, 1, GUSS)
        bild.rechteck(25 + dx, 12 + oy, 5, 1, GUSS)
        bild.rechteck(26 + dx, 9 + oy, 3, 3, dimmen(KERZE, licht * 0.55) if licht else FENSTER)
        if licht:
            bild.setze(27 + dx, 11 + oy, GUSS)                     # Kerzchen
            bild.setze(27 + dx, 10 + oy, dimmen(FLAMME, licht))
    else:                                                          # Tür mit Guss-Bogen
        bild.rechteck(35 + dx, 10 + oy, 3, 4, TUER)
        bild.rechteck(35 + dx, 9 + oy, 3, 1, GUSS)


def dachplatte(bild, seite, dx, dy, schnee_bis=-1):
    xs = range(22, 32) if seite == "l" else range(32, 42)
    for x in xs:
        y = dach_oben(x) + dy
        bild.setze(x + dx, y, GUSS if x < schnee_bis else DACHPLATTE)
        bild.setze(x + dx, y + 1, DACHPLATTE)


def kueche(bild):
    """Küchenfenster mit Nachthimmel und Stern links, roter Faltstern rechts an der Wand."""
    bild.rechteck(3, 1, 10, 8, RAHMEN)
    bild.rechteck(4, 2, 8, 6, NACHT)
    bild.rechteck(7, 2, 2, 6, RAHMEN)                              # Fensterkreuz, zwei Spalten
    bild.setze(5, 3, STERN)
    bild.rechteck(4, 7, 3, 1, (190, 200, 235))                     # Schnee auf dem Sims draußen
    bild.rechteck(9, 7, 3, 1, (190, 200, 235))
    bild.rechteck(55, 0, 1, 2, (150, 150, 170))                    # Faden
    bild.figur(53, 2, [".r.", "rrr", ".r."], {"r": (200, 0, 30)})


def bilder():
    liste = []
    for f in range(255):
        bild = Bild(WANDFARBE)
        kueche(bild)
        bild.rechteck(0, 14, 64, 1, TISCHKANTE)
        bild.rechteck(0, 15, 64, 1, TISCH)
        oy = -round(17 * anteil(f, HEBEN_VON, HEBEN_BIS) ** 1.6)   # zum Schluss hochgehoben

        # Wände: von links und rechts hereingetragen
        t = weich(anteil(f, WAND_KOMMT, WAND_DA))
        dl, dr = round(-34 * (1 - t)), round(34 * (1 - weich(anteil(f, WAND_KOMMT + 4, WAND_DA + 2))))
        licht = 0
        if f >= KERZE_AN:
            licht = min(1.0, (f - KERZE_AN + 1) / 4) * (0.75 if f % 5 == 2 else 1.0)
        wandhaelfte(bild, "l", dl, oy, licht)
        wandhaelfte(bild, "r", dr, oy, 0)
        if f < WAND_LOS + 8:
            weg = round(12 * weich(anteil(f, WAND_LOS, WAND_LOS + 8)))
            hand_seite(bild, "l", 21 + dl - weg, 10, ARMEL_L)
            hand_seite(bild, "r", 40 + dr + weg, 10, ARMEL_R)

        # Fuge mit dickem Guss (zwei Spalten)
        fuge = 6 + round(7 * anteil(f, FUGE_VON, FUGE_BIS)) if f >= FUGE_VON else None
        if fuge is not None:
            bild.rechteck(31, 6 + oy, 2, fuge - 5, GUSS)

        # Dachplatten
        t = weich(anteil(f, DACH_KOMMT + 4, DACH_DA))
        ldx, ldy = round(-24 * (1 - t)), round(-6 * (1 - t))
        t = weich(anteil(f, DACH_KOMMT, DACH_DA - 4))
        rdx, rdy = round(24 * (1 - t)), round(-6 * (1 - t))
        k = 3 * anteil(f, RUTSCH_VON, RUTSCH_BIS) ** 2 - 3 * weich(anteil(f, RETTEN_VON, RETTEN_BIS))
        k = round(k)
        if f >= RUTSCH_VON:
            rdx, rdy = 2 * k, k
        schnee = 22 + round(20 * anteil(f, SCHNEE_VON, SCHNEE_BIS)) if f >= SCHNEE_VON else -1
        if f >= DACH_KOMMT:
            dachplatte(bild, "l", ldx, ldy + oy, schnee)
            dachplatte(bild, "r", rdx, rdy + oy, schnee)
        if DACH_KOMMT <= f < DACH_DA + 8:
            weg = round(12 * weich(anteil(f, DACH_DA + 1, DACH_DA + 8)))
            hand_seite(bild, "l", 19 + ldx - weg, 7 + ldy, ARMEL_L)
            hand_seite(bild, "r", 42 + rdx + weg, 7 + rdy, ARMEL_R)

        # Rettung: rechte Hand schiebt die Platte zurück und hält sie fest
        if RUTSCH_BIS - 4 <= f < 148:
            if f < RETTEN_VON:
                hx = 42 + 6 + round(14 * (1 - anteil(f, RUTSCH_BIS - 4, RETTEN_VON)))
                hy = 10
            else:
                hx, hy = 42 + rdx, 7 + rdy
            hx += round(14 * weich(anteil(f, 140, 148)))
            hand_seite(bild, "r", hx, hy, ARMEL_R)

        # Guss am First und unter der rechten Dachkante
        if f >= FIRST_VON:
            breite = 2 + 2 * (f >= FIRST_VON + 3)
            bild.rechteck(32 - breite // 2, 3 + oy, breite, 1, GUSS)
        if f >= KANTE_VON:
            bis = 33 + round(7 * anteil(f, KANTE_VON, KANTE_BIS))
            for x in range(33, bis):
                bild.setze(x, dach_oben(x) + 2 + oy, GUSS)
        if f >= SCHNEE_VON + 6:                                    # Tropfen an den Traufen
            bild.setze(22, 10 + oy, GUSS)
        if f >= SCHNEE_BIS:
            bild.setze(41, 10 + oy, GUSS)
            if f >= SCHNEE_BIS + 4:
                bild.setze(41, 11 + oy, GUSS)

        # Bonbons: fallen aus der Hand aufs Dach
        for bx, farbe, seite, fall in BONBONS:
            ziel = dach_oben(bx) - 2
            if f >= fall:
                bild.rechteck(bx, min(ziel, 2 + (f - fall)) + oy, 2, 2, farbe)
        for seite, armel, punkte in (
                ("l", ARMEL_L, [(144, 16, -3), (150, 24, 0), (152, 24, 0), (158, 28, 0), (160, 28, 0),
                                (168, 22, -3)]),
                ("r", ARMEL_R, [(150, 46, -3), (156, 37, 0), (158, 37, 0), (164, 33, 0), (166, 33, 0),
                                (174, 42, -3)])):
            p = bahn(f, punkte)
            if p:
                bild.rechteck(p[0], p[1], 3, 2, HAUT)
                for bx, farbe, s, fall in BONBONS:                 # noch gehaltenes Bonbon
                    if s == seite and fall - 8 <= f < fall and abs(p[0] - bx) <= 6:
                        bild.rechteck(p[0] if seite == "l" else p[0] + 1, p[1] + 2, 2, 2, farbe)

        # Spritztüte: Fuge, Rettung am First, Schneedach
        for punkte, armel in (
                ([(36, 32, -6), (FUGE_VON, 32, 6), (FUGE_BIS, 32, 13), (68, 32, -6)], ARMEL_L),
                ([(106, 32, -6), (FIRST_VON, 32, 3), (KANTE_VON, 33, 4), (KANTE_BIS, 40, 9),
                  (142, 40, -6)], ARMEL_L),
                ([(172, 22, -6), (SCHNEE_VON, 22, 7)]
                 + [(SCHNEE_VON + (SCHNEE_BIS - SCHNEE_VON) * (x - 22) // 20, x, dach_oben(x) - 1)
                    for x in (26, 31, 32, 37, 41)] + [(212, 41, -6)], ARMEL_R)):
            if punkte[0][0] <= f <= punkte[-1][0]:
                if punkte[1][0] <= f <= punkte[-2][0] and len(punkte) >= 4:
                    p = lineare_bahn(f, punkte[1:-1])
                else:
                    p = bahn(f, punkte)
                spritztuete(bild, p[0], p[1], armel)

        # Zum Schluss: beide Hände greifen das Haus und heben es hoch
        if f >= HEBEN_GREIFT:
            weg = round(16 * (1 - weich(anteil(f, HEBEN_GREIFT, HEBEN_GREIFT + 10))))
            hand_seite(bild, "l", 21 - weg, 10, ARMEL_L, oy)
            hand_seite(bild, "r", 40 + weg, 10, ARMEL_R, oy)
        liste.append(bild)
    return liste


def lineare_bahn(f, punkte):
    """Gleichmäßiger Weg (zum Spritzen), ohne Abbremsen an den Stützpunkten."""
    for (f0, x0, y0), (f1, x1, y1) in zip(punkte, punkte[1:]):
        if f <= f1:
            t = anteil(f, f0, f1)
            return round(x0 + (x1 - x0) * t), round(y0 + (y1 - y0) * t)
    return punkte[-1][1:]
