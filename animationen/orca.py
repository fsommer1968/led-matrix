"""Orca: Polarmeer in der Dämmerung des hohen Nordens, der Himmel in vier Bändern von Blau nach
Rosa, davor drei Eisschollen mit zwei Lücken. Links auf der Scholle steht ein Pinguin (acht Pixel
hoch) und schaut aufs Wasser, in den Lücken ziehen zwei hohe schwarze Rückenflossen. Die linke
Flosse taucht ab, und der erste Orca springt groß im Bogen aus der linken Lücke über die mittlere
Scholle in die rechte: schwarzer Rücken mit hoher Finne vor dem hellen Himmel, weißer Bauch, weißer
Augenfleck, Brustflosse, Fluke. Der Pinguin reißt die Flügel hoch, hüpft und schaut dem Sprung nach,
dann dreht er sich nach vorn, blinzelt und hebt ratlos die Flügel. Der zweite Orca springt von
rechts zurück und taucht direkt neben dem Pinguin ein: Gischt fliegt, die Scholle schaukelt, der
Pinguin schüttelt sich und schaut wieder verdutzt. Danach tauchen beide Flossen wieder auf – die
Runde geht ohne Sprung in sich über, 255 Bilder.

Sparsam gezeichnet (07.12.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum Himmel und Meer als waagerechte Bänder (alle Spalten
gleich), flache Schollen, kein Schnee, ein kleiner Mond; die Bytes gehen in den Orca. Schwarz ist
auf den LEDs aus: Orca, Flossen und Pinguin stehen deshalb als Schattenriss vor dem hellen Himmel,
nie vor dem dunklen Wasser (unter der Wasserlinie wird nichts von ihnen gezeichnet).
Der Orca ist kein festes Bildchen: Sein Körper liegt auf der Sprungbahn (Parabel) und biegt sich
mit ihr, jedes Pixel bekommt seine Farbe aus Lage längs (u, Fluke → Schnauze) und quer (d, Bauch →
Rücken) zum Körper. Der zweite Sprung ist der erste, gespiegelt.
"""
import math

from basis import B, Bild

NAME = "orca"
TITEL = "Orcas zwischen den Schollen"
MODELL = "Fable xhigh"

# Himmel in Bändern (Zeile, Höhe, Farbe): hell genug, dass Schwarz davor als Schattenriss steht
HIMMEL = [(0, 3, (30, 44, 124)), (3, 3, (62, 54, 146)), (6, 3, (112, 62, 150)), (9, 3, (176, 78, 130))]
MOND = (240, 230, 170)
MEER = (0, 22, 66)                             # große Fläche: gedämpft dunkelblau
WELLE = (24, 70, 150)
KANTE = (215, 228, 250)                        # Oberseite der Schollen
EIS = (70, 120, 200)                           # Seite der Schollen
GISCHT = (215, 235, 255)
SCHWARZ = (0, 0, 0)
WEISS = (255, 255, 255)
BAUCH = (235, 240, 255)
SCHNABEL = (255, 120, 0)
BRUST = (255, 200, 40)

WASSER = 12                                    # erste Wasserzeile; Schollen-Oberseite in Zeile 11
SCHOLLEN = [(0, 13), (28, 41), (56, 63)]       # von–bis; dazwischen die Lücken 14–27 und 42–55
WELLEN = [(3, 14, 0, 51), (19, 13, 20, 85), (33, 14, 30, 51), (47, 13, 60, 85), (59, 14, 10, 51),
          (24, 15, 40, 85), (51, 15, 5, 51)]   # x, Zeile, Phase, Periode (teilt 255)

# ── Sprungbahn: Parabel von der linken in die rechte Lücke ─────────
MITTE, HALB, SCHEITEL, LINIE = 34.5, 14.0, 5.5, 11.5     # Scheitel bei x 34,5; Wasserlinie bei y 11,5
SPIEGEL = 69                                   # zweiter Sprung: x → 69 − x
LAENGE = 23.0                                  # Körper von der Schwanzwurzel (u = 0) bis zur Schnauze
TEMPO = 1.5                                    # Pixel je Bild längs der Bahn
SPRUNG = 42                                    # Bilder, bis auch die Fluke wieder im Wasser ist
EINTAUCHEN = 24                                # so viele Bilder nach dem Start trifft die Schnauze das Wasser
SPRUNG_1, SPRUNG_2 = 36, 132


