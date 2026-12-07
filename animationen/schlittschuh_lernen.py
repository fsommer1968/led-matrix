"""Schlittschuh lernen: Ein Kind (rote Bommelmütze, gelbe Jacke, grüner Schal) schiebt einen großen
Stützpinguin – die Lernhilfe mit Griff – von links aufs Eis. Es wackelt bei jedem Schritt, einmal
rutschen ihm die Füße weg und es hängt strampelnd am Griff. In der Bildmitte richtet es sich auf,
nimmt erst eine Hand weg, gibt dem Pinguin einen Schubs und steht mit ausgebreiteten Armen frei.
Dann gleitet es allein los: lange Schritte, eine Standwaage quer übers Eis, zwei Jubelsprünge.
Zum Schluss holt es den Pinguin im Vorbeigleiten ab und zieht ihn winkend nach links hinaus –
dort wendet es, und die nächste Runde kommt herein.

0–43     schieben, wacklig (Oberkörper pendelt, Füße rutschen vor und zurück)
44–61    die Füße rutschen weg: das Kind hängt am Griff und strampelt, zieht sich wieder hoch
62–83    weiter schieben bis zur Bildmitte
84–113   loslassen: aufrichten, eine Hand weg, Schubs (Pinguin rollt fünf Pixel weiter), Arme
         ausgebreitet, erst pendelnd, dann ruhig
114–166  frei nach rechts am Pinguin vorbei: drei Schritte, dann Standwaage mit Gleitspur
167–180  Jubel: zwei Sprünge mit hochgerissenen Armen, dabei umdrehen
181–212  frei zurück nach links
213–254  Pinguin am Griff mitnehmen und winkend links hinaus, bis nur noch Bauch und Schnabel
         am Rand zu sehen sind; dort wird gewendet, Bild 0 schiebt ihn wieder herein – die Runde
         schließt ohne Sprung

Sparsam gezeichnet: Die Matrix speichert nur 80 KB je Animation, jedes Bild wird einzeln und
spaltenweise komprimiert. Darum nur Nachthimmel und zwei Eiszeilen als waagerechte Bänder, drei
Sterne, ein Mond mit Spiegelung auf dem Eis; die Bytes gehen in die beiden großen Figuren (Kind 12, Pinguin 9 Pixel hoch).
Der Pinguin ist kräftig blau statt schwarz – Schwarz wäre auf den LEDs aus.
"""
from basis import B, GELB, HAUT, NACHTBLAU, ORANGE, ROT, WEISS, Bild, dimmen

NAME = "schlittschuh_lernen"
TITEL = "Schlittschuh lernen"
MODELL = "Fable xhigh"

EIS_KANTE = (90, 130, 220)                     # Eisfläche: helle Kante, darunter gedämpft
EIS = (25, 50, 120)
SPUR = WEISS                                   # frische Gleitspur
MOND = (240, 230, 170)
MOND_EIS = (190, 200, 210)
STERN = (255, 240, 200)
STERNE = [(5, 1, 0), (27, 0, 17), (38, 1, 34)]                      # x, y, Phase (Takt 51 Bilder)

FARBEN = {"o": WEISS, "m": ROT, "h": HAUT, "a": (50, 25, 10), "s": (0, 210, 70), "j": GELB,
          "g": (0, 210, 70), "b": (170, 30, 255), "k": WEISS,
          "p": (0, 50, 210), "w": WEISS, "e": ORANGE, "r": ROT}

# Stützpinguin, Blick nach rechts, Zeilen 5–13; Spalte 0 ist der Griff (r) in Schulterhöhe des Kindes
PINGUIN = ["..pppp..",
           ".pppwpee",
           ".pppppp.",
           "rppwwww.",
           ".ppwwwww",
           ".ppwwwww",
           ".ppwwwww",
           "..pwwww.",
           "..ee.ee."]

# Beine des Kindes (Zeilen 11–13, Blick nach rechts); Spalte 5 ist die linke Rumpfspalte
BEINE = {
    "zu":    [".....bbbb....", "......bb.....", "......kkkk..."],      # steht / gleitet
    "weit":  [".....bbbb....", "....bb..bb...", "....kk...kk.."],      # Füße auseinander
    "vor":   ["......bbbb...", "........bbb..", ".........kkkk"],      # Füße rutschen nach vorn
    "rueck": ["....bbbb.....", "...bbb.......", "..kkkk......."],      # Füße rutschen nach hinten
    "schub": ["....bbbbb....", "..bb...bb....", ".kk....kkkk.."],      # Abstoß mit dem hinteren Bein
    "flug":  ["kkbbbbbbb....", ".......bb....", ".......kkkk.."],      # Standwaage
}

