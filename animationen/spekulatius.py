"""Spekulatius, von oben auf den Backtisch gesehen: Links liegt das dunkle Holzmodel mit zwei
geschnitzten Mulden (Windmühle und Pferd), rechts das leere Blech. Eine Hand schiebt einen
Teigklumpen auf jede Mulde und drückt zweimal: der Teig quillt in Flügel, Kopf und Beine. Ein Messer
zieht den Rest ab und nimmt ihn mit – die Figuren stehen hell im Holz. Das Model klappt wie eine
Buchseite auf das Blech, die Faust klopft dreimal auf den Rücken (Funken), das Model klappt zurück:
Pferd und Mühle liegen blass und spiegelverkehrt auf dem Blech, die Mulden sind leer. Die Heizstäbe
über und unter dem Blech glühen auf, die Figuren bräunen von den Rändern her in fünf Stufen
goldgelb und blitzen zum Schluss auf; dann gleitet das Blech hinaus und ein leeres kommt nach – die
Runde geht ohne Sprung in sich über. 255 Bilder.

Sparsam gezeichnet (28.11.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum schwarzer Tisch, Model und Blech als glatte Rechtecke,
eine spiegelgleiche Mühle, ein gedrungenes Pferd mit breiten Beinen, Hand, Messer und Heizstäbe aus
gleichen Spalten. Gemessen: das offene Model mit beiden Mulden kostet rund 140 Bytes je Bild, die
beiden Figuren auf dem Blech ebenso viel, das Bräunen in zwei Stufen zugleich höchstens 25 mehr.
Goldgelb statt Braun, weil Braun auf den LEDs orange leuchtet; das Holz sehr dunkel. Kein Text.
"""
import math

from basis import HAUT, HELLBRAUN, ROT, WEISS, Bild

NAME = "spekulatius"
TITEL = "Spekulatius aus dem Holzmodel"

TISCH = (0, 0, 0)
HOLZ = HELLBRAUN                               # Model: sehr dunkel, sonst leuchtet es orange
HOLZKANTE = (82, 33, 0)                        # Kante des Models, solange es klappt
MULDE = (0, 0, 0)                              # geschnitzte Mulde: Schatten
BLECH = (34, 34, 46)
BLECHRAND = (110, 115, 145)
# Teig: roh blass, bräunt in deutlichen Stufen goldgelb (kein Braun); das Relief je eine Spur dunkler
TEIG = [(255, 240, 190), (255, 232, 150), (255, 220, 100), (255, 208, 60), (255, 200, 25)]
RELIEF = [(165, 145, 100), (170, 148, 85), (175, 145, 55), (180, 140, 30), (185, 140, 10)]
GLIMMT, GLUEHT = (90, 10, 0), (200, 45, 0)     # Heizstab wird warm
HEISS = [(255, 100, 0), (255, 140, 10)]        # … und glüht langsam auf und ab
SCHEIN = (80, 16, 0)
AERMEL = (170, 180, 215)
KLINGE = (205, 205, 225)
FUNKE = (255, 220, 60)
BLITZ = (255, 250, 215)

# Model offen links: Spalten 1 bis 29, Zeilen 1 bis 14; Scharnier in Spalte 31; zugeklappt liegt es
# auf dem Blech (Spalten 33 bis 61). Das Blech füllt die ganze Höhe, Rand in den Spalten 32 und 62.
ACHSE = 31
M_VON, M_BIS = 2, 30                           # Abstand der Model-Kanten von der Achse
OBEN, UNTEN = 1, 14
BLECH_X0, BLECH_X1 = 32, 62

# Figuren, so wie sie auf dem Blech liegen (im Model spiegelverkehrt): x Teig, s Relief
MUEHLE = ["x.......x",
          "xx.....xx",
          ".xx...xx.",
          "..x.s.x..",
          "...sxs...",
          "...sxs...",
          "..xsssx..",
          ".xxsssxx.",
          "xx.sss.xx",
          "x.ssxss.x",
          "..ssxss.."]
PFERD = [".........x..",
         "........xxx.",
         ".......sxsxx",
         "......sxxxxx",
         ".....sxxx...",
         "s.xxxxxxx...",
         "sxxxxxxxx...",
         "s.xxxxxxx...",
         "s.xx...xx...",
         "..xx...xx...",
         "..xx...xx..."]
# Figur, linke Spalte auf dem Blech, oberste Zeile, Mitte (dort wird der Teig aufgedrückt)
FIGUREN = [(PFERD, 35, 2, (40, 7)), (MUEHLE, 50, 2, (54, 7))]

