"""Buntspecht am Stamm: An einem hellen Wintertag steht ein großer, sehr dunkler Baumstamm senkrecht
im Bild, dahinter verschneite Fichten und ein heller Himmel, am Stamm kleben ein paar vom Wind
angewehte Schneeflecken. Ein Buntspecht (schwarz-weiß, roter Nacken, rote Unterschwanzfedern) kommt
im Wellenflug von links, krallt sich am Stamm fest und stützt sich mit dem Schwanz ab. Dann hämmert
er in schnellen Schlägen (Kopf vor und zurück, Klopf-Striche): zuerst stäubt der Schneefleck weg,
dann fliegen Rindenstücke, ein Loch entsteht. Er stochert hinein, zieht eine helle Larve heraus,
die zappelt, und verschluckt sie. Zufrieden hüpft er in kleinen Sprüngen am Stamm hinauf und aus dem
Bild; eine Windböe weht Schnee an den Stamm und verschließt das Loch wieder. Anfang und Ende zeigen
dasselbe leere Bild – 255 Bilder.

Sparsam gezeichnet (29.11.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum Himmel in waagerechten Streifen, die Rinde aus
senkrechten Furchen (jede Spalte für sich einfarbig), drei gleiche Fichten hinten, kein Schneefall –
nur die Krümel und Späne beim Hämmern und die Flocken der Böe. Der Stamm ist sehr dunkel (Braun
leuchtet auf den LEDs sonst orange) und steht vor hellem Grund; der Specht klammert so am Stamm,
dass sein schwarzer Rücken vor dem Himmel und Wangen und Bauch vor der dunklen Rinde liegen.
"""
import math
import random

from basis import B, BRAUN, HELLBRAUN, Bild

NAME = "specht"
TITEL = "Buntspecht findet eine Larve"
MODELL = "Opus 5.5 hoch"

# ── Farben ─────────────────────────────────────────────────────────
HIMMEL = [(40, 72, 150)] * 4 + [(58, 94, 176)] * 4 + [(80, 116, 196)] * 6     # Zeilen 0–13, hell
FICHTE = (150, 164, 212)                       # verschneite Fichten hinten, heller als der Himmel
FICHTE_SCHATTEN = (112, 128, 180)
BODEN = (200, 210, 240)                        # Schneedecke unten
RINDE = HELLBRAUN                              # Stamm sehr dunkel (auf den LEDs Holzbraun) …
FURCHE = BRAUN                                 # … mit dunkleren Furchen
ANGEWEHT = (185, 195, 232)                     # Schnee, am Stamm angeweht
HOLZ_HELL = (170, 150, 100)                    # frisches Holz am Rand des Lochs
LOCH = (0, 0, 0)
SPAN = (66, 30, 4)                             # Rindenstücke: dunkel vor dem hellen Himmel
KRUEMEL = (235, 240, 255)
KLOPF = (255, 225, 110)                        # Klopf-Striche
LARVE = (245, 232, 185)

# Specht: k schwarz, w weiß, r rot (Nacken, Unterschwanz), a Auge, s Schnabel, g Füße
VOGEL = {"k": (0, 0, 0), "w": (255, 255, 255), "r": (255, 0, 20), "a": (0, 0, 0),
         "s": (120, 120, 135), "g": (90, 90, 105)}

# ── Orte ───────────────────────────────────────────────────────────
STAMM_X, STAMM_B = 30, 12                      # Stamm: Spalten 30–41
FURCHEN = [30, 33, 37, 40]                     # dunkle Furchen (ganze Spalten)
BODEN_Y = 14
FICHTEN = [(6, 6), (19, 5), (53, 6)]           # Mitte, Höhe über dem Boden
AST = (42, 7, 5)                               # Aststummel rechts: x, y, Länge
SPECHT_X, SPECHT_Y = 27, 2                     # linke obere Ecke des klammernden Spechts
LOCH_X, LOCH_Y = 34, 4                         # linke obere Ecke des Lochs (2×2)
FLECK = [(34, 3), (33, 4), (34, 4), (35, 4), (34, 5), (35, 5), (36, 5)]   # Schneefleck über dem Loch
FLECKEN = [(38, 9), (39, 9), (38, 10), (31, 12), (32, 12), (36, 0), (36, 1)]  # weitere, bleiben

