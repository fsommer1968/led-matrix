"""Orca: Dunkles Polarmeer in der rosa-violetten Dämmerung des hohen Nordens, drei Eisschollen
liegen nebeneinander auf dem Wasser, hinten am Horizont treiben zwei kleine Schollen langsam vorbei.
Vorn ziehen zwei hohe schwarze Rückenflossen ihre Kreise. Ein kleiner Pinguin auf der linken
Scholle dreht den Kopf hin und her. Links taucht eine Flosse ab, und der erste Orca (schwarz,
weißer Augenfleck, weißer Bauch) springt in hohem Bogen aus der Lücke über die mittlere Scholle in
die rechte Lücke (Spritzer); der Pinguin reißt die Flügel hoch und schaut verdutzt hin und her.
Dann springt der zweite von rechts zurück und taucht direkt neben dem Pinguin ein; die Welle
schaukelt die Scholle, der Pinguin wankt, kippt fast um und fängt sich wieder. Danach kreisen die
Flossen wieder. Die Runde geht ohne Sprung in sich über – 255 Bilder.

Sparsam gezeichnet (29.11.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum waagerechte Bänder (Himmel, Meer – alle Spalten
gleich), Schollen aus zwei Zeilen, kein Schnee, ein Stern, wenige Spritzer. Das Orca-Schwarz
liegt vor dem hellen Dämmerhimmel und den hellen Schollen, das Wasser ist gedämpft dunkelblau.
Anders als Wal (türkise Dämmerung, Eisberge, Fontäne), Pinguine (Mond, Lichterkette) und
Eisbrecher (geschlossenes Eis, Schiff): offenes Wasser zwischen Schollen, zwei Sprünge im Bogen.
Alles, was sich wiederholt (Flossenkreise, treibende Schollen, Wellen), hat eine Periode, die in
255 aufgeht.
"""
import math

from basis import B, Bild

NAME = "orca"
TITEL = "Orcas zwischen den Schollen"
MODELL = "Opus 5.5 hoch"

# Himmel in Bändern: oben dunkel, zum Horizont hin rosa-violett heller (dahinter die Orcas)
HIMMEL = [(0, 2, (14, 20, 70)), (2, 3, (34, 34, 108)), (5, 2, (74, 48, 124)), (7, 2, (116, 58, 112))]
STERN = (255, 240, 200)
FERNE = (40, 50, 112)                          # fernes Wasser am Horizont
MEER = (0, 20, 62)                             # große Fläche: gedämpft dunkelblau
WELLE = (30, 70, 140)
KANTE = (205, 222, 250)                        # Oberseite der Schollen
EIS = (62, 102, 178)                           # Seite der Schollen
FERN_EIS = (120, 145, 205)                     # kleine Schollen am Horizont
GISCHT = (200, 225, 255)
SCHWARZ = (0, 0, 0)
WEISS = (255, 255, 255)
SCHNABEL = (255, 120, 0)

HORIZONT, EIS_Y, WASSER_Y = 9, 10, 12          # Horizontzeile, Oberseite der Schollen, Wasserfläche
SCHOLLEN = [(0, 18), (29, 10), (51, 13)]       # links (Pinguin), Mitte, rechts: x, Breite
LUECKE_L, LUECKE_R = 23, 46                    # Mitte der beiden Lücken
HOEHE = 10                                     # so hoch springen sie (über die mittlere Scholle)
FERN = [(6, 5), (37, 3)]                       # kleine Schollen am Horizont: Start-x, Breite

# Orca im Sprung (Blick nach rechts), 13 breit: k schwarz, w weiß (Augenfleck, Bauch)
ORCA = ["......k......",
        ".....kk......",
        "k..kkkkkkkk..",
        "kkkkkkkkkwkk.",
        "k...kwwwwwwkk"]
# Rückenflosse beim Kreisen (Blick nach rechts): hoch und schmal, darunter der Rücken
FLOSSE = ["..k..",
          ".kk..",
          ".kk..",
          "kkkkk"]
