"""Bergwacht im Abendrot: Ein Skihang im Schwarzwald in der Abenddämmerung, der Himmel geht in
deutlichen Stufen von Nachtblau über Violett ins Abendrot über, oben am Hang steht eine Tanne.
Zwei Bergretter in roten Jacken mit weißem Kreuz bringen einen verunglückten Skifahrer im orangen
Akja ins Tal: Der vordere fährt zwischen den Holmen und zieht, der hintere hängt am Bremsseil und
lehnt sich zurück. Sie fahren kontrolliert in drei Etappen hinab, bei jedem Abbremsen stiebt hinten
Schnee auf; der Skifahrer liegt in eine goldene Rettungsdecke gepackt im Akja und winkt. Unten im
Tal wartet das Pistenfahrzeug der Bergwacht mit Rettungskabine, sein Blaulicht kreist und wirft
blaue Blitze auf den Schnee am Hang. Bei der Ankunft geht die Hecktür auf, der Skifahrer hebt den
Daumen, der vordere Retter winkt dem Fahrer, dann verschwinden alle drei in der warm erleuchteten
Kabine, und die Tür schließt sich. Anfang und Ende zeigen dasselbe Bild – 255 Bilder (Geschichte
„Schwarzwald“).

0–150    Abfahrt in drei Etappen (Anfahren, Gleiten, Abbremsen), der Skifahrer winkt
150–160  Halt neben dem Wagen; 152–158 geht die Hecktür auf
160–195  der Skifahrer hebt den Daumen, der vordere Retter winkt dem Fahrer
195–232  einer nach dem anderen in den Wagen; 232–240 schließt sich die Tür
Blaulicht: fünf Phasen zu je drei Bildern (15 teilt 255), in der hellsten blitzt der Hang blau

Sparsam gezeichnet (29.11.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum ein Himmel in waagerechten Streifen, der Hang fällt
in Stufen zu je vier Spalten, eine schlanke Tanne, ein Stern, kein Schneefall und kein Bergrücken
(der kostete 4 KB); das Fahrzeug aus Rechtecken mit vielen gleichen Nachbarspalten und einer Kette
als durchgehendem Band (Räder kosteten fast 30 Bytes je Bild). Der Blitz am Hang ändert nur die
Farbe der Hangkante. Haut blass wie HAUT, keine Schrift, keine Zeichen außer dem weißen Kreuz auf
den Jacken.
"""
import math

from basis import B, HAUT, WEISS, Bild, dimmen

NAME = "bergwacht"
TITEL = "Bergwacht bringt Skifahrer ins Tal"
MODELL = "Opus 5.5 hoch"

# Abendhimmel: je Zeile eine Farbe, in deutlichen Stufen, unten Abendrot
HIMMEL = ([(14, 18, 66)] * 3 + [(36, 30, 100)] * 3 + [(78, 46, 116)] * 2
          + [(140, 66, 96)] * 2 + [(205, 100, 56)] * 6)
KANTE = (205, 215, 245)                        # Oberkante des Hangs
HANG = (82, 90, 140)                           # darunter gedämpft (große Fläche)
BLITZ_KANTE = (110, 170, 255)                  # Blaulicht auf dem Schnee
TANNE = (0, 70, 34)
STAMM = (33, 11, 0)
STERN = (255, 240, 200)

# Bergretter (Blick nach rechts): k Helm, h Haut, r rote Jacke, w weißes Kreuz, b Hose; die Ski
# zeichnet figur_am_hang
JACKE = (255, 0, 0)
HELM = (225, 228, 240)
HOSE = (30, 30, 52)
SKI = (255, 190, 0)
SEIL = (150, 150, 170)
HOLM = (120, 120, 140)
RETTER = [".kk", ".hh", "rwr", "www", "rwr", "bbb", "b.b"]
RETTER_HINTEN = ["kk.", "hh.", "rwr", "www", "rwr", "bbb", "b.b"]       # lehnt sich zurück
RETTER_WINKT = [".kkh", ".hhh", "rwr.", "www.", "rwr.", "bbb.", "b.b."]
RETTER_FARBEN = {"k": HELM, "h": HAUT, "r": JACKE, "w": WEISS, "b": HOSE}

