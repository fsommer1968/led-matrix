"""Gämsen im Fels: klarer Wintertag im Gebirge, hinten blasse Gipfel, vorn vier verschneite
Felsstufen mit Abgründen dazwischen. Eine Gämse (sehr dunkles Winterfell, helles Gesicht mit
schwarzem Streifen durchs Auge, kleine nach hinten gebogene Hörner) kommt von links, schaut sich
um und springt in Bögen von Fels zu Fels; bei jedem Absprung und jeder Landung bröselt Schnee von
der Kante und rieselt in die Tiefe. Ihr Kitz lugt erst hinter ihr hervor und folgt dann Sprung für
Sprung, zögert vor der breitesten Kluft, tritt vor und wieder zurück, während die Mutter sich
umdreht und es lockt – dann wagt es den Satz, und ein dicker Klumpen Schnee bricht von der
Kante. Zusammen springen beide rechts aus dem Bild. Anfang und Ende zeigen dieselben leeren
Felsen – 255 Bilder.

Sparsam gezeichnet (29.11.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum Himmel in waagerechten Streifen, Felsen mit glatten
Flanken (gleiche Nachbarspalten), Gipfel in langen Stufen, kein Schneefall – nur die Brösel.
Das braune Fell ist sehr dunkel gehalten (leuchtet auf den LEDs sonst orange) und steht immer
vor hellem Himmel oder Schnee.
"""
import math

from basis import B, H, Bild

NAME = "gaemse"
TITEL = "Gämsen im Fels"
MODELL = "Opus 5.5 hoch"

# Wintertag: oben kräftiges Blau, zum Horizont heller (je Zeile eine Farbe)
HIMMEL = [(30, 62, 150)] * 3 + [(52, 86, 170)] * 3 + [(80, 112, 188)] * 4 + [(104, 132, 198)] * 6
BERG = (128, 138, 186)                         # ferne Gipfel, blass
BERG_SCHNEE = (190, 200, 238)
TAL = (78, 92, 148)                            # Dunst in der Tiefe
FELS = (74, 74, 92)
FELS_DUNKEL = (44, 44, 58)                     # Schattenseite
KANTE = (215, 225, 250)                        # Schneehaube der Felsen
FLECK = (170, 180, 222)                        # Schneeflecken in der Flanke
BROESEL = (235, 240, 255)

# Gämse (Blick nach rechts): f Fell, d Läufe, h Horn, g helles Gesicht, s schwarzer Streifen
FELL = (33, 15, 4)                             # Helligkeitsstufe 4: auf der Matrix dunkles Braun
LAUF = (14, 8, 4)
HORN = (0, 0, 0)
GESICHT = (215, 210, 195)
STREIFEN = (0, 0, 0)
FARBEN = {"f": FELL, "d": LAUF, "h": HORN, "g": GESICHT, "s": STREIFEN}

MUTTER = {
    "steht": ["......hh.", ".......h.", ".......gg", ".ffffffsg", "fffffff..", "fffffff..",
              ".dd..dd.."],
    "geht": ["......hh.", ".......h.", ".......gg", ".ffffffsg", "fffffff..", "fffffff..",
             "d..dd..d."],
    "schaut": ["..........", "......hh..", ".......h..", ".ffffffgg.", "ffffffffsg", "fffffff...",
               ".dd..dd..."],                     # Kopf gesenkt, äugt in die Tiefe
    "duckt": ["......hh.", ".......h.", ".......gg", ".ffffffsg", "fffffff..", "fffffff.."],
    "streckt": ["......hh.", ".......h.", ".......gg", ".ffffffsg", "fffffff..", "dffffffd.",
                "d.......d"],                     # im Flug gestreckt: Hinterläufe zurück, Vorderläufe vor
    "zieht": ["......hh.", ".......h.", ".......gg", ".ffffffsg", "fffffff..", "fffffff..",
              "..d...d.d"],                       # Vorderläufe greifen nach dem Fels
}
KITZ = {
    "steht": ["....h.", "....gg", "fffffs", "fffff.", ".d..d."],
    "geht": ["....h.", "....gg", "fffffs", "fffff.", "d.dd.d"],
    "duckt": ["....h.", "....gg", "fffffs", "fffff."],
    "streckt": [".....h", "....gg", "fffffs", "fffff.", "d....d"],
    "zieht": ["....h.", "....gg", "fffffs", "fffff.", ".dddd."],
}