def _bahn():
    """Punkte der Bahn im Abstand 0,2 längs des Bogens: (s, x, y, tx, ty); s = 0 an der Wasserlinie links."""
    k = (LINIE - SCHEITEL) / HALB ** 2
    punkte, s, naechst = [], 0.0, 0.0
    x, dx = MITTE - HALB - 14, 0.01
    roh = []
    while x < MITTE + HALB + 14:
        steig = 2 * k * (x - MITTE)
        roh.append((s, x, SCHEITEL + k * (x - MITTE) ** 2, steig))
        s += math.hypot(1, steig) * dx
        x += dx
    s0 = min(roh, key=lambda p: abs(p[1] - (MITTE - HALB)))[0]
    for s, x, y, steig in roh:
        if s >= naechst:
            n = math.hypot(1, steig)
            punkte.append((s - s0, x, y, 1 / n, steig / n))
            naechst = s + 0.2
    return punkte


BAHN = _bahn()


def _dicke(u):
    """Halbe Körperdicke: dünne Schwanzwurzel, dickste Stelle hinter dem Kopf, runde Schnauze."""
    if u < 0 or u > LAENGE:
        return 0.0
    if u < 3:
        return 1.1
    if u < 12:
        return 1.1 + 1.7 * (u - 3) / 9
    if u <= 18:
        return 2.8
    return 2.8 * math.sqrt(max(0.0, 1 - ((u - 18) / 5) ** 2))


def _orca_farbe(u, d):
    """Farbe an der Stelle u längs (0 Schwanzwurzel … 23 Schnauze), d quer (+ Rücken, − Bauch)."""
    r = _dicke(u)
    if 0 <= u <= LAENGE and abs(d) <= r:
        if 16.8 <= u <= 19.6 and 0.45 <= d <= 1.6:                   # Augenfleck
            return WEISS
        if 7 <= u <= 22.3 and d <= -0.35 * r:                        # Bauch und Kinn; der Schwanz bleibt schwarz
            return WEISS
        if 7.5 <= u <= 10.5 and d <= 0.2 * r:                        # Flankenfleck hinter der Finne
            return WEISS
        return SCHWARZ
    if 10.3 <= u <= 14.8 and d > 0:                                  # Rückenfinne, hoch und leicht nach hinten
        hoch = 3.7 * (14.8 - u) / 3.3 if u >= 11.5 else 3.7 * (u - 10.3) / 1.2
        if d <= r + hoch:
            return SCHWARZ
    if d < 0:                                                        # Brustflosse: Paddel nach hinten unten
        ax, ay, bx, by = 16.6, -2.3, 13.4, -4.9
        t = max(0.0, min(1.0, ((u - ax) * (bx - ax) + (d - ay) * (by - ay)) / ((bx - ax) ** 2 + (by - ay) ** 2)))
        if math.hypot(u - ax - t * (bx - ax), d - ay - t * (by - ay)) <= 0.95:
            return SCHWARZ
    if -2.4 <= u < 1.5:                                              # Fluke: Fächer mit Kerbe
        if abs(d) <= 0.9 + (1.5 - u) * 0.5 and not (u < -1.3 and abs(d) < 0.5):
            return SCHWARZ
    return None


def orca(bild, t, spiegeln):
    """Zeichnet den springenden Orca t Bilder nach dem Start, nur über der Wasserlinie."""
    kopf = -1.0 + TEMPO * t
    punkte = [p for p in BAHN if kopf - LAENGE - 3.2 <= p[0] <= kopf + 0.4]
    if not punkte:
        return
    x_von = min(p[1] for p in punkte) - 7
    x_bis = max(p[1] for p in punkte) + 7
    for py in range(WASSER):
        for px in range(B):
            x = SPIEGEL - px if spiegeln else px
            if not x_von <= x <= x_bis:
                continue
            s, cx, cy, tx, ty = min(punkte, key=lambda p: (x - p[1]) ** 2 + (py - p[2]) ** 2)
            farbe = _orca_farbe(s - (kopf - LAENGE), (x - cx) * ty - (py - cy) * tx)
            if farbe is not None:
                bild.setze(px, py, farbe)


# ── Gischt ─────────────────────────────────────────────────────────
# Tropfen: (Versatz x, vx, vy, Verzug) – steigen aus der Wasserlinie und fallen zurück
ABSPRUNG = [(-3, -0.45, 1.0, 0), (3, 0.3, 1.1, 1), (-4, -0.7, 0.8, 3), (4, 0.5, 0.9, 5), (-3, -0.3, 1.2, 7),
            (2, 0.25, 0.9, 10)]
