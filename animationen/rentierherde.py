"""Rentierherde: Polarnacht über der Tundra. Unter dem Nordlicht zieht die Herde ohne Ende nach
rechts über den Schnee: vier Rentiere mit hellem Geweih, weißer Halsmähne und weißem Spiegel,
zwischen ihnen ein Kalb mit zwei kleinen Geweihspitzen, das doppelt so viele Schritte macht.
Mitten in der Herde gleitet der Hirte auf langen Skiern mit: blauer Kittel mit gelber Borte,
rote Mütze; er setzt den Stock vorn ein, zieht sich vorbei und stößt sich nach hinten ab.

Das Nordlicht ist ein Vorhang am oberen Rand (violett, grün, heller Saum). Meist glimmt er
ruhig; einmal je Runde hellt er auf und eine Woge läuft von rechts nach links der Herde
entgegen: Dort hängt der Vorhang tief herab und seine Falten wandern. Danach wird es wieder
still, und einmal fällt eine Sternschnuppe.

Die Runde schließt ohne Sprung: Der Zug läuft auf einer Rundbahn von BAHN Spalten (alle drei
Bilder ein Schritt, 255 Bilder = 85 Spalten); wer rechts hinaus ist, kommt links wieder herein,
gewechselt wird außerhalb des Bildes. Schritt und Stockschub dauern 17 Bilder (15-mal je Runde).

Sparsam gezeichnet (08.12.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum sind Himmel und Schnee waagerechte Streifen, und
alle großen Rentiere sind dieselbe Zeichnung im selben Schritt: Unter gleichem Himmel kostet
das zweite bis vierte fast nichts. Eine Welle über die ganze Breite wäre zu teuer (jede Spalte
eines Rentiers unter anderem Himmel zählt neu), deshalb die schmale, wandernde Woge; Sterne
gingen zwischen den hellen Geweihspitzen unter und fehlen.
Das Fell ist sehr dunkel (Braun leuchtet auf den LEDs orange) und steht vor dem hellen Schnee,
nur das Geweih ragt in den dunklen Himmel.
"""
import math

from basis import B, H, HAUT, NACHTBLAU, Bild, dimmen

NAME = "rentierherde"
TITEL = "Rentierherde im hohen Norden"
MODELL = "Fable xhigh"

RUNDE = 255
BAHN = 85                                      # Rundbahn in Spalten: alle drei Bilder ein Schritt
HORIZONT = 7                                   # erste Schneezeile
BODEN = 14                                     # Zeile der Hufe und der Skier

# Nordlicht: ein Vorhang am oberen Rand – oben violett, darunter grün, unten ein heller Saum
VIOLETT = (80, 0, 120)
GRUEN = (0, 110, 60)
BANDSAUM = (0, 170, 75)                        # Saum des ruhigen Bands
LICHTSAUM = (70, 255, 90)                      # Saum in der Woge
BAND = 2                                       # Zeile des Saums in Ruhe
WOGE_DAUER = 180                               # so viele Bilder läuft die Woge von rechts nach links durch
WOGE_BREIT = 30
WOGE_TIEF = 3.5
RUHE_HELL = 0.6                                # in der Ruhe glimmt das Band nur
SCHNUPPE = 214                                 # Bild, in dem die Sternschnuppe beginnt
STERN = (255, 240, 200)
KANTE = (150, 165, 205)                        # Horizont: heller Streifen
SCHNEE = (78, 90, 140)                         # große Fläche gedämpft

FELL = (58, 23, 2)
DUNKEL = (33, 11, 0)                           # Beine, Kopf, Skier, Stock
MAEHNE = (210, 210, 220)
GEWEIH = (205, 190, 150)
KITTEL = (0, 60, 255)
MUETZE = (255, 0, 0)
BORTE = (255, 210, 0)
FARBEN = {"a": GEWEIH, "f": FELL, "k": DUNKEL, "w": MAEHNE, "b": KITTEL, "r": MUETZE,
          "y": BORTE, "h": HAUT, "m": MUETZE, "p": DUNKEL, "s": DUNKEL}

# Rentier, Blick nach rechts, 12 breit: Geweih (3 Zeilen), Kopf tief getragen, Mähne, Spiegel
REN = ["....a..a..a.",
       ".....a.a.a..",
       "......aaa...",
       ".......akkk.",
       "wffffffwkkkk",
       "fffffffww...",
       "fffffffww...",
       ".ffffffww..."]
# Beine: gestreckt, gerade, gesammelt, gerade
REN_BEINE = [[".k.k..k.k...", "k..k..k..k..", "k..k..k..k.."],
             [".k.k..k.k...", ".k.k..k.k...", ".k.k..k.k..."],
             [".k.k..k.k...", ".k..kk..k...", ".k..kk..k..."],
             [".k.k..k.k...", ".k.k..k.k...", ".k.k..k.k..."]]

# Kalb, 9 breit, erst zwei Geweihspitzen; macht doppelt so viele Schritte
KALB = [".....a.a.",
        "......kk.",
        "wfffffkkk",
        "fffffww.."]
