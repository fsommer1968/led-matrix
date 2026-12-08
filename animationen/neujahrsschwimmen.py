"""Neujahrsschwimmen: Nacht am See, links das verschneite Ufer, rechts das dunkle, eisige Wasser,
dahinter der Waldsaum des anderen Ufers, Mond und drei Sterne. Drei Badegäste mit Bommelmützen
(rote Nikolausmütze, gelbe und grüne Mütze; gelbe Badehose, pinker Badeanzug, lila Badehose) stehen
am Ufer. Einer nach dem anderen rennt mit hochgerissenen Armen in den See: Beim Eintauchen spritzt
eine Fontäne auf, das Wasser steigt ihnen bis zum Bauch. Kurz jubeln sie, dann schlägt die Kälte zu:
Arme vor die Brust, die Haut wird in drei deutlichen Stufen blau, sie zittern. Sofort kehren sie um
und rennen bibbernd wieder heraus, der Ufernächste zuerst. Am Ufer schlottern sie weiter, bis die
Haut in Stufen wieder warm wird – dann stehen sie da wie am Anfang. Kein Text – 255 Bilder.

0–18     alle drei stehen am Ufer, der Rechte reißt schon die Arme hoch
18–76    sie rennen nacheinander (Abstand 12 Bilder) hinein, Fontäne beim Eintauchen, Gischt beim Waten
61–116   bis zum Bauch im Wasser: zehn Bilder Jubel, dann Arme vor die Brust, in drei Stufen blau, Zittern
104–151  kehrt: alle drei flüchten dicht hintereinander bibbernd heraus, der Ufernächste voran
136–219  am Ufer schlottern sie, in Stufen wird die Haut wieder warm
219–255  sie stehen wieder still am Ufer wie am Anfang

Die Runde schließt ohne Sprung: Am Ende steht jeder wieder hautfarben an seinem Platz, das Wasser
ist glatt; die Sterne funkeln im Takt von 17, 51 und 85 Bildern, der Mondschein auf dem Wasser
im Takt von 51 (alle teilen 255).

Sparsam gezeichnet: Die Matrix speichert nur 80 KB je Animation, jedes Bild wird einzeln und
spaltenweise komprimiert. Darum einfarbiger Himmel, ein Waldsaum mit gleichmäßigen Zacken, ein
glattes Ufer und glattes Wasser; die Bytes gehen in die drei großen Figuren und die Spritzer.

Farben für die LEDs: Haut blass (HAUT), die Arme eine Stufe dunkler, damit man sie vor dem Körper
sieht; das Blau der Kälte in drei klar getrennten Stufen. Kein Braun im Bild.
"""
import math

from basis import B, GELB, HAUT, HELLGRUEN, LILA, NACHTBLAU, PINK, ROT, WEISS, Bild, dimmen

NAME = "neujahrsschwimmen"
TITEL = "Neujahrsschwimmen im eisigen See"
MODELL = "Fable xhigh"

# ── Farben ─────────────────────────────────────────────────────────
KANTE = (215, 225, 250)                        # Schneekante des Ufers
SCHNEE = (78, 90, 140)                         # Uferschnee darunter, gedämpft (große Fläche)
WALD = (0, 44, 24)                             # Waldsaum am anderen Ufer
SPIEGEL = (30, 95, 175)                        # Wasseroberfläche
TIEF = (0, 28, 92)                             # Wasser darunter
SCHAUM = (205, 235, 255)                       # Gischt, Spritzer
TROPFEN = (95, 165, 235)                       # ältere Spritzer
MOND = (240, 230, 170)
GLANZ = (140, 140, 120)                        # Mondschein auf dem Wasser
STERN = (255, 240, 200)
AUGE = (40, 20, 10)
KALT = [HAUT, (180, 182, 205), (120, 160, 235), (55, 115, 255)]      # Haut: warm … blau gefroren
STERNE = [(31, 1, 0, 17), (44, 3, 20, 51), (52, 0, 40, 85)]          # x, y, Phase, Periode

# ── Gelände ────────────────────────────────────────────────────────
UFER = 26                                      # bis hier Schnee (Kante Zeile 11), dann eine Stufe
WASSER = 28                                    # ab hier Wasser (Oberfläche Zeile 12)
BODEN = 10                                     # Fußzeile auf dem Ufer

# Badegäste: Mütze, Krempe, Bommel, Rumpf (None = Haut), Hose, Platz am Ufer, Platz im Wasser
GAESTE = [(ROT, WEISS, WEISS, None, GELB, 20, 56),
          (GELB, GELB, WEISS, PINK, PINK, 12, 47),
          ((40, 230, 60), (40, 230, 60), WEISS, None, LILA, 4, 38)]
