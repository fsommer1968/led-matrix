"""Auerhahnbalz im Morgenrot: Am rechten Rand steht eine Kiefer, ihr langer verschneiter Ast reicht
weit ins Bild, dahinter dämmert der Morgen in deutlichen Stufen von Nachtblau über Violett zum
Morgenrot. Auf dem Ast sitzt ein Auerhahn (schwarzgrau, grün schimmernde Brust, rote Rose über dem
Auge). Er reckt den Hals, stellt den Schwanz zum großen Fächer mit weißen Flecken auf, die Rose
schwillt, und er balzt: knappt mit dem Schnabel (kleine Atemwölkchen in der kalten Luft), macht den
Hauptschlag, wetzt mit offenem Schnabel und zitterndem Fächer, trippelt auf dem Ast vor und zurück,
macht einen Flattersprung (der Ast wippt, Schnee rieselt) und balzt weiter; zum Schluss legt er den
Fächer wieder zusammen. Unten im Schnee pickt eine braun gesprenkelte Henne, schaut zu, kommt ein
paar Schritte näher, hüpft bei seiner Landung vor Schreck, wendet sich dann ab und geht an ihren
Platz zurück. Anfang und Ende zeigen dasselbe Bild – 255 Bilder.

Sparsam gezeichnet (28.11.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum Himmel in waagerechten Streifen (gleiche Spalten), Ast
und Boden waagerecht, keine Sterne, kein Schneefall – nur ein paar Krümel nach dem Sprung; der
Hahn blockig mit möglichst gleichen Nachbarspalten, der Fächer aus Spaltenpaaren. Das dunkle
Gefieder steht vor dem helleren Morgenhimmel, die sehr dunkel gehaltene braune Henne vor dem
Morgenrot (Braun leuchtet auf den LEDs sonst orange).
"""
import math

from basis import B, BRAUN, HELLBRAUN, Bild, dimmen

NAME = "auerhahn"
TITEL = "Auerhahnbalz im Morgenrot"
MODELL = "Opus 5.5 hoch"

# Morgenhimmel: je Zeile eine Farbe, in deutlichen Stufen; unten Morgenrot
HIMMEL = ([(22, 30, 92)] * 3 + [(48, 46, 120)] * 3 + [(84, 62, 136)] * 3
          + [(130, 72, 112)] * 3 + [(170, 88, 96)] * 2)
KANTE = (215, 225, 250)                        # Schneedecke oben
BODEN = (120, 132, 180)                        # darunter gedämpft
AST_SCHNEE = (170, 182, 228)
HOLZ = HELLBRAUN                               # Kiefernrinde, sehr dunkel (auf den LEDs Holzbraun)
KRUEMEL = (235, 240, 255)
HAUCH = (150, 160, 200)                        # Atemwölkchen

# Auerhahn: k schwarzgrau, g grüne Brust, G Schimmer, r Rose, b Schnabel, w Flügel, s weißer
# Schulterfleck, f Füße; F Schwanzfedern (noch dunkler), W weiße Flecken im Fächer
HAHN = {"k": (46, 46, 56), "g": (0, 120, 70), "G": (0, 190, 120), "r": (255, 0, 0), "b": (215, 210, 170),
        "w": (72, 66, 70), "s": (200, 205, 215), "f": (110, 110, 122), "F": (22, 22, 30),
        "W": (225, 230, 240)}
# Henne: h Braun, d dunkle Bänderung, s helle Sprenkel, k Schnabel, f Füße
HENNE = {"h": HELLBRAUN, "d": BRAUN, "s": (125, 116, 104), "k": (160, 150, 120), "f": (95, 90, 90)}

AST_Y = 11                                     # Schnee auf dem Ast, Holz in Zeile 12
AST_VON, STAMM_X = 24, 60                      # Astspitze, Stamm am rechten Rand
BODEN_Y = 14                                   # Schneedecke ab Zeile 14
HAHN_X = 32                                    # linke Spalte des Hahns (Schnabel)
HAHN_Y = AST_Y - 10                            # oberste Zeile des Hahns
HENNE_X = 6                                    # Stammplatz der Henne

# Hahn (Blick nach links), 10 Zeilen, Füße in Zeile AST_Y - 1. Blockig gezeichnet: Nachbarspalten
# möglichst gleich (spart Speicher), der Fächer aus Spaltenpaaren
RUHE = [".............",
        ".............",
        ".rk..........",
        "bkk..........",
        ".gkkkkkkk....",
        ".ggkkkkkkkk..",
        "..gswwwwkkk..",
        "...kwwwwkk...",
        "....kkkkk....",
        ".....f..f...."]
BALZ = [".rr..........",                        # Hals gereckt, Kopf hoch, Rose geschwollen
        "bkk..........",
        ".kk..........",
        "kkg..........",
        ".ggkkkkkk....",
        ".ggkkkkkkkk..",
        "..gswwwwwkk..",
        "...wwwwwwk...",
        "...wwwwww....",
        "...w..f..f..."]