# Arme (Spalte ab linker Rumpfspalte, Zeile, Zeichen); Schulter in Zeile 8
ARME = {
    "seit":   [(-1, 8, "j"), (-2, 8, "j"), (-3, 8, "g"), (4, 8, "j"), (5, 8, "j"), (6, 8, "g")],
    "kipp_a": [(-1, 8, "j"), (-2, 7, "j"), (-3, 7, "g"), (4, 8, "j"), (5, 9, "j"), (6, 9, "g")],
    "kipp_b": [(-1, 8, "j"), (-2, 9, "j"), (-3, 9, "g"), (4, 8, "j"), (5, 7, "j"), (6, 7, "g")],
    "hoch":   [(-1, 8, "j"), (-2, 7, "j"), (-2, 6, "j"), (-2, 5, "g"),
               (4, 8, "j"), (5, 7, "j"), (5, 6, "j"), (5, 5, "g")],
    "vor":    [(4, 8, "j"), (5, 8, "j"), (6, 8, "j"), (7, 8, "g")],                       # am Griff
    "eine":   [(4, 8, "j"), (5, 8, "j"), (6, 8, "j"), (7, 8, "g"), (-1, 8, "j"), (-2, 7, "j"), (-3, 6, "g")],
    "zieh_a": [(-1, 8, "j"), (-2, 8, "j"), (-3, 8, "j"), (-4, 8, "g"), (4, 8, "j"), (5, 7, "j"), (6, 6, "g")],
    "zieh_b": [(-1, 8, "j"), (-2, 8, "j"), (-3, 8, "j"), (-4, 8, "g"), (4, 8, "j"), (5, 7, "j"), (5, 6, "j"), (5, 5, "g")],
}

# die Füße sind weggerutscht: das Kind hängt am Griff (Spalte 3 = linke Rumpfspalte, Zeilen 2–13)
HAENGEN = [["...........", "...........", "..o........", ".mmmm......", ".mmmm......", ".hhah......",
            ".hhhhjjjjjg", "..ssjjjj...", "....jjjjj..", ".....jjbbb.", ".......bbbb", ".........kk"],
           ["...........", "...........", "..o........", ".mmmm......", ".mmmm......", ".hhah......",
            ".hhhhjjjjjg", "..ssjjjj...", "....jjjjj..", ".....jjbbbk", ".......bbbk", "..........."]]

# Wackeln beim Schieben: Neigung des Oberkörpers, Beine – je vier Bilder
WACKELN = [(0, "zu"), (1, "rueck"), (0, "weit"), (-1, "vor"), (0, "zu"), (-1, "weit"), (1, "rueck"), (0, "weit")]


def weich(u):
    """Sanft anfahren und abbremsen (0 → 1)."""
    return u * u * (3 - 2 * u)


def pinguin(bild, x):
    bild.figur(x, 5, PINGUIN, FARBEN)


def kind(bild, x, blick=1, neig=0, arme="seit", beine="zu", hoch=0, schal=0):
    """Kind mit dem Rumpf in den Spalten x…x+3. neig schiebt Kopf und Schal nach vorn (+) oder
    hinten (−), ab 2 werden auch die Schultern breiter; hoch hebt die ganze Figur (Sprung); schal: 0 hängt,
    1/2 flattert nach hinten. blick −1 spiegelt die Figur um den Rumpf."""
    s = (neig > 1) - (neig < -1)
    p = [(c - 5, 11 + k, z) for k, zeile in enumerate(BEINE[beine]) for c, z in enumerate(zeile) if z != "."]
    p += [(dx, 8, "j") for dx in range(min(0, s), 4 + max(0, s))]
    for dx in range(4):
        p += [(dx, 9, "j"), (dx, 10, "j")]
        p += [(dx + neig, 3, "m"), (dx + neig, 4, "m"), (dx + neig, 5, "h"), (dx + neig, 6, "h"),
              (dx + neig, 7, "s")]
    p += [(neig + 1, 2, "o"), (neig + 2, 5, "a")]
    if schal == 0:
        p += [(neig - 1, 7, "s"), (neig - 1, 8, "s")]
    else:
        p += [(neig - 1, 7, "s"), (neig - 2, 7, "s"), (neig - 3, 6 if schal == 1 else 7, "s")]
    for dx, r, z in p + ARME[arme]:
        bild.setze(x + (dx if blick > 0 else 3 - dx), r - hoch, FARBEN[z])


