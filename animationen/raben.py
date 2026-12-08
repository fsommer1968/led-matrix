"""Raben: Im Schnee liegt eine Nuss. Zwei Raben hüpfen von links und rechts heran, picken beide
danach, krächzen sich an, zerren die Nuss hin und her und springen flatternd gegeneinander an.
Während sie zetern, stößt ein dritter Rabe von oben herab, schnappt die Nuss und steigt mit ihr
davon. Die beiden ducken sich, schauen ihm nach, lassen die Köpfe hängen und hüpfen fort. Der Dieb
fliegt noch einmal über die Lichtung, krächzt – und verliert die Nuss: Sie fällt zurück in den
Schnee, die Runde beginnt von vorn – 255 Bilder.

Sparsam gezeichnet: Die Raben sind schwarze Schattenrisse (LEDs aus) vor einem gedämpft blauen
Dämmerhimmel in zwei Flächen, nur Auge und Nuss leuchten. Himmel und Schnee sind in allen Spalten
gleich, zwei gleiche Tannen am Rand, der Mond in der Mitte (vor ihm zieht der Dieb vorbei), drei
feste Sterne, kein Schneefall.
"""
import math

from basis import B, Bild, dimmen

NAME = "raben"
TITEL = "Raben streiten um die Nuss"
MODELL = "Fable xhigh"

HIMMEL_OBEN = (8, 24, 84)                      # Zeilen 0–6
HIMMEL_UNTEN = (22, 50, 122)                   # Zeilen 7–11, heller zum Horizont
KANTE = (215, 225, 250)                        # Schneekante, Zeile 12
SCHNEE = (95, 108, 160)                        # darunter gedämpft
MOND = (240, 230, 170)
TANNE = (0, 95, 35)
RABE = (0, 0, 0)
AUGE = (255, 220, 90)
NUSS = (150, 66, 0)
NUSS_HELL = (235, 150, 40)
STAUB = (255, 255, 255)
STERN = (150, 160, 200)
STERNE = [(13, 1), (45, 3), (22, 5)]
# Federn, die beim Gezeter fliegen: Beginn, x, y; sinken pendelnd in 20 Bildern bis auf den Schnee
FEDERN = [(98, 27, 4), (109, 36, 3), (120, 26, 3)]

BODEN = 12                                     # erste Schneezeile; die Raben stehen darauf
NUSS_X, NUSS_Y = 30, 9                         # linke obere Ecke der liegenden Nuss (4 × 3)
FARBEN = {"#": RABE, "o": AUGE}
NUSS_BILD = [".nn.", "hnnn", "nnnn"]
NUSS_FARBEN = {"n": NUSS, "h": NUSS_HELL}

# Raben am Boden, Blick nach rechts, 12 breit und 11 hoch (unterste Zeile = Füße auf dem Schnee)
STEHT = ["............", "............", ".......###..", "......##o###", "......#####.", ".....#####..",
         "...#######..", "..#######...", ".#######....", "###.#..#....", "....##.##..."]
LUFT = STEHT[:10] + ["............"]                                 # im Hupf: Füße angezogen
FLATTERT = ["..##........", "..###.......", "...###.###..", "...#####o###", "....#######.", "....######..",
            "...#######..", "..#######...", ".#######....", "###.#..#....", "....#..#...."]
KRAECHZT = ["............", "............", "............", ".......#####", "......##o#..", "......######",
            "...#######..", "..#######...", ".#######....", "###.#..#....", "....##.##..."]
BUECKT = ["............", "............", "............", "............", "##..........", ".###........",
          "..######....", "..########..", "...######o#.", "...#..#.####", "...##.##..#."]
BUECKT_FLUEGEL = ["............", "............", ".....##.....", "....###.....", "##..###.....", ".######.....",
                  "..######....", "..########..", "...######o#.", "...#..#.####", "...##.##..#."]
SCHAUT = ["............", "..........##", ".......####.", "......##o#..", "......####..", ".....#####..",
          "...#######..", "..#######...", ".#######....", "###.#..#....", "....##.##..."]
HAENGT = ["............", "............", "............", "............", ".....####...", "....#######.",
          "...#####o##.", "..#######.##", ".#######...#", "###.#..#....", "....##.##..."]