# Akja (Blick nach rechts), 10 breit: m Helm des Skifahrers, h Gesicht, g Rettungsdecke, o Akja
AKJA = ["..mm......", "..hh......", ".gggggggo.", "oooooooooo", ".oooooooo."]
AKJA_FARBEN = {"m": (0, 80, 255), "h": HAUT, "g": (255, 170, 0), "o": (255, 80, 0)}
ARM_X = 5                                      # Spalte des winkenden Arms im Akja

# Pistenfahrzeug der Bergwacht (Rettungskabine mit Hecktür links, Fahrerhaus rechts)
WAGEN_X = 50
WAGEN = (175, 180, 196)
STREIFEN = (220, 0, 0)
KETTE = (36, 36, 46)
FENSTER = (90, 110, 150)
INNEN = (255, 200, 110)                        # warmes Licht hinter der Hecktür
BLAU_AN, BLAU_HALB, BLAU_AUS = (40, 110, 255), (0, 40, 170), (0, 16, 70)

# Zeitplan
P0, P_HALT, P_WEG = -4, 45, 69                 # Spalte des vorderen Retters
ABFAHRT, HALT, TUER_AUF, DAUMEN, DAUMEN_ENDE, EINSTEIGEN, TUER_ZU, TUER_FERTIG = (
    150, 150, 152, 165, 195, 195, 232, 240)