# Pinguin, 7 breit (außen nur die hochgerissenen Flügel): k schwarz, w weiß, o Schnabel und Füße
PING_VORN = ["..kkk..", "..kok..", ".kwwwk.", ".kwwwk.", "..o.o.."]
PING_RECHTS = ["..kkk..", "..kkwo.", "..kww..", "..kww..", "...oo.."]
PING_LINKS = [z[::-1] for z in PING_RECHTS]
PING_STAUNT = ["..kkk..", "k.kok.k", ".kwwwk.", "..www..", "..o.o.."]    # Flügel hoch, verdutzt
PING_X = 6
FARBEN = {"k": SCHWARZ, "w": WEISS, "o": SCHNABEL}

# Ablauf (Bildnummern)
SPRUNG = 32                                    # Dauer eines Sprungs
A_TAUCHT, A_SPRINGT = 30, 40                   # links taucht die Flosse ab, der erste springt nach rechts
B_TAUCHT, B_SPRINGT = 58, 100                  # rechts taucht die Flosse ab, der zweite springt nach links
SCHAUKELT = B_SPRINGT + SPRUNG                 # seine Welle schaukelt die Scholle
L_WIEDER, R_WIEDER = 146, 156                  # die Flossen tauchen wieder auf
KREIS = 85                                     # Flossen kreisen (teilt 255)


def flosse(bild, f, mitte, phase, von, bis):
    """Rückenflosse auf einem flachen Kreis vor den Schollen; wächst beim Auftauchen, schrumpft beim
    Abtauchen (von/bis: sichtbare Bilder, über das Rundenende hinweg)."""
    if not (von <= f < bis):
        return
    hoch = min(4, f - von + 1, bis - f)
    w = 2 * math.pi * (f + phase) / KREIS
    x = round(mitte + 9 * math.cos(w))
    y = 14 + round(math.sin(w))                # vorn tiefer, hinten höher
    rechts = math.sin(w) < 0                   # Laufrichtung
    zeilen = FLOSSE[4 - hoch:]
    bild.figur(x - 2, y - hoch + 1, zeilen, FARBEN, spiegeln=not rechts)
    bild.setze(x + (3 if rechts else -3), y, GISCHT)                  # Bugwelle


def orca_sprung(bild, t, xa, xb):
    """Orca springt in hohem Bogen von xa nach xb; t von 0 bis 1. Er wird in Flugrichtung gedreht
    (jedes Bildpixel holt sich seinen Punkt aus der Figur, so bleibt er geschlossen); unter der
    Wasserfläche verschwindet er."""
    x = xa + (xb - xa) * t
    yc = 13 - HOEHE * 4 * t * (1 - t)
    steigung = -HOEHE * 4 * (1 - 2 * t) / abs(xb - xa)               # in Blickrichtung
    w = max(-1.0, min(1.0, math.atan(steigung)))
    c, s = math.cos(w), math.sin(w)
    links = xb < xa
    for sy in range(max(0, math.floor(yc - 8)), min(WASSER_Y, math.ceil(yc + 8))):
        for sx in range(math.floor(x - 8), math.ceil(x + 9)):
            rx, ry = sx - x, sy - yc
            if links:
                rx = -rx
            u, v = c * rx + s * ry, -s * rx + c * ry
            spalte, zeile = round(u + 6), round(v + 2)
            if 0 <= spalte < 13 and 0 <= zeile < 5 and ORCA[zeile][spalte] != ".":
                bild.setze(sx, sy, FARBEN[ORCA[zeile][spalte]])


