"""Figuren und Kniffe der siebzigsten Welle in hellen Farben: Christbaum mit Gesicht in jeder Größe, dicke Kerze ohne Gesicht, Zipfelmützen in zwei Größen, Knochen, Rodelschlitten, Stube, deren Licht sich ändert, Seil, größere Maus mit rosa statt schwarzem Mund, Splitter ohne dunklen Rest, lachende Sonne und Maulwurf mit Lampe."""
import math

from _form import STUFEN, mal, strich
from _stell import zu

DUNKEL, WEISS, GOLD = (30, 14, 36), (255, 255, 255), (255, 214, 60)
GRUEN, GRUEN_H, STAMM = (0, 140, 66), (40, 190, 96), (190, 116, 76)
KUGELN = ((255, 80, 90), (255, 214, 60), (90, 190, 255), (255, 130, 220), (255, 150, 60))


def stube(b, leer, wand, wand_leer=None, boden=(150, 84, 60), boden_d=(96, 52, 48)):
    """Glatte Wand und Dielenboden; wand_leer = Farbe für Anfang und Schluss, wenn sich das Licht im Zimmer ändert."""
    for e, c in ((b, wand), (leer, wand_leer or wand)):
        e.rechteck(0, 0, 64, 14, c)
        e.rechteck(0, 14, 64, 1, boden)
        e.rechteck(0, 15, 64, 1, boden_d)


