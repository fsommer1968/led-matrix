"""Flammkuchen aus dem Holzofen: Am Weihnachtsmarktstand steht links ein gemauerter Holzofen (sehr
dunkle Steine, Schneehaube, kleiner Kamin) mit runder Öffnung im Steinbogen; drinnen lodert hinten
das Holzfeuer. Rechts daneben, unter der roten Markise mit zwei Lämpchen, liegt auf dem Tisch der
lange Schieber. Der Bäcker (weiße Mütze, rotes Halstuch) rollt einen dünnen hellen Teigfladen darauf
aus, streicht weißen Schmand auf, streut rote Speckwürfel und grüne Zwiebeln darüber, greift den
Stiel und schießt den Flammkuchen ins Feuer. Drinnen werfen sich Blasen, bräunen und fallen wieder,
die Ränder werden dunkel. Der Bäcker holt den Flammkuchen knusprig heraus, Dampf steigt auf; ein
Mann und ein Kind kommen an den Stand. Hinter dem Tisch schneidet er ihn in drei Stücke: das Kind
bekommt das erste, der Mann langt über das Kind hinweg nach dem zweiten, das dritte isst der Bäcker
selbst. Die beiden gehen kauend davon, und die Runde geht ohne Sprung in sich über – 255 Bilder.

Sparsam gezeichnet (29.11.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum ist der Ofen ein Kasten mit nur waagerechten Fugen
(Stoßfugen kosteten rund 9 KB) und eckigem Dach (abgerundete Ecken 1,9 KB), die Öffnung ein Bogen mit
zwei Stufen, das Feuer hat zwei Formen in drei Farben und ist links und rechts gleich, und es steht
nicht am Rand der Öffnung, sondern in den gleichen Spalten. Weggelassen, weil zu teuer: Brennholz
unter dem Ofen (8 KB) oder unter dem Tisch (2 KB), Zacken an der Markise (9 KB), ein drittes
Lämpchen, das karierte Tischtuch. Die Kunden kommen erst kurz vor dem Herausholen. Ofensteine und
Krusten sind sehr dunkel (Braun leuchtet auf den LEDs sonst orange), der Teig bleibt hell, die Haut
blass.
"""
from basis import B, BLAU, GELB, HAUT, HELLBRAUN, NACHTBLAU, ORANGE, PINK, ROT, TUERKIS, WEISS, Bild

NAME = "flammkuchen"
TITEL = "Flammkuchen aus dem Holzofen"
MODELL = "Opus 5.5 hoch"

RUNDE = 255

# ── Farben ─────────────────────────────────────────────────────────
KANTE = (215, 225, 250)                        # Schnee: Oberkante, darunter gedämpft
BODEN = (78, 90, 140)
STEIN = HELLBRAUN                              # Ofensteine, sehr dunkel
FUGE = (55, 52, 64)
BOGEN = (100, 96, 110)                         # Steinbogen um die Öffnung
INNEN = (34, 0, 0)                             # Ofenraum, dunkelrot
HERD = (70, 70, 82)                            # Backboden
FEUER = {"r": (170, 0, 0), "o": ORANGE, "y": GELB}
MARKISE = (190, 0, 20)
LAMPE = GELB
TUCH = (200, 0, 25)
BEIN = (70, 70, 85)
SCHIEBER = (150, 150, 175)                     # Blatt
STIEL = (95, 95, 115)                          # langer Stiel (Metall)
MESSER = (190, 195, 220)
TEIG = (240, 228, 180)
SCHMAND = (255, 255, 255)
SPECK = (235, 0, 35)
ZWIEBEL = (40, 210, 40)
RAND1 = (100, 45, 5)                           # Rand wird dunkel …
KRUSTE = (60, 24, 0)                           # … und knusprig (dunkel halten, sonst orange)
DAMPF = [(150, 150, 175), (100, 100, 120), (60, 60, 75)]
AUGE = (50, 25, 10)
HOSE = (40, 40, 90)

# Bäcker (Blick nach links), 4 breit, Zeilen 3–13: Spalte 0 bleibt für den Arm frei
KOCH = [".www", ".www", ".ahh", ".hhh", ".sss", ".jjj", ".jjj", ".jjj", ".bbb", ".bbb", ".b.b"]
KOCH_GEHT = KOCH[:-1] + [".bb."]
KOCH_FARBEN = {"w": WEISS, "a": AUGE, "h": HAUT, "s": ROT, "j": (200, 205, 225), "b": HOSE}
# Mann (Zeilen 4–13) und Kind (Zeilen 8–13), Blick nach links
MANN = ["..k.", ".mmm", ".ahh", ".hhh", ".ccc", ".ccc", ".ccc", ".ccc", ".bbb", ".b.b"]
MANN_GEHT = MANN[:-1] + [".bb."]
MANN_FARBEN = {"k": WEISS, "m": ROT, "a": AUGE, "h": HAUT, "c": BLAU, "b": HOSE}
KIND = [".mmm", ".ahh", ".jjj", ".jjj", ".bbb", ".b.b"]
KIND_GEHT = KIND[:-1] + [".bb."]
KIND_FARBEN = {"m": PINK, "a": AUGE, "h": HAUT, "j": TUERKIS, "b": BLAU}

