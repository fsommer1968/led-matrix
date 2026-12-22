"""Das Kind lässt im Winterwind seinen Papierdrachen steigen, da reißt eine Böe es mit in die Luft. Als sich alles gedreht hat, steht der Drache unten im Schnee, hält die Schnur und lässt lachend das Kind steigen."""
import math

from szene import eff, szene
from _buehne import draussen, huepft, weich
from _figurinen import KIND, KINDF as KINDF_BLAU
from _form import mal, strich
from _raffen import gerafft
from _stell import zu

NAME = "drachentausch"
TITEL = "Der Drache lässt das Kind steigen"
MODELL = "Opus 5.6"

HIMMEL, WIND, SCHNUR = (70, 130, 220), (200, 226, 255), (255, 250, 225)
DRACHE = ["....r....", "...rry...", "..rrryy..", ".rkrrkyy.", "rrkrrkyyy", ".gggwbbb.", "..ggwbb..", "...ggb...", "....g...."]
DF = {"r": (240, 50, 70), "y": (255, 210, 60), "g": (60, 200, 110), "b": (70, 110, 245), "k": (24, 16, 44), "w": (255, 255, 255)}
KINDF = {**KINDF_BLAU, "b": (255, 190, 50)}              # gelbe Jacke: hebt sich vom Himmel ab
SCHWEIF = ((240, 50, 70), (255, 210, 60), (255, 255, 255))
FLATTERT = [["...w...", "..rrrr.", ".rrrrrr", "h.hkhkh", ".bhhhhb", "..bbbb.", ".bbbb..", "dd..d.."], ["...w...", "..rrrr.", ".rrrrrr", "..hkhkh", "hbhhhhb", "..bbbb.", ".bbbb..", "d..dd.."]]
LAUF, BOEE, UNTEN, ENDE = 34, 72, 136, 254


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL)
    for b in (bild, leer):
        b.rechteck(20, 13, 26, 1, (225, 232, 250))


def drache(bild, x, y, f, froh=False):
    z = list(DRACHE)
    if froh:                                            # lachende Augen
        z[4] = "rrrrrryyy"
    if zu(f, 48, 12):
        z[3] = ".rrrryyy."
    mal(bild, x, y, z, DF)
    if froh:
        bild.rechteck(round(x) - 1, round(y) - 2, 3, 1, (120, 20, 50))


def kind(bild, x, y, f, froh=False, geht=False):
    z = list(KIND)
    if froh and (f // 10) % 2 or zu(f, 52, 10):
        z[3] = z[3].replace("k", "h")
    if geht and (f // 4) % 2:
        z[-1] = z[-1][1:] + "."
    mal(bild, x, y, z, KINDF)


def schnur(bild, x0, y0, x1, y1, haengt):
    n = 24
    punkte = [(x0 + (x1 - x0) * k / n, y0 + (y1 - y0) * k / n + haengt * 4 * k / n * (1 - k / n)) for k in range(n + 1)]
    strich(bild, punkte, SCHNUR)


def schweif(bild, x, y, f, dx, dy):
    """Bunte Schleifen am Ende des Drachens."""
    for k in range(3):
        sx = x + dx * (k + 1) + (math.sin(f * 0.35 + k) if dy else 0)
        sy = y + dy * (k + 1) + (0 if dy else math.sin(f * 0.35 + k))
        if sy < 14:
            bild.rechteck(round(sx) - 1, round(sy), 2, 1, SCHWEIF[k])


def extra(bild, f, leer):
    boee = BOEE - 14 <= f < UNTEN
    # der Wind
    takt = 14 if boee else 30
    for k in range(3 if boee else 2):
        u = (f + k * 11) % takt
        wx = -10 + 80 * u / takt
        wy = (3, 11, 7)[k]
        if boee or 6 < f:
            bild.rechteck(round(wx), wy, 9 if boee else 5, 1, WIND)
    if f < BOEE:                                        # wie es sein soll
        kx = -5 + 19 * weich(f, 0, LAUF)
        zieht = 3 * weich(f, BOEE - 14, BOEE)
        dx, dy = kx + 26 + 3 * math.sin(f * 0.1), 10 + 0.9 * math.sin(f * 0.17)
        schweif(bild, dx - 1, dy, f, -1.2, 1.3)
        schnur(bild, kx + 3 + zieht, 10, dx, dy - 3, 0.8)
        drache(bild, dx, dy, f)
        kind(bild, kx + zieht, 13 - (1 if f > BOEE - 10 and (f // 2) % 2 else 0), f, geht=f < LAUF, froh=f > LAUF)
        return
    if f < UNTEN:                                       # die Böe wirbelt beide umeinander
        p = weich(f, BOEE, UNTEN)
        w = math.pi * 3 * p
        cx, cy = 31, 8
        kx, ky = cx - 14 * math.cos(w), cy + 3.5 - 4.5 * math.sin(w) * (1 if p < 1 else 0)
        dx, dy = cx + 14 * math.cos(w), cy + 2.5 + 3.5 * math.sin(w)
        ky, dy = ky + 1.5 - 5 * p, dy + 2 * p
        ky, dy = min(13, max(7, ky)), min(13, max(8, dy))
        # am Ende: Drache links unten, Kind rechts oben
        schweif(bild, dx, dy, f, 0, 1.2)
        schnur(bild, kx, ky - 4, dx, dy - 4, 0)
        drache(bild, dx, dy, f)
        kind(bild, kx, ky, f)
        return
    # vertauscht: Der Drache steht im Schnee, das Kind flattert am Himmel
    dx, dy = 17, 12 - huepft(f, 1, 9)
    kx, ky = 45 + 3 * math.sin(f * 0.1), 8 + 1.2 * math.sin(f * 0.17)
    schweif(bild, kx - 3, ky, f, -1.6, 1.4)
    schnur(bild, dx + 5, dy - 3, kx - 1, ky - 2, 1.2)
    bild.rechteck(dx - 2, dy + 1, 1, 13 - dy, (255, 210, 60))    # zwei Beine aus Schnur
    bild.rechteck(dx + 2, dy + 1, 1, 13 - dy, (255, 210, 60))
    bild.rechteck(dx + 4, dy - 3, 2, 1, (70, 110, 245))
    drache(bild, dx, dy, f, froh=True)
    z = FLATTERT[(f // 4) % 2]
    if (f // 12) % 3 == 0:
        z = [r.replace("k", "h") for r in z]
    mal(bild, kx, ky, z, KINDF)


bilder = gerafft(szene("kammer", [], [eff("ausruf", BOEE - 12, 12, 8, 0), eff("frage", UNTEN + 4, 16, 32, 0), eff("herz", UNTEN + 40, 24, 30, 4), eff("herz", UNTEN + 72, 24, 30, 4)], ende=ENDE, hinten=hinten, extra=extra), 230)
