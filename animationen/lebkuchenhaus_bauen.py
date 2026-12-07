"""Lebkuchenhaus bauen: Auf dem Küchentisch schieben zwei Kinderhände die beiden Hälften der
Giebelwand zusammen, die Spritztüte klebt die Fuge mit weißem Zuckerguss. Dann werden die beiden
Dachplatten aufgelegt – die rechte rutscht den Giebel hinunter und lehnt schief am Haus. Eine Hand
schiebt sie wieder hinauf und hält sie fest, die Spritztüte setzt einen dicken Klecks auf den
First, der Guss läuft über beide Dachseiten und tropft an den Traufen: Das Dach hält. Zum Schluss
fallen bunte Süßigkeiten aufs Dach und an den Giebel, in den Fenstern geht Licht an, und das
fertige Haus wird zur Seite weggezogen. 255 Bilder, die Runde beginnt und endet mit dem leeren Tisch.

Sparsam gezeichnet (07.12.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum steht das Haus groß (26 Spalten, 14 Zeilen) vor einer
einfarbigen Küchenwand, Giebel und Dach steigen im Zweierraster (je zwei gleiche Spalten), Ärmel
sind einfarbige Balken. Lebkuchen ist auf den LEDs nur als sehr dunkles Braun richtig, darum ist
die Küchenwand ein gedämpftes Blau; Blickfang sind der weiße Guss und die Süßigkeiten.
"""
from basis import GELB, HAUT, HELLBLAU, HELLGRUEN, ORANGE, PINK, ROT, Bild

NAME = "lebkuchenhaus_bauen"
TITEL = "Kinder bauen ein Lebkuchenhaus"
MODELL = "Fable xhigh"

WAND = (12, 20, 60)                            # Küchenwand, gedämpft
TISCH = (105, 0, 20)                           # Tischdecke
TISCHKANTE = (170, 10, 40)
LEBKUCHEN = (50, 18, 0)                        # Giebelwand, sehr dunkel (sonst leuchtet es orange)
DACHPLATTE = (84, 30, 0)                       # Dach eine deutliche Stufe heller
TUER = (8, 2, 0)
FENSTER = (8, 2, 0)
KERZE = (255, 190, 40)                         # Licht im Fenster
KERZE2 = (255, 140, 0)
GUSS = (240, 244, 255)
TUETE = (110, 180, 255)                        # Spritztüte
ROTER_AERMEL = (235, 0, 40)                    # Kind links
GRUENER_AERMEL = (0, 170, 50)                  # Kind rechts
RAHMEN = (50, 60, 100)                          # Küchenfenster rechts: Winternacht mit Schnee im Rahmen
NACHT = (0, 0, 14)
FENSTERSCHNEE = (140, 150, 190)
STERN = (255, 240, 200)
KRANZGRUEN = (0, 110, 30)                      # Türkranz links an der Wand
SCHLEIFE = (220, 0, 30)
KRANZ = ["..ggg..", ".ggggg.", "gg...gg", "gg...gg", "gg...gg", ".ggrgg.", "..rrr.."]

# Alle Teile sind für die LINKE Haushälfte beschrieben (Spalten 19–31); die rechte ist das
# Spiegelbild (Spalte 63 − x). Die Mitte des Hauses liegt zwischen Spalte 31 und 32.

# Bild, ab dem die rechte Dachplatte rutscht → wie viele Spalten sie verrutscht ist
RUTSCH = [(98, 1), (104, 2), (108, 3), (110, 4), (112, 5), (113, 6), (114, 7), (115, 8), (116, 9), (117, 10)]
# Süßigkeiten: Start, linke Spalte, Zeile (oben), Höhe, Farbe, gespiegelt
SUESSES = [(184, 22, 3, 2, GELB, False), (190, 22, 3, 2, HELLBLAU, True),
           (196, 26, 1, 2, PINK, False), (201, 26, 1, 2, HELLGRUEN, True),
           (206, 31, 6, 2, ROT, False),
           (210, 27, 7, 1, ORANGE, False), (213, 27, 7, 1, HELLGRUEN, True)]
LICHT_AN = 222
WEG = 230                                      # ab hier wird das Haus nach rechts weggezogen