# Ablauf
T_TEIG = [(4, 1), (22, 0)]                     # Beginn, Figur: erst die Mühle (links im Model), dann das Pferd
T_MESSER = 42                                  # 16 Bilder quer übers Model, 5 Bilder nach unten hinaus
T_ZU, T_ZU_ENDE = 70, 84                       # Model klappt aufs Blech
T_KLOPFEN = [87, 93, 99]
T_AUF, T_AUF_ENDE = 108, 122                   # … und zurück
T_HEISS, T_KALT = 130, 206                     # Heizstäbe an
T_BLITZ = [(210, 1), (215, 0)]                 # fertig: die Figuren blitzen auf
T_RAUS, T_REIN = 224, 239                      # Blech gleitet hinaus, das leere herein


def spiegel(x):
    """Spalte auf dem Blech ↔ Spalte im offenen Model."""
    return 2 * ACHSE - x


def klumpen(bild, cx, cy, halb_b, halb_h, ab_x=0):
    """Teig mit abgerundeten Ecken um (cx, cy); links von ab_x hat ihn das Messer schon abgezogen."""
    for y in range(cy - halb_h, cy + halb_h + 1):
        for x in range(max(ab_x, cx - halb_b), cx + halb_b + 1):
            if not (abs(x - cx) == halb_b and abs(y - cy) == halb_h):
                bild.setze(x, y, TEIG[0])


def hand(bild, x, y, faust=False):
    """Hand von unten: fünf Spalten breit, Fingerspitzen bei y, links der Daumen, der Ärmel reicht
    bis zum Rand. Die Faust ist oben gerade und hat keinen Daumen."""
    bild.rechteck(x if faust else x + 1, y, 5 if faust else 3, 1, HAUT)
    bild.rechteck(x, y + 1, 5, 3, HAUT)
    if not faust:
        bild.setze(x - 1, y + 2, HAUT)
    bild.rechteck(x, y + 4, 5, max(0, 16 - y - 4), AERMEL)


def gefuellt(f, k, x, y):
    """Steckt im Bild f Teig im Muldenpixel (x, y in Blech-Koordinaten) der Figur k?"""
    if f >= T_AUF:
        return False                                                 # herausgeklopft
    start = next(s for s, nr in T_TEIG if nr == k)
    mx, my = FIGUREN[k][3]
    t = f - start
    if t < 6:
        return False
    # erster Druck: nur die Mitte; beim zweiten quillt der Teig in drei Bildern bis in die Spitzen
    return t >= 13 or (x - mx) ** 2 + (y - my) ** 2 <= (6 if t < 11 else 20 if t == 11 else 32)


def messer(f):
    """→ (Spalte, Zeilenversatz) des Messers oder None."""
    t = f - T_MESSER
    if 0 <= t < 16:
        return round(t * 29 / 15), 0
    if 16 <= t < 21:
        return 29, 3 * (t - 15)
    return None


def weich(a):
    a = max(0.0, min(1.0, a))
    return 0.5 - 0.5 * math.cos(math.pi * a)