# Felsstufen: (von x, bis x einschließlich, Oberkante)
FELSEN = [(0, 12, 12), (18, 27, 9), (34, 42, 11), (49, 63, 8)]
# Schneebänder auf den Absätzen in der Flanke (x, Zeile, Länge) – über die ganze Breite (billig)
FLECKEN = [(0, 14, 11), (18, 12, 8), (34, 14, 7), (49, 11, 13)]
# ferne Gipfel: (Mitte x, Spitze); die Flanken fallen alle vier Spalten um eine Zeile
GIPFEL = [(12, 3), (40, 2), (58, 5)]

# Drehbuch: je Tier eine Folge von Abschnitten (bis Bild, Art, Daten)
#   ("geh", x0, x1, boden)          laufen     ("steh", x, boden, pose, spiegeln)
#   ("sprung", x0, boden0, x1, boden1, hoehe)
WEG_MUTTER = [
    (26, "geh", -10, 2, 12), (34, "steh", 2, 12, "steht", False), (44, "steh", 2, 12, "schaut", False),
    (48, "steh", 2, 12, "steht", False),
    (60, "sprung", 2, 12, 18, 9, 3.5), (88, "steh", 18, 9, "steht", False),
    (100, "sprung", 18, 9, 34, 11, 2.5), (126, "steh", 34, 11, "steht", False),
    (138, "sprung", 34, 11, 50, 8, 3.0), (150, "geh", 50, 55, 8),
    (158, "steh", 55, 8, "steht", True), (170, "steh", 55, 8, "schaut", True),   # dreht sich um, lockt
    (204, "steh", 55, 8, "steht", True), (214, "steh", 55, 8, "steht", False),
    (226, "sprung", 55, 8, 74, 4, 3.0), (255, "weg",),
]
WEG_KITZ = [
    (14, "steh", -8, 12, "steht", False), (26, "geh", -8, -4, 12),    # lugt hinter der Mutter hervor
    (52, "steh", -4, 12, "steht", False), (66, "geh", -4, 4, 12), (84, "steh", 4, 12, "steht", False),
    (96, "sprung", 4, 12, 20, 9, 3.0), (130, "steh", 20, 9, "steht", False),
    (140, "sprung", 20, 9, 35, 11, 2.5), (146, "steh", 35, 11, "steht", False),
    (152, "geh", 35, 37, 11), (160, "steh", 37, 11, "steht", False),   # tritt an die Kante, zögert
    (166, "geh", 37, 34, 11), (172, "steh", 34, 11, "steht", False),   # weicht zurück
    (178, "geh", 34, 37, 11),
    (192, "sprung", 37, 11, 49, 8, 3.5), (226, "steh", 49, 8, "steht", False),
    (240, "sprung", 49, 8, 70, 4, 3.0), (255, "weg",),
]

# Schnee bröselt: (Bild, x, Zeile, Anzahl) – fällt in die Kluft neben der Kante
BROESEL_EREIGNISSE = [
    (49, 13, 12, 2), (61, 17, 9, 3), (89, 28, 9, 2), (101, 33, 11, 3), (127, 43, 11, 2),
    (139, 48, 8, 3),                                                   # Mutter: Absprung, Landung
    (85, 13, 12, 2), (97, 17, 9, 2), (131, 28, 9, 2), (141, 33, 11, 2), (153, 43, 11, 2),
    (179, 43, 11, 3), (193, 48, 8, 3),                                 # Kitz
]
# ein Klumpen Schnee bricht beim Absprung des Kitzes von der dritten Stufe ab
WECHTE_BRICHT = 179


def felsen_y(x):
    for von, bis, oben in FELSEN:
        if von <= x <= bis:
            return oben
    return None


