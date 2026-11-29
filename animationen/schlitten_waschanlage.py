"""Schlitten-Waschanlage: Beim Weihnachtsmann im Wichteldorf steht eine Waschhalle. Der etwas
schmutzige rote Schlitten (graue Flecken) rollt auf der Schiene hinein und hält in der Mitte. Aus
den Düsen an der Decke rieselt Schaum, auf dem Schlitten quillt ein weißer Schaumberg. Die blaue
und die grüne Bürstenwalze fahren drehend über den Schlitten hin und zurück und schrubben die
Flecken weg. Wasserstrahlen spülen den Schaum ab, die Trockenhaube senkt sich, Luft bläst, die
letzten Tropfen fliegen seitlich weg – und von hinten nach vorn wird der Schlitten glänzend rot.
Die Lampe am Ausgang springt auf Grün, der Schlitten rollt heraus, funkelt und blitzt, der Wichtel
draußen reckt den Daumen hoch und winkt ihm nach, als er davonrollt. Gleich darauf kommt der
nächste schmutzige Schlitten – 255 Bilder, die Runde schließt ohne Sprung.

Sparsam gezeichnet (29.11.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum schwarzer Himmel mit nur einem Stern (jeder weitere
kostet fast 2 KB), die Halle als offener Schnitt mit einfarbigem dunklem Innenraum, Dach, Schiene
und Boden aus durchgehenden Zeilen, Bürstenwalzen mit waagerechten Streifen (gleiche
Nachbarspalten, nur drei Drehphasen, und sie drehen sich nur beim Waschen), Wasser und Luft nur
in wenigen Spalten. Kein Braun (Kufen golden, Gesicht blass), keine Schrift, keine Marken.

0–40     der schmutzige Schlitten rollt auf der Schiene herein und hält in der Halle
42–72    Schaum rieselt aus den Düsen, der Schaumberg wächst
72–128   die Bürstenwalzen fahren drehend über den Schlitten hin und zurück, die Flecken verschwinden
128–158  Wasserstrahlen spülen den Schaum ab, unter dem Schlitten eine Pfütze
158–184  die Trockenhaube senkt sich und bläst, Tropfen fliegen weg, der Schlitten wird glänzend
182–206  die Lampe springt auf Grün, der Schlitten rollt heraus
206–236  er funkelt, der Wichtel reckt den Daumen hoch
236–254  der Schlitten rollt davon, der Wichtel winkt
"""
import math

from basis import B, GRUEN, HAUT, ROT, WEISS, Bild, dimmen

NAME = "schlitten_waschanlage"
TITEL = "Schlitten in der Waschanlage"
MODELL = "Opus 5.5 hoch"

# ── Farben ─────────────────────────────────────────────────────────
HIMMEL = (0, 0, 0)
STERN = (255, 240, 200)
STERNE = [(52, 0, 17, 85)]                    # x, y, Phase, Periode (teilt 255)
KANTE = (190, 200, 235)                        # Schnee auf dem Dach und am Boden
BODEN = (90, 100, 145)                         # Schnee darunter, gedämpft
DACH = (120, 0, 20)
WAND = (70, 80, 120)
INNEN = (0, 8, 36)                             # Innenraum der Halle: dunkel, aber nicht schwarz
DECKE = (45, 45, 65)
DUESE = (150, 150, 170)
SCHIENE = (110, 110, 130)
ESTRICH = (40, 40, 55)                         # Hallenboden
LAMPE_ROT = (255, 0, 0)
LAMPE_GRUEN = (0, 230, 40)

