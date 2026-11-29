"""Zimtsterne, ganz nah auf der Arbeitsplatte: Links liegt der dunkle Zimtteig ausgerollt, rechts
das Blech. Eine Hand drückt die Sternform in den Teig und hebt sie wieder ab – der Stern ist
ausgestochen. Ein Löffel streicht Zeile für Zeile weiße Glasur darauf, dann schiebt die Hand den
Stern mit dem Tortenheber hinüber aufs Blech. So wandert Stern um Stern in zwei Reihen aufs Blech,
bis sechs weiße Sterne darauf liegen; sie glänzen nacheinander auf. Das volle Blech gleitet hinaus,
ein leeres kommt nach, und das Nudelholz rollt die Löcher im Teig wieder zu – die Runde geht ohne
Sprung in sich über, 255 Bilder.

Sparsam gezeichnet (29.11.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum schwarze Arbeitsplatte, Teig und Blech als glatte
Flächen, sechs gleiche Sterne in festem Raster (jede Kopie kostet fast nichts), Hände, Löffel und
Nudelholz aus wenigen Pixeln. Der Zimtteig bleibt sehr dunkel (Braun leuchtet auf den LEDs sonst
orange); der Blickfang ist die weiße Glasur. Kein Text.
"""
import math

from basis import HAUT, HELLBRAUN, WEISS, Bild, dimmen

NAME = "zimtsterne"
TITEL = "Zimtsterne ausstechen"
MODELL = "Opus 5.5 hoch"

RUNDE = 255

# ── Farben ─────────────────────────────────────────────────────────
PLATTE = (0, 0, 0)                             # Arbeitsplatte
TEIG = HELLBRAUN                               # Zimtteig: sehr dunkel, sonst leuchtet er orange
GLASUR = (205, 210, 235)                       # weißer Eischnee-Zucker-Guss
NASS = WEISS                                   # frisch gestrichen glänzt er
BLECH = (34, 34, 46)
BLECHRAND = (110, 115, 145)
STAHL = (190, 195, 215)                        # Sternform, Löffel, Tortenheber
HEBER = (95, 100, 125)                         # Blatt des Tortenhebers unter dem Stern
GRIFF = (60, 60, 75)
AERMEL = (170, 20, 30)                         # rote Bäckerjacke
HOLZ = (150, 121, 100)                         # Nudelholz: blasses Holz
HOLZ_GRIFF = (90, 70, 55)
FUNKE = (255, 240, 190)

# Stern 7×7 (x Teig)
STERN = ["...x...",
         "..xxx..",
         "xxxxxxx",
         ".xxxxx.",
         "..xxx..",
         ".xx.xx.",
         ".x...x."]
STERN_PX = [(x, y) for y, z in enumerate(STERN) for x, c in enumerate(z) if c == "x"]
# Schnittlinie: Pixel neben dem Stern (außerhalb) – hier sitzt die Form, hier bleibt ein Spalt
SCHNITT_PX = sorted({(x + dx, y + dy) for x, y in STERN_PX for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))}
                    - set(STERN_PX))

# Teig links (Spalten 0 bis 24), Blech rechts (Rand 33 und 63)
TEIG_BIS = 24
BLECH_X0, BLECH_X1 = 33, 63
REIHEN = [1, 8]                                # obere Zeile der Sterne
TEIG_SPALTEN = [1, 9, 17]
BLECH_SPALTEN = [36, 45, 54]
# Reihenfolge: obere Reihe von links nach rechts, dann die untere
PLAETZE = [(TEIG_SPALTEN[s], BLECH_SPALTEN[s], REIHEN[r]) for r in range(2) for s in range(3)]

