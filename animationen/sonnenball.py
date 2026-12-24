"""Am Abend sinkt die rote Sonne immer tiefer, da fängt der Seehund sie mit der Nase auf, balanciert sie und stupst sie wieder hoch in den Himmel, und gleich ist es noch einmal hell. Dann gähnt sie, da setzt er sie sanft hinter dem Eis ab, und schon plumpst ihm der Mond auf die Nase."""
import math

from szene import szene
from _beiwerk import ausruf
from _buehne import scheibe, weich
from _form import mal
from _raffen import gerafft
from _setzkasten import herzchen
from _stell import mischen, zu

NAME = "sonnenball"
TITEL = "Der letzte Sonnenball"
MODELL = "Opus 5.6"

TAG, ABEND, NACHT = (70, 146, 226), (112, 62, 140), (16, 24, 90)
MEER, MEER_D, EIS, EIS_D = (50, 110, 210), (24, 44, 130), (240, 246, 255), (160, 196, 246)
SEEHUND = ["n............", "ggg..........", "mgkg.........", "mggg.........", ".gggg........", ".bggggg....f.", ".bbgggggg.ff.", "..bbggggggff.", ".ffb.gggg...."]
SF = {"g": (150, 170, 228), "k": (16, 14, 40), "n": (50, 40, 90), "m": (240, 244, 255), "b": (214, 224, 250), "f": (104, 122, 190)}
SX = 45                                                 # Mitte des Seehunds, die Nase sechs Spalten weiter links
NX = SX - 6
FAENGT1, STUPS1, FAENGT2, STUPS2, FAENGT3, TRAEGT, UNTER, MOND, SITZT, ENDE = 34, 52, 100, 116, 162, 178, 206, 206, 220, 254


def hinten(bild, f, leer):
    leer.rechteck(0, 0, 64, 11, NACHT)
    leer.rechteck(0, 11, 64, 5, MEER_D)


def flug(f, t0, t1):
    """Im Bogen von der Nase nach links in den Himmel, dort scheint sie eine Weile, dann kommt sie wieder herunter."""
    p = weich(f, t0, t0 + 16) - weich(f, t1 - 18, t1)
    return NX - 28 * p, 3 + 1 * p


def sonnenort(f):
    """Ort der Sonne; auf der Nase liegt ihre Mitte bei Zeile 3."""
    if f < FAENGT1:
        p = weich(f, 0, FAENGT1)
        return 11 + (NX - 11) * p, 4 - p
    if STUPS1 <= f < FAENGT2:
        return flug(f, STUPS1, FAENGT2)
    if STUPS2 <= f < FAENGT3:
        return flug(f, STUPS2, FAENGT3)
    if f < TRAEGT:
        return NX, 3
    p = weich(f, TRAEGT, UNTER)
    return NX - 24 * math.sin(min(1, p * 1.25) * math.pi / 2), 3 + 13 * p * p


def ballgesicht(b, x, y, farbe, zu_, gaehnt=False, blass=None):
    """Runder Ball mit Gesicht, 7 breit: Sonne oder (blass) Mond."""
    x, y = round(x), round(y)
    scheibe(b, x, y, 3.3, farbe)
    k = (130, 30, 60) if blass is None else (90, 80, 130)
    if zu_:
        b.rechteck(x - 2, y - 1, 2, 1, k)
        b.rechteck(x + 1, y - 1, 2, 1, k)
    else:
        b.rechteck(x - 1, y - 2, 1, 2, k)
        b.rechteck(x + 1, y - 2, 1, 2, k)
    if gaehnt:
        b.rechteck(x - 1, y + 1, 2, 2, k)
    else:
        b.setze(x - 2, y + 1, k)
        b.setze(x + 2, y + 1, k)
        b.rechteck(x - 1, y + 2, 3, 1, k)


def extra(bild, f, leer):
    x, y = sonnenort(f)
    # je höher die Sonne, desto heller der Himmel; ist sie weg, wird es Nacht
    if f < TRAEGT:
        # der Himmel folgt langsam: nach jedem Stups wird es Tag, vor dem Auffangen wieder Abend
        hell = 1 - weich(f, 4, FAENGT1)
        for t0, t1 in ((STUPS1, FAENGT2), (STUPS2, FAENGT3)):
            if t0 <= f < t1:
                hell = weich(f, t0, t0 + 18) * (1 - weich(f, t1 - 20, t1))
        hell = round(hell * 8) / 8
        himmel, meer = mischen(ABEND, TAG, hell), MEER
    else:
        p = round(weich(f, TRAEGT + 8, UNTER + 4) * 6) / 6
        himmel, meer = mischen(ABEND, NACHT, p), mischen(MEER, MEER_D, p)
    bild.rechteck(0, 0, 64, 11, himmel)
    if f >= UNTER:                                      # Sterne gehen auf
        for k, (sx, sy) in enumerate(((5, 3), (14, 7), (22, 2), (57, 6), (52, 1), (61, 2))):
            if f > UNTER + 3 * k:
                bild.setze(sx, sy, (230, 234, 255))
    wackelt = round(1.2 * math.sin(f * 0.45)) if FAENGT1 <= f < STUPS1 - 6 or FAENGT2 <= f < STUPS2 - 6 or FAENGT3 <= f < TRAEGT - 4 or f >= SITZT else 0
    muede = f >= STUPS2 + 28
    if y < 17 and f < UNTER + 2:
        farbe = (255, 210, 60) if x < NX - 14 and f < TRAEGT else (255, 176, 50) if x < NX - 4 and f < TRAEGT else (255, 130, 50)
        ballgesicht(bild, x + wackelt, y, farbe, muede or f % 46 < 4, gaehnt=FAENGT3 - 16 <= f < FAENGT3 + 12)
        if x < NX - 20 and f < TRAEGT:                  # am Tag strahlt sie
            for k in range(8):
                w = k * math.pi / 4 + 0.39
                bild.setze(x + 5.4 * math.cos(w), y + 5.4 * math.sin(w), (255, 236, 130))
    # Meer davor, darauf die Scholle
    bild.rechteck(0, 11, 64, 5, meer)
    for k in range(5):
        wx = (13 * k + f // 5) % 64
        bild.rechteck(wx, 12 + k % 2 * 2, 4, 1, mischen(meer, (255, 255, 255), 0.3))
    bild.rechteck(34, 14, 23, 1, EIS)
    bild.rechteck(35, 15, 21, 1, EIS_D)
    # der Seehund duckt sich vor dem Stups ein wenig
    duckt = 1 if STUPS1 - 5 <= f < STUPS1 or STUPS2 - 5 <= f < STUPS2 else 0
    froh = f >= SITZT + 6 or STUPS1 + 4 <= f < STUPS1 + 24 or STUPS2 + 4 <= f < STUPS2 + 20
    z = list(SEEHUND)
    if froh and (f // 9) % 2 or zu(f, 52, 20):
        z[2] = "mgfg........."
    if duckt:
        z = z[:4] + z[5:]
    mal(bild, SX + 0.5, 14, z, SF)
    if f >= MOND:                                       # der Mond plumpst herunter
        u = f - MOND
        my = min(3, -5 + 0.09 * u * u) if u < 11 else 3 + round(2 * abs(math.sin((u - 11) * 0.5)) * max(0, 1 - (u - 11) / 8))
        ballgesicht(bild, NX + wackelt, my, (250, 244, 206), f % 50 < 4, blass=True)
    if MOND + 6 <= f < SITZT + 12:
        ausruf(bild, NX - 8, 5, (255, 230, 90))
    if f >= SITZT + 14:
        herzchen(bild, 50, 2 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 185)