KORB_MATT = (150, 10, 10)                      # schmutzig: stumpfes Rot
KORB_MATT_DUNKEL = (80, 0, 10)
KORB = (235, 0, 15)                            # sauber: leuchtend rot
KORB_DUNKEL = (120, 0, 15)
KORB_GLANZ = (255, 110, 110)                   # heller Rand oben: glänzt
KUFE_MATT = (150, 110, 30)
KUFE = (255, 170, 0)
FLECK = (95, 95, 105)                          # graue Schmutzflecken
SCHAUM = (230, 235, 255)
SCHAUM_TIEF = (150, 160, 205)
WASSER = (0, 130, 230)
WASSER_HELL = (120, 210, 255)
LUFT = (85, 90, 120)
HAUBE = (120, 120, 140)
HAUBE_DUNKEL = (50, 50, 65)
FUNKE = (255, 255, 255)
FUNKE_ARM = (255, 220, 110)

BLAU_HELL, BLAU_DUNKEL = (0, 70, 255), (0, 20, 110)                 # Bürstenwalzen
GRUEN_HELL, GRUEN_DUNKEL = (0, 190, 30), (0, 70, 10)

PUPILLE = (50, 25, 10)
STIEFEL = (150, 0, 20)
FAEUSTLING = (255, 200, 0)

# ── Ort ────────────────────────────────────────────────────────────
HALLE_L, HALLE_R = 10, 43                      # Außenkanten der Wände (je zwei Spalten breit)
SCHIENE_Y = 13                                 # Kufen stehen auf Zeile 12
SX = 21                                        # linke Kante des Schlittens beim Waschen
SX_RAUS = 43                                   # … draußen vor dem Wichtel
SY = 6                                         # oberste Zeile des Schlittens
DUESEN = [17, 21, 25, 29, 33, 37]              # Düsen an der Decke (Schaum und Wasser)
PARK_BLAU, PARK_GRUEN = 13, 38                 # hier warten die Bürsten (linke Spalte, drei breit)
BUERSTE_OBEN, BUERSTE_UNTEN = 4, 12
WICHTEL_X = 57

# ── Ablauf ─────────────────────────────────────────────────────────
T_DA = 40
T_SCHAUM, T_BUERSTE, T_WASSER, T_FOEHN, T_RAUS = 42, 72, 128, 158, 184
T_DRAUSSEN, T_DAUMEN, T_DAUMEN_ENDE, T_WEG = 206, 208, 236, 236
RUNDE = 255

# ── Figuren ────────────────────────────────────────────────────────
# Schlitten (Blick nach rechts, 13 breit, Zeilen 6 bis 12): r Kasten, d dunkel (Unterseite), k Kufe
SCHLITTEN = ["r............",
             "rr...........",
             "rrr......rr..",
             "rrrrrrrrrrr..",
             "rrrrrrrrrrr.k",
             "ddddddddddd.k",
             "kkkkkkkkkkkk."]
FLECKEN = [(1, 2), (4, 3), (5, 3), (8, 4), (9, 3), (2, 4), (6, 5), (10, 4)]   # (Spalte, Zeile) im Schlitten
OBEN = [min(z for z in range(7) if SCHLITTEN[z][c] != ".") for c in range(13)]  # oberste Zeile je Spalte
SCHAUMBERG = [1, 2, 2, 3, 3, 2, 3, 3, 2, 3, 2, 2, 1]                # Schaumhöhe je Spalte
SCHAUM_SEITE = [(1, 4), (4, 4), (7, 5), (10, 4), (3, 5)]            # Schaumflocken an der Seitenwand
FUNKEN = [(0, -1, 0), (9, 1, 6), (5, 3, 11), (12, 3, 3), (2, 4, 9)]  # (Spalte, Zeile, Phase)

# Wichtel (Blick nach rechts, wird gespiegelt): w Bommel/Bart, r Mütze, h Gesicht, a Auge,
# g Gewand, b Stiefel, y Fäustling
W_STEHT = ["w......", ".rr....", ".rrr...", ".hah...", ".gww...", ".ggg...", ".ggg...", ".b.b..."]
W_DAUMEN = ["w......", ".rr..y.", ".rrr.y.", ".hah.yy", ".gwwgyy", ".ggg...", ".ggg...", ".b.b..."]
W_DAUMEN_TIEF = ["w......", ".rr....", ".rrr.y.", ".hah.y.", ".gwwgyy", ".ggg.yy", ".ggg...", ".b.b..."]
W_WINKT = [["w......", ".rr..y.", ".rrr.g.", ".hah.g.", ".gwwg..", ".ggg...", ".ggg...", ".b.b..."],
           ["w......", ".rr.y..", ".rrrg..", ".hahg..", ".gwg...", ".ggg...", ".ggg...", ".b.b..."]]