# Flammkuchen: 8 Spalten, oben Belag (d Teigrand, s Schmand, r Speck, g Zwiebel), unten der Teig
BELAG = "drsgsrgd"
BLASEN = [(4, 6, True), (1, 16, False), (6, 28, False), (2, 40, True)]   # Spalte, Backzeit, Brandfleck?

# Orte
TISCH_X = 23                                   # Schieberblatt auf dem Tisch (9 breit, Zeile 10)
OFEN_X = 10                                    # … und im Ofen
GRIFF = 17                                     # Hand am Stielende: Blatt + 17
FEUERFOLGE = "AAABBAABBBAABBB"                 # 15 Bilder, geht in 255 auf

# Ablauf
T_RUECK, T_REIN, T_LOS, T_RAUS1 = 36, 44, 64, 66          # zum Stiel, einschießen, ablegen, Schieber zurück
T_WARTET, T_HOLEN, T_HEBEN, T_RAUS2 = 84, 120, 140, 142   # backen, holen, aufnehmen, herausziehen
T_DRAUSSEN = 160
# Bäcker nach dem Herausziehen: (Bild, Stelle, Tätigkeit) – gehen bis zur Stelle oder schneiden
SCHNEIDEN = [(160, 40, "geht"), (170, 30, "schneidet"), (176, 30, "geht"), (179, 27, "schneidet"),
             (185, 27, "geht"), (191, 33, "steht")]
SCHNITT = {170: 5, 179: 2}                     # Schnittbeginn → Spalte im Flammkuchen
T_KUNDEN, T_ANGEKOMMEN = 146, 180              # Kind und Mann kommen von rechts
T_VOR, T_VORN = 186, 194                       # … treten näher
T_GEHEN_KIND, T_GEHEN_MANN = 214, 228
# Stücke: Wege (Bild, x, y) vom Schieber zum Mund, Bisse; k = erste Spalte im Flammkuchen
STUECK_WEGE = {6: ([(192, 29, 8), (195, 31, 8), (196, 38, 9)], (204, 210)),            # fürs Kind
               3: ([(200, 26, 8), (204, 31, 8), (205, 38, 6), (210, 38, 6), (213, 42, 6)], (218, 226)),   # Mann
               0: ([(212, 23, 8), (216, 31, 8), (218, 32, 5)], (226, 234))}             # Bäcker selbst


def lerp(a, b, t0, t1, f):
    if f <= t0:
        return a
    if f >= t1:
        return b
    return a + (b - a) * (f - t0) / (t1 - t0)


def blatt_x(f):
    """Linke Kante des Schieberblatts."""
    if f < T_REIN:
        return TISCH_X
    if f < T_RAUS1:
        return round(lerp(TISCH_X, OFEN_X, T_REIN, T_LOS, f))
    if f < T_HOLEN:
        return round(lerp(OFEN_X, TISCH_X, T_RAUS1, T_WARTET, f))
    if f < T_RAUS2:
        return round(lerp(TISCH_X, OFEN_X, T_HOLEN, T_HEBEN - 2, f))
    return round(lerp(OFEN_X, TISCH_X, T_RAUS2, T_DRAUSSEN, f))


def backzeit(f):
    if f < T_LOS:
        return 0
    return min(f, T_HEBEN) - T_LOS


def flammkuchen(f):
    """→ Liste von 8 Spalten (oben, unten, Blase darüber) nach Belegen und Backen."""
    b = backzeit(f)
    spalten = []
    for c in range(8):
        unten = TEIG if f >= 8 - c or f >= T_REIN else None
        oben = TEIG if c in (0, 7) and unten else None
        if 1 <= c <= 6 and (f >= 10 + 2 * (c - 1) or f >= T_REIN):
            oben = {"s": SCHMAND, "r": SPECK if f >= (22 if c == 1 else 26) or f >= T_REIN else SCHMAND,
                    "g": ZWIEBEL if f >= (30 if c == 3 else 33) or f >= T_REIN else SCHMAND}[BELAG[c]]
        blase = None
        for spalte, start, bleibt in BLASEN:                         # Blase wirft sich, bräunt, fällt
            if spalte == c and b >= start:
                if b < start + 12:
                    blase = TEIG
                elif b < start + 20:
                    blase = KRUSTE
                elif bleibt:
                    oben = KRUSTE
        if c in (0, 7) and b >= 26:                                  # die Ränder werden dunkel
            oben = unten = RAND1 if b < 48 else KRUSTE
        if c in (1, 6) and b >= 48:
            unten = RAND1
        spalten.append((oben, unten, blase))
    return spalten


