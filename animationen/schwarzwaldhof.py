"""Schwarzwaldhof: Groß und nah steht der Hof mit dem mächtigen, verschneiten Walmdach vor dem
Schneehang, aus dem Kamin steigt Rauch. Davor arbeitet der Hofhund: Er schiebt mit der Nase den
Schnee zu einem Häufchen zusammen und wirft ihn mit einem Ruck hoch, dass es stiebt; drinnen gehen
die Fenster nacheinander an. Zum Schluss trottet er zurück und setzt sich, die Lichter gehen aus –
255 Bilder, die Runde geht ohne Sprung in sich über.

Sparsam gezeichnet: Die Matrix speichert nur 80 KB je Animation, jedes Bild wird einzeln und
spaltenweise komprimiert. Darum ein glatter Hang hinter dem Hof, eine Holzwand mit fünf gleichen
Fenstern (gleiche Spalten kosten fast nichts), wenige Rauchwölkchen über dem Walm, zwei Sterne, kein Schneefall.
Holz und Fell sehr dunkel (auf den LEDs leuchtet Braun sonst orange), der Hund immer vor dem
hellen Hang, nie vor der dunklen Wand.
"""
from basis import NACHTBLAU, Bild, dimmen, mischen

NAME = "schwarzwaldhof"
TITEL = "Hofhund am Schwarzwaldhof"
MODELL = "Opus 5.5 hoch"

STERN = (255, 240, 200)
# x, y, Phase, Periode (teilt 255); links über dem Walm, dort kosten sie wenig
STERNE = [(2, 2, 0, 51), (6, 0, 20, 85)]
KANTE = (215, 225, 250)                        # Schneekanten
HANG = (90, 102, 150)                          # Schneehang, gedämpft (große Fläche)
FURCHE = (50, 58, 100)                         # wo der Hund den Schnee weggeschoben hat
DACH = (120, 132, 180)                         # verschneites Dach
WALM = (75, 85, 130)                           # der rechte Walm liegt im Schatten
WAND = (33, 13, 2)                             # Holzwand, sehr dunkel
FENSTER_AUS = (18, 22, 50)
FENSTER_AN = (255, 185, 40)
SCHEIN = mischen(HANG, FENSTER_AN, 0.45)       # Licht fällt auf den Schnee
KAMIN = (70, 55, 62)
RAUCH = (150, 150, 165)
FELL = (49, 19, 0)                             # wie HELLBRAUN
FELL_DUNKEL = (33, 11, 0)                      # wie BRAUN: Ohren, Rute, Läufe
BRUST = (200, 200, 215)
HALSBAND = (220, 0, 0)
NASE = (0, 0, 0)

# ── Hof ────────────────────────────────────────────────────────────
FIRST, FIRST_X0, FIRST_X1 = 4, 9, 24           # First in Zeile 4; je Zeile tiefer eine Spalte breiter
TRAUFE = 10                                    # unterste Dachzeile
WAND_X0, WAND_X1 = 5, 28                       # Holzwand, Zeilen 11 bis 14
FENSTER = [7, 11, 15, 19, 23]                  # Fensterband: fünf Fenster, je drei Spalten, Zeilen 12 und 13
FENSTER_AN_AB = [14, 26, 38, 50, 62]           # gehen nacheinander an …
FENSTER_AUS_AB = [246, 242, 250, 238, 234]     # … und zum Schluss wieder aus
KAMIN_X = 27                                   # auf dem rechten Walm, zwei Spalten breit, Zeilen 4 bis 7
RAUCH_TAKT = 17                                # alle 17 Bilder ein Wölkchen (17 teilt 255)
RAUCH_DAUER = 51                               # drei Wölkchen zugleich


def hang_y(x):
    """Oberkante des Schneehangs hinter dem Hof: links flach, rechts steigt er an."""
    return 8 if x < 31 else 7 if x < 48 else 6 if x < 56 else 5