# Rabe im Flug, Blick nach rechts, 13 breit; Schnabelspitze in Spalte 12, Zeile 4
FLUG_AUF = ["...###.......", "...####......", "....####.....", "##..#####.##.", ".#########o##", "..#########.."]
FLUG_MITTE = [".............", ".............", "..#####......", "##.######.##.", ".#########o##", "..#########.."]
FLUG_AB = [".............", ".............", ".............", "##........##.", ".#########o##", "..#########..",
           "...######....", "...####......", "...###......."]
FLUG_RUF = [".............", ".............", "..#####......", "##.######.###", ".#########o..", "..###########"]
FLUG = [FLUG_AUF, FLUG_MITTE, FLUG_AB, FLUG_MITTE]
# Sturzflug schräg nach rechts unten, 9 breit; Schnabelspitze in Spalte 8, Zeile 7
STURZFLUG = ["##...##..", ".##.###..", "..#####..", "...#####.", "....##o#.", ".....####", "......###", "........#"]

STURZ, GRIFF, WEG = 128, 138, 153              # der Dieb stößt herab, greift, ist fort
UEBER, LOS, LIEGT = 214, 226, 238              # Überflug, Nuss fällt, liegt wieder


def huepft(t, von, nach, spruenge, takt=7, hoch=2):
    """Hüpfen in gleichen Sätzen: x und Hebung im Bild t (letztes Bild jedes Satzes am Boden)."""
    k, i = divmod(t, takt)
    p = (i + 1) / takt
    return round(von + (nach - von) * (k + p) / spruenge), round(hoch * math.sin(math.pi * p))


def zerren(f):
    """Ausschlag beim Tauziehen um die Nuss (Bilder 70–95) und ob gerade der linke Rabe zieht."""
    w = 2 * math.pi * (f - 70) / 13
    return round(2.6 * math.sin(w)), math.cos(w) < 0


def rabe(f, zweiter):
    """Streithahn im Bild f: (Zeilen, x0, Hebung, umgedreht) in den Koordinaten des linken Raben
    (der rechte wird gespiegelt gezeichnet und ist stets etwas später dran) oder None."""
    v = 4 if zweiter else 0
    if f < v:
        return None
    if f < 28 + v:                                                   # heranhüpfen
        x, heb = huepft(f - v, -12, 16, 4)
        return (LUFT if heb else STEHT), x, heb, False
    if f < 36 + v:
        return STEHT, 16, 0, False
    if f < 44 + v:                                                   # nach der Nuss picken
        return BUECKT, 18, 0, False
    if f < 50:
        return STEHT, 16, 0, False
    if f < 66:                                                       # erst krächzt der linke, dann der rechte
        if (f < 58) != zweiter:
            return (STEHT if (f - 50) % 4 == 3 else KRAECHZT), 16, 0, False
        return STEHT, 15, 0, False
    if f < 70:
        return BUECKT, 18, 0, False
    if f < 96:                                                       # beide zerren an der Nuss
        aus, links_zieht = zerren(f)
        zieht = links_zieht != zweiter
        return (BUECKT_FLUEGEL if zieht and f % 4 < 2 else BUECKT), 18 + (-aus if zweiter else aus), 0, False
    if f < 100:
        return STEHT, 14, 0, False
    if f < 131:                                                      # flatternd gegeneinander anspringen
        x = 14
        for start in ((105, 116) if zweiter else (100, 111, 122)):
            if f >= start + 8:
                x -= 2
            elif f >= start:
                i = f - start
                heb = (1, 2, 3, 3, 3, 2, 1, 0)[i]
                pose = STEHT if heb == 0 else (FLATTERT if i % 4 < 2 else LUFT)
                return pose, x - (i + 1) // 4, heb, False
        return (KRAECHZT if f % 4 < 3 else STEHT), x, 0, False
    if zweiter:                                                      # ducken sich vor dem Dieb, schauen ihm nach
        if f < 140:
            return HAENGT, 6, 0, False
        if f < 143:
            return STEHT, 6, 0, False
    elif f < 150:                                                    # über den linken fliegt er hinweg
        return HAENGT, 6, 0, False
    if f < 168:
        return SCHAUT, 6, 0, not zweiter                             # beide blicken nach links oben
    if f < 174:
        return STEHT, 6, 0, False
    v //= 2
    if f < 186 + v:                                                  # lassen die Köpfe hängen
        return HAENGT, 6, 0, False
    if f < 190 + v:
        return HAENGT, 6, 0, True
    if f < 211 + v:                                                  # hüpfen fort
        x, heb = huepft(f - 190 - v, 6, -12, 3)
        return (LUFT if heb else STEHT), x, heb, True
    return None