def spur(bild, x, richtung, laenge):
    """Gleitspur auf der Eiskante, von x aus entgegen der Fahrtrichtung."""
    for i in range(laenge):
        bild.setze(x - richtung * i, 14, SPUR if i < laenge - 2 else dimmen(SPUR, 0.75))


def szene(bild, f):
    if f < 44 or 62 <= f < 84:                                       # schieben und wackeln
        kx = -13 + (f * 17 + 22) // 44 if f < 44 else 4 + (f - 61) * 9 // 22
        neig, beine = WACKELN[(f // 4) % len(WACKELN)]
        pinguin(bild, kx + 8)
        kind(bild, kx, neig=neig, arme="vor", beine=beine)
    elif f < 62:                                                     # die Füße rutschen weg
        t, kx = f - 44, 4
        pinguin(bild, kx + 8)
        if t < 2:
            kind(bild, kx, neig=-2, arme="vor", beine="vor")
        elif t < 11:
            bild.figur(kx - 3, 2, HAENGEN[(t // 2) % 2], FARBEN)
        elif t < 14:
            kind(bild, kx, neig=-1, arme="vor", beine="weit")
        else:
            kind(bild, kx, neig=1, arme="vor", beine="rueck")
    elif f < 114:                                                    # loslassen
        t, kx = f - 84, 13
        pinguin(bild, kx + 8 + max(0, min(5, t - 10)))
        if t < 5:
            kind(bild, kx, arme="vor")
        elif t < 11:
            kind(bild, kx, neig=-1 if t < 8 else 0, arme="eine")
        elif t < 14:
            kind(bild, kx, arme="vor")
        elif t < 26:
            a = ((t - 14) // 3) % 2 == 0
            kind(bild, kx, neig=-1 if a else 1, arme="kipp_a" if a else "kipp_b", beine="weit" if a else "zu")
        else:
            kind(bild, kx)
    elif f < 167:                                                    # frei nach rechts
        t = f - 114
        kx = 13 + round(32 * weich(t / 52))
        pinguin(bild, 26)
        flattern = 1 + (f // 3) % 2 if t > 5 else 0
        if t < 30:
            schritt = (t // 6) % 2 == 0
            arme = "seit" if t >= 18 else ("kipp_a" if schritt else "kipp_b")
            kind(bild, kx, arme=arme, beine="schub" if schritt else "zu", schal=flattern)
        elif t < 47:
            spur(bild, kx, 1, min(9, t - 28))
            kind(bild, kx, neig=2, beine="flug", schal=flattern)
        else:
            kind(bild, kx, schal=flattern)
    elif f < 181:                                                    # Jubel, dabei umdrehen
        t, kx = f - 167, 45
        pinguin(bild, 26)
        blick = 1 if t < 7 else -1
        if 2 <= t < 7 or 8 <= t < 13:
            kind(bild, kx, blick, arme="hoch", hoch=[1, 2, 2, 1, 0][(t - 2) % 6])
        else:
            kind(bild, kx, blick)
    elif f < 213:                                                    # frei zurück nach links
        t = f - 181
        kx = 45 - round(27 * weich(t / 31))
        pinguin(bild, 26)
        if 8 <= t < 28:
            spur(bild, kx + 5, -1, min(7, t - 6))
        kind(bild, kx, -1, arme="seit" if t < 28 else "zieh_a",
             beine="schub" if t < 6 or 12 <= t < 18 else "zu", schal=1 + (f // 3) % 2)
    else:                                                            # mit dem Pinguin links hinaus
        t = f - 213
        kx = 18 - round(32 * weich(t / 41))
        pinguin(bild, kx + 8)
        if t > 8:
            spur(bild, kx + 16, -1, min(6, 254 - f))        # verschwindet mit dem Pinguin
        kind(bild, kx, -1, arme="zieh_a" if (t // 5) % 2 == 0 else "zieh_b",
             beine="schub" if (t // 6) % 2 else "zu", schal=1 + (f // 3) % 2)


def bilder():
    liste = []
    for f in range(255):
        bild = Bild(NACHTBLAU)
        for x, y, phase in STERNE:                                   # wenige Sterne, funkeln langsam
            bild.setze(x, y, dimmen(STERN, 1.0 if (f + phase) % 51 < 34 else 0.5))
        bild.kreis(58, 3, 2.2, MOND)
        bild.rechteck(0, 14, B, 1, EIS_KANTE)
        bild.rechteck(0, 15, B, 1, EIS)
        bild.rechteck(56, 14, 5, 1, MOND_EIS)                         # der Mond spiegelt sich im Eis
        bild.rechteck(57, 15, 3, 1, dimmen(MOND_EIS, 0.5))
        szene(bild, f)
        liste.append(bild)
    return liste