KALB_BEINE = [[".k...k...", ".k...k...", ".k...k..."],
              [".k...k...", "k.k.k.k..", "k.k.k.k.."]]

# Hirte auf Skiern, 13 breit: Kopf, dann je Haltung Kittel, Beine, Stock und Skier
KOPF = [".....rr......",
        "....rrrr.....",
        ".....hh......",
        ".....hh......"]
VOR = ["....bbbb.....",                        # Stock vorn eingesetzt, Beine im Schritt
       "....bbbbbm...",
       "....bbbb..p..",
       "....yyyy..p..",
       "....k..k...p.",
       "...k....k..p.",
       "..kk....kk.p.",
       "sssssssssssss"]
MITTE = ["....bbbb.....",                      # Stock senkrecht neben dem Körper, Beine zusammen
         "....bbbb.....",
         "....bbbbbm...",
         "....yyyy.p...",
         ".....kk..p...",
         ".....kk..p...",
         ".....kkk.p...",
         ".sssssssssss."]
HINTEN = ["....bbbb.....",                     # abgestoßen, Stock zeigt nach hinten, gleiten
          "...bbbbb.....",
          "..mbbbb......",
          ".p..yyyy.....",
          ".p...kk......",
          "p....kk......",
          "p....kkk.....",
          ".sssssssssss."]
HOLEN = ["....bbbb.....",                      # Stock angehoben nach vorn holen
         "....bbbbbm...",
         "....bbbb.p...",
         "....yyyy.p...",
         ".....kk......",
         ".....kk......",
         ".....kkk.....",
         ".sssssssssss."]
SCHUB = [VOR] * 4 + [MITTE] * 3 + [HINTEN] * 6 + [HOLEN] * 4          # 17 Bilder, 15-mal je Runde
GANG = [0] * 4 + [1] * 4 + [2] * 5 + [3] * 4                         # Schritt der Rentiere, ebenfalls 17 Bilder

# Zug von vorn nach hinten: Art, Abstand hinter dem Vordersten (linke Kante)
ZUG = [("ren", 0), ("ren", 15), ("kalb", 27), ("ren", 41), ("ren", 56), ("hirte", 71)]


def nordlicht(bild, f):
    """Der Vorhang liegt ruhig und gedämpft am oberen Rand. Einmal je Runde hellt er auf und eine
    Woge läuft von rechts nach links hindurch: Dort hängt der Vorhang tief herab, und in der Woge
    wandern die Falten weiter. Nur die Woge kostet Speicher (schmal halten)."""
    rand = min(f, WOGE_DAUER - f) if f < WOGE_DAUER else 0           # Abstand zu Anfang/Ende der Woge
    hell = RUHE_HELL + (1 - RUHE_HELL) * min(4, rand // 4) / 4       # in vier Stufen auf- und abblenden
    mitte = B - 1 + WOGE_BREIT / 2 - (B + WOGE_BREIT) * f / WOGE_DAUER
    for x in range(B):
        u = (x - mitte) / WOGE_BREIT
        e = BAND
        if f < WOGE_DAUER and abs(u) < 0.5:
            falten = 0.62 + 0.38 * math.sin(2 * math.pi * (2.2 * u + 2 * f / WOGE_DAUER))
            e += round(WOGE_TIEF * math.cos(math.pi * u) ** 1.5 * falten)
        e = max(1, min(5, e))
        bild.setze(x, 0, dimmen(VIOLETT, hell))
        bild.rechteck(x, 1, 1, e - 1, dimmen(GRUEN, hell))
        bild.setze(x, e, dimmen(LICHTSAUM if e > BAND else BANDSAUM, hell))


def sternschnuppe(bild, f):
    """Kurze Schnuppe in der ruhigen Zeit: flach von rechts oben nach links unten, acht Bilder."""
    t = f - SCHNUPPE
    if 0 <= t < 8:
        for k in range(3):
            if t >= k:
                bild.setze(44 - 2 * (t - k), 3 + (t - k) // 3, dimmen(STERN, 1 - k * 0.35))


def bilder():
    liste = []
    for f in range(RUNDE):
        bild = Bild(NACHTBLAU)
        sternschnuppe(bild, f)
        nordlicht(bild, f)
        bild.rechteck(0, HORIZONT, B, 1, KANTE)
        bild.rechteck(0, HORIZONT + 1, B, H - HORIZONT - 1, SCHNEE)
        g = f // 3                                                   # Weg des Zugs in Spalten
        for art, hinten in ZUG:
            x = (g - hinten) % BAHN - 13                             # −13 … 71: Umlauf außerhalb des Bildes
            if art == "ren":
                zeilen = REN + REN_BEINE[GANG[f % 17]]
            elif art == "kalb":
                zeilen = KALB + KALB_BEINE[GANG[f % 17] % 2]
            else:
                zeilen = KOPF + SCHUB[f % 17]
            bild.figur(x, BODEN + 1 - len(zeilen), zeilen, FARBEN)
        liste.append(bild)
    return liste
