"""Eisblumen: Blick aus der Weihnachtsstube auf das Sprossenfenster in der Winternacht. Draußen
liegt das verschneite Dorf unter dem Mond; dann wachsen an der Scheibe von allen Ecken her
Eisblumen als große, gefiederte Ranken, bis beide Flügel zugefroren sind. Ein Kind mit roter
Pudelmütze taucht unter dem Fensterbrett auf, haucht dreimal gegen das Eis – die Scheibe beschlägt,
und ein rundes Guckloch taut auf. Durch das Loch sieht man den Mond, ein Haus mit hellem Fenster
und eine Sternschnuppe; das Kind staunt, blinzelt und duckt sich wieder weg. Langsam kriechen die
Ranken vom Rand her ins Guckloch und frieren es zu, zuletzt zieht sich das Eis in die Ecken zurück
– 255 Bilder, die Runde schließt ohne Sprung.

Auf dem Fensterbrett brennt eine Kerze.

Sparsam gezeichnet (29.11.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum ist das Eis eine einfarbige, gedämpfte Fläche, auf
der nur vier Eisfarne hell leuchten: gerade Stiele unter 45° mit Fiedern im festen Takt (schräg
verschobene gleiche Spalten sind billig). Der rechte Flügel ist eine genaue Kopie des linken,
so wiederholen sich ganze Spaltenfolgen; das Eis wächst in 16 Stufen. Das Dorf besteht aus
wenigen gleich gebauten Häusern, alle Takte (Sterne, Flamme) teilen 255.
"""
import math

from basis import B, H, HAUT, HELLBRAUN, NACHTBLAU, ROT, WEISS, Bild, dimmen

NAME = "eisblumen"
TITEL = "Guckloch in die Eisblumen"
MODELL = "Opus 5.5 hoch"

RUNDE = 255
RAHMEN = HELLBRAUN                             # Fensterholz, sehr dunkel (leuchtet sonst orange)
STERN = (255, 240, 200)
MOND = (240, 230, 170)
KANTE = (215, 225, 250)                        # Schnee draußen
BODEN = (105, 118, 165)
HAUS = (30, 32, 64)                            # Hauswände im Mondlicht
FENSTER = (255, 170, 30)
EIS = (52, 70, 118)                            # Eisfläche, gedämpft (große Fläche)
RANKE = (165, 195, 245)                        # die Eisblumen selbst
DUNST = (110, 120, 160)                        # angehauchte Scheibe
RAND = (28, 38, 80)                            # angetauter Rand des Gucklochs
MUETZE = ROT
BOMMEL = WEISS
HAAR = (82, 46, 10)
AUGE = (50, 25, 10)
MUND = (150, 0, 20)
JACKE = (0, 70, 210)
KERZE = (150, 0, 20)
FLAMME = (255, 210, 0)
FLAMME_SPITZE = (255, 120, 0)

# Fenster: zwei Flügel, dazwischen der Pfosten
FLUEGEL = [(2, 30), (33, 61)]                  # x von, bis; Scheiben in den Zeilen 1 bis 14
OBEN, UNTEN = 1, 14
LOCH = (49, 7)                                 # Mitte des Gucklochs
LOCH_R = 5.2

STERNE = [(6, 2, 0, 51), (25, 1, 11, 85), (40, 2, 23, 51), (58, 1, 5, 85)]   # Perioden teilen 255
HAEUSER = [(5, 6), (14, 5), (24, 6), (36, 5), (45, 6), (56, 5)]      # x links, Breite
KIRCHE = 19                                     # Turm zwischen zwei Häusern

# Kind im Profil (Blick nach rechts, die Nase ragt vor): w Bommel, m Mütze, k Krempe, g Haar, h Haut,
# a Auge, o Mund, j Jacke
KIND = ["..w....", ".mmm...", "mmmmm..", "kkkkkk.", "ghhhhh.", "ghhahhh", "ghhhhh.",
        ".hhhhh.", "..hhh..", ".jjjjj.", "jjjjjjj", "jjjjjjj"]
