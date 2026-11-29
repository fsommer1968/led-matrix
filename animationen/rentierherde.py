"""Rentierherde: Unter einem ruhigen Nordlicht zieht eine Herde von sechs Rentieren im Gänsemarsch
von links nach rechts über die weite, verschneite Tundra, ein Kalb ohne Geweih mitten darin.
Hinterher gleitet der Hirte in blau-roter Tracht auf Skiern und stößt sich mit dem Stock ab,
sein Hund läuft nebenher, mal vor, mal zurück – 255 Bilder, die Runde schließt ohne Sprung
(der Zug läuft auf einer Bahn von BAHN Spalten genau einmal herum).

Das Fell ist sehr dunkel (Braun leuchtet auf den LEDs orange) und steht vor dem hellen Schnee,
nur Hals und Schwanz sind hell; das Geweih ragt in den Nachthimmel.

Sparsam gezeichnet (29.11.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum ist das Nordlicht nur Hintergrund: zwei breite
Bänder aus Blöcken von RASTER gleichen Spalten in wenigen klaren Farben, die sich langsam
heben und senken (eine Welle je Runde); Schnee und Horizont sind waagerechte Streifen, drei Sterne.
"""
import math

from basis import B, HAUT, NACHTBLAU, Bild, dimmen

NAME = "rentierherde"
TITEL = "Rentierherde im hohen Norden"
MODELL = "Opus 5.5 hoch"

RUNDE = 255
BAHN = 144                                     # Länge der Bahn: in einer Runde genau einmal herum
VERSATZ = 40                                   # Bahnstelle 0 liegt 40 Spalten links vom Bild
RASTER = 8                                     # Breite eines Nordlicht-Blocks in Spalten

STERN = (255, 240, 200)
STERNE = [(3, 1, 0, 51), (30, 0, 20, 85), (57, 2, 40, 51)]          # x, y, Phase, Periode (teilt 255)
GRUENLICHT = (20, 150, 70)                     # Nordlicht gedämpft: nur Hintergrund
TUERKISLICHT = (0, 100, 110)
VIOLETT = (90, 20, 130)
HORIZONT = 8                                   # ferner Rand der Ebene
KANTE = (170, 182, 225)
SCHNEE = (100, 112, 160)                       # weite Ebene, hell, aber gedämpft (große Fläche)
VORN = (118, 130, 180)                         # vorn etwas heller

FELL = (40, 15, 2)                             # sehr dunkel (Helligkeitsstufe 5): auf den LEDs Dunkelbraun
LAUF = (24, 9, 1)
HALS = (150, 145, 135)                         # helle Halsmähne und Schwanz
GEWEIH = (175, 155, 120)

TRACHT = (0, 60, 255)                          # Hirte: blaue Kofte mit rotem Saum
SAUM = (255, 0, 0)
GELB = (255, 200, 0)
HOSE = (20, 20, 60)
SKI = (49, 19, 0)
STOCK = (130, 130, 150)
SPUR = (88, 98, 145)

HUND = (22, 22, 30)                            # schwarzer Hütehund mit weißer Brust
HUND_HELL = (170, 170, 185)

# Rentier (Blick nach rechts), Füße in der untersten Zeile. g Geweih, k Kopf, f Fell, w Hals, l Lauf
RENTIER = [["...g.g...", "....g.g..", ".....gg..", "......kkk", "wfffffk..", ".fffffw..", ".l...l...", "l.l.l.l.."],
           ["...g.g...", "....g.g..", ".....gg..", "......kkk", "wfffffk..", ".fffffw..", ".l...l...", ".l...l..."]]
KALB = [[".....kk", "wffffk.", ".ffffw.", ".l..l..", "l.l.l.l"],
        [".....kk", "wffffk.", ".ffffw.", ".l..l..", ".l..l.."]]
RENTIER_FARBEN = {"g": GEWEIH, "k": FELL, "f": FELL, "w": HALS, "l": LAUF}

# Hirte auf Skiern (Blick nach rechts): r Mütze/Saum, b Tracht, h Gesicht, y Gürtel, d Hose, s Ski
HIRTE = [["..r....", ".rbb...", "..hh...", "..bbb..", ".bbbb..", "..yyy..", "..rrr..", "..d.d..", "sssssss."],
         ["..r....", ".rbb...", "..hh...", "..bbb..", "..bbbb.", "..yyy..", "..rrr..", "..dd...", ".sssssss"]]
