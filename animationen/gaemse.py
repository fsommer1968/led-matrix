"""Gämse im Fels: Abend im Gebirge, hinten ein blasser Grat, vorn drei verschneite Felsen mit
zwei dunklen Klüften dazwischen, links und rechts je eine Zinne. Eine Gämse (dunkles Winterfell,
helles Gesicht mit dunklem Zügel, zwei nach hinten gebogene Krickel, heller Spiegel) steht links,
ihr Atem dampft, sie äugt in die Kluft, duckt sich und setzt hinüber auf den mittleren Fels,
dann hinauf auf den rechten. Dort steht sie eine Weile, wendet, atmet aus und springt denselben
Weg zurück. Bei jedem Absprung und jeder Landung stiebt Schnee unter den Hufen auf und bröselt
von den Kanten in die Tiefe. Links senkt sie den Kopf an die Zinne, dreht sich um und steht
wieder wie am Anfang – 255 Bilder, die Runde schließt ohne Sprung.

Sparsam gezeichnet (07.12.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum Himmel in zwei Streifen, ein Grat in langen Stufen,
Felsen mit senkrechten Wänden (gleiche Nachbarspalten), ein Stern, kein Schneefall – nur die
Brösel. Das Fell ist sehr dunkles Braun (leuchtet auf den LEDs sonst orange) und steht immer vor
dem helleren Abendhimmel; die schwarzen Krickel sind dort als Schattenriss zu sehen.
"""
from basis import B, H, Bild, dimmen

NAME = "gaemse"
TITEL = "Gämsen im Fels"
MODELL = "Fable xhigh"

HIMMEL_OBEN = (12, 30, 104)                    # Abendhimmel, Zeilen 0–5
HIMMEL_UNTEN = (22, 50, 140)
FERN = (58, 76, 150)                           # ferner Grat, blass
TIEFE = (6, 12, 44)                            # die Klüfte: dunkel ab Zeile 12
ATEM = (150, 160, 200)
FELS = (72, 74, 98)
FELS_SCHATTEN = (38, 40, 60)                   # Schattenseite (rechts)
KANTE = (215, 225, 250)                        # Schneekappe
BROESEL = (240, 244, 255)
STERN = (255, 240, 200)
STERNE = [(43, 2, 13, 40)]                     # x, y, Phase, Periode (jeder Stern kostet ~2 KB)

FELL = (58, 24, 4)                             # Helligkeitsstufe 7: auf der Matrix dunkles Braun
LAUF = (33, 11, 0)                             # abgewandte Läufe, Stufe 4
HORN = (0, 0, 0)
HELL = (232, 222, 190)                         # Gesicht, Kehle, Spiegel
ZUEGEL = (20, 8, 2)                            # dunkler Streifen durchs Auge bis zur Nase
FARBEN = {"f": FELL, "d": LAUF, "h": HORN, "g": HELL, "s": ZUEGEL}

# ferner Grat: (ab Spalte, Oberkante), lange Stufen
GRAT = [(0, 9), (11, 7), (17, 5), (25, 7), (31, 9), (45, 7), (57, 9)]

# Felsen: Oberkante je Spalte (None = Kluft), Kanten zur Kluft abgerundet, Wände senkrecht
# (schräge Flanken kosteten 6,6 KB). Links und rechts ragt je eine Zinne auf.
OBEN = [None] * B
for _x, _y in zip(range(0, 17), [7, 6, 8, 10] + [12] * 11 + [13, 13]):
    OBEN[_x] = _y
for _x, _y in zip(range(25, 40), [14] + [13] * 13 + [14]):
    OBEN[_x] = _y
for _x, _y in zip(range(48, 64), [12] + [11] * 11 + [8, 5, 3, 4]):
    OBEN[_x] = _y
SCHATTEN = [3, 15, 16, 38, 39, 63]             # Spalten auf der Schattenseite (kosten 4 KB)
# Kanten zur Kluft je Fels: (Spalte neben dem Fels, Zeile, Richtung vom Fels weg)
KANTEN = {"L": [(17, 13, 1)], "M": [(24, 13, -1), (40, 13, 1)], "R": [(47, 11, -1)]}

# Standplätze: Mitte des Rumpfs (Spalte), Oberkante des Felsens
ORT = {"L": (10, 12), "M": (32, 13), "R": (53, 11)}