KIND_PUSTET = KIND[:7] + [".hhhho.", "..hhh.."] + KIND[9:]
KIND_STAUNT = KIND[:7] + [".hhhoh.", "..hhh.."] + KIND[9:]
KIND_BLINZELT = KIND[:5] + ["ghhhhhh"] + KIND[6:]
KIND_FARBEN = {"w": BOMMEL, "m": MUETZE, "k": WEISS, "g": HAAR, "h": HAUT, "a": AUGE, "o": MUND,
               "j": JACKE}

# Ablauf
WACHSEN, VOLL = 18, 90                         # Eis wächst von WACHSEN bis VOLL
KIND_KOMMT, KIND_DA = 98, 110
HAUCHE = [(114, 2.2), (130, 3.8), (146, LOCH_R)]   # Beginn des Hauchs, Loch danach
SCHNUPPE = 170
KIND_GEHT, KIND_WEG = 188, 198
ZUFRIEREN, ZU = 198, 228
WEICHEN = 230                                  # danach zieht sich das Eis in die Ecken zurück

# Eisfarne im linken Flügel: Start, Richtung, Länge, längste Fieder, Beginn des Wuchses
WEDEL = [(2, 14, 1, -1, 13, 3, 0.0), (30, 1, -1, 1, 12, 3, 0.1),
         (2, 1, 1, 1, 5, 2, 0.3), (30, 14, -1, -1, 5, 2, 0.35)]