def lauf(f, a, b, von, nach):
    """Wert, der von Bild a bis Bild b gleichmäßig von `von` nach `nach` läuft."""
    if f <= a:
        return von
    if f >= b:
        return nach
    return round(von + (nach - von) * (f - a) / (b - a))


def setzen(bild, punkte, ox=0, oy=0, sp=False, hx=0):
    """Punkte der linken Hälfte, um (ox, oy) verschoben; sp spiegelt auf die rechte Seite,
    hx verschiebt danach das ganze Haus auf dem Tisch."""
    for x, y, farbe in punkte:
        x += ox
        bild.setze((63 - x if sp else x) + hx, y + oy, farbe)


def halbe_wand(fenster):
    """Halbe Giebelwand: unten fünf Zeilen Wand, darüber der Giebel in Zweierstufen; halbe Tür, Fenster."""
    p = [(x, y, LEBKUCHEN) for x in range(22, 32) for y in range(4 + (31 - x) // 2, 14)]
    p += [(x, y, TUER) for x in (30, 31) for y in range(10, 14)]
    p += [(x, y, fenster) for x in (24, 25, 26) for y in (10, 11)]
    return p


DACH = [(30 - 2 * k + d, 2 + k + r, DACHPLATTE) for k in range(6) for d in (0, 1) for r in (0, 1)]


def dachguss(klecks, stufen, tropfen):
    """Zuckerguss auf dem Dach: Klecks am First (1–2 Zeilen), dann Stufe für Stufe hinunter,
    zuletzt der Überhang an der Traufe mit dem Tropfen."""
    p = [(30 + d, 1 - r, GUSS) for d in (0, 1) for r in range(klecks)]
    p += [(30 - 2 * k + d, 1 + k, GUSS) for k in range(1, stufen + 1) for d in (0, 1)]
    p += [(19, 6 + t, GUSS) for t in range(tropfen)]
    return p


def arm(x, y, aermel):
    """Arm von der Bildkante: Hand (2×2) endet an Spalte x, davor der Ärmel als Balken."""
    p = [(x - d, y + r, HAUT) for d in (0, 1) for r in (0, 1)]
    p += [(xx, y + r, aermel) for xx in range(-70, x - 1) for r in (0, 1)]
    return p


def tuete_senkrecht(t):
    """Spritztüte von oben, die Spitze sitzt in Zeile t über der Fuge (Spalten 31/32)."""
    p = [(x, t, GUSS) for x in (31, 32)] + [(x, t - 1, TUETE) for x in (31, 32)]
    p += [(x, y, TUETE) for x in range(30, 34) for y in (t - 3, t - 2)]
    p += [(x, t - 4, TUETE) for x in range(29, 35)]
    p += [(x, y, HAUT) for x in range(30, 34) for y in (t - 6, t - 5)]
    p += [(x, y, ROTER_AERMEL) for x in range(30, 34) for y in range(t - 24, t - 6)]
    return p


def tuete_waagrecht():
    """Spritztüte von links, die Spitze zeigt bei (29, 1) auf den First."""
    p = [(29, 1, GUSS), (28, 1, TUETE)] + [(x, y, TUETE) for x in range(24, 28) for y in range(3)]
    p += [(x, y, HAUT) for x in (22, 23) for y in range(3)]
    p += [(x, y, ROTER_AERMEL) for x in range(-40, 22) for y in (0, 1)]
    return p


def kueche(bild):
    """Ruhiger Hintergrund: Kranz mit roter Schleife links, Fenster zur Winternacht rechts, Tischdecke."""
    bild.figur(4, 1, KRANZ, {"g": KRANZGRUEN, "r": SCHLEIFE})
    bild.rechteck(51, 1, 11, 9, RAHMEN)
    for x0 in (52, 57):
        bild.rechteck(x0, 2, 4, 6, NACHT)
        bild.rechteck(x0, 8, 4, 1, FENSTERSCHNEE)
    bild.setze(52, 7, FENSTERSCHNEE)
    bild.setze(60, 7, FENSTERSCHNEE)
    bild.setze(54, 3, STERN)
    bild.setze(58, 5, STERN)
    bild.rechteck(0, 14, 64, 1, TISCHKANTE)
    bild.rechteck(0, 15, 64, 1, TISCH)


def bilder():
    liste = []
    for f in range(255):
        bild = Bild(WAND)
        kueche(bild)
        hx = 2 * (f - WEG) if f > WEG else 0                         # Haus wird weggezogen
        fenster = FENSTER if f < LICHT_AN else (KERZE if (f // 4) % 2 else KERZE2)

        # ── Wände: zwei Hälften werden zusammengeschoben ──
        links, rechts = lauf(f, 3, 20, -32, 0), lauf(f, 7, 24, -32, 0)
        if f >= 3:
            setzen(bild, halbe_wand(fenster), ox=links, hx=hx)
        if f >= 7:
            setzen(bild, halbe_wand(fenster), ox=rechts, sp=True, hx=hx)
        if f >= 28:                                                  # Fuge aus Zuckerguss, wächst nach unten
            unten = min(9, 4 + (f - 28) // 2)
            setzen(bild, [(x, y, GUSS) for x in (31, 32) for y in range(4, unten + 1)], hx=hx)

        # ── Dachplatten ──
        if f >= 46:
            setzen(bild, DACH, ox=lauf(f, 46, 62, -28, 0), oy=lauf(f, 62, 66, -2, 0), hx=hx)
        dx = 0                                                       # rechte Platte: so weit verrutscht
        if f >= 62:
            if f < 98:
                ox, oy = lauf(f, 62, 78, -28, 0), lauf(f, 78, 82, -2, 0)
            else:
                dx = max(s for start, s in RUTSCH if f >= start) if f < 131 else lauf(f, 131, 147, 10, 0)
                ox, oy = -dx, dx // 2
            setzen(bild, DACH, ox=ox, oy=oy, sp=True, hx=hx)

        # ── Zuckerguss rettet das Dach ──
        if f >= 151:
            guss = dachguss(1 if f < 153 else 2, max(0, min(5, (f - 153) // 2)),
                            0 if f < 165 else 1 if f < 167 else 2 if f < 170 else 3)
            setzen(bild, guss, hx=hx)
            setzen(bild, guss, sp=True, hx=hx)

        # ── Süßigkeiten fallen von oben an ihren Platz ──
        for start, x, ziel, hoch, farbe, sp in SUESSES:
            if f >= start:
                y = min(ziel, -2 + (f - start))
                setzen(bild, [(x + d, y + r, farbe) for d in (0, 1) for r in range(hoch)], sp=sp, hx=hx)

        # ── Spritztüte ──
        if 24 <= f < 46:
            t = lauf(f, 24, 28, -2, 4) if f < 28 else 4 + (f - 28) // 2 if f < 40 else 9 - 3 * (f - 39)
            setzen(bild, tuete_senkrecht(t))
        if 142 <= f < 175:
            setzen(bild, tuete_waagrecht(), ox=lauf(f, 142, 150, -30, 0) if f < 160 else lauf(f, 166, 174, 0, -30))

        # ── Arme ──
        if 3 <= f < 51:                                              # schieben die Wandhälften
            setzen(bild, arm(21 + links if f < 41 else lauf(f, 41, 50, 21, -2), 10, ROTER_AERMEL))
        if 7 <= f < 53:
            setzen(bild, arm(21 + rechts if f < 43 else lauf(f, 43, 52, 21, -2), 10, GRUENER_AERMEL), sp=True)
        if 46 <= f < 76:                                             # legen die Dachplatten auf
            setzen(bild, arm(19 + lauf(f, 46, 62, -28, 0) if f < 67 else lauf(f, 67, 75, 19, -2),
                             7 + lauf(f, 62, 66, -2, 0), ROTER_AERMEL))
        if 62 <= f < 92:
            setzen(bild, arm(19 + lauf(f, 62, 78, -28, 0) if f < 83 else lauf(f, 83, 91, 19, -2),
                             7 + lauf(f, 78, 82, -2, 0), GRUENER_AERMEL), sp=True)
        if 122 <= f < 183:                                           # schiebt die Platte zurück und hält sie
            x = lauf(f, 122, 130, -2, 9) if f < 131 else 19 - dx if f < 172 else lauf(f, 172, 182, 19, -2)
            setzen(bild, arm(x, 7 + dx // 2, GRUENER_AERMEL), sp=True)
        if f >= 222:                                                 # zieht das fertige Haus weg
            setzen(bild, arm(lauf(f, 222, 230, -2, 21), 10, GRUENER_AERMEL), sp=True, hx=hx)
        liste.append(bild)
    return liste