def hof(bild, f):
    for x in range(64):                                              # Hang
        y0 = hang_y(x)
        bild.setze(x, y0, KANTE)
        bild.rechteck(x, y0 + 1, 1, 15 - y0, HANG)
    bild.rechteck(KAMIN_X, 4, 2, 4, KAMIN)                           # Kamin, unten vom Dach verdeckt
    bild.rechteck(KAMIN_X, 4, 2, 1, KANTE)
    for y in range(FIRST, TRAUFE + 1):                               # Walmdach
        k = y - FIRST
        x0, x1 = FIRST_X0 - k, FIRST_X1 + k
        bild.rechteck(x0, y, x1 - x0 + 1, 1, KANTE if y in (FIRST, TRAUFE) else DACH)
        bild.rechteck(FIRST_X1 + (k + 1) // 2, y, k - (k + 1) // 2 + 1, 1, WALM)   # rechter Walm im Schatten
        bild.setze(x0, y, KANTE)
    bild.rechteck(WAND_X0, 11, WAND_X1 - WAND_X0 + 1, 4, WAND)
    for i, fx in enumerate(FENSTER):
        an = FENSTER_AN_AB[i] <= f < FENSTER_AUS_AB[i]
        bild.rechteck(fx, 12, 3, 2, FENSTER_AN if an else FENSTER_AUS)
        if an:
            bild.rechteck(fx, 15, 3, 1, SCHEIN)


def rauch(bild, f):
    """Wölkchen steigen aus dem Kamin, treiben langsam nach rechts, werden größer und blasser.
    Sie bleiben meist über dem Walm: Dessen Spalten sind ohnehin alle verschieden, dort kostet
    der Rauch wenig."""
    for k in range(RAUCH_DAUER // RAUCH_TAKT):
        t = (f % RAUCH_TAKT) + k * RAUCH_TAKT
        y = 3 - t // 10
        x = KAMIN_X + t // 9
        farbe = dimmen(RAUCH, 1.0 if t < 20 else 0.6 if t < 38 else 0.35)
        bild.rechteck(x, y, 2 if t >= 5 else 1, 2 if t >= 18 else 1, farbe)


# ── Hund (Blick nach rechts): b Fell, d dunkles Fell (Ohr, Rute, Läufe), w Brust und Schnauze,
#    c Halsband, n Nase; sieben Zeilen, die Pfoten stehen in Zeile 15 ──
STEHT = [["...........", ".......d...", "t.....bbbw.", ".t...cbbwwn", ".bbbbbww...", ".bbbbbw....", ".d.d..d.d.."],
         ["...........", ".......d...", ".t....bbbw.", "t....cbbwwn", ".bbbbbww...", ".bbbbbw....", ".d.d..d.d.."]]
# Nase am Boden, schiebt: zwei Schritte
SCHIEBT = [["...........", "...........", "t..........", ".t.........", ".bbbbbbd...", ".bbbbbcbbw.", ".d.d..d.bwn"],
           ["...........", "...........", "t..........", ".t.........", ".bbbbbbd...", ".bbbbbcbbw.", "..d.d.d.bwn"]]
WIRFT = ["........n..", ".......ww..", "t.....dbb..", ".t...cbb...", ".bbbbbbw...", ".bbbbbw....", ".d.d..d.d.."]
# sitzt (Blick nach rechts, wird gespiegelt): Rute liegt im Schnee
SITZT = [["............", ".......d....", "......bbb...", "t....cbbwwn.", ".t..bbbw....", "..bbbbbw....", ".bbbbd.d...."],
         ["............", ".......d....", "......bbb...", ".....cbbwwn.", "t...bbbw....", ".tbbbbbw....", ".bbbbd.d...."]]
GEHT = [STEHT[0], STEHT[1][:-1] + ["..dd...dd.."]]
HUND_FARBEN = {"b": FELL, "d": FELL_DUNKEL, "t": FELL_DUNKEL, "w": BRUST, "c": HALSBAND, "n": NASE}
HUND_Y = 9

# ── Ablauf des Hundes ───────────────────────────────────────────────
SITZ_X = 34                                    # hier sitzt er am Anfang und am Ende (Blick zum Hof)
# Schieben: (Start, Ende, von x, bis x); danach wirft er den Haufen hoch
SCHUBE = [(24, 72, 33, 41), (104, 152, 41, 49)]
WURF_DAUER = 26
HOPSEN = (180, 192)                            # hopst nach dem zweiten Wurf
ZURUECK = (196, 232)                           # trottet zurück zum Sitzplatz


def haufen_groesse(n):
    """Schnee vor der Nase je nach geschobenem Weg: Liste (dx, dy) relativ zur Nasenspitze."""
    stufen = [(0, 0)], [(0, 0), (1, 0)], [(0, 0), (1, 0), (0, -1)], [(0, 0), (1, 0), (0, -1), (2, 0), (1, -1)]
    return stufen[min(3, n // 2)]


def wurf_flocken(x0, n):
    """Flugbahnen der hochgeworfenen Flocken: Liste von (Start-x, Tempo nach rechts, Tempo nach oben)."""
    bahnen = []
    for k in range(n):
        vx = (-1.2, -0.8, -0.45, -0.1, 0.3)[k % 5]               # meist zurück über den Hund
        vy = (1.4, 1.65, 1.8, 1.55, 1.3)[k % 5]
        bahnen.append((x0 + k % 2, vx, vy))
    return bahnen


def hund(bild, f, furche):
    """Zeichnet den Hund und seinen Schnee; pflegt die Furche (Menge von x in Zeile 15)."""
    for i, (s0, s1, xa, xb) in enumerate(SCHUBE):
        if s0 <= f < s1:                                             # schiebt
            x = xa + (xb - xa) * (f - s0) // (s1 - s0)
            bild.figur(x, HUND_Y, SCHIEBT[(f // 3) % 2], HUND_FARBEN)
            for fx in range(xa + 8, x + 9):
                furche.add(fx)
            for dx, dy in haufen_groesse(x - xa):
                bild.setze(x + 11 + dx, 15 + dy, KANTE)
            return
        if s1 <= f < s1 + WURF_DAUER:                               # wirft hoch
            t = f - s1
            bild.figur(xb, HUND_Y, WIRFT if 2 <= t < 12 else STEHT[0], HUND_FARBEN)
            if t < 2:
                for dx, dy in haufen_groesse(xb - xa):
                    bild.setze(xb + 11 + dx, 15 + dy, KANTE)
            g = 0.22
            for x0, vx, vy in wurf_flocken(xb + 9, len(haufen_groesse(xb - xa)) + 2):
                tt = t - 2
                if tt < 0:
                    continue
                y = 9 - vy * tt + g * tt * tt / 2
                x = x0 + vx * tt
                if y < 15:
                    bild.setze(x, y, KANTE)
                else:
                    furche.difference_update(range(round(x) - 3, round(x) + 4))
            if t == WURF_DAUER - 1:
                furche.clear()
            return
    a, b = ZURUECK
    if a <= f < b:                                                   # trottet zurück (Blick zum Hof)
        x = SCHUBE[-1][3] + (SITZ_X - SCHUBE[-1][3]) * (f - a) / (b - a)
        bild.figur(round(x), HUND_Y, GEHT[(f // 3) % 2], HUND_FARBEN, spiegeln=True)
        return
    if f < SCHUBE[0][0] - 6 or f >= b + 4:                           # sitzt, Rute wedelt
        bild.figur(SITZ_X, HUND_Y, SITZT[(f // 4) % 2], HUND_FARBEN, spiegeln=True)
    elif f < SCHUBE[0][0]:                                           # steht auf, dreht sich um
        bild.figur(SITZ_X - 1, HUND_Y, STEHT[(f // 3) % 2], HUND_FARBEN)
    elif f < b:                                                      # zwischen den Würfen: schaut, wedelt;
        hopst = HOPSEN[0] <= f < HOPSEN[1] and (f - HOPSEN[0]) // 3 % 2  # nach dem zweiten hopst er vor Freude
        bild.figur(SCHUBE[-1][3] if f >= SCHUBE[-1][1] else SCHUBE[0][3], HUND_Y - hopst,
                   STEHT[(f // 3) % 2], HUND_FARBEN)
    else:
        bild.figur(SITZ_X, HUND_Y, STEHT[0], HUND_FARBEN, spiegeln=True)


def bilder():
    liste = []
    furche = set()
    for f in range(255):
        bild = Bild(NACHTBLAU)
        for x, y, phase, periode in STERNE:                          # wenige Sterne, funkeln langsam
            bild.setze(x, y, dimmen(STERN, 1.0 if (f + phase) % periode < periode * 0.6 else 0.5))
        hof(bild, f)
        rauch(bild, f)
        for x in furche:
            if bild.hole(x, 15) == HANG:
                bild.setze(x, 15, FURCHE)
        hund(bild, f, furche)
        liste.append(bild)
    return liste