LOS = [18, 30, 42]                             # der Rechte läuft zuerst (hat den weitesten Weg)
RAUS = [116, 112, 108]                         # heraus alle fast zugleich, der Ufernächste voran
TEMPO_LAND, TEMPO_REIN, TEMPO_RAUS_W, TEMPO_RAUS_L = 1.25, 0.8, 1.0, 1.5

# ── Figuren, 7 breit, 11 hoch, Blick nach rechts ───────────────────
# w Bommel, m Mütze, r Krempe, h Haut, e Auge, k Rumpf, a Arm, t Hose, b Bein
KOPF = ["...w...", "..mmm..", "..rrr..", "..hhe..", "..hhh.."]
KOPF_HOCH = ["...w...", "..mmm..", "..rrr..", "a.hhe.a", "a.hhh.a"]         # Hände neben dem Kopf
RUMPF = [".akkka.", ".akkka.", "..ttt.."]                                   # Arme hängen
RUMPF_HOCH = [".akkka.", "..kkk..", "..ttt.."]                              # Schultern zu den erhobenen Armen
RUMPF_BREIT = ["aakkkaa", "..kkk..", "..ttt.."]                             # Arme zur Seite
RUMPF_ZU = [".aaaaa.", "..kkk..", "..ttt.."]                                # Arme vor der Brust
STAND = ["..b.b..", "..b.b..", "..b.b.."]
SCHRITT = [["..b.b..", ".b...b.", ".b...bb"], ["..bb...", "..bb...", "..bbb.."]]