def gesichtsbaum(b, x, oben, unten, f, augen="auf", mund="froh", blick=0, licht=False, ab=0, takt=14):
    """Christbaum mit Gesicht, Spitze (x, oben), unterste Zweige auf unten; augen: auf, zu, ohne; mund: froh, traurig, o; ab = Zeilen, um die das Gesicht tiefer sitzt; takt = wie gemächlich die Lämpchen blinken."""
    x, oben, unten = round(x), round(oben), round(unten)
    n = unten - oben + 1
    for k in range(n):
        halb = STUFEN[min(len(STUFEN) - 1, k)]
        b.rechteck(x - halb, oben + k, 2 * halb + 1, 1, GRUEN)
        if k and halb > STUFEN[min(len(STUFEN) - 1, k + 1)] or k == n - 1:
            b.setze(x - halb, oben + k, GRUEN_H)
            b.setze(x + halb, oben + k, GRUEN_H)
    b.rechteck(x - 1, unten + 1, 3, 1, STAMM)
    if licht:
        orte = [(dx, k) for k in range(3, n) for dx in range(-8, 9) if (dx * 2 + k * 5) % 9 == 0 and abs(dx) < STUFEN[min(len(STUFEN) - 1, k)]]
        for i, (dx, k) in enumerate(orte):
            if not (abs(dx) <= 3 and 5 + ab <= k <= 9 + ab):    # das Gesicht bleibt frei
                b.setze(x + dx, oben + k, KUGELN[i % 5] if (f // takt + i) % 4 else WEISS)
    if augen == "ohne":
        return
    y = oben + 6 + ab
    for s in (-1, 1):
        if augen == "zu" or zu(f, 58, 22):
            b.rechteck(x + 2 * s - (s < 0), y + 1, 2, 1, (4, 60, 40))
        else:
            b.rechteck(x + 2 * s - (s < 0), y, 2, 2, WEISS)
            b.rechteck(x + 2 * s - (s < 0) + (1 if blick > 0 or blick == 0 and s < 0 else 0), y, 1, 2, DUNKEL)
    if mund == "froh":
        b.setze(x - 2, y + 2 + 1, (255, 120, 130))
        b.setze(x + 2, y + 3, (255, 120, 130))
        b.rechteck(x - 1, y + 4, 3, 1, (255, 120, 130))
    elif mund == "traurig":
        b.rechteck(x - 1, y + 3, 3, 1, (255, 120, 130))
        b.setze(x - 2, y + 4, (255, 120, 130))
        b.setze(x + 2, y + 4, (255, 120, 130))
    else:
        b.rechteck(x - 1, y + 3, 2, 2, (120, 20, 50))


def dochtkerze(b, x, y, hoch, an, f, farbe=(240, 56, 70), k=0):
    """Kerze ohne Gesicht, 3 breit; Fuß auf y; brennt sie, steht eine 3 breite Flamme darüber."""
    x, y = round(x), round(y)
    b.rechteck(x - 1, y - hoch + 1, 3, hoch, farbe if an else tuple(v * 3 // 5 for v in farbe))
    if an:
        b.rechteck(x - 1, y - hoch - 1, 3, 2, (255, 140, 40))
        b.setze(x, y - hoch, (255, 246, 190))
        b.setze(x, y - hoch - 1, (255, 226, 90))
        b.setze(x + ((f // 5 + k) % 3 - 1) * ((f // 5 + k) % 2), y - hoch - 2, (255, 170, 50))
    else:
        b.setze(x, y - hoch, (120, 110, 140))


KNOCHEN = ["ww...ww", "wwwwwww", "ww...ww"]


def knochen(b, x, y):
    """Weißer Knochen, 7 breit und 3 hoch, Mitte (x, y)."""
    mal(b, x + 0.5, y + 1, KNOCHEN, {"w": (250, 244, 226)})


ZIPFEL = [".......ww.", ".......ww.", "...rrrrr..", "..rrrrrr..", ".rrrrrrrr.", "wwwwwwwwww"]
ZIPFELCHEN = ["..w", "rr.", "www"]


def zipfelmuetze(b, x, y, links=False):
    """Große rote Zipfelmütze, 10 breit und 6 hoch, Mitte bei x, unterste Zeile y."""
    mal(b, x, y, ZIPFEL, {"r": (240, 40, 60), "w": WEISS}, links)


def zipfelchen(b, x, y, links=False):
    """Winzige rote Zipfelmütze, 3 breit und 3 hoch."""
    mal(b, x + 0.5, y, ZIPFELCHEN, {"r": (240, 40, 60), "w": WEISS}, links)


def rodel(b, x, y, breit, farbe=(236, 60, 72)):
    """Rodelschlitten von der Seite, fährt nach rechts: Sitz, zwei Streben und Kufe mit Schnabel; Mitte bei x, Kufe auf y."""
    x0, y = round(x) - breit // 2, round(y)
    b.rechteck(x0, y - 2, breit, 1, farbe)
    b.setze(x0 + 1, y - 1, (255, 190, 90))
    b.setze(x0 + breit - 2, y - 1, (255, 190, 90))
    b.rechteck(x0, y, breit + 1, 1, (255, 190, 90))
    b.setze(x0 + breit + 1, y - 1, (255, 190, 90))


def seil(b, x0, y0, x1, y1, durch=0.0, farbe=(236, 220, 190)):
    """Seil, das in der Mitte um durch Zeilen durchhängt."""
    n = 8
    punkte = [(x0 + (x1 - x0) * k / n, y0 + (y1 - y0) * k / n + 4 * durch * (k / n) * (1 - k / n)) for k in range(n + 1)]
    strich(b, punkte, farbe)


def runde(b, x, y, r, farbe, mitte=None, r2=0):
    """Gefüllte Scheibe, wahlweise mit andersfarbiger Mitte."""
    for py in range(math.floor(y - r - 1), math.ceil(y + r + 2)):
        for px in range(math.floor(x - r - 1), math.ceil(x + r + 2)):
            d = math.hypot(px - x, py - y)
            if d <= r + 0.2:
                b.setze(px, py, mitte if mitte and d <= r2 + 0.2 else farbe)


def rosamaus(b, x, y, f, mund="zu", zu_=False):
    """Größere Maus von vorn wie in _stoeberkiste, 9 breit und 8 hoch, aber mit rotem Mund (ein schwarzer wirkt wie ein Bart); mund: zu, froh, o."""
    z = [".aa...aa.", ".aabbbaa.", "..bbbbb..", ".bkbbbkb.", ".bbbabbb.", ".bbbbbbb.", "..bbbbb..", "..bb.bb.."]
    if zu_ or zu(f, 46, 14):
        z[3] = ".bbbbbbb."
    if mund == "froh":
        z[5], z[6] = ".brbbbrb.", "..brrrb.."
    elif mund == "o":
        z[5] = ".bbbrbbb."
    mal(b, x + 0.5, y, z, {"a": (255, 120, 160), "b": (206, 210, 232), "k": (18, 12, 34), "r": (214, 40, 90), "z": (255, 120, 150)})


def splitter(b, f, t, x, y, farbe, r=6, dauer=10):
    """Etwas zerspringt bei Bild t: acht Funken fliegen auseinander und gehen aus, ohne dunkel zu werden."""
    u = f - t
    if 0 <= u < dauer:
        q = 1 + (r - 1) * u / (dauer - 1)
        for k in range(8):
            if u < dauer * 0.7 or k % 2:
                w = k * math.pi / 4 + 0.3
                b.setze(x + q * math.cos(w), y + q * math.sin(w), farbe)


def lachsonne(b, x, y, f):
    """Runde Sonne, 7 breit, mit lachendem Mund und acht kurzen Strahlen, Mitte bei (x, y)."""
    x, y = round(x), round(y)
    for k in range(8):
        r = 5 + (f // 10 + k) % 2 * 0.8
        b.setze(x + r * math.cos(k * math.pi / 4), y + r * math.sin(k * math.pi / 4), (255, 180, 40))
    runde(b, x, y, 3.2, (255, 214, 50))
    for s in (-1, 1):
        b.setze(x + s, y - 1, (120, 50, 20))
        b.setze(x + 2 * s, y + 1, (226, 70, 60))
    b.rechteck(x - 1, y + 2, 3, 1, (226, 70, 60))


GRABEN = ["..yyy..", ".yyWyy.", "mmmmmmm", "mkmmmkm", "mmmpmmm", ".mhhhm.", "pp.m.pp"]


def lampenmaulwurf(b, x, y, f, graebt=False, zu_=False):
    """Maulwurf mit gelbem Helm und Lampe, rosa Nase und Schaufelpfoten, 7 breit und 7 hoch."""
    z = list(GRABEN)
    if zu_ or zu(f, 48, 12):
        z[3] = "mmmmmmm"
    if graebt and (f // 3) % 2:
        z[4], z[5], z[6] = "pmmpmmp", "pmhhhmp", "..m.m.."
    mal(b, x + 0.5, y, z, {"m": (136, 126, 214), "h": (190, 182, 244), "y": (255, 200, 40), "W": WEISS, "k": (20, 12, 40), "p": (255, 140, 170)})