# Gämse, Blick nach rechts, 17 breit; Rumpfmitte in Spalte 5.
# f Fell, d abgewandte Läufe, h Krickel, g hell, s Zügel
STEHT = ["........h.h......",
         ".........h.h.....",
         ".........h.h.....",
         "........fgsg.....",
         "........fggss....",
         ".fffffffffg......",
         "gffffffffff......",
         ".fffffffff.......",
         ".f.d...d.f.......",
         ".f.d...d.f.......",
         ".f.d...d.f......."]
SENKT = [".................",
         ".................",
         ".................",
         ".................",
         "..........h.h....",
         ".ffffffffffh.h...",
         "gffffffffffgsg...",
         ".fffffffff.ggss..",
         ".f.d...d.f.......",
         ".f.d...d.f.......",
         ".f.d...d.f......."]
DUCKT = [".................",
         "........h.h......",
         ".........h.h.....",
         ".........h.h.....",
         "........fgsg.....",
         "........fggss....",
         ".fffffffffg......",
         "gffffffffff......",
         ".fffffffff.......",
         "ff.d...d.ff......",
         ".f.d...d.f......."]
AUF = [".................",                    # Absprung: vorn hoch, Hinterläufe strecken sich
       ".........h.h.....",
       "..........h.h....",
       "..........h.h....",
       ".....fffffgsg....",
       ".ffffffffffggss..",
       "gffffffffffg.....",
       ".fffff..d.ff.....",
       ".f.d.......ff....",
       "f.d..............",
       "f.d.............."]
FLUG = [".................",                   # gestreckt über der Kluft
        ".........h.h.....",
        "..........h.h....",
        "..........h.h....",
        ".........fgsg....",
        "..fffffffffggss..",
        ".gffffffffffg....",
        ".ffffffffffff....",
        ".f.d......d.ff...",
        "f.d........d..ff."]
AB = [".................",                     # Landung: Vorderläufe greifen nach unten
      ".........h.h.....",
      "..........h.h....",
      "..........h.h....",
      ".ffff....fgsg....",
      "gffffffffffggss..",
      ".fffffffffffg....",
      "ff.d..ffffff.....",
      "........d.f......",
      ".........d.f.....",
      ".........d.f....."]
LAUSCHT = STEHT[:3] + [".......ffgsg....."] + STEHT[4:]     # Lauscher zuckt nach hinten
RUECKEN = {id(STEHT): 5, id(LAUSCHT): 5, id(SENKT): 5, id(DUCKT): 6, id(AUF): 5, id(FLUG): 5, id(AB): 5}
LUFT = 14                                      # Bilder je Sprung

# Ablauf: (Bilder, Art, Ort bzw. von, Blick nach links bzw. nach)
ABLAUF = [(22, "steht", "L", False), (14, "senkt", "L", False), (6, "steht", "L", False),
          (5, "duckt", "L", False), (LUFT, "sprung", "L", "M"), (4, "duckt", "M", False),
          (14, "steht", "M", False),
          (5, "duckt", "M", False), (LUFT, "sprung", "M", "R"), (4, "duckt", "R", False),
          (20, "steht", "R", False), (18, "steht", "R", True),
          (5, "duckt", "R", True), (LUFT, "sprung", "R", "M"), (4, "duckt", "M", True),
          (12, "steht", "M", True),
          (5, "duckt", "M", True), (LUFT, "sprung", "M", "L"), (4, "duckt", "L", True),
          (17, "steht", "L", True), (18, "senkt", "L", True), (6, "steht", "L", True),
          (16, "steht", "L", False)]
assert sum(a[0] for a in ABLAUF) == 255


def grund():
    """Himmel, Grat, Klüfte und Felsen – in jedem Bild gleich."""
    bild = Bild(HIMMEL_UNTEN)
    bild.rechteck(0, 0, B, 6, HIMMEL_OBEN)
    for k, (x0, y0) in enumerate(GRAT):
        x1 = GRAT[k + 1][0] if k + 1 < len(GRAT) else B
        bild.rechteck(x0, y0, x1 - x0, H - y0, FERN)
    bild.rechteck(0, 12, B, 4, TIEFE)
    for x in range(B):
        if OBEN[x] is not None:
            bild.rechteck(x, OBEN[x], 1, H - OBEN[x], FELS_SCHATTEN if x in SCHATTEN else FELS)
            bild.setze(x, OBEN[x], KANTE)
    return bild.px


def broesel(bild, t, x, y, richtung, anzahl):
    """Schnee bröselt von der Kante in die Kluft: Körnchen um Körnchen, abwechselnd in zwei
    Spalten ab (x, y); t = Bilder seit dem Stoß."""
    for k in range(anzahl):
        u = t - 2 * k
        if u < 0:
            continue
        py = y + int(u * 0.35 + u * u * 0.012)
        if py < H:
            bild.setze(x + richtung * (k % 2), py, BROESEL if u < 5 else dimmen(BROESEL, 0.6))