W_FARBEN = {"w": WEISS, "r": ROT, "h": HAUT, "a": PUPILLE, "g": GRUEN, "b": STIEFEL, "y": FAEUSTLING}


def sanft(t):
    t = max(0.0, min(1.0, t))
    return t * t * (3 - 2 * t)


def schlitten_x(f):
    if f < T_DA:                                                     # rollt herein und bremst
        t = f / T_DA
        return round(-13 + (SX + 13) * (1 - (1 - t) ** 2))
    if f < T_RAUS:
        return SX
    if f < T_DRAUSSEN:
        return round(SX + (SX_RAUS - SX) * sanft((f - T_RAUS) / (T_DRAUSSEN - T_RAUS)))
    if f < T_WEG:
        return SX_RAUS
    t = (f - T_WEG) / (RUNDE - 1 - T_WEG)                            # rollt davon, schneller werdend
    return round(SX_RAUS + (B + 1 - SX_RAUS) * t * t)


def buersten(f):
    """Linke Spalte der blauen und der grünen Walze, und ob sie sich drehen."""
    if T_BUERSTE <= f < T_WASSER:
        u = (f - T_BUERSTE) / (T_WASSER - T_BUERSTE)
        weg = 18 * (1 - math.cos(2 * math.pi * u)) / 2
        return round(PARK_BLAU + weg), round(PARK_GRUEN - weg), True
    return PARK_BLAU, PARK_GRUEN, False


def walze(bild, x, f, hell, dunkel, dreht):
    """Bürstenwalze, drei Spalten breit, waagerecht gestreift; beim Drehen wandern die Streifen."""
    phase = f % 3 if dreht else 0
    bild.rechteck(x + 1, 3, 1, 1, DUESE)                             # Aufhängung an der Deckenschiene
    for y in range(BUERSTE_OBEN, BUERSTE_UNTEN + 1):
        bild.rechteck(x, y, 3, 1, dunkel if (y + phase) % 3 == 0 else hell)