def tiefe(cx):
    """Wie weit die Figur an dieser Stelle einsinkt: Uferstufe 1, dann alle zwei Spalten tiefer."""
    return 0 if cx < UFER else min(4, 1 + (cx - UFER) // 2)


def _weg_rein(i, t):
    """Ort beim Hineinrennen, t Bilder nach dem Start; an Land schneller als im Wasser."""
    start, ziel = GAESTE[i][5], GAESTE[i][6]
    t_land = (UFER + 1 - start) / TEMPO_LAND
    if t < t_land:
        return start + TEMPO_LAND * t
    return min(ziel, UFER + 1 + TEMPO_REIN * (t - t_land))


def _weg_raus(i, t):
    start, ziel = GAESTE[i][5], GAESTE[i][6]
    t_wasser = (ziel - UFER - 1) / TEMPO_RAUS_W
    if t < t_wasser:
        return ziel - TEMPO_RAUS_W * t
    return max(start, UFER + 1 - TEMPO_RAUS_L * (t - t_wasser))


AN = [LOS[i] + math.ceil((UFER + 1 - g[5]) / TEMPO_LAND + (g[6] - UFER - 1) / TEMPO_REIN)
      for i, g in enumerate(GAESTE)]
ZURUECK = [RAUS[i] + math.ceil((g[6] - UFER - 1) / TEMPO_RAUS_W + (UFER + 1 - g[5]) / TEMPO_RAUS_L)
           for i, g in enumerate(GAESTE)]


def zustand(i, f):
    """Liefert (cx, Zeilen, gespiegelt, Kältestufe, zittert, watet) für Gast i im Bild f."""
    start, ziel = GAESTE[i][5], GAESTE[i][6]
    if f < LOS[i]:                                                   # am Ufer, gleich geht es los
        bereit = f >= LOS[i] - 8
        return start, (KOPF_HOCH + RUMPF_HOCH if bereit else KOPF + RUMPF) + STAND, False, 0, False, False
    if f < AN[i]:                                                    # hinein, Arme hoch
        cx = round(_weg_rein(i, f - LOS[i]))
        return cx, KOPF_HOCH + RUMPF_HOCH + SCHRITT[(f // 2) % 2], False, 0, False, cx >= WASSER
    if f < RAUS[i]:                                                  # im Wasser
        t = f - AN[i]
        if t < 10:                                                   # kurzer Jubel
            oben = KOPF_HOCH + RUMPF_HOCH if (t // 3) % 2 == 0 else KOPF + RUMPF_BREIT
            return ziel, oben + STAND, False, 0, False, False
        return ziel, KOPF + RUMPF_ZU + STAND, False, min(3, t // 10), True, False
    if f < ZURUECK[i]:                                               # bibbernd heraus
        cx = round(_weg_raus(i, f - RAUS[i]))
        return cx, KOPF + RUMPF_ZU + SCHRITT[(f // 2) % 2], True, 3, False, cx >= WASSER
    t = f - ZURUECK[i]                                               # am Ufer: schlottern, auftauen
    stufe = 3 if t < 28 else 2 if t < 48 else 1 if t < 68 else 0
    if stufe:
        return start, KOPF + RUMPF_ZU + STAND, t < 20, stufe, True, False
    return start, KOPF + RUMPF + STAND, False, 0, False, False


# Fontäne beim Eintauchen: Tropfen mit (vx, vy), fliegen im Bogen und fallen zurück
FONTAENE = [(-1.7, -1.1), (-1.2, -1.7), (-0.7, -2.1), (-0.2, -2.3), (0.4, -2.2), (0.9, -1.9), (1.4, -1.5),
            (1.9, -1.0)]
SCHWERE = 0.3


def fontaene(bild, x0, alter):
    for vx, vy in FONTAENE:
        y = 11 + vy * alter + SCHWERE * alter * alter / 2
        if y < 11.5:
            bild.setze(x0 + vx * alter, y, SCHAUM if alter < 6 else TROPFEN)


def _eintauchen(i):
    """Bild, in dem Gast i zum ersten Mal im Wasser steht."""
    return next(f for f in range(LOS[i], AN[i] + 1) if round(_weg_rein(i, f - LOS[i])) >= WASSER)


PLATSCH = [(_eintauchen(i), WASSER + 1) for i in range(3)] + [(RAUS[i], GAESTE[i][6] - 2) for i in range(3)]


def hintergrund(bild, f):
    for x, y, phase, periode in STERNE:                              # wenige Sterne, funkeln langsam
        bild.setze(x, y, dimmen(STERN, 1.0 if (f + phase) % periode < periode * 0.6 else 0.5))
    bild.rechteck(60, 0, 2, 4, MOND)                                 # kleiner runder Mond
    bild.rechteck(59, 1, 4, 2, MOND)
    for x in range(B):                                               # Waldsaum mit gleichmäßigen Zacken
        bild.rechteck(x, 8 if x % 4 == 1 else 9, 1, 4, WALD)
    for x in range(WASSER):                                          # Ufer: Schneekante, zum Wasser eine Stufe
        oben = 11 if x < UFER else 12
        bild.setze(x, oben, KANTE)
        bild.rechteck(x, oben + 1, 1, 15 - oben, SCHNEE)


def wasser(bild, f):
    bild.rechteck(WASSER, 12, B - WASSER, 1, SPIEGEL)
    bild.rechteck(WASSER, 13, B - WASSER, 3, TIEF)
    bild.rechteck(60, 12, 2, 2 if f % 51 < 26 else 1, GLANZ)         # Mondschein, schimmert langsam


def bilder():
    liste = []
    for f in range(255):
        bild = Bild(NACHTBLAU)
        hintergrund(bild, f)
        gischt = []
        for start, x0 in PLATSCH:                                    # Fontänen hinter den Figuren
            if 0 <= f - start < 16:
                fontaene(bild, x0, f - start)
        for i, (muetze, krempe, bommel, rumpf, hose, _, _) in enumerate(GAESTE):
            cx, zeilen, spiegeln, stufe, zittert, watet = zustand(i, f)
            haut = KALT[stufe]
            arm = dimmen(haut, 0.7)
            farben = {"w": bommel, "m": muetze, "r": krempe, "h": haut, "e": AUGE, "k": rumpf or haut,
                      "a": arm, "t": hose, "b": haut}
            ruck = (f // 2 + i) % 2 if zittert else 0                # Zittern: ein Pixel hin und her
            y0 = BODEN - 10 + tiefe(cx)
            bild.figur(cx - 3 + ruck, y0, zeilen, farben, spiegeln)
            if zittert:                                              # Zitterstriche neben den Schultern
                k = (f // 2) % 2
                gischt.append((cx - 4 + ruck, y0 + 4 + k, TROPFEN))
                gischt.append((cx + 4 + ruck, y0 + 5 - k, TROPFEN))
            if cx >= WASSER:                                         # Schaum um den Bauch
                weit = 3 if (watet and f % 2) else 2
                gischt += [(cx - weit, 12, SCHAUM), (cx + weit, 12, SCHAUM)]
            if watet:                                                # Gischt vor und hinter dem Watenden
                r = -1 if spiegeln else 1
                gischt += [(cx + r * 3, 11 - f % 2, SCHAUM), (cx + r * 4, 10 - (f + 1) % 3, TROPFEN),
                           (cx - r * 3, 11 - (f + 1) % 2, TROPFEN)]
        wasser(bild, f)
        for x, y, farbe in gischt:
            bild.setze(x, y, farbe)
        liste.append(bild)
    return liste