# ── Figuren (Blick nach rechts zum Stamm) ───────────────────────────
# Kopf = Zeilen 0–3 (schiebt beim Hämmern vor und zurück), Körper darunter; die Spalten 0–2 liegen vor
# dem Himmel, ab Spalte 3 vor dem Stamm
KOPF = [".kkk...",
        "rkwaw..",
        "rkwwwss",
        ".kkww.."]
KOERPER = ["kwkww",
           "kwkww",
           "kkkww",
           "kwkrr",
           "kkkrr",
           ".kk.g",
           "..kk."]
KOERPER_SPRUNG = ["kwkww",                    # beim Hüpfen: Schwanz vom Stamm abgehoben
                  "kwkww",
                  "kkkww",
                  "kwkrr",
                  "kkkrg",
                  "kk...",
                  "k...."]
# Flug (waagerecht, Kopf rechts): Flügel oben, unten, angelegt (Wellenflug)
FLUG_OBEN = ["....kwk.....",
             "....wkw..kk.",
             "kkkkkkkkrkwss",
             "...rrwwwwww.."]
FLUG_UNTEN = [".........kk.",
              "kkkkkkkkrkwss",
              "...rrwwwwww..",
              "....kwk......",
              "....wkw......"]
FLUEGEL_OBEN = ["k..",                         # ausgebreiteter Flügel beim Landen (links vom Körper)
                "wk.",
                "kwk",
                ".kw",
                "..k"]
FLUEGEL_UNTEN = FLUEGEL_OBEN[::-1]
FLUG_ZU = [".........kk.",
           "kkkkwwkkrkwss",
           "...rrwwwwww.."]

# ── Ablauf (Bildnummern) ───────────────────────────────────────────
FLUG_AB, LANDUNG = 6, 40                        # fliegt von links heran, krallt sich fest
SALVEN = [(54, 66), (76, 90), (100, 116), (126, 142)]   # Hämmern: Fleck weg, Kerbe, kleines, ganzes Loch
STOCHERT = (150, 160)                          # Kopf im Loch
ZIEHT = 160                                    # zieht die Larve heraus
SCHLUCKT = (176, 190)
HUEPFT_AB, HUEPF_TAKT, HUEPFER = 198, 5, 9     # neun Sprünge zu zwei Zeilen: hinauf und aus dem Bild
BOE = (226, 250)                               # Böe weht den Schneefleck wieder zu

ZUFALL = random.Random(131)
FLOCKEN_BOE = [(ZUFALL.uniform(0, 1), ZUFALL.choice([-1, 0, 1])) for _ in range(len(FLECK))]


def zeichne(bild, x0, y0, zeilen):
    for dy, zeile in enumerate(zeilen):
        for dx, c in enumerate(zeile):
            if c != ".":
                bild.setze(x0 + dx, y0 + dy, VOGEL[c])


def specht(bild, x0, y0, kopf_dx=0, kopf_dy=0, sprung=False):
    """Klammernder Specht; liefert die Schnabelspitze."""
    zeichne(bild, x0, y0 + 4, KOERPER_SPRUNG if sprung else KOERPER)
    if kopf_dy < 0:                            # Kopf gereckt: der Hals bleibt geschlossen
        zeichne(bild, x0, y0 + 3, KOPF[3:])
    zeichne(bild, x0 + kopf_dx, y0 + kopf_dy, KOPF)
    return (x0 + kopf_dx + 6, y0 + kopf_dy + 2)


def hintergrund(bild):
    for y, farbe in enumerate(HIMMEL):
        bild.rechteck(0, y, B, 1, farbe)
    for x, h in FICHTEN:                       # verschneite Fichten: Stufen, unten breiter
        for k in range(h):
            halb = (k + 1) // 2
            bild.rechteck(x - halb, BODEN_Y - h + k, 2 * halb + 1, 1, FICHTE)
            if k % 2 == 1:
                bild.rechteck(x - halb, BODEN_Y - h + k, halb, 1, FICHTE_SCHATTEN)
    bild.rechteck(0, BODEN_Y, B, 16 - BODEN_Y, BODEN)
    bild.rechteck(STAMM_X, 0, STAMM_B, BODEN_Y + 1, RINDE)
    for x in FURCHEN:
        bild.rechteck(x, 0, 1, BODEN_Y + 1, FURCHE)
    x, y, n = AST
    bild.rechteck(x, y, n, 1, RINDE)
    bild.rechteck(x, y - 1, n, 1, ANGEWEHT)    # Schnee auf dem Ast
    for p in FLECKEN:
        bild.setze(*p, ANGEWEHT)
    bild.setze(STAMM_X - 1, BODEN_Y, BODEN)    # Schnee am Stammfuß angehäuft
    bild.setze(STAMM_X + STAMM_B, BODEN_Y, BODEN)