def zeichne_stueck(bild, x, y, spalten, breite=2):
    for k in range(breite):
        oben, unten, _ = spalten[k]
        bild.setze(x + k, y, oben)
        bild.setze(x + k, y + 1, unten)


def ofen(bild, f):
    bild.rechteck(3, 0, 3, 1, KANTE)                                 # Kamin mit Schneehaube
    bild.rechteck(3, 1, 3, 1, STEIN)
    bild.rechteck(0, 2, 22, 1, KANTE)                                # Schnee auf dem Ofen
    for y in range(3, 14):                                           # Steine, waagerechte Fugen
        bild.rechteck(0, y, 22, 1, FUGE if y % 3 == 2 else STEIN)
    bild.rechteck(6, 4, 11, 1, BOGEN)                                # runde Öffnung mit Steinbogen
    bild.rechteck(4, 5, 15, 1, BOGEN)
    bild.rechteck(6, 5, 11, 1, INNEN)
    bild.rechteck(3, 6, 17, 5, BOGEN)
    bild.rechteck(4, 6, 15, 5, INNEN)
    bild.rechteck(3, 11, 17, 1, HERD)
    form = FEUER_A if FEUERFOLGE[f % 15] == "A" else FEUER_B          # Feuer hinten links
    for dy, zeile in enumerate(form):
        for dx, c in enumerate(zeile):
            if c != ".":
                bild.setze(6 + dx, 6 + dy, FEUER[c])


# Flammen links und rechts gleich (gleiche Spalten kosten fast nichts), Spitze mittig oder außen
FEUER_A = [".rr.", "roor", "oyyo", "oyyo", "ryyr"]
FEUER_B = ["r..r", "orro", "oyyo", "oyyo", "ryyr"]


def stand(bild):
    """Markise mit Schneekante, Lämpchen, Tisch mit Tuch, Schnee am Boden."""
    bild.rechteck(23, 0, B - 23, 1, KANTE)
    bild.rechteck(23, 1, B - 23, 1, MARKISE)
    for x in (44, 59):
        bild.setze(x, 2, LAMPE)
    bild.rechteck(22, 11, 11, 1, TUCH)
    bild.rechteck(22, 12, 11, 1, TUCH)
    bild.setze(23, 13, BEIN)
    bild.setze(31, 13, BEIN)
    bild.rechteck(0, 14, 64, 1, KANTE)
    bild.rechteck(0, 15, 64, 1, BODEN)


def figur(bild, x0, y0, zeilen, farben, rechts=False, extra=()):
    """Figur (Blick nach links) mit Zusatzpixeln (dx, dy, Farbe); rechts = gespiegelt."""
    bild.figur(x0, y0, zeilen, farben, spiegeln=rechts)
    for dx, dy, farbe in extra:
        bild.setze(x0 + (3 - dx if rechts else dx), y0 + dy, farbe)


