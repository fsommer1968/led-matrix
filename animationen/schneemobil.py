"""Schneemobil: Weite verschneite Ebene im hohen Norden unter klarem Himmel, tief am Horizont eine
blasse Wintersonne hinter flachen Fjällhügeln. Ein knallgelbes Schneemobil mit roter Seite, Kufe und
Raupe saust von links nach rechts, auf dem Sitz der Fahrer in roter Jacke mit weißem Helm und
blauem Visier; hinter der Raupe weht eine lange Schneefahne. Es klettert eine Schneewelle hinauf,
hebt ab (die Federung streckt sich), fliegt ein Stück, landet federnd und lässt den Schnee nach
beiden Seiten spritzen. Die Kamera zieht mit: der Boden mit Welle und Markierstangen wandert nach
links, die Hügel hinten nur halb so schnell (Parallaxe), die Sonne steht fest. Hinter dem
Schneemobil bleibt eine dunkle Spur, über der Welle eine Lücke; danach verweht der Wind die Spur
langsam in Stufen, ein paar Flocken treiben über die Ebene. Die Runde geht ohne Sprung in sich
über – 255 Bilder.

Anders als Pistenraupe (Nacht, Hang, Cordspur), Schneepflug (Dorfstraße) und Hundeschlitten
(Gespann bleibt stehen, Landschaft zieht vorbei): hier fährt das Fahrzeug selbst durchs Bild, die
Kamera folgt nur halb, und es gibt einen Sprung.

Sparsam gezeichnet (29.11.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum Himmel und Ebene in waagerechten Bändern, die Hügel
als Muster von 32 Spalten, das um genau eine Musterlänge weiterzieht (der Boden um zwei Stangen-
abstände), die Welle liegt am Anfang und am Ende der Runde außerhalb des Bildes, die Schneefahne
besteht aus wenigen weißen Flecken, die Spur ist eine einzige Zeile und verweht in Blöcken.
"""
import math

from basis import HAUT, WEISS, Bild, dimmen

NAME = "schneemobil"
TITEL = "Schneemobil im hohen Norden"
MODELL = "Opus 5.5 hoch"

# ── Farben ─────────────────────────────────────────────────────────
HIMMEL = [(0, 8, 46), (0, 8, 46), (0, 8, 46), (0, 26, 86), (0, 26, 86),
          (14, 52, 124), (14, 52, 124), (80, 74, 150), (80, 74, 150)]   # Zeilen 0–8: klar, unten heller
SONNE = (255, 175, 60)
KAMM = (120, 136, 192)                         # Hügelkamm hinten
FERN = (36, 48, 98)                            # Hügel, dunkel (große Fläche)
HORIZONT = (104, 116, 170)                     # Zeile 9: ferne Ebene, etwas heller
EBENE = (74, 86, 138)                          # Ebene, gedämpft (große Fläche)
KANTE = (215, 225, 250)                        # Kamm der Schneewelle
WELLE_FARBE = (128, 140, 192)
SPUR = [(34, 42, 88), (50, 60, 108), (62, 74, 124)]   # frische Spur, dann zwei Stufen beim Verwehen
STANGE = (150, 150, 170)
STANGE_KOPF = (240, 20, 20)
STERN = (255, 240, 200)
STERNE = [(9, 0, 0, 51), (31, 1, 20, 85)]      # x, y, Phase, Periode (teilt 255)

GELB = (255, 205, 0)                           # Schneemobil
ROT = (235, 15, 10)
JACKE = (230, 0, 40)
HELM = (235, 238, 248)
VISIER = (0, 150, 255)
SCHEIBE = (70, 130, 190)
SITZ = (22, 22, 30)
KETTE = (58, 58, 74)
GLIED = (140, 140, 160)
KUFE = (170, 170, 192)

# Schneemobil (Blick nach rechts), 14 breit, 8 hoch: Zeilen 0–5 Aufbau, 6–7 Fahrwerk.
# h Helm, v Visier, g Gesicht, j Jacke, a Arm, w Scheibe, s Sitz, y gelb, r rot, k Raupe, l Kufe
AUFBAU = [".....hhh......",
          ".....hvv......",
          "....jjjg.w....",
          "...jjjjaaww...",
          "..sssjjyyyyyy.",
          ".rrrryyyyyyrr."]