def loch(bild, stufe):
    """stufe 0: Fleck ganz, 1: Fleck weg, 2: Kerbe, 3: kleines Loch, 4: ganzes Loch."""
    if stufe == 0:
        for p in FLECK:
            bild.setze(*p, ANGEWEHT)
        return
    if stufe == 1:                             # weggehämmert, ein Rest Schnee bleibt
        for p in FLECK[:2] + FLECK[-1:]:
            bild.setze(*p, ANGEWEHT)
        return
    if stufe == 2:
        bild.setze(LOCH_X, LOCH_Y, HOLZ_HELL)
        bild.setze(LOCH_X + 1, LOCH_Y, HOLZ_HELL)
        return
    if stufe == 3:                             # kleines Loch, unten und rechts frisches Holz
        bild.rechteck(LOCH_X, LOCH_Y, 2, 1, LOCH)
        bild.rechteck(LOCH_X, LOCH_Y + 1, 2, 1, HOLZ_HELL)
        bild.setze(LOCH_X + 2, LOCH_Y, HOLZ_HELL)
        return
    bild.rechteck(LOCH_X, LOCH_Y, 2, 2, LOCH)    # ganzes Loch, oben und rechts frisches Holz
    bild.rechteck(LOCH_X, LOCH_Y - 1, 2, 1, HOLZ_HELL)
    bild.rechteck(LOCH_X + 2, LOCH_Y, 1, 3, HOLZ_HELL)
    bild.setze(LOCH_X + 1, LOCH_Y + 2, HOLZ_HELL)


def splitter(bild, f, salve, art):
    """Späne und Schneekrümel der Schläge einer Salve (feste Zufallswerte je Schlag): sie fliegen
    über und unter dem Kopf nach links vor den Himmel oder über den Stamm nach rechts hinaus."""
    a, e = salve
    for start in range(max(a, f - 14), min(f, e - 1) + 1):
        if (start - a) % 2:
            continue
        z = random.Random(start)
        t = f - start
        vx = z.choice([-1, -1, 1]) * z.uniform(0.7, 1.3)
        vy = z.choice([-1.1, -0.8, 0.3])
        x = LOCH_X + 0.5 + vx * t
        y = LOCH_Y + vy * t + 0.09 * t * t
        farbe = KRUEMEL if art == "schnee" or z.random() < 0.35 else SPAN
        if farbe == SPAN and STAMM_X <= x < STAMM_X + STAMM_B:
            continue                           # dunkle Späne vor dunkler Rinde: nicht zeichnen
        bild.setze(x, y, farbe)


def klopf(bild, spitze):
    """Kurze Klopf-Striche rechts neben der Schnabelspitze."""
    x, y = spitze
    bild.linie(x + 2, y - 2, x + 3, y - 3, KLOPF)
    bild.setze(x + 3, y, KLOPF)
    bild.setze(x + 4, y, KLOPF)
    bild.linie(x + 2, y + 2, x + 3, y + 3, KLOPF)