OFFEN = {(0, 0): "b", (0, 1): ".", (0, 2): "b"}    # Schnabel offen: (Spalte, Zeile) → Zeichen
# Schwanz: F Federn, W weiße Flecken; angelegt, halb aufgestellt, Fächer (zweimal: er zittert)
SCHWANZ_ZU = ["", "", "", "", "",
              "...........FF",
              "...........FFF",
              "..........FFF."]
SCHWANZ_HALB = ["",
                ".............FF",
                "............FFFF",
                "..........FFWWFF",
                ".........FFFFFF.",
                "..........WW...."]
FAECHER_1 = ["......FF..FF....",
             "....FFFFFFFFFF..",
             "....FFWWFFFFWWFF",
             "..FFFFFFFFFFFFFF",
             "..FFWWFFWWFFFFFF",
             "..........FFFF..",
             "..........WW...."]
FAECHER_2 = ["....FF..FF..FF..",
             "....FFFFFFFFFFFF",
             "....FFFFWWFFFFFF",
             "..FFFFFFFFFFWWFF",
             "..FFFFWWFFFFFFFF",
             "..........FFFF..",
             "..........WW...."]
# Flattersprung: Kopf eingezogen, die Flügel schlagen (oben / unten hängend wie in BALZ)
SPRUNG_FIGUR = ["", "", ".rr", "bkk"] + BALZ[4:]
FLUEGEL_HOCH = [(3, 3, 5), (4, 2, 5), (5, 1, 4), (6, 0, 3), (7, -1, 2), (8, -1, 1)]   # Spalte, oben, unten

# Henne (Blick nach rechts), Füße in Zeile BODEN_Y - 1
STEHT = ["......hh.",
         "......hhk",
         "d....hh..",
         "hh..hhhh.",
         "hhhshhshh",
         ".hhhhhhh.",
         "..hhhhh..",
         "...f..f.."]
GEHT = STEHT[:-1] + ["..f...f.."]
PICKT = [".........",
         ".........",
         "d........",
         "hh.......",
         "hhhshhhh.",
         ".hshhhhhh",
         "..hhhhhhh",
         "...f..f.k"]

# Ablauf (Bildnummern)
AUF, BALZ_AB = 18, 40                          # Fächer stellt sich auf
SPRUNG, LANDET = 148, 162                      # Flattersprung
ZU, ZU_ENDE = 214, 234                         # Fächer legt sich zusammen
ZYKLUS = 36                                    # ein Balzgesang: Knappen, Hauptschlag, Wetzen


def himmel(bild):
    for y, farbe in enumerate(HIMMEL):
        bild.rechteck(0, y, B, 1, farbe)


def hahn(bild, x0, y0, figur, schwanz, schnabel_auf=False, schimmer=0, fluegel=None):
    """Hahn mit oberer linker Ecke (x0, y0): erst der Schwanz, davor der Körper; fluegel = Liste
    (Spalte, oben, unten) für den Flattersprung."""
    bild.figur(x0, y0, schwanz, HAHN)
    zeilen = [list(z) for z in figur]
    if schnabel_auf:
        for (sx, sy), z in OFFEN.items():
            zeilen[sy][sx] = z
    if schimmer:                                                     # Lichtschimmer auf der Brust
        for sy in range(len(zeilen)):
            for sx in range(len(zeilen[sy])):
                if zeilen[sy][sx] == "g" and sy == 3 + schimmer % 4:
                    zeilen[sy][sx] = "G"
    bild.figur(x0, y0, ["".join(z) for z in zeilen], HAHN)
    if fluegel:
        for sx, oben, unten in fluegel:
            bild.rechteck(x0 + sx, y0 + oben, 1, unten - oben + 1, HAHN["w"])
        bild.setze(x0 + fluegel[0][0], y0 + fluegel[0][1], HAHN["s"])


def baum(bild, wippt=0):
    """Kiefer am rechten Rand (Schnee an der Wetterseite), langer verschneiter Ast nach links."""
    bild.rechteck(STAMM_X, 0, 1, BODEN_Y, AST_SCHNEE)
    bild.rechteck(STAMM_X + 1, 0, B - STAMM_X - 1, BODEN_Y, HOLZ)
    bild.rechteck(30, AST_Y, STAMM_X - 30, 1, AST_SCHNEE)            # Ast, die Spitze wippt
    bild.rechteck(30, AST_Y + 1, STAMM_X - 30, 1, HOLZ)
    bild.rechteck(AST_VON, AST_Y + wippt, 30 - AST_VON, 1, AST_SCHNEE)
    bild.rechteck(AST_VON, AST_Y + 1 + wippt, 30 - AST_VON, 1, HOLZ)