def lage(weg, f, figuren):
    """Liefert (x, Zeile unter den Füßen, Sprite-Zeilen, spiegeln, Staub bei der Landung) oder None."""
    start = 0
    for i, (bis, art, *d) in enumerate(weg):
        if f < bis:
            t = f - start
            n = bis - start
            if art == "weg":
                return None
            if art == "geh":
                x0, x1, boden = d
                x = x0 + (x1 - x0) * t / n
                return round(x), boden, figuren["geht" if (f // 3) % 2 else "steht"], x1 < x0, False
            if art == "steh":
                x, boden, pose, spiegeln = d
                nach = weg[i + 1] if i + 1 < len(weg) else None
                if nach and nach[1] == "sprung" and n - t <= 2:              # holt Schwung
                    pose = "duckt"
                elif i > 0 and weg[i - 1][1] == "sprung" and t < 2:          # federt die Landung ab
                    pose = "duckt"
                staub = i > 0 and weg[i - 1][1] == "sprung" and t < 3
                return x, boden + (pose == "duckt"), figuren[pose], spiegeln, staub
            x0, b0, x1, b1, hoehe = d
            s = (t + 0.5) / n
            x = x0 + (x1 - x0) * s
            boden = b0 + (b1 - b0) * s - hoehe * 4 * s * (1 - s)
            zeilen = figuren["streckt" if s < 0.55 else "zieht"]
            return round(x), round(boden), zeilen, False, False
        start = bis
    return None


def hintergrund(bild):
    for y in range(H):
        bild.rechteck(0, y, B, 1, HIMMEL[y])
    for x in range(B):                                                  # ferne Gipfel, oben verschneit
        oben = min(spitze + (abs(x - mitte) + 2) // 4 for mitte, spitze in GIPFEL)
        bild.rechteck(x, oben, 1, 2, BERG_SCHNEE)
        bild.rechteck(x, oben + 2, 1, 11 - oben, BERG)
    bild.rechteck(0, 13, B, 3, TAL)
    for von, bis, oben in FELSEN:                                        # Felsstufen bis zum Boden
        bild.rechteck(von, oben, bis - von + 1, H - oben, FELS)
        bild.rechteck(bis - 1, oben + 1, 2, H - oben, FELS_DUNKEL)       # Schattenseite
        bild.rechteck(von, oben, bis - von + 1, 1, KANTE)
    for x, y, n in FLECKEN:
        bild.rechteck(x, y, n, 1, FLECK)


def broesel(bild, f):
    for start, x0, y0, anzahl in BROESEL_EREIGNISSE:
        for k in range(anzahl):
            t = f - start - k * 2
            if t < 0:
                continue
            richtung = 1 if felsen_y(x0 + 1) is None else -1                # weg vom Fels
            x = x0 + richtung * (k % 2) + round(math.sin(t / 4 + k) * 0.6)
            y = y0 + 0.03 * t * t + 0.25 * t
            if y < H:
                bild.setze(x, y, BROESEL)
    # die Wechte: ein Klumpen aus drei Spalten, fällt und zerfällt
    t = f - WECHTE_BRICHT
    if t >= 0:
        y = 11 + 0.04 * t * t
        if y < H + 1:
            for k in range(3 if t < 6 else 2):
                bild.setze(43 + k + (t >= 6) * (k == 1), y + (k == 1 and t >= 6), BROESEL)


def bilder():
    liste = []
    for f in range(255):
        bild = Bild()
        hintergrund(bild)
        broesel(bild, f)
        for weg, figuren in ((WEG_KITZ, KITZ), (WEG_MUTTER, MUTTER)):
            ort = lage(weg, f, figuren)
            if ort:
                x, boden, zeilen, spiegeln, staub = ort
                bild.figur(x, boden - len(zeilen), zeilen, FARBEN, spiegeln=spiegeln)
                if staub:                                                # Schnee stiebt beim Aufsetzen
                    for sx in (x - 1, x + len(zeilen[0])):
                        sy = boden - 1 - (f % 2)
                        if bild.hole(sx, sy) not in FARBEN.values():        # nicht auf ein Tier
                            bild.setze(sx, sy, BROESEL)
        liste.append(bild)
    return liste