# Ablauf
T_ROLLEN = 20                                  # 0 … 19: Nudelholz rollt die Löcher zu
T_STERN = 20                                   # ab hier je Stern JE Bilder
JE = 34
T_GLANZ = T_STERN + 6 * JE                     # 224 … 239: die Sterne glänzen
T_RAUS, T_REIN = 240, 247                      # Blech gleitet hinaus, das leere herein
# innerhalb eines Sterns
S_RUNTER, S_DRUCK, S_HOCH, S_LOEFFEL, S_HEBER, S_FAHRT, S_ENDE = 0, 5, 8, 12, 21, 23, 33


def weich(a):
    a = max(0.0, min(1.0, a))
    return 0.5 - 0.5 * math.cos(math.pi * a)


def stern(bild, x0, y0, farbe):
    for x, y in STERN_PX:
        bild.setze(x0 + x, y0 + y, farbe)


def arm_oben(bild, x, y, breit=3):
    """Hand von oben (breit × 2) bei y, darüber der Ärmel bis zum Rand."""
    bild.rechteck(x, y, breit, 2, HAUT)
    bild.rechteck(x, 0, breit, max(0, y), AERMEL)


def sternform(bild, x0, y0):
    """Ausstecher (Stahlrand um den Stern) mit der Hand obendrauf."""
    for x, y in SCHNITT_PX:
        bild.setze(x0 + x, y0 + y, STAHL)
    arm_oben(bild, x0 + 2, y0 + 2)


def loeffel(bild, x, y):
    """Löffel mit Glasur bei (x, y), Stiel schräg nach rechts oben, Hand am Ende."""
    bild.rechteck(x, y, 2, 1, WEISS)
    bild.setze(x - 1, y, STAHL)
    bild.setze(x + 2, y, STAHL)
    for k in range(1, 4):
        bild.setze(x + 2 + k, y - k, STAHL)
    hx, hy = x + 5, y - 5
    bild.rechteck(hx, hy, 3, 2, HAUT)
    bild.rechteck(hx, 0, 3, max(0, hy), AERMEL)


def tortenheber(bild, x0, y0):
    """Blatt unter dem Stern (ein Pixel Rand), Griff nach links, Hand am Griff."""
    bild.rechteck(x0 - 1, y0 - 1, 9, 9, HEBER)
    bild.rechteck(x0 - 6, y0 + 3, 5, 1, GRIFF)
    bild.rechteck(x0 - 9, y0 + 2, 3, 3, HAUT)
    bild.rechteck(x0 - 12, y0 + 2, 3, 3, AERMEL)                    # Ärmelstulpe


def blech(bild, schub):
    breite = BLECH_X1 - BLECH_X0 + 1
    bild.rechteck(BLECH_X0 + schub, 0, breite, 16, BLECHRAND)
    bild.rechteck(BLECH_X0 + 1 + schub, 1, breite - 2, 14, BLECH)


def nudelholz(bild, x):
    x = round(x)
    bild.rechteck(x, 0, 3, 16, HOLZ)
    bild.rechteck(x + 1, 0, 1, 1, HOLZ_GRIFF)
    bild.rechteck(x + 1, 15, 1, 1, HOLZ_GRIFF)