FAHRWERK = [".kkkkkkk..l..l",
            "..kkkkk.lllll."]
FARBEN = {"h": HELM, "v": VISIER, "g": HAUT, "j": JACKE, "a": JACKE, "w": SCHEIBE, "s": SITZ,
          "y": GELB, "r": ROT, "k": KETTE, "l": KUFE}

# ── Ablauf ─────────────────────────────────────────────────────────
RUNDE = 255
LOS, ENDE = 8, 150                             # Kamera zieht von LOS bis ENDE mit
WEG = 80                                       # so weit zieht der Boden (zwei Stangenabstände)
TEMPO = 1.2                                    # Schneemobil, Spalten je Bild (in der Welt)
X_START = -16
BODEN = 14                                     # Zeile, auf der die Kufe aufsetzt
WELLE_X = 66                                   # Welle in der Welt: am Anfang rechts, am Ende links außerhalb
WELLE = [1, 1, 2, 2, 3, 3, 3, 2, 1]
ABSPRUNG = WELLE_X + 5                         # hier verlässt die Mitte des Schneemobils den Kamm
STEIG, FALL = 1.0, 1 / 6                       # Wurf: Anfangsgeschwindigkeit, Schwerkraft
STANGEN = 40                                   # Markierstangen alle 40 Spalten
HUEGEL = [1, 1, 2, 2, 3, 3, 4, 4, 4, 3, 3, 2, 2, 1, 1, 1, 1, 2, 2, 2, 3, 3, 3, 2, 2, 1, 1, 0, 0, 0, 1, 1]
VERWEHT = 92                                   # in so vielen Bildern nach ENDE ist die Spur fort


def glatt(t):
    t = max(0.0, min(1.0, t))
    return t * t * (3 - 2 * t)


def kamera(f):
    return WEG * glatt((f - LOS) / (ENDE - LOS))


def welt_x(f):
    return X_START + TEMPO * (f - LOS)


def boden(gx):
    i = gx - WELLE_X
    return WELLE[i] if 0 <= i < len(WELLE) else 0


T_AB = LOS + (ABSPRUNG - 7 - X_START) / TEMPO        # Absprung (Bildnummer, nicht ganzzahlig)
H_AB = boden(ABSPRUNG)
FLUG = (STEIG + math.sqrt(STEIG ** 2 + 2 * FALL * H_AB)) / FALL
T_LAND = T_AB + FLUG


def hoehe(f):
    """Höhe des Schneemobils über der Ebene und ob es fliegt."""
    if T_AB <= f < T_LAND:
        t = f - T_AB
        return H_AB + STEIG * t - FALL * t * t / 2, True
    return boden(round(welt_x(f)) + 7), False


def zufall(n):
    return (n * 2654435761 >> 7) % 1000 / 1000