def stieben(bild, t, x, y, richtung):
    """Schnee stiebt unter den Hufen auf: drei Körnchen im flachen Bogen von (x, y) weg."""
    if t > 4:
        return
    for k in range(3):
        px = x + richtung * (1 + k + t * 0.4)
        py = y - k % 2 - (0.9 * t - 0.2 * t * t)
        bild.setze(px, min(round(py), y), BROESEL if t < 3 else dimmen(BROESEL, 0.6))


def atem(bild, t, x, y, richtung):
    """Atemwölkchen vor dem Äser (x, y): steigt auf und vergeht."""
    if 0 <= t < 2:
        bild.setze(x + richtung, y, ATEM)
    elif 2 <= t < 5:
        bild.rechteck(min(x + richtung, x + 2 * richtung), y - 1, 2, 1, dimmen(ATEM, 0.75))
    elif 5 <= t < 7:
        bild.setze(x + 2 * richtung, y - 2, dimmen(ATEM, 0.5))


def lage(f):
    """Liefert für Bild f: (Figur, Rumpfmitte x, Rücken y, Blick nach links) und die Stöße
    (Bild, x, y, Richtung, Anzahl), bei denen Schnee bröselt."""
    t0 = 0
    for dauer, art, a, b in ABLAUF:
        if f < t0 + dauer:
            break
        t0 += dauer
    t = f - t0
    if art == "sprung":
        (xa, ta), (xb, tb) = ORT[a], ORT[b]
        s = (t + 0.5) / dauer
        x = xa + (xb - xa) * s
        y = (ta - 6) + (tb - ta) * s - 8 * s * (1 - s)               # Bogen, zwei Pixel hoch
        figur = AUF if t < 4 else (FLUG if t < dauer - 4 else AB)
        return figur, round(x), round(y), xb < xa
    x, oben = ORT[a]
    figur = {"steht": STEHT, "senkt": SENKT, "duckt": DUCKT}[art]
    if art == "steht" and dauer >= 12 and t % 9 in (5, 6):           # Lauscher zuckt ab und zu
        figur = LAUSCHT
    return figur, x, oben - 11 + RUECKEN[id(figur)], b


def stoesse():
    """Absprung: Schnee bröselt von der Kante, über die es geht, und stiebt hinter den
    Hinterläufen auf; Landung: bröselt von beiden Kanten des Ziels, stiebt vor den Vorderläufen.
    Liefert (Bild, Art, x, y, Richtung, Anzahl)."""
    liste, t0 = [], 0
    for dauer, art, a, b in ABLAUF:
        if art == "sprung":
            r = 1 if ORT[b][0] > ORT[a][0] else -1
            liste.append((t0, "fall", *KANTEN[a][-1 if r > 0 else 0], 6))
            liste.append((t0, "stieb", ORT[a][0] - 4 * r, ORT[a][1] - 1, -r, 0))
            for kante in KANTEN[b]:
                liste.append((t0 + dauer, "fall", *kante, 5 if kante[2] == -r else 3))
            liste.append((t0 + dauer, "stieb", ORT[b][0] + 4 * r, ORT[b][1] - 1, r, 0))
        t0 += dauer
    return liste


def bilder():
    px = grund()
    stoss = stoesse()
    liste = []
    for f in range(255):
        bild = Bild()
        bild.px = [zeile[:] for zeile in px]
        for x, y, phase, periode in STERNE:                          # ein Stern, funkelt langsam
            bild.setze(x, y, dimmen(STERN, 1.0 if (f + phase) % periode < periode * 0.6 else 0.5))
        for start, art, x, y, richtung, anzahl in stoss:
            if 0 <= f - start < 24:
                if art == "fall":
                    broesel(bild, f - start, x, y, richtung, anzahl)
                else:
                    stieben(bild, f - start, x, y, richtung)
        figur, x, y, links = lage(f)
        bild.figur(x - (11 if links else 5), y - RUECKEN[id(figur)], figur, FARBEN, spiegeln=links)
        atem(bild, f - 8, 17, 5, 1)                                   # links, vor dem Blick in die Kluft
        atem(bild, f - 126, 46, 4, -1)                                # oben rechts, nach dem Wenden
        atem(bild, f - 133, 46, 4, -1)
        liste.append(bild)
    return liste