HIRTE_FARBEN = {"r": SAUM, "b": TRACHT, "h": HAUT, "y": GELB, "d": HOSE, "s": SKI}

# Hund (Blick nach rechts): d Fell, w Schwanzspitze und Brust; läuft vorn vor der Herde
HUND_LAUF = [[".....d.", "w...ddd", ".ddddw.", "d....d."], [".....d.", "w...ddd", ".ddddw.", "..d.d.."]]
HUND_FARBEN = {"d": HUND, "w": HUND_HELL}

# Zug: Bahnabstand hinter dem Leittier; (Abstand, Kalb?)
HERDE = [(0, False), (10, False), (20, False), (28, True), (37, False), (47, False)]
HIRTE_AB = 61


def bahn_x(f, abstand):
    """Bildspalte eines Zugmitglieds: alle laufen gleich schnell und genau einmal um die Bahn."""
    s = (f * BAHN / RUNDE - abstand) % BAHN
    return round(s) - VERSATZ, s


def nordlicht(bild, f):
    """Zwei breite Bänder aus Blöcken mit dunklem Himmel dazwischen: unten ein grünes, das sich
    langsam hebt und senkt, oben ein schwaches türkis-violettes, das stellenweise verlischt."""
    w = 2 * math.pi * f / RUNDE
    for g in range(B // RASTER):
        x0 = g * RASTER
        unten = 4 + round(math.sin(g * 0.7 - w))
        hell = math.sin(g * 0.5 + w + 1.0) > -0.3
        bild.rechteck(x0, unten, RASTER, 1, GRUENLICHT if hell else dimmen(GRUENLICHT, 0.6))
        bild.rechteck(x0, unten - 1, RASTER, 1, dimmen(GRUENLICHT, 0.55 if hell else 0.35))
    for g in range(B // (2 * RASTER)):                               # oberes Band doppelt so grob
        x0 = g * 2 * RASTER
        oben = round(0.5 + 0.6 * math.sin(g * 1.8 + w + 1.0))
        if math.sin(g * 1.2 + w) > -0.4:
            bild.rechteck(x0, oben, 2 * RASTER, 1, TUERKISLICHT)
            bild.rechteck(x0, oben - 1, 2 * RASTER, 1, VIOLETT)


def sterne(bild, f):
    for x, y, phase, periode in STERNE:
        if bild.hole(x, y) == NACHTBLAU:
            bild.setze(x, y, dimmen(STERN, 1.0 if (f + phase) % periode < periode * 0.6 else 0.5))


def bilder():
    liste = []
    for f in range(RUNDE):
        bild = Bild(NACHTBLAU)
        nordlicht(bild, f)
        sterne(bild, f)
        bild.rechteck(0, HORIZONT, B, 1, KANTE)
        bild.rechteck(0, HORIZONT + 1, B, 4, SCHNEE)
        bild.rechteck(0, 13, B, 3, VORN)                             # vorn läuft der Hund
        for abstand, kalb in HERDE:                                  # Herde im Gänsemarsch
            x, s = bahn_x(f, abstand)
            schritt = int(s) // 2 % 2
            if kalb:
                bild.figur(x + 1, 8, KALB[schritt], RENTIER_FARBEN)
            else:
                bild.figur(x, 5, RENTIER[schritt], RENTIER_FARBEN)
        x, s = bahn_x(f, HIRTE_AB)                                   # Hirte auf Skiern mit Stock
        takt = int(s) // 4 % 2
        for k in range(1, 8):                                        # kurze Skispur
            bild.setze(x - k, 12, SPUR)
        bild.figur(x, 4, HIRTE[takt], HIRTE_FARBEN)
        if takt:                                                     # stößt sich ab: Stock nach hinten
            bild.linie(x + 1, 8, x - 2, 12, STOCK)
        else:                                                        # setzt den Stock vorn ein
            bild.linie(x + 5, 8, x + 6, 12, STOCK)
        # Hund läuft nebenher, mal vor, mal zurück (drei Pendel je Runde)
        w = 2 * math.pi * f / RUNDE
        pendel = 20 * math.sin(3 * w)
        x, s = bahn_x(f, 33 - pendel)
        rueckwaerts = math.cos(3 * w) * 20 * 3 * 2 * math.pi / RUNDE + BAHN / RUNDE < 0
        bild.figur(x, 12, HUND_LAUF[f // 2 % 2], HUND_FARBEN, spiegeln=rueckwaerts)
        liste.append(bild)
    return liste