PLATSCH = [(-3, -0.7, 1.5, 0), (3, 0.6, 1.6, 1), (-2, -0.35, 1.8, 2), (2, 0.3, 1.75, 4), (-4, -1.0, 1.15, 3),
           (4, 0.9, 1.2, 5), (-1, -0.15, 1.5, 8), (1, 0.2, 1.6, 10), (-3, -0.5, 1.2, 12), (3, 0.55, 1.1, 14),
           (-2, -0.25, 1.3, 16), (2, 0.3, 1.0, 18)]


KRONE = [2, 3, 5, 6, 6, 5, 5, 4, 3, 3, 2, 2, 1, 1]              # Höhe der Schaumkrone je Bild


def gischt(bild, k, x0, tropfen, spiegeln, schaum):
    """Tropfen k Bilder nach dem Aufschlag um x0; dazu Schaum auf der Wasserlinie, der auseinanderläuft."""
    for dx, vx, vy, verzug in tropfen:
        j = k - verzug
        if j < 0:
            continue
        y = LINIE - (vy * j - 0.11 * j * j)
        x = x0 + dx + vx * j
        if y < LINIE:
            bild.setze(SPIEGEL - x if spiegeln else x, y, GISCHT)
    if schaum and 0 <= k < 34:
        mitte = SPIEGEL - x0 if spiegeln else x0
        if k < len(KRONE):                                           # Krone: zwei Säulen, die auseinandergehen
            for seite in (-1, 1):
                x = round(mitte) + seite * (2 + k // 4)
                bild.rechteck(x, WASSER - KRONE[k], 1, KRONE[k], GISCHT)
                bild.rechteck(x - seite, WASSER - KRONE[k] + 2, 1, max(0, KRONE[k] - 2), GISCHT)
        if k < 18:                                                   # Schaumteppich an der Eintauchstelle
            for x in range(round(mitte) - 4, round(mitte) + 5):
                bild.setze(x, WASSER, GISCHT)
        else:                                                        # zwei Wellen laufen nach außen
            weg = 3 + (k - 18) // 3
            for seite in (-1, 1):
                x = round(mitte) + seite * weg
                if all(not a <= x <= b for a, b in SCHOLLEN):
                    bild.rechteck(x, WASSER, 2, 1, WELLE)


# ── Rückenflossen in den Lücken ────────────────────────────────────
FLOSSE = ["...k...", "...k...", "..kk...", "..kkk..", ".kkkkk."]
# (Mitte, Phase, [(auf ab Bild, ab ab Bild), …]) – auftauchen 6 Bilder, abtauchen 8 Bilder
FLOSSEN = [(20.5, 0.0, [(196, 279)]), (48.5, 2.2, [(216, 303), (100, 120)])]


def flossen(bild, f):
    for mitte, phase, zeiten in FLOSSEN:
        for auf, ab in zeiten:
            g = f if f >= auf else f + 255                           # Fenster dürfen über das Rundenende laufen
            if not auf <= g < ab + 8:
                continue
            tief = max(0, 5 - (g - auf)) if g < ab else min(5, (g - ab + 1) * 5 // 8 + 1)
            w = 2 * math.pi * f / 85 + phase
            x = round(mitte + 3 * math.sin(w))
            rechts = math.cos(w) >= 0
            for dy, zeile in enumerate(FLOSSE):
                y = 7 + dy + tief
                if y < WASSER:
                    bild.figur(x - 3, y, [zeile], {"k": SCHWARZ}, spiegeln=rechts)
            if tief < 4:                                             # Kielwasser hinter der Flosse
                bild.rechteck(x - (5 if rechts else -3), WASSER, 3, 1, WELLE)


# ── Pinguin ────────────────────────────────────────────────────────
RUMPF_S = [".kkyw..", ".kkwww.", ".kkwww.", "..kww..", "..o.o.."]          # von der Seite, Blick nach rechts
RUMPF_V = [".kwywk.", ".kwwwk.", ".kwwwk.", "..www..", "..o.o.."]          # von vorn
SEITE = ["..kkk..", "..kkeo.", "..kkk.."] + RUMPF_S
HOCH = ["..kkko.", "..kke..", "..kkk.."] + RUMPF_S                         # schaut dem Sprung nach
VORN = ["..kkk..", "..eke..", "..kok.."] + RUMPF_V
VORN_ZU = ["..kkk..", "..kkk..", "..kok.."] + RUMPF_V                      # blinzelt
ACHSEL = ["..kkk..", "..eke..", "..kok..", "kkwywkk", "..www..", "..www..", "..www..", "..o.o.."]
SCHRECK = ["k.kkk.k", "k.eke.k", ".kkokk.", "..wow..", "..www..", "..www..", "..www..", "..o.o.."]
P_FARBEN = {"k": SCHWARZ, "e": WEISS, "o": SCHNABEL, "w": BAUCH, "y": BRUST}
P_X = 4


def pinguin_pose(f):
    """Liefert (Zeilen, gespiegelt, dx, dy) für Bild f."""
    if f < SPRUNG_1 + 2:                                             # schaut aufs Wasser, blinzelt nach vorn
        return (VORN if 8 <= f < 20 else SEITE), False, 0, 0
    if f < SPRUNG_1 + 12:                                            # Schreck: der Orca schießt heraus
        return SCHRECK, False, 0, -1 if f < SPRUNG_1 + 8 else 0
    if f < SPRUNG_1 + 27:
        return HOCH, False, 0, 0
    if f < 84:
        return SEITE, False, 0, 0
    if f < 120:                                                      # verdutzt: nach vorn, blinzeln, Flügel heben
        if f in (90, 91, 98, 99):
            return VORN_ZU, False, 0, 0
        return (ACHSEL if 104 <= f < 114 else VORN), False, 0, 0
    if f < SPRUNG_2 + 4:
        return SEITE, False, 0, 0
    if f < SPRUNG_2 + EINTAUCHEN - 3:                                # der zweite kommt auf ihn zu
        return HOCH, False, 0, 0
    if f < SPRUNG_2 + EINTAUCHEN + 16:                               # Platsch direkt nebenan: zurückweichen
        return SCHRECK, False, -1, -1 if f < SPRUNG_2 + EINTAUCHEN + 5 else 0
    if f < 196:                                                      # schüttelt sich
        return SEITE, (f // 3) % 2 == 0, 0, 0
    if f < 226:
        if f in (201, 202, 209, 210):
            return VORN_ZU, False, 0, 0
        return (ACHSEL if 214 <= f < 224 else VORN), False, 0, 0
    return SEITE, False, 0, 0


def schaukeln(f):
    """Die linke Scholle schaukelt nach dem zweiten Platsch: +1 = tiefer."""
    k = f - (SPRUNG_2 + EINTAUCHEN + 3)
    return (1, 0, -1, 0, 1, 0)[k // 6] if 0 <= k < 36 else 0


def bilder():
    liste = []
    for f in range(255):
        bild = Bild(MEER)
        for y0, h, farbe in HIMMEL:
            bild.rechteck(0, y0, B, h, farbe)
        bild.rechteck(57, 1, 2, 4, MOND)                             # kleiner runder Mond rechts oben
        bild.rechteck(56, 2, 4, 2, MOND)
        for x, y, phase, periode in WELLEN:                          # ruhige Wellenstriche
            if (f + phase) % periode < periode * 0.55:
                bild.rechteck(x + ((f + phase) % periode > periode * 0.27), y, 3, 1, WELLE)
        flossen(bild, f)
        for start, spiegeln in ((SPRUNG_1, False), (SPRUNG_2, True)):
            t = f - start
            if 0 <= t < SPRUNG:
                orca(bild, t, spiegeln)
            if 0 <= t < 30:
                gischt(bild, t, MITTE - HALB, ABSPRUNG, spiegeln, False)
            if 0 <= t - EINTAUCHEN < 40:
                gischt(bild, t - EINTAUCHEN, MITTE + HALB, PLATSCH, spiegeln, True)
        tief = schaukeln(f)
        for nr, (a, b) in enumerate(SCHOLLEN):
            dy = tief if nr == 0 else 0
            for y in (WASSER - 1, WASSER, WASSER + 1):               # Platz der Scholle erst leeren
                if nr == 0:
                    bild.rechteck(a, y, b - a + 1, 1, HIMMEL[3][2] if y < WASSER else MEER)
            bild.rechteck(a, WASSER - 1 + dy, b - a + 1, 1, KANTE)
            bild.rechteck(a, WASSER + dy, b - a + 1, 1, EIS)
        zeilen, gespiegelt, dx, dy = pinguin_pose(f)
        bild.figur(P_X + dx, 3 + dy + tief, zeilen, P_FARBEN, spiegeln=gespiegelt)
        liste.append(bild)
    return liste
