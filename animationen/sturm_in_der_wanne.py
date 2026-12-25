"""Ein kleines Segelboot mit der Maus an Bord tanzt auf hohen Wellen, und es wird immer wilder. Da geht der Blick zurück, immer weiter und weiter, und das Meer ist eine Badewanne, und die Wellen macht der große Bär, der darin sitzt und planscht. Vor dem Fenster schneit es, und drinnen ist es herrlich warm."""
import math

from szene import szene
from _form import mal
from _krimskrams import wegpunkt
from _raffen import gerafft
from _schatulle import sparblende
from _setzkasten import herzchen
from _wunderkiste import spritzer

NAME = "sturm_in_der_wanne"
TITEL = "Der Sturm auf dem Meer"
MODELL = "Opus 5.6"

WAND, WASSER, SCHAUM = (112, 150, 214), (24, 92, 200), (232, 244, 255)
WANNE, WANNE_D, BODEN = (246, 236, 240), (206, 190, 214), (150, 84, 60)
NACHT, RAHMEN = (20, 30, 100), (255, 206, 130)
#      Boot mit der Maus von nahem, 17 breit und 13 hoch
GROSS = ["........h........", ".......wh........", "......wwh........", ".....wwwh........", "....wwwwh.aa.aa..", "...wwwwwh.aabba..", "..wwwwwwh..bbkbn.", ".rrrrrrrh..bbbbb.", "........h..ssss..", "oooooooohoooooooo", ".ooooooooooooooo.", "..oooooooooooooo.", "...ooooooooooo..."]
KLEIN = ["..h....", ".wh.a..", "wwh.bk.", "rrh.bbn", "ooooooo", ".ooooo."]
BF = {"h": (120, 70, 50), "w": (255, 255, 255), "r": (255, 90, 110), "o": (206, 112, 56), "a": (255, 120, 160), "b": (206, 210, 232), "k": (18, 12, 34), "n": (255, 120, 160), "s": (255, 214, 60)}
ZOOM = 2.7
BOOT, BAER = 20, 40                                     # wo sie in der Wanne sind
WILD, ZURUECK, DA, FROH, ENDE = 60, 112, 160, 178, 268
FLOCKEN = ((56, 0), (59, 5), (57, 9), (60, 12))


def welle(x, f):
    """Oberkante des Wassers in Spalte x."""
    stark = 0.45 + 0.75 * wegpunkt(f, ((10, 0), (WILD + 30, 1))) - 0.55 * wegpunkt(f, ((DA, 0), (FROH + 10, 1)))
    return 7.6 - stark * math.sin(x * 0.42 + f * 0.24)


def farbe(x, y, f):
    """Farbe des Badezimmers am Ort (x, y)."""
    if 7 <= x < 49 and y < 9.0 and y >= welle(x, f):
        return SCHAUM if y < welle(x, f) + 0.45 else WASSER
    if 5 <= x < 51 and 9.0 <= y < 13.5:                 # die Wanne
        if y < 10:
            return WANNE
        rand = 1.2 + (y - 10) * 0.9
        return (WANNE_D if y > 12.4 else WANNE) if 5 + rand <= x < 51 - rand else WAND
    if y >= 14:
        return BODEN
    if 13.5 <= y < 14 and (10 <= x < 13 or 43 <= x < 46):
        return (255, 206, 60)
    return WAND