def spur_stufe(gx, f):
    """0, 1, 2 = Spur in Stufen verweht, 3 = fort; None = hier fuhr keiner (oder es flog)."""
    gelegt = LOS + (gx - X_START - 1) / TEMPO       # Heck der Raupe erreicht die Spalte
    if gelegt > f or gelegt < LOS + 12 / TEMPO and gx < X_START + 13:
        return None
    if T_AB <= LOS + (gx - 4 - X_START) / TEMPO < T_LAND:
        return None                                  # über der Welle in der Luft
    alter = (f - gelegt) / 170
    wind = (f - ENDE) / VERWEHT
    p = max(alter, wind) + (zufall(gx // 3) - 0.5) * 0.3
    return min(3, max(0, int(p * 3.4)))


def flocken(f, liste):
    """Schneefahne: alle zwei Bilder ein Fleck am Heck, er steigt, wird blass und bleibt zurück."""
    for e in range(int(f) - 17, int(f) + 1):
        if e % 2 or e < LOS or welt_x(e) > 150 or T_AB - 1 <= e < T_LAND:
            continue
        a = f - e
        z = zufall(e)
        gx = welt_x(e) + 1 - a * 0.35 - z * 2
        gy = BODEN - 1 - boden(round(gx)) - min(5, a * (0.28 + 0.14 * z))
        liste.append((gx, gy, 1.0 if a < 6 else 0.7 if a < 11 else 0.45))
    a = f - T_LAND                                   # Landung: Schnee spritzt nach beiden Seiten
    if 0 <= a < 10:
        x0 = welt_x(T_LAND)
        for k, (vx, vy) in enumerate([(-0.9, 1.1), (-0.5, 1.4), (-1.4, 0.7), (0.6, 1.2), (1.1, 0.8)]):
            gx = x0 + (1 if vx < 0 else 12) + vx * a
            gy = BODEN - 1 - vy * a + 0.12 * a * a
            if gy <= BODEN - 1:
                liste.append((gx, gy, 1.0 if a < 5 else 0.6))


def kulisse(bild, f, kam):
    for y, farbe in enumerate(HIMMEL):
        bild.rechteck(0, y, 64, 1, farbe)
    for x, y, phase, periode in STERNE:
        bild.setze(x, y, dimmen(STERN, 0.7 if (f + phase) % periode < periode * 0.6 else 0.35))
    bild.figur(45, 4, [".ss.", "ssss", "ssss"], {"s": SONNE})          # tiefe Wintersonne hinter den Hügeln
    versatz = round(kam * len(HUEGEL) / WEG)        # Hügel ziehen um genau eine Musterlänge
    for x in range(64):
        h = HUEGEL[(x + versatz) % len(HUEGEL)]
        if h:
            bild.setze(x, 9 - h, KAMM)
            bild.rechteck(x, 10 - h, 1, h - 1, FERN)
    bild.rechteck(0, 9, 64, 1, HORIZONT)
    bild.rechteck(0, 10, 64, 6, EBENE)
    k = round(kam)
    for gx in range(k - 1, k + 65):                 # Boden: Stangen, Welle
        x = gx - k
        if gx % STANGEN == 20:
            bild.setze(x, 10, STANGE_KOPF)
            bild.setze(x, 11, STANGE)
        g = boden(gx)
        if g:
            bild.setze(x, BODEN - g, KANTE)
            bild.rechteck(x, BODEN - g + 1, 1, g, WELLE_FARBE)
    for gx in range(k - 1, k + 65):                 # Spur
        s = spur_stufe(gx, f)
        if s is not None and s < 3:
            bild.setze(gx - k, BODEN - boden(gx), SPUR[s])


def schneemobil(bild, f, kam):
    wx = welt_x(f)
    x = round(wx - kam)
    if x < -15 or x > 64:
        return
    h, fliegt = hoehe(f)
    oben = BODEN - 7 - round(h)
    nach = f - T_LAND
    fahr_y = oben + 6 + (1 if fliegt and f - T_AB > 1 else 0)       # in der Luft streckt sich die Federung
    auf_y = oben + (1 if 0 <= nach < 4 else 0)                      # beim Landen federt der Aufbau ein
    bild.figur(x, auf_y, AUFBAU, FARBEN)
    bild.figur(x, fahr_y, FAHRWERK, FARBEN)
    for dx in range(2, 7):                                         # Glieder der Raupe laufen um
        if (dx + f) % 3 == 0:
            bild.setze(x + dx, fahr_y + 1, GLIED)


def bilder():
    liste = []
    for f in range(RUNDE):
        bild = Bild()
        kam = kamera(f)
        kulisse(bild, f, kam)
        schneemobil(bild, f, kam)
        flecken = []
        flocken(f, flecken)
        for gx, gy, hell in flecken:
            bild.setze(gx - kam, gy, dimmen(WEISS, hell))
        if ENDE + 10 <= f < RUNDE - 4:                             # Wind treibt ein paar Flocken
            for k, start in enumerate((ENDE + 10, ENDE + 50)):
                t = f - start
                if 0 <= t < 80:
                    bild.setze(66 - t * 0.9, 12 + k - (t // 6) % 2, dimmen(WEISS, 0.55))
        liste.append(bild)
    return liste