def henne(bild, f):
    """Henne: pickt, schaut zu, kommt näher, wendet sich ab und geht zurück."""
    links, hoch = False, 0
    if f < 40:                                                       # pickt im Schnee
        x, figur = HENNE_X, PICKT if 4 <= f < 36 and f % 10 >= 6 else STEHT
    elif f < 132:                                                    # schaut zu
        x, figur = HENNE_X, STEHT
    elif f < 148:                                                    # kommt vier Schritte näher
        t = f - 132
        x, figur = HENNE_X + t // 4, GEHT if t % 4 < 2 else STEHT
    elif f < 200:                                                    # staunt über den Sprung
        x, figur = HENNE_X + 4, STEHT
        if LANDET <= f < LANDET + 3:                                 # hüpft vor Schreck
            hoch = 1
    elif f < 244:                                                    # wendet sich ab und geht zurück
        t = f - 200
        links = True
        x = HENNE_X + 4 - max(0, min(4, (t - 8) // 6))
        figur = GEHT if 8 <= t < 32 and (t // 3) % 2 else STEHT
    else:
        x, figur = HENNE_X, STEHT
    bild.figur(x, BODEN_Y - len(figur) - hoch, figur, HENNE, spiegeln=links)


def bilder():
    liste = []
    for f in range(255):
        bild = Bild()
        himmel(bild)
        wippt = 1 if 0 <= f - LANDET < 4 or 7 <= f - LANDET < 9 else 0
        baum(bild, wippt)
        bild.rechteck(0, BODEN_Y, B, 1, KANTE)
        bild.rechteck(0, BODEN_Y + 1, B, 1, BODEN)

        # Hahn
        if f < AUF or f >= ZU_ENDE:                                  # sitzt ruhig
            hahn(bild, HAHN_X, HAHN_Y, RUHE, SCHWANZ_ZU)
        elif f < BALZ_AB or f >= ZU:                                 # Fächer auf- bzw. zuklappen
            t = f - AUF if f < BALZ_AB else ZU_ENDE - 1 - f
            stufe = min(3, t * 4 // (BALZ_AB - AUF))
            figur = BALZ if stufe >= 2 else RUHE
            schwanz = [SCHWANZ_ZU, SCHWANZ_HALB, SCHWANZ_HALB, FAECHER_1][stufe]
            hahn(bild, HAHN_X, HAHN_Y, figur, schwanz)
        elif SPRUNG <= f < LANDET:                                   # Flattersprung
            t = (f - SPRUNG) / (LANDET - SPRUNG)
            hoch = round(3 * math.sin(math.pi * t))
            fl = FLUEGEL_HOCH if (f // 2) % 2 == 0 and hoch else None
            hahn(bild, HAHN_X, HAHN_Y - hoch, SPRUNG_FIGUR, FAECHER_1, fluegel=fl)
        else:                                                        # Balz
            u = (f - BALZ_AB) % ZYKLUS if f < SPRUNG else (f - LANDET) % ZYKLUS
            x = HAHN_X
            if f < SPRUNG and 76 <= f - BALZ_AB < 108:               # trippelt zwei Schritte vor und zurück
                s = f - BALZ_AB - 76
                x = HAHN_X - min(2, s // 4, (31 - s) // 4)
            auf, schwanz, dy = False, FAECHER_1, 0
            if u < 16:                                               # Knappen
                auf = u % 4 == 0 and u > 0
            elif u < 20:                                             # Hauptschlag: Kopf zuckt
                auf, dy = True, -1 if u < 18 else 0
            else:                                                    # Wetzen: Schnabel offen, Fächer zittert
                auf, schwanz = True, FAECHER_2 if f % 4 < 2 else FAECHER_1
            hahn(bild, x, HAHN_Y + dy, BALZ, schwanz, auf, schimmer=f // 6)
            if dy:                                                   # Füße bleiben auf dem Ast
                for sx in (3, 6, 9):
                    bild.setze(x + sx, AST_Y - 1, HAHN["w" if sx == 3 else "f"])
            # Atemwölkchen nach jedem Knapp und beim Wetzen
            for k in range(1, 4):
                a = u - 4 * k
                if 0 <= a < 6:
                    bild.setze(x - 1 - a // 2, HAHN_Y - a // 2, dimmen(HAUCH, 1 - a / 8))
            if 20 <= u < 34:
                a = (u - 20) % 7
                bild.setze(x - 1 - a // 2, HAHN_Y - a // 3, dimmen(HAUCH, 1 - a / 9))

        # Schnee rieselt nach der Landung vom Ast
        for sx, spaet in ((HAHN_X + 4, 0), (HAHN_X + 9, 2), (AST_VON + 3, 4)):
            t = f - LANDET - spaet
            y = AST_Y + 2 + t // 2
            if t >= 0 and y < BODEN_Y:
                bild.setze(sx, y, KRUEMEL)

        henne(bild, f)
        liste.append(bild)
    return liste