def bilder():
    liste = []
    for f in range(255):
        bild = Bild(TISCH)

        # ── Blech (gleitet am Ende hinaus, ein leeres kommt herein) ──
        if f < T_RAUS:
            schub = 0
        elif f < T_REIN:                                             # fährt an
            schub = round(32 * ((f - T_RAUS + 1) / (T_REIN - T_RAUS)) ** 2)
        else:                                                        # bremst ab
            schub = round(32 * ((255 - f) / (255 - T_REIN)) ** 2)
        breite = BLECH_X1 - BLECH_X0 + 1
        bild.rechteck(BLECH_X0 + schub, 0, breite, 16, BLECHRAND)
        bild.rechteck(BLECH_X0 + 1 + schub, 1, breite - 2, 14, BLECH)
        if T_AUF <= f < T_REIN:                                      # die Figuren liegen auf dem Blech
            hitze = (f - T_HEISS - 6) / 14                           # je 14 Bilder eine Stufe brauner
            for form, x0, y0, _ in FIGUREN:
                for j, zeile in enumerate(form):
                    # nah an den Heizstäben (oben und unten) bräunt es zuerst, die Mitte zieht nach
                    stufe = max(0, min(4, math.floor(hitze + (abs(y0 + j - 7) - 5) / 6)))
                    for i, z in enumerate(zeile):
                        if z != ".":
                            bild.setze(x0 + i + schub, y0 + j, (TEIG if z == "x" else RELIEF)[stufe])
            for start, k in T_BLITZ:                                 # ein Stern blitzt auf
                t = f - start
                if 0 <= t < 5:
                    mx, my = FIGUREN[k][3]
                    bild.setze(mx, my - 2, WEISS)
                    if 1 <= t < 4:
                        for dx, dy in ((-1, 0), (1, 0), (0, -1), (0, 1)):
                            bild.setze(mx + dx, my - 2 + dy, BLITZ)
        # Heizstäbe über und unter dem Blech
        if T_HEISS <= f < T_KALT:
            t = min(f - T_HEISS, T_KALT - 1 - f)
            glut = GLIMMT if t < 3 else GLUEHT if t < 6 else HEISS[(f // 8) % 2]
            bild.rechteck(BLECH_X0, 0, breite, 1, glut)
            bild.rechteck(BLECH_X0, 15, breite, 1, glut)
            if t >= 6:                                               # ihr Schein fällt auf den Rand des Blechs
                bild.rechteck(BLECH_X0 + 1, 1, breite - 2, 1, SCHEIN)
                bild.rechteck(BLECH_X0 + 1, 14, breite - 2, 1, SCHEIN)

        # ── Model: klappt um die Achse aufs Blech und zurück ──
        if T_ZU <= f < T_ZU_ENDE:
            winkel = math.pi * weich((f - T_ZU + 1) / (T_ZU_ENDE - T_ZU + 1))
        elif T_ZU_ENDE <= f < T_AUF:
            winkel = math.pi
        elif T_AUF <= f < T_AUF_ENDE:
            winkel = math.pi * (1 - weich((f - T_AUF + 1) / (T_AUF_ENDE - T_AUF + 1)))
        else:
            winkel = 0.0
        c = math.cos(winkel)
        hoch = 1 if math.sin(winkel) > 0.5 else 0                    # die freie Kante kommt dem Auge näher
        xa, xb = round(ACHSE - M_BIS * c), round(ACHSE - M_VON * c)
        bild.rechteck(min(xa, xb), OBEN - hoch, abs(xa - xb) + 1, UNTEN - OBEN + 1 + 2 * hoch, HOLZ)
        if 0 < winkel < math.pi:                                     # die freie Kante fängt Licht
            bild.rechteck(xa, OBEN - hoch, 1, UNTEN - OBEN + 1 + 2 * hoch, HOLZKANTE)
        if c > 0.15:                                                 # Vorderseite mit den Mulden, gestaucht
            for x in range(min(xa, xb), max(xa, xb) + 1):
                quelle = round(ACHSE + (ACHSE - x) / c)              # zugehörige Spalte auf dem Blech
                for k, (form, x0, y0, _) in enumerate(FIGUREN):
                    if 0 <= quelle - x0 < len(form[0]):
                        for j, zeile in enumerate(form):
                            if zeile[quelle - x0] != ".":
                                bild.setze(x, y0 + j, TEIG[0] if gefuellt(f, k, quelle, y0 + j) else MULDE)

        # ── Teig aufs Model: die Hand schiebt den Klumpen hin und drückt zweimal ──
        hand_x = hand_y = None
        faust = False
        klinge = messer(f)
        ab_x = 99 if f >= T_MESSER + 16 else klinge[0] + 1 if klinge else 0
        for start, k in T_TEIG:
            t = f - start
            mx, my = FIGUREN[k][3]
            mx = spiegel(mx)
            if t < 0:
                continue
            if t < 6:                                                # Klumpen wandert vor der Hand herauf
                y = my + 2 * (5 - t)
                klumpen(bild, mx, y, 2, 1)
                hand_x, hand_y = mx - 2, y + 2
            elif t < 11:                                             # erster Druck, Hand hebt sich
                klumpen(bild, mx, my, 2, 2)
                hand_x, hand_y = mx - 2, my - 1 if t < 9 else my + 2
            else:                                                    # zweiter Druck: der Teig quillt in die Mulde
                klumpen(bild, mx, my, 3, 3, ab_x)
                if t < 14:
                    hand_x, hand_y = mx - 2, my - 1
                elif t < 18:
                    hand_x, hand_y = mx - 2, my - 1 + 3 * (t - 13)
        if klinge:                                                   # Messer mit rotem Griff, davor der Teigrest
            x, dy = klinge
            if x >= 5:
                bild.rechteck(x + 1, 4 + dy, 2, 7, TEIG[0])
            bild.rechteck(x, dy, 1, 13, KLINGE)
            bild.rechteck(x, 13 + dy, 1, 3, ROT)

        # ── Klopfen: die Faust schlägt auf den Rücken des Models ──
        for start in T_KLOPFEN:
            t = f - start
            if 0 <= t < 6:
                hand_x, hand_y, faust = 45, [11, 8, 6, 6, 8, 11][t], True
                if t in (2, 3):
                    for dx, dy in ((-3, 0), (7, 0), (-2, -2), (6, -2)):
                        bild.setze(hand_x + dx, hand_y + dy + 1, FUNKE)
        if hand_x is not None:
            hand(bild, hand_x, hand_y, faust)
        liste.append(bild)
    return liste