def dieb(f):
    """Der dritte Rabe: (Zeilen, x0, y0, gespiegelt, Ecke der Nuss im Schnabel oder None) oder None."""
    if STURZ <= f < GRIFF:                                           # steil von rechts oben herab
        d = (GRIFF - f) * 1.4
        return STURZFLUG, round(33 + d), round(9 - d) - 7, True, None
    if GRIFF <= f < WEG:                                             # greift und zieht nach links oben ab
        t = f - GRIFF
        bx, by = 33 - 2 * t, round(9 - 1.1 * max(0, t - 1))
        return (FLUG_AUF if t < 2 else FLUG[(f // 2) % 4]), bx, by - 4, True, (bx - 3, by)
    if f >= UEBER:                                                   # Überflug von links nach rechts
        x0 = -14 + 2 * (f - UEBER)
        zeilen = FLUG_RUF if LOS <= f < LOS + 8 else FLUG[(f // 2) % 4]
        return zeilen, x0, 0, False, ((x0 + 12, 4) if f < LOS else None)
    return None


def nuss_ort(f):
    """Ecke der Nuss, solange sie nicht im Schnabel des Diebs ist; None, wenn sie fort ist."""
    if 70 <= f < 96:
        return NUSS_X + zerren(f)[0], NUSS_Y
    if f < GRIFF or f >= LIEGT:
        return NUSS_X, NUSS_Y
    if LOS <= f < LIEGT:                                             # fällt im Bogen in den Schnee
        s = (f - LOS) / (LIEGT - LOS)
        return round(22 + 8 * (1 - (1 - s) ** 2)), round(4 + 5 * s * s)
    return None


def tanne(bild, x):
    """Schlanke Tanne am Rand, fünf Spalten, Schneehaube und Schnee auf zwei Ästen."""
    for k in range(8):
        halb = min(2, (k + 1) // 3)
        bild.rechteck(x - halb, BODEN - 8 + k, 2 * halb + 1, 1, TANNE)
    bild.setze(x, BODEN - 9, KANTE)
    bild.setze(x - 1, BODEN - 6, KANTE)
    bild.setze(x + 2, BODEN - 3, KANTE)


def nuss(bild, ort):
    bild.figur(ort[0], ort[1], NUSS_BILD, NUSS_FARBEN)


def bilder():
    liste = []
    for f in range(255):
        bild = Bild(HIMMEL_OBEN)
        bild.rechteck(0, 7, B, BODEN - 7, HIMMEL_UNTEN)
        for x, y in STERNE:
            bild.setze(x, y, STERN)
        bild.kreis(31.5, 2.5, 2.6, MOND)
        tanne(bild, 2)
        tanne(bild, 61)
        bild.rechteck(0, BODEN, B, 1, KANTE)
        bild.rechteck(0, BODEN + 1, B, 3, SCHNEE)
        ort = nuss_ort(f)
        if ort:
            nuss(bild, ort)
        for zweiter in (False, True):                                # die beiden Streithähne
            r = rabe(f, zweiter)
            if r:
                zeilen, x0, heb, um = r
                bild.figur(52 - x0 if zweiter else x0, BODEN - 11 - heb, zeilen, FARBEN, spiegeln=um != zweiter)
        d = dieb(f)
        if d:
            zeilen, x0, y0, spiegeln, beute = d
            bild.figur(x0, y0, zeilen, FARBEN, spiegeln=spiegeln)
            if beute:
                nuss(bild, beute)
        for start, x, y in FEDERN:
            t = f - start
            if 0 <= t < 20:
                bild.setze(x + (1 if (t // 4) % 2 else 0), y + t * (BODEN - 1 - y) / 19, RABE)
        for start in (GRIFF, LIEGT):                                 # Schnee stäubt beim Griff und beim Aufprall
            t = f - start
            if 0 <= t < 4:
                for seite in (-1, 1):
                    bild.setze(NUSS_X + (4 + t if seite > 0 else -1 - t), BODEN - 1 - t, dimmen(STAUB, 1 - t * 0.2))
        liste.append(bild)
    return liste
