"""Am Christbaum hängt eine große rote Kugel, und der Blick fliegt hinein. Da steht darin wieder ein Christbaum, und daneben wieder die Maus, und auch an diesem Baum hängt eine Kugel, und darin steht wieder einer. So geht es immer weiter hinein, von der roten Kugel in die rosa und in die blaue, und am Ende ist man wieder beim ersten Baum."""
import math

from basis import Bild

NAME = "kugel_ohne_ende"
TITEL = "Die Kugel in der Kugel"
MODELL = "Opus 5.6"

ANZAHL, STUFE = 210, 70                                 # Bilder der ganzen Runde und je Kugel
MX, MY = 31.5, 7.5                                      # die Mitte der Kugel ist die Mitte des Bildes
R = 3.7                                                 # Halbmesser der Kugel am Baum
K = 11.6                                                # so viel größer wird die Welt, bis die Kugel das Bild füllt
# je Welt: Himmel, Kugelfarbe, Halstuch; der Himmel in der Kugel hat die Farbe der Kugel
WELT = (((14, 26, 104), (235, 40, 60), (255, 214, 60)), ((150, 16, 50), (255, 90, 190), (90, 220, 255)), ((130, 24, 116), (60, 130, 255), (255, 150, 50)))
GRUEN, GRUEND, SCHNEE, STAMM = (0, 158, 74), (0, 116, 62), (238, 242, 255), (196, 120, 70)
LICHTER = ((-4.5, 5.2, (255, 214, 60)), (-7.5, 9.6, (90, 200, 255)), (6.6, 8.4, (255, 214, 60)), (-6, 12.4, (255, 130, 210)), (9, 12.2, (255, 100, 90)), (4, 4.2, (255, 150, 230)), (3, 12.6, (255, 214, 60)))
MAUS = [".aa...", ".bbbb.", ".bbkba", ".ssss.", "abbb.."]
MF = {"a": (255, 130, 165), "b": (206, 210, 232), "k": (18, 12, 34)}


def farbe_in(welt, x, y, hop, korn):
    """Farbe des Punkts (x, y) in dieser Welt; None heißt: er liegt in der Kugel. korn = Breite eines Bildpunkts in dieser Welt."""
    himmel, kugel, schal = WELT[welt]
    dx, dy = x - MX, y - MY
    d = math.hypot(dx, dy)
    if d <= R:
        if d > R - 0.75:
            return kugel if not (dx < 0 and dy < 0) else tuple(min(255, c + 90) for c in kugel)
        return None
    if abs(dx) <= 1 and -R - 1 <= dy <= -R + 0.2:
        return (255, 214, 110)
    # die Maus sitzt rechts neben dem Baum und schaut zur Kugel
    u, v = math.floor(x + 0.5) - 47, math.floor(y + 0.5) - (9 - hop)
    if 0 <= u < 6 and 0 <= v < 5:
        c = MAUS[v][5 - u]
        if c != ".":
            return schal if c == "s" else MF[c]
    if y >= 13.5:
        return SCHNEE if y < 13.5 + max(1, korn) else (150, 168, 226)  # die Schneekante ist immer mindestens einen Bildpunkt dick
    if abs(dx) + abs(y - 0.6) * 1.1 <= 1.5:             # der Stern auf der Spitze
        return (255, 224, 90)
    for lx, ly, c in LICHTER:
        if abs(dx - lx) <= 0.55 and abs(y - ly) <= 0.55:
            return c
    for oben, unten, a, b in ((1.4, 5.2, 0.6, 5.4), (4.6, 9.2, 2.6, 8.6), (8.6, 12.7, 4.6, 11.6)):
        if oben <= y <= unten and abs(dx) <= a + (b - a) * (y - oben) / (unten - oben):
            return GRUEND if y > unten - 0.8 and abs(dx) < b - 2 and unten < 12 else GRUEN
    if y > 12 and abs(dx) <= 1.5:
        return STAMM
    return himmel


def bilder():
    liste = []
    for f in range(ANZAHL):
        welt, u = f // STUFE, (f % STUFE) / STUFE
        # beim Baum bleibt der Blick kurz stehen, dann fliegt er hinein
        p = 0 if u < 0.3 else ((u - 0.3) / 0.7) ** 2 * (3 - 2 * (u - 0.3) / 0.7)
        s = K ** p
        b = Bild()
        for py in range(16):
            for px in range(64):
                x, y, w, c = MX + (px - MX) / s, MY + (py - MY) / s, welt, None
                for tiefe in range(3):
                    hop = 1 if (f // 5) % 2 and f % STUFE < 18 and tiefe == 0 else 0
                    c = farbe_in(w, x, y, hop, K ** tiefe / s)
                    if c is not None:
                        break
                    x, y, w = MX + (x - MX) * K, MY + (y - MY) * K, (w + 1) % 3
                b.px[py][px] = c or WELT[w][0]
        liste.append(b)
    return liste