def koch(f):
    """→ (x0, rechts, gehend, Arm-Pixel relativ zu (x0, 3), Messer oder None)."""
    jacke = KOCH_FARBEN["j"]
    if f < T_RUECK:                                                  # belegt den Flammkuchen
        return 33, False, False, [(0, 5, jacke), (-1, 4 + (f // 3) % 2, HAUT)], None
    if f < T_RUECK + 8:                                              # tritt zurück an den Stiel
        return round(lerp(33, 40, T_RUECK, T_RUECK + 8, f)), False, True, [], None
    if f < T_DRAUSSEN:                                               # hält den Stiel
        bx = blatt_x(f)
        geht = bx != blatt_x(f - 1) or bx != blatt_x(f + 1)
        return bx + GRIFF, False, geht, [(0, 7, HAUT)], None
    for (t0, x0, was), (t1, x1, _) in zip(SCHNEIDEN, SCHNEIDEN[1:]):
        if f < t1:
            if was == "schneidet":
                unten = 2 <= f - t0 < 5
                return x0, False, False, [(0, 4, jacke), (-1, 4, HAUT)], (x0 - 2, 6 + unten)
            x = round(lerp(x0, x1, t0, t1, f))
            return x, False, x != x1, [], None
    # bedient: holt ein Stück (links), reicht es hinüber (rechts), isst das letzte selbst
    if 192 <= f < 196 or 200 <= f < 204 or 210 <= f < 216:
        return 33, False, False, [(0, 5, jacke)], None
    if 196 <= f < 200:
        return 34, True, False, [(0, 7, jacke)], None
    if 204 <= f < 210:
        return 34, True, False, [(0, 4, jacke)], None
    if 216 <= f < 236:
        return 33, False, False, [(0, 4, jacke)], None
    return 33, False, False, [], None


def stueck_ort(k, f):
    """Ort eines Stücks: None = liegt noch auf dem Schieber, sonst (x, y, Breite); Breite 0 = gegessen."""
    weg, bisse = STUECK_WEGE[k]
    if f < weg[0][0]:
        return None
    x, y = weg[-1][1], weg[-1][2]
    for (t0, x0, y0), (t1, x1, y1) in zip(weg, weg[1:]):
        if f < t1:
            x, y = round(lerp(x0, x1, t0, t1, f)), round(lerp(y0, y1, t0, t1, f))
            break
    return x, y, 2 - sum(f >= b for b in bisse)


def kunden(bild, f):
    if f < T_KUNDEN:
        return
    schritt = (f // 3) % 2
    if f < T_GEHEN_KIND:
        kx = round(lerp(66, 46, T_KUNDEN, T_ANGEKOMMEN, f) if f < T_VOR else lerp(46, 39, T_VOR, T_VORN, f))
        geht = f < T_ANGEKOMMEN or T_VOR <= f < T_VORN
        arm = [(0, 2, KIND_FARBEN["j"])] if 196 <= f < T_GEHEN_KIND else []
        figur(bild, kx, 8, KIND_GEHT if geht and schritt else KIND, KIND_FARBEN, False, arm)
    else:
        kx = round(lerp(39, 66, T_GEHEN_KIND, T_GEHEN_KIND + 30, f))
        figur(bild, kx, 8, KIND_GEHT if schritt else KIND, KIND_FARBEN, True)
    if f < T_GEHEN_MANN:
        mx = round(lerp(70, 50, T_KUNDEN, T_ANGEKOMMEN, f) if f < T_VOR else lerp(50, 43, T_VOR, T_VORN, f))
        geht = f < T_ANGEKOMMEN or T_VOR <= f < T_VORN
        arm = []
        if 204 <= f < 210:                                           # langt über das Kind hinweg
            arm = [(-d, 3, MANN_FARBEN["c"]) for d in range(4)]
        elif f >= 210:
            arm = [(0, 4, MANN_FARBEN["c"])]
        figur(bild, mx, 4, MANN_GEHT if geht and schritt else MANN, MANN_FARBEN, False, arm)
    else:
        mx = round(lerp(43, 70, T_GEHEN_MANN, RUNDE - 1, f))
        figur(bild, mx, 4, MANN_GEHT if schritt else MANN, MANN_FARBEN, True)


def bilder():
    liste = []
    for f in range(RUNDE):
        bild = Bild(NACHTBLAU)
        ofen(bild, f)
        stand(bild)
        kunden(bild, f)
        x0, rechts, geht, arm, messer = koch(f)
        figur(bild, x0, 3, KOCH_GEHT if geht and (f // 3) % 2 else KOCH, KOCH_FARBEN, rechts, arm)
        bx = blatt_x(f)                                              # Schieber
        bild.rechteck(bx, 10, 9, 1, SCHIEBER)
        bild.rechteck(bx + 9, 10, GRIFF - 9, 1, STIEL)
        spalten = flammkuchen(f)
        fx, fy = (OFEN_X, 9) if T_LOS <= f < T_HEBEN else (bx, 8)
        for c, (oben, unten, blase) in enumerate(spalten):
            if any(f >= t + 4 and c == s for t, s in SCHNITT.items()):
                continue                                             # Schnitt
            if f >= T_DRAUSSEN and any(c in (k, k + 1) and stueck_ort(k, f) for k in STUECK_WEGE):
                continue                                             # Stück schon genommen
            bild.setze(fx + c, fy, oben)
            bild.setze(fx + c, fy + 1, unten)
            if blase and fy == 9:
                bild.setze(fx + c, fy - 1, blase)
        if messer:
            bild.rechteck(messer[0], messer[1], 1, 2, MESSER)
        for k in STUECK_WEGE:                                        # Stücke in der Hand
            ort = stueck_ort(k, f)
            if ort and ort[2]:
                zeichne_stueck(bild, ort[0], ort[1], spalten[k:k + 2], ort[2])
        dampf(bild, f)
        liste.append(bild)
    return liste


def dampf(bild, f):
    """Dampf steigt vom frischen Flammkuchen auf: zwei Fäden, je 12 Bilder von Zeile 7 bis 3."""
    if not T_RAUS2 + 8 <= f < 214:
        return
    for x, phase in ((25, 0), (29, 6)):
        t = (f + phase) % 12
        y = 7 - t // 3
        stufe = min(2, t // 4)
        bild.setze(x + (t // 6), y, DAMPF[stufe])