def bilder():
    liste = []
    for f in range(RUNDE):
        bild = Bild(PLATTE)

        # ── Blech ──
        if f < T_RAUS:
            schub = 0
        elif f < T_REIN:                                             # volles Blech fährt hinaus
            schub = round(31 * ((f - T_RAUS + 1) / (T_REIN - T_RAUS)) ** 2)
        else:                                                        # leeres bremst herein
            schub = round(31 * ((RUNDE - f) / (RUNDE - T_REIN + 1)) ** 2)
        blech(bild, schub)

        # ── Teig, Löcher vom letzten Mal (das Nudelholz rollt sie zu) ──
        bild.rechteck(0, 0, TEIG_BIS + 1, 16, TEIG)
        if f < T_ROLLEN:
            if f < 12:
                rx = -2 + f * 2.4
            else:
                rx = 26.8 - (f - 11) * 3.7
            zu = -2 + min(f, 11) * 2.4                               # bis hierhin glatt gerollt
        else:
            rx, zu = None, None

        voll = f >= T_REIN                                           # das neue Blech ist leer
        for k, (tx, bx, y0) in enumerate(PLAETZE):
            t = f - T_STERN - k * JE                                 # Zeit dieses Sterns
            if f < T_ROLLEN:
                if tx + 3 > zu + 1:                                  # noch nicht überrollt: Loch
                    stern(bild, tx, y0, PLATTE)
                continue
            if t < 0:
                continue
            if S_DRUCK + 1 <= t < S_FAHRT:                           # ausgestochen: Spalt rundherum
                for x, y in SCHNITT_PX:
                    if x + tx <= TEIG_BIS:
                        bild.setze(tx + x, y0 + y, PLATTE)
            if t >= S_FAHRT:                                         # Stern weg: Loch in Sternform
                stern(bild, tx, y0, PLATTE)

        # ── Sterne auf dem Blech ──
        if not voll:
            for k, (tx, bx, y0) in enumerate(PLAETZE):
                t = f - T_STERN - k * JE
                if t >= S_ENDE:
                    stern(bild, bx + schub, y0, GLASUR)

        # ── der Stern in Arbeit ──
        k = (f - T_STERN) // JE
        if T_STERN <= f < T_GLANZ:
            tx, bx, y0 = PLAETZE[k]
            t = (f - T_STERN) % JE
            if t < S_FAHRT:                                          # liegt im Teig
                glasiert = 0 if t < S_LOEFFEL else min(7, t - S_LOEFFEL + 1)
                if t >= S_HEBER:
                    tortenheber(bild, tx, y0)
                for x, y in STERN_PX:
                    if y < glasiert:
                        farbe = NASS if y >= glasiert - 2 and t < S_HEBER else GLASUR
                    else:
                        farbe = TEIG
                    bild.setze(tx + x, y0 + y, farbe)
            if t < S_DRUCK:                                          # Form kommt von oben
                sternform(bild, tx, y0 - (S_DRUCK - t) * 3)
            elif t < S_HOCH:                                         # drückt
                sternform(bild, tx, y0)
            elif t < S_LOEFFEL:                                      # hebt ab
                sternform(bild, tx, y0 - (t - S_HOCH + 1) * 4)
            elif t < S_HEBER:                                        # Löffel streicht Zeile für Zeile
                zeile = min(6, t - S_LOEFFEL)
                spalten = [x for x, y in STERN_PX if y == zeile]
                lx = spalten[0] if t % 2 else spalten[-1] - 1
                loeffel(bild, tx + lx, y0 + zeile)
            elif t < S_ENDE:                                         # mit dem Tortenheber aufs Blech
                a = weich((t - S_FAHRT + 1) / (S_ENDE - S_FAHRT))
                x = round(tx + (bx - tx) * a)
                if t >= S_FAHRT:
                    tortenheber(bild, x, y0)
                    stern(bild, x, y0, GLASUR)

        # ── fertig: die Sterne glänzen nacheinander ──
        if T_GLANZ <= f < T_RAUS + 3:
            g = f - T_GLANZ
            for k, (tx, bx, y0) in enumerate(PLAETZE):
                h = g - k * 2
                if 0 <= h < 6:
                    cx, cy = bx + schub + 3, y0 + 2
                    stern(bild, bx + schub, y0, NASS if 1 <= h < 4 else GLASUR)
                    arm = 2 if 2 <= h < 4 else 1                     # Funke an der rechten Zacke
                    for d in range(1, arm + 1):
                        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                            bild.setze(cx + 4 + dx * d, cy - 1 + dy * d, dimmen(FUNKE, 0.7 if d == 1 else 0.4))
                    bild.setze(cx + 4, cy - 1, WEISS)

        if rx is not None and rx < 27:
            nudelholz(bild, rx)
        liste.append(bild)
    return liste