def spritzer(bild, t, x):
    """Wenige Tropfen und ein kurzer heller Ring an der Eintauch-/Auftauchstelle (t Bilder danach)."""
    if 0 <= t < 8:
        h = [1, 2, 3, 3, 2, 1, 0, 0][t]
        for dx in (-2, 2):
            if h:
                bild.setze(x + dx * (1 + t // 4), WASSER_Y - h, GISCHT)
        if t < 6:
            bild.setze(x - 3 - t // 2, WASSER_Y, WELLE)
            bild.setze(x + 3 + t // 2, WASSER_Y, WELLE)


def kippen(f):
    """Neigung der mittleren Scholle: nach jeder Landung schaukelt sie und beruhigt sich."""
    n = 0.0
    for start, stark in ((A_SPRINGT + SPRUNG, 0.7), (SCHAUKELT, 1.6)):
        t = f - start
        if 0 <= t < 40:
            n += stark * math.exp(-t / 14) * math.sin(2 * math.pi * t / 14)
    return n


def pinguin(f, n):
    """Welche Haltung der Pinguin hat."""
    if abs(n) > 0.6:
        return PING_STAUNT
    for start in (A_SPRINGT, B_SPRINGT):       # beide Sprünge sieht er rechts von sich
        t = f - start
        if -6 <= t < SPRUNG + 16:
            if SPRUNG * 0.3 <= t < SPRUNG * 0.6:
                return PING_STAUNT             # hoch über ihm: Flügel hoch
            if t < SPRUNG + 2:
                return PING_RECHTS
            return (PING_VORN, PING_LINKS, PING_VORN, PING_RECHTS)[(t // 3) % 4]   # verdutzt: hin und her
    u = f % 51                                 # sonst: Kopf hin und her
    return PING_LINKS if u < 17 else (PING_VORN if u < 25 else PING_RECHTS if u < 43 else PING_VORN)


def bilder():
    liste = []
    for f in range(255):
        bild = Bild(MEER)
        for y0, h, farbe in HIMMEL:
            bild.rechteck(0, y0, B, h, farbe)
        bild.setze(57, 1, STERN)
        bild.rechteck(0, HORIZONT, B, 1, FERNE)
        for x0, b in FERN:                     # kleine Schollen treiben einmal je Runde durchs Bild
            for k in range(b):
                bild.setze((x0 + k + f * B // 255) % B, HORIZONT, FERN_EIS)
        schub = f * 17 // 255                  # Wellen im Vordergrund
        for x in range(B):
            if (x + schub) % 17 < 2:
                bild.setze(x, 15, WELLE)
        # Sprünge (hinter den Schollen)
        if A_SPRINGT <= f < A_SPRINGT + SPRUNG:
            orca_sprung(bild, (f - A_SPRINGT) / (SPRUNG - 1), LUECKE_L, LUECKE_R)
        if B_SPRINGT <= f < B_SPRINGT + SPRUNG:
            orca_sprung(bild, (f - B_SPRINGT) / (SPRUNG - 1), LUECKE_R, LUECKE_L)
        # Schollen; die mittlere schaukelt
        n = kippen(f)
        for i, (x0, b) in enumerate(SCHOLLEN):
            for x in range(x0, x0 + b):
                d = round(n * (x - (x0 + b / 2 - 0.5)) / (b / 2)) if i == 0 else 0
                bild.setze(x, EIS_Y + d, KANTE)
                bild.setze(x, EIS_Y + 1 + d, EIS)
                if d < 0:
                    bild.setze(x, EIS_Y + 2 + d, EIS)
        # Pinguin: lehnt sich mit der Scholle
        lehnt = n * 1.4
        for dy, zeile in enumerate(pinguin(f, n)):
            bild.figur(round(PING_X + lehnt * (4 - dy) / 4), EIS_Y - 5 + dy, [zeile], FARBEN)
        for t0, x in ((A_SPRINGT, LUECKE_L), (A_SPRINGT + SPRUNG - 3, LUECKE_R),
                      (B_SPRINGT, LUECKE_R), (B_SPRINGT + SPRUNG - 3, LUECKE_L)):
            spritzer(bild, f - t0, x)
        # Rückenflossen vorn: links und rechts je ein Kreis
        flosse(bild, f, 14, 8, -999, A_TAUCHT)
        flosse(bild, f, 14, 8, L_WIEDER, 999)
        flosse(bild, f, 48, 50, -999, B_TAUCHT)
        flosse(bild, f, 48, 50, R_WIEDER, 999)
        liste.append(bild)
    return liste