def larve(bild, spitze, laenge, f):
    """Larve hängt von der Schnabelspitze hinunter (vor der dunklen Rinde); das Ende zappelt."""
    x, y = spitze
    for k in range(laenge):
        zappel = ((f // 2) % 2) * 2 - 1 if k == 3 else 0
        bild.setze(x + zappel, y + 1 + k, LARVE)


def bilder():
    liste = []
    for f in range(255):
        bild = Bild()
        hintergrund(bild)

        # Zustand des Lochs
        if f < SALVEN[0][0] + 4 or f >= BOE[1]:
            stufe = 0
        elif f < SALVEN[1][0] + 6:
            stufe = 1
        elif f < SALVEN[2][0] + 6:
            stufe = 2
        elif f < SALVEN[3][0] + 6:
            stufe = 3
        else:
            stufe = 4
        if BOE[0] <= f < BOE[1]:                # Böe: Flocken fliegen von links an, Fleck wächst zu
            loch(bild, 4)
            for i, (p, (verzug, dy)) in enumerate(zip(FLECK, FLOCKEN_BOE)):
                ankunft = BOE[0] + 4 + i * 2 + round(verzug * 3)
                if f >= ankunft:
                    bild.setze(*p, ANGEWEHT)
                else:
                    x = p[0] - (ankunft - f) * 3
                    bild.setze(x, p[1] + dy * ((f // 2) % 2), KRUEMEL)
            # ein paar Flocken treiben am Stamm vorbei
            for k in range(3):
                x = (f - BOE[0]) * 3 - 8 - k * 11
                if x < STAMM_X:
                    bild.setze(x, 8 + k * 2 + (f + k) % 2, KRUEMEL)
        else:
            loch(bild, stufe)

        if FLUG_AB <= f < LANDUNG - 3:          # Wellenflug von links
            t = (f - FLUG_AB) / (LANDUNG - 3 - FLUG_AB)
            x = round(-13 + 30 * t)
            phase = (f - FLUG_AB) % 10
            welle = round(1.5 * math.sin((f - FLUG_AB) / 10 * 2 * math.pi))
            if phase < 6:                       # Flügelschläge
                zeichne(bild, x, SPECHT_Y + 3 + welle, FLUG_OBEN if f % 2 else FLUG_UNTEN)
            else:                               # angelegt, gleitet
                zeichne(bild, x, SPECHT_Y + 3 + welle, FLUG_ZU)
        elif LANDUNG - 3 <= f < LANDUNG:        # richtet sich auf und bremst mit den Flügeln
            n = LANDUNG - f
            x0, y0 = SPECHT_X - n, SPECHT_Y + n
            specht(bild, x0, y0, sprung=True)
            zeichne(bild, x0 - 3, y0 + (1 if f % 2 else 5), FLUEGEL_OBEN if f % 2 else FLUEGEL_UNTEN)
        elif LANDUNG <= f < HUEPFT_AB + HUEPF_TAKT * HUEPFER:
            kopf_dx, kopf_dy = 0, 0
            salve = next((s for s in SALVEN if s[0] <= f < s[1]), None)
            schlag = salve is not None and (f - salve[0]) % 2 == 0
            if salve is not None:
                kopf_dx = 1 if schlag else -1
            elif LANDUNG <= f < LANDUNG + 3:   # landet: kurz zurückgelehnt
                kopf_dx = -1
            elif f < SALVEN[0][0] and (f // 4) % 2:   # schaut sich um
                kopf_dy = -1
            elif SALVEN[0][1] <= f < SALVEN[-1][1] and (f // 3) % 3 == 0:   # Pause: Kopf hoch
                kopf_dy = -1
            elif STOCHERT[0] <= f < STOCHERT[1]:
                kopf_dx = 1 + (f // 2) % 2      # stochert im Loch
            elif ZIEHT <= f < SCHLUCKT[0]:
                kopf_dy = -1 if f < ZIEHT + 3 else 0   # zieht die Larve heraus
            elif SCHLUCKT[0] <= f < SCHLUCKT[1]:
                kopf_dy = -1 if (f // 3) % 2 else 0   # schluckt mit Kopfrucken
            elif SCHLUCKT[1] <= f < HUEPFT_AB and (f // 3) % 2:
                kopf_dy = -1                    # zufrieden
            y0, sprung = SPECHT_Y, False
            if f >= HUEPFT_AB:
                n, t = divmod(f - HUEPFT_AB, HUEPF_TAKT)
                y0 = SPECHT_Y - 2 * n - (1 if t == 0 else 2)      # halber Sprung, dann gelandet
                sprung = t < 2
            spitze = specht(bild, SPECHT_X, y0, kopf_dx, kopf_dy, sprung)
            if STOCHERT[0] <= f < STOCHERT[1]:  # Schnabel steckt im Loch
                bild.setze(LOCH_X, LOCH_Y, LOCH)
                bild.setze(LOCH_X + 1, LOCH_Y, LOCH)
            if ZIEHT <= f < SCHLUCKT[0]:
                larve(bild, spitze, 4, f)
            elif SCHLUCKT[0] <= f < SCHLUCKT[1]:
                larve(bild, spitze, 4 - (f - SCHLUCKT[0]) * 4 // (SCHLUCKT[1] - SCHLUCKT[0]), f)
            if schlag:
                klopf(bild, spitze)
        # Späne und Krümel fliegen nach jedem Schlag noch ein Stück
        for salve in SALVEN:
            if salve[0] <= f < salve[1] + 12:
                splitter(bild, f, salve, "schnee" if salve == SALVEN[0] else "rinde")
        liste.append(bild)
    return liste