def schaumhoehe(f, c):
    """Wie hoch der Schaum über Spalte c des Schlittens steht."""
    if f < T_SCHAUM + 6:
        return 0
    if f < T_WASSER:
        return min(SCHAUMBERG[c], (f - T_SCHAUM - 6 - (c * 5) % 7) // 5 + 1)
    return max(0, min(SCHAUMBERG[c], SCHAUMBERG[c] - (f - T_WASSER - 4 - (c % 4) * 2) // 4))


def glaenzt(f, c):
    """Von hinten nach vorn wird der Schlitten unter der Trockenhaube glänzend."""
    return f >= T_FOEHN + 8 + c


def zeichne_schlitten(bild, f, x0):
    blau, gruen, dreht = buersten(f)
    reich_blau = blau + 2 if dreht else -99
    reich_gruen = gruen if dreht else 99
    if dreht:                                                        # so weit sind die Walzen schon gekommen
        u = min(0.5, (f - T_BUERSTE) / (T_WASSER - T_BUERSTE))
        weg = 18 * (1 - math.cos(2 * math.pi * u)) / 2
        reich_blau, reich_gruen = PARK_BLAU + 2 + weg, PARK_GRUEN - weg
    sauber = f >= T_WASSER
    for c in range(13):
        neu = glaenzt(f, c)
        farben = ({"r": KORB, "d": KORB_DUNKEL, "k": KUFE} if neu else
                  {"r": KORB_MATT, "d": KORB_MATT_DUNKEL, "k": KUFE_MATT})
        for z in range(7):
            ch = SCHLITTEN[z][c]
            if ch != ".":
                farbe = farben[ch]
                if neu and ch == "r" and z == OBEN[c] and z >= 2:
                    farbe = KORB_GLANZ                               # heller Rand oben
                bild.setze(x0 + c, SY + z, farbe)
    for c, z in FLECKEN:                                             # graue Flecken, bis die Walze sie wegschrubbt
        sx = SX + c
        weg = sauber or (dreht and (sx <= reich_blau or sx >= reich_gruen))
        if not weg and f < T_RAUS:
            bild.setze(x0 + c, SY + z, FLECK)


def zeichne_schaum(bild, f):
    for c in range(13):
        h = schaumhoehe(f, c)
        for k in range(h):
            bild.setze(SX + c, SY + OBEN[c] - 1 - k, SCHAUM if k == h - 1 else SCHAUM_TIEF)
    for i, (c, z) in enumerate(SCHAUM_SEITE):                        # Flocken an der Seite
        if T_SCHAUM + 12 + i * 3 <= f < T_WASSER + 6 + i * 3:
            bild.setze(SX + c, SY + z, SCHAUM)


def oberflaeche(f, x):
    """Erste belegte Zeile unter der Decke in Spalte x (Schlitten mit Schaum oder Boden)."""
    c = x - SX
    if 0 <= c < 13:
        return SY + OBEN[c] - schaumhoehe(f, c)
    return SCHIENE_Y


def kulisse(bild, f):
    for x, y, phase, periode in STERNE:                              # der Stern funkelt langsam
        bild.setze(x, y, dimmen(STERN, 1.0 if (f + phase) % periode < periode * 0.6 else 0.5))
    # Halle: Dach mit Schnee, Wände über den Toren, dunkler Innenraum, Deckenschiene mit Düsen
    bild.rechteck(HALLE_L + 2, 0, HALLE_R - HALLE_L - 3, 1, KANTE)
    bild.rechteck(HALLE_L, 1, HALLE_R - HALLE_L + 1, 1, DACH)
    bild.rechteck(HALLE_L - 1, 2, HALLE_R - HALLE_L + 3, 1, DACH)
    bild.rechteck(HALLE_L, 3, 2, 2, WAND)
    bild.rechteck(HALLE_R - 1, 3, 2, 2, WAND)
    bild.rechteck(HALLE_L + 2, 3, HALLE_R - HALLE_L - 3, 1, DECKE)
    bild.rechteck(HALLE_L + 2, 4, HALLE_R - HALLE_L - 3, SCHIENE_Y - 4, INNEN)
    for x in DUESEN:
        bild.setze(x, 3, DUESE)
    # Lampe am Ausgang: rot, solange gewaschen wird
    bild.rechteck(HALLE_R + 1, 3, 2, 2, LAMPE_ROT if T_DA <= f < T_FOEHN + 24 else LAMPE_GRUEN)
    # Schiene, Hallenboden, Schnee draußen
    bild.rechteck(0, SCHIENE_Y, B, 1, SCHIENE)
    bild.rechteck(0, 14, B, 1, KANTE)
    bild.rechteck(0, 15, B, 1, BODEN)
    bild.rechteck(HALLE_L, 14, HALLE_R - HALLE_L + 1, 2, ESTRICH)


def strahlen(bild, f, schaum):
    """Schaum rieselt (einzelne Flocken) oder Wasser strömt (gestrichelte Strahlen) aus den Düsen."""
    for x in DUESEN:
        unten = oberflaeche(f, x)
        for y in range(4, unten):
            if schaum:
                if (y - f // 2 + x) % 4 == 0:
                    bild.setze(x, y, SCHAUM)
            elif (y - f) % 3:
                bild.setze(x, y, WASSER)
        if not schaum:                                               # es spritzt
            seite = 1 if f % 2 else -1
            bild.setze(x + seite, unten - 1, WASSER_HELL)


def foehn(bild, f):
    """Trockenhaube: senkt sich, bläst, hebt sich wieder; seitlich fliegen Tropfen weg."""
    t = f - T_FOEHN
    tief = min(2, t // 3, (T_RAUS - 2 - f) // 3)
    if tief < 0:
        return
    for y in range(3, 4 + tief):
        bild.rechteck(SX - 1, y, 15, 1, HAUBE)
    bild.rechteck(SX - 1, 3 + tief, 15, 1, HAUBE_DUNKEL)             # Unterseite mit den Luftschlitzen
    if tief == 2:
        for x in range(SX + 1, SX + 13, 3):                          # Luftstöße
            for y in range(6, oberflaeche(f, x)):
                if (y - f) % 3 == 0:
                    bild.setze(x, y, LUFT)
        if t < 20:                                                   # Tropfen fliegen nach beiden Seiten weg
            for k in range(3):
                w = (t + k * 4) % 12
                bild.setze(SX - 1 - w, 9 + k, WASSER_HELL)
                bild.setze(SX + 13 + w, 8 + k, WASSER_HELL)


def pfuetze(bild, f):
    if T_WASSER + 4 <= f < T_FOEHN + 14:
        breite = min(8, (f - T_WASSER) // 3)
        bild.rechteck(SX + 6 - breite, 14, 2 * breite + 1, 1, WASSER)


def funkeln(bild, f, x0):
    """Glanzlicht wandert über den Kasten, Funken blitzen auf."""
    if f < T_RAUS:
        return
    p = (f - T_RAUS) % 18
    if p < 13:
        for z in (3, 4):
            c = p - (z - 3)
            if 0 <= c < 11:
                bild.setze(x0 + c, SY + z, FUNKE)
    for c, z, phase in FUNKEN:
        k = (f + phase) % 14
        x, y = x0 + c, SY + z
        if k < 5:
            bild.setze(x, y, FUNKE)
            if 1 <= k <= 3:
                for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    bild.setze(x + dx, y + dy, FUNKE_ARM)


def wichtel(bild, f):
    if T_DAUMEN <= f < T_DAUMEN_ENDE:
        figur = W_DAUMEN if (f - T_DAUMEN) // 5 % 2 == 0 else W_DAUMEN_TIEF
    elif T_WEG + 4 <= f < RUNDE - 2:
        figur = W_WINKT[(f // 4) % 2]
    else:
        figur = W_STEHT
    bild.figur(WICHTEL_X, 5, figur, W_FARBEN, spiegeln=True)


def bilder():
    liste = []
    for f in range(RUNDE):
        bild = Bild(HIMMEL)
        kulisse(bild, f)
        blau, gruen, dreht = buersten(f)
        x0 = schlitten_x(f)
        if not dreht:                                                # ruhende Walzen stehen hinten
            walze(bild, blau, f, BLAU_HELL, BLAU_DUNKEL, False)
            walze(bild, gruen, f, GRUEN_HELL, GRUEN_DUNKEL, False)
        pfuetze(bild, f)
        wichtel(bild, f)
        zeichne_schlitten(bild, f, x0)
        if T_SCHAUM <= f < T_FOEHN:
            zeichne_schaum(bild, f)
        if dreht:                                                    # beim Schrubben vor dem Schlitten
            walze(bild, blau, f, BLAU_HELL, BLAU_DUNKEL, True)
            walze(bild, gruen, f, GRUEN_HELL, GRUEN_DUNKEL, True)
        if T_SCHAUM <= f < T_SCHAUM + 34:
            strahlen(bild, f, schaum=True)
        if T_WASSER <= f < T_FOEHN - 2:
            strahlen(bild, f, schaum=False)
        if T_FOEHN <= f < T_RAUS:
            foehn(bild, f)
        funkeln(bild, f, x0)
        liste.append(bild)
    return liste