def hang_y(x):
    """Oberkante des Hangs: oben links Zeile 3, alle vier Spalten eine Zeile tiefer, ab 34 flach."""
    return max(3, min(12, 4 + (x - 2) // 4))


def team_x(f):
    """Spalte des vorderen Retters: drei Etappen mit Anfahren und Abbremsen, dann in den Wagen."""
    if f < ABFAHRT:
        u = f / ABFAHRT
        return P0 + (P_HALT - P0) * (u - math.sin(6 * math.pi * u) / (6 * math.pi))
    if f < EINSTEIGEN:
        return P_HALT
    u = min(1.0, (f - EINSTEIGEN) / (TUER_ZU - EINSTEIGEN))
    return P_HALT + (P_WEG - P_HALT) * u


def bremst(f):
    """Bremst gerade ab (zweite Hälfte jeder Etappe)?"""
    if f >= ABFAHRT:
        return False
    w = (6 * math.pi * f / ABFAHRT) % (2 * math.pi)
    return 3.6 < w < 5.8


def figur_am_hang(bild, x0, zeilen, farben, grenze):
    """Starre Figur, deren Fußzeile über der Hangkante ihrer mittleren Spalte steht; die Ski folgen
    Spalte für Spalte dem Hang. Nichts rechts von grenze (dort ist der Wagen)."""
    boden = hang_y(x0 + 1) - 1                                       # Zeile der Ski
    for dy, zeile in enumerate(zeilen):
        for dx, c in enumerate(zeile):
            if c != "." and x0 + dx < grenze:
                bild.setze(x0 + dx, boden - len(zeilen) + dy, farben[c])
    for x in range(x0, x0 + 4):
        if x < grenze:
            bild.setze(x, hang_y(x) - 1, SKI)


def akja(bild, x0, f, grenze):
    """Akja Spalte für Spalte auf dem Hang, mit winkendem Arm (oder Daumen hoch)."""
    for dx in range(len(AKJA[0])):
        x = x0 + dx
        if x >= grenze:
            continue
        boden = hang_y(x)
        for dy, zeile in enumerate(AKJA):
            if zeile[dx] != ".":
                bild.setze(x, boden - len(AKJA) + dy, AKJA_FARBEN[zeile[dx]])
    x = x0 + ARM_X
    y = hang_y(x) - 4                                                # über der Decke
    if DAUMEN <= f < DAUMEN_ENDE:                                    # Daumen hoch
        punkte = [(0, 0), (0, -1), (1, -1), (0, -2)]
    elif f < HALT:                                                   # winkt
        punkte = [(0, 0), (-1, -1) if (f // 5) % 2 else (1, -1)]
    else:
        punkte = []
    for dx, dy in punkte:
        if x + dx < grenze:
            bild.setze(x + dx, y + dy, HAUT)


def wagen(bild, f):
    """Pistenfahrzeug der Bergwacht: hinten die Rettungskabine mit Hecktür, vorn das Fahrerhaus,
    darunter die Kette (ein durchgehendes Band, kostet kaum Speicher)."""
    x0 = WAGEN_X
    bild.rechteck(x0, 5, 9, 6, WAGEN)                                # Rettungskabine
    bild.rechteck(x0 + 9, 7, 4, 4, WAGEN)                            # Fahrerhaus
    bild.rechteck(x0 + 10, 7, 2, 2, FENSTER)
    bild.rechteck(x0, 9, 13, 1, STREIFEN)
    bild.rechteck(x0, 11, 13, 2, KETTE)                              # Kette
    # Hecktür: geht auf (warmes Licht), schließt sich wieder
    if TUER_AUF <= f < TUER_FERTIG:
        if f < TUER_AUF + 3 or f >= TUER_FERTIG - 3:
            bild.rechteck(x0, 5, 1, 4, INNEN)                        # halb offen
        else:
            bild.rechteck(x0, 5, 3, 4, INNEN)
            bild.rechteck(x0 - 1, 5, 1, 4, WAGEN)                    # aufgeklappter Flügel
    # Blaulicht: fünf Phasen zu je drei Bildern
    phase = (f // 3) % 5
    links, rechts = [(BLAU_AN, BLAU_HALB), (BLAU_AN, BLAU_AN), (BLAU_HALB, BLAU_AN),
                     (BLAU_AUS, BLAU_HALB), (BLAU_AUS, BLAU_AUS)][phase]
    bild.setze(x0 + 4, 4, links)
    bild.setze(x0 + 5, 4, rechts)
    if phase == 1:                                                   # Blitz
        bild.setze(x0 + 3, 4, BLAU_HALB)
        bild.setze(x0 + 6, 4, BLAU_HALB)
        bild.setze(x0 + 4, 3, BLAU_HALB)
        bild.setze(x0 + 5, 3, BLAU_HALB)


def tanne(bild, x):
    """Schlanke Tanne in Stufen (drei Spalten, die äußeren gleich), Schneehaube, Stamm."""
    fuss = hang_y(x)
    for k, breit in enumerate([1, 3, 1, 3, 3]):
        bild.rechteck(x - breit // 2, fuss - 6 + k, breit, 1, TANNE)
    bild.setze(x, fuss - 1, STAMM)
    bild.setze(x, fuss - 7, KANTE)


def bilder():
    liste = []
    for f in range(255):
        bild = Bild()
        for y, farbe in enumerate(HIMMEL):
            bild.rechteck(0, y, B, 1, farbe)
        bild.setze(22, 1, dimmen(STERN, 1.0 if f % 51 < 34 else 0.6))     # Abendstern
        blitz = (f // 3) % 5 == 1                                    # wie die Blitzphase in wagen()
        for x in range(B):
            y0 = hang_y(x)
            nah = blitz and 28 <= x < WAGEN_X
            bild.setze(x, y0, BLITZ_KANTE if nah else KANTE)
            bild.rechteck(x, y0 + 1, 1, 15 - y0, HANG)
        tanne(bild, 10)
        p = round(team_x(f))
        grenze = WAGEN_X - 1 if f >= HALT else B                     # hinter der Hecktür verschwunden
        winkt = DAUMEN + 6 <= f < DAUMEN_ENDE - 4 and (f // 6) % 2
        figur_am_hang(bild, p, RETTER_WINKT if winkt else RETTER, RETTER_FARBEN, grenze)
        # Holme vom Akja zum vorderen Retter, Seil vom hinteren Retter zum Akja
        hand = hang_y(p + 1) - 5
        for dx in (1, 2):
            if p - dx < grenze:
                bild.setze(p - dx, round(hand + (hang_y(p - 3) - 3 - hand) * dx / 3), HOLM)
        akja(bild, p - 12, f, grenze)
        hinten = p - 17
        figur_am_hang(bild, hinten, RETTER_HINTEN if f < HALT else RETTER, RETTER_FARBEN, grenze)
        hand = hang_y(hinten + 1) - 5
        for dx in (3, 4):
            if hinten + dx < grenze:
                bild.setze(hinten + dx, round(hand + (hang_y(p - 12) - 3 - hand) * (dx - 2) / 3), SEIL)
        if bremst(f):                                                # Schnee stiebt beim Bremsen
            for k in range(3):
                sx = hinten + 3 + k
                bild.setze(sx, hang_y(sx) - 1 - (k + f) % 2, dimmen(WEISS, 0.9 - k * 0.2))
        wagen(bild, f)
        liste.append(bild)
    return liste