def extra(bild, f, leer):
    p = wegpunkt(f, ((ZURUECK, 0), (DA, 1)))
    z = ZOOM ** (1 - p)
    mx, my = BOOT + (31.5 - BOOT) * p, 5.9 + (7.5 - 5.9) * p
    for py in range(16):
        for px in range(64):
            leer.px[py][px] = WAND if py < 11 else SCHAUM if py < 12 else WASSER
            bild.px[py][px] = farbe(mx + (px - 31.5) / z, my + (py - 7.5) / z, f)

    def ort(x, y):
        return 31.5 + (x - mx) * z, 7.5 + (y - my) * z

    # der große Bär sitzt in der Wanne und macht die Wellen
    froh = f >= FROH
    if z < 2.4:
        bx, by = ort(BAER, 8.5)
        gross(bild, bx, by, z, f, froh)
        arm = (f // 5) % 2
        for s in (-1, 1):                               # er patscht mit den Tatzen ins Wasser
            ax, ay = ort(BAER + (5 if s > 0 else -8), 5 + (arm if s > 0 else 1 - arm))
            bild.rechteck(round(ax), round(ay), round(3 * z), round(3 * z), (190, 114, 54))
        if z < 1.05:
            for s in (-1, 1):
                spritzer(bild, round(bx) + s * 8, 7, f % 10, SCHAUM, 3, 1.5, 9)
    # das Boot tanzt auf den Wellen
    wy = sum(welle(BOOT + d, f) for d in (-2, 0, 2)) / 3
    bx, by = ort(BOOT, wy + 0.5)
    if z > 1.1:
        neigung = (welle(BOOT + 3, f) - welle(BOOT - 3, f)) * 0.17
        t = z / ZOOM                                    # das große Boot, so weit verkleinert wie der Blick
        n, breit = len(GROSS), len(GROSS[0])
        for py in range(round(by + 2 - n * t) - 6, round(by) + 8):
            for px in range(round(bx - breit * t / 2) - 1, round(bx + breit * t / 2) + 2):
                u = math.floor((px + 0.5 - bx) / t + breit / 2)
                v = math.floor((py + 0.5 - by - (px - bx) * neigung) / t - 3 + n)
                if 0 <= u < breit and 0 <= v < n and GROSS[v][u] != ".":
                    bild.setze(px, py, BF[GROSS[v][u]])
    else:
        mal(bild, bx + 0.5, round(by), KLEIN, BF)
    for py in range(16):                                # Wasser und Wannenrand liegen vor ihnen
        wy_ = my + (py - 7.5) / z
        for px in range(64):
            wx_ = mx + (px - 31.5) / z
            if wy_ >= 8.9 or 7 <= wx_ < 49 and wy_ >= welle(wx_, f) + 1.0:
                bild.px[py][px] = farbe(wx_, wy_, f)
    # das Fenster, vor dem es schneit
    if z < 1.9:
        x0, y0 = ort(54, 1)
        b_, h_ = round(8 * z), round(6 * z)
        x0, y0 = round(x0), round(y0)
        bild.rechteck(x0 - 1, y0 - 1, b_ + 2, h_ + 2, RAHMEN)
        bild.rechteck(x0, y0, b_, h_, NACHT)
        for k, (fx, ph) in enumerate(FLOCKEN):
            v = ((f / 5 + ph) % 6) * z
            if round(v) < h_:
                bild.setze(x0 + (fx - 55) * z, y0 + v, (255, 255, 255))
    if f >= FROH + 16:
        herzchen(bild, 27, 1 + (f // 10) % 2)


def gross(b, x, unten, z, f, froh):
    """Der Bär im Wasser: Kopf und Schultern, 13 breit und 8 hoch, z-fach vergrößert."""
    zeilen = [".bb.......bb.", "bobbbbbbbbbob", ".bbbbbbbbbbb.", ".bbkbbbbbkbb.", ".bbbbnnnbbbb.", ".bbbnnknnbbb.", "..bbnrrrnbb..", ".bbbbbbbbbbb."]
    if froh and (f // 9) % 2 or f % 50 in (10, 11, 12):
        zeilen[3] = ".bbobbbbbobb."
    fb = {"b": (190, 114, 54), "o": (236, 160, 130), "n": (245, 208, 155), "k": (24, 14, 34), "r": (200, 40, 80)}
    for py in range(16):
        for px in range(round(x - 6.5 * z) - 1, round(x + 6.5 * z) + 2):
            u, v = math.floor((px + 0.5 - x) / z + 6.5), math.floor((py + 0.5 - unten) / z + 8)
            if 0 <= u < 13 and 0 <= v < 8 and zeilen[v][u] != ".":
                b.setze(px, py, fb[zeilen[v][u]])


bilder = sparblende(gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 200))