def _wedel(sx, sy, dx, dy, n, lmax, t0):
    """Ein Eisfarn: gerader Stiel, an jedem zweiten Punkt zwei Fiedern schräg nach vorn, zur
    Spitze hin kürzer. Liefert {Punkt: Wuchszeit}."""
    punkte = {}
    w = math.atan2(dy, dx)
    fiedern = [(round(math.cos(w + d)), round(math.sin(w + d))) for d in (0.785, -0.785)]
    for i in range(n):
        x, y = sx + dx * i, sy + dy * i
        t = t0 + i / n * 0.55                                        # der Stiel wächst zur Spitze
        punkte[(x, y)] = min(punkte.get((x, y), 9), t)
        if i % 2:
            for fx, fy in fiedern:
                for j in range(1, min(lmax, (n - i) // 2) + 1):
                    p = (x + fx * j, y + fy * j)
                    punkte[p] = min(punkte.get(p, 9), t + 0.03 * j)
    return punkte


def _feld():
    """Für jeden Punkt des linken Flügels die Wuchszeit (0…1) und die Ranken. Der rechte Flügel ist
    eine Kopie (ganze Spaltenfolgen wiederholen sich, das kostet fast nichts)."""
    x0, x1 = FLUEGEL[0]
    ranken = {}
    for w in WEDEL:
        for (x, y), t in _wedel(*w).items():
            if x0 <= x <= x1 and OBEN <= y <= UNTEN:
                ranken[(x, y)] = min(ranken.get((x, y), 9), t)
    zeit = {}
    for y in range(OBEN, UNTEN + 1):
        for x in range(x0, x1 + 1):                                  # das Eis wächst um die Ranken
            zeit[(x, y)] = min(t + 0.03 * math.hypot(x - p[0], y - p[1]) for p, t in ranken.items())
    hoechst = max(zeit.values())
    return {p: v / hoechst for p, v in zeit.items()}, {p: t / hoechst for p, t in ranken.items()}


ZEIT, RANKEN = _feld()


def eis_stand(f):
    """0 = klare Scheibe, 1 = ganz zugefroren; in Stufen."""
    if f < WACHSEN:
        g = 0
    elif f < VOLL:
        g = (f - WACHSEN) / (VOLL - WACHSEN)
    elif f < WEICHEN:
        g = 1
    else:
        g = 1 - (f - WEICHEN) / (RUNDE - 1 - WEICHEN)
    return round(g * 16) / 16 * 1.001


def loch(f):
    """Radius des Gucklochs (0 = keins)."""
    r = 0
    for start, nach in HAUCHE:
        if f >= start + 8:
            r = nach
    if ZUFRIEREN <= f < ZU:
        r = LOCH_R * (1 - (f - ZUFRIEREN) / (ZU - ZUFRIEREN))
        r = math.ceil(r * 2) / 2
    elif f >= ZU:
        r = 0
    return r


def draussen(bild, f):
    """Das verschneite Dorf unter dem Mond."""
    for x, y, phase, periode in STERNE:
        bild.setze(x, y, dimmen(STERN, 1.0 if (f + phase) % periode < periode * 0.6 else 0.5))
    bild.kreis(51, 4, 1.9, MOND)
    bild.rechteck(KIRCHE, 3, 2, 8, HAUS)                              # Kirchturm mit Spitze
    bild.setze(KIRCHE, 2, KANTE)
    bild.setze(KIRCHE + 1, 2, KANTE)
    bild.rechteck(KIRCHE, 5, 2, 1, FENSTER)
    for x0, b in HAEUSER:
        bild.rechteck(x0, 9, b, 3, HAUS)
        bild.rechteck(x0, 8, b, 1, KANTE)                            # Schnee auf dem Dach
        bild.rechteck(x0 + 1, 7, b - 2, 1, KANTE)
        bild.rechteck(x0 + 2, 10, 2, 1, FENSTER)
    bild.rechteck(0, 12, B, 1, KANTE)
    bild.rechteck(0, 13, B, 3, BODEN)
    t = f - SCHNUPPE                                                  # Sternschnuppe überm Loch
    if 0 <= t < 8:
        for k in range(3):
            if t >= k:
                bild.setze(54 - (t - k), 3 + (t - k) // 2, dimmen(WEISS, 1 - k * 0.3))


def bilder():
    liste = []
    for f in range(RUNDE):
        bild = Bild(NACHTBLAU)
        draussen(bild, f)
        g = eis_stand(f)
        r = loch(f)
        lx, ly = LOCH
        for (x, y), v in ZEIT.items():
            if v >= g:
                continue
            for xx in (x, x + FLUEGEL[1][0] - FLUEGEL[0][0]):             # beide Flügel gleich
                ranke = RANKEN.get((x, y), 9) < g
                d = math.hypot(xx - lx, (y - ly) * 1.15)
                if d < r - (1.2 if ranke and r < LOCH_R else 0):          # Guckloch: die Ranken tauen zuletzt
                    continue
                rand = r >= 2 and not ranke and d < r + 0.9                 # angetauter Rand ums Loch
                bild.setze(xx, y, RANKE if ranke else RAND if rand else EIS)
        # Hauch: die Scheibe beschlägt
        for start, nach in HAUCHE:
            t = f - start
            if 2 <= t < 12:
                rad = nach + 1.5 if t < 9 else nach + 1.5 - (t - 8)
                for y in range(OBEN, UNTEN + 1):
                    for x in range(lx - 8, lx + 9):
                        if math.hypot(x - lx, (y - ly) * 1.15) < rad:
                            bild.setze(x, y, DUNST if t < 9 else dimmen(DUNST, 0.7))
        # Rahmen
        bild.rechteck(0, 0, B, 1, RAHMEN)
        bild.rechteck(0, 15, B, 1, RAHMEN)
        bild.rechteck(0, 0, 2, H, RAHMEN)
        bild.rechteck(62, 0, 2, H, RAHMEN)
        bild.rechteck(31, 0, 2, H, RAHMEN)
        # Kerze auf dem Fensterbrett, die Flamme flackert ruhig
        bild.rechteck(9, 12, 2, 3, KERZE)
        bild.setze(9, 11, FLAMME)
        if (f // 3) % 5 != 0:
            bild.setze(9, 10, FLAMME_SPITZE)
        # Kind
        if KIND_KOMMT <= f < KIND_WEG:
            if f < KIND_DA:
                y0 = 16 - round((f - KIND_KOMMT) / (KIND_DA - KIND_KOMMT) * 12)
            elif f >= KIND_GEHT:
                y0 = 4 + round((f - KIND_GEHT) / (KIND_WEG - KIND_GEHT) * 12)
            else:
                y0 = 4
            figur = KIND
            for start, _ in HAUCHE:
                if 0 <= f - start < 9:
                    figur = KIND_PUSTET
            if SCHNUPPE <= f < SCHNUPPE + 14:
                figur = KIND_STAUNT
            if f in (160, 161, 181, 182):
                figur = KIND_BLINZELT
            bild.figur(37, y0, figur, KIND_FARBEN)
        liste.append(bild)
    return liste
