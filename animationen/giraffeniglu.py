"""Im Schneesturm klopft die frierende Giraffe am Iglu der Pinguine an, sie kriecht hinein, bis nichts mehr von ihr zu sehen ist. Da macht es plopp, und ihr langer Hals ragt oben aus dem Dach, und ein Pinguin wirft ihr noch eine Mütze auf."""
import math

from szene import eff, szene
from _buehne import draussen, weich
from _gestalten import wurf
from _stell import platzer, zu

NAME = "giraffeniglu"
TITEL = "Die Giraffe im Iglu"
MODELL = "Opus 5.6"

HIMMEL = (38, 60, 140)
EIS, EIS_H, FUGE, LOCH = (190, 222, 250), (240, 250, 255), (130, 175, 230), (26, 36, 92)
FELL, FLECK = (255, 205, 80), (200, 110, 35)
# Giraffe, Blick nach rechts
GIRAFFE = ["........f.f.", ".......ffff.", ".......ffkff", ".......fffnn", ".......ff...", ".......df...", ".......ff...", ".......fd...", ".fffffffff..", "ffdfffdfff..", "f.ffdffffd..", "..f.f..f.f..", "..f.f..f.f..", "..f.f..f.f.."]
GC = {"f": FELL, "d": FLECK, "k": (20, 12, 20), "n": (255, 235, 190)}
PINGUIN = [".sss..", ".swkoo", "ssssss", "swwws.", "swwws.", ".o.o.."]
PC = {"s": (16, 20, 58), "w": (255, 255, 255), "k": (10, 10, 25), "o": (255, 160, 20)}
IX, R = 37, 7                                           # Mitte und Halbmesser des Iglus
KOMMT, KLOPFT, KRIECHT, DRIN, PLOPP, WIRFT, SITZT, ENDE = 4, 38, 66, 110, 126, 158, 174, 234


def hinten(bild, f, leer):
    draussen(bild, leer, himmel=HIMMEL)
    if f < PLOPP + 30:                                  # Schneesturm, legt sich danach
        for k in range(7):
            u = (f * 0.55 + k * 9.3) % 78
            bild.rechteck(round(u) - 6, (3 * k + round(u * 0.12)) % 14, 2, 1, (225, 235, 255))


def iglu(bild, f):
    for y in range(14 - R, 14):
        halb = round(math.sqrt(max(0, (R + 0.5) ** 2 - (13 - y) ** 2)) * 1.35)
        bild.rechteck(IX - halb, y, 2 * halb + 1, 1, EIS)
        if y == 14 - R:
            bild.rechteck(IX - halb, y, 2 * halb + 1, 1, EIS_H)
    bild.rechteck(IX - 6, 9, 13, 1, FUGE)
    bild.rechteck(IX - 7, 11, 15, 1, FUGE)
    bild.rechteck(IX - 14, 8, 7, 6, EIS_H)              # der Eingang links
    bild.rechteck(IX - 13, 7, 6, 1, EIS_H)
    bild.rechteck(IX - 14, 9, 5, 5, LOCH)


def pinguin(bild, x, y, f, links=False, versatz=0, froh=False):
    z = list(PINGUIN)
    if zu(f, 46, 10 + versatz) or froh and (f // 9) % 2:
        z[1] = z[1].replace("k", "w")
    bild.figur(round(x) - 3, round(y) - 5, z, PC, spiegeln=links)


def giraffe(bild, f):
    """Sie kommt von links, bückt sich und kriecht durch den Eingang."""
    if f < KOMMT or f >= DRIN:
        return
    x = -8 + 17 * weich(f, KOMMT, KLOPFT)
    if f < KRIECHT:
        zittert = (f // 2) % 2 if f % 20 < 14 else 0
        z = list(GIRAFFE)
        if f < KLOPFT and (f // 5) % 2:                 # sie stapft
            z[11] = z[12] = z[13] = "...f.f.f.f.."
        if zu(f, 40):
            z[2] = z[2].replace("k", "f")
        bild.figur(round(x) - 6 + zittert, 0, z, GC)
        return
    p = weich(f, KRIECHT, KRIECHT + 12)                 # der Hals senkt sich nach vorn
    q = weich(f, KRIECHT + 8, DRIN)
    x = 9 + 20 * q
    kante = IX - 10

    def punkt(px, py, c):
        if px <= kante:
            bild.setze(px, py, c)
    for dy, r in enumerate(GIRAFFE[8:]):
        for dx, c in enumerate(r):
            if c != "." and dx < 10:
                punkt(round(x) - 6 + dx, 8 + dy, GC[c])
    for k in range(9):                                  # Hals und Kopf, immer waagerechter
        w = math.pi / 2 * (1 - p)
        hx, hy = x + 2 + k * math.cos(w), 9 - k * math.sin(w) + (2 * p if k > 2 else p)
        c = FLECK if k in (3, 6) else FELL
        punkt(round(hx), round(hy), c)
        punkt(round(hx) + (1 if p < 0.5 else 0), round(hy) + (1 if p >= 0.5 else 0), FELL)
    for dy in range(3):
        for dx in range(4):
            w = math.pi / 2 * (1 - p)
            hx, hy = x + 2 + 8 * math.cos(w) + dx, 8 - 8 * math.sin(w) + 2 * p + dy
            punkt(round(hx), round(hy), GC["k"] if (dx, dy) == (1, 1) else GC["n"] if dx == 3 and dy else FELL)


def hals(bild, f):
    """Plopp, oben ragt sie wieder heraus."""
    if f < PLOPP:
        return
    p = min(1, (f - PLOPP) / 7)
    unten = 14 - R                                      # oberste Zeile des Dachs
    kopfy = round(unten - 7 * p)
    z = list(GIRAFFE[:8])
    if f >= SITZT + 6 and (f // 10) % 2 or zu(f, 40, 20):
        z[2] = z[2].replace("k", "d")
    dreht = PLOPP + 10 <= f < PLOPP + 20                # sie schaut sich verdutzt um
    bild.figur(IX - (8 if not dreht else 4), kopfy, z[:max(1, unten - kopfy)], GC, spiegeln=dreht)
    bild.rechteck(IX - 2, unten, 5, 1, LOCH)            # Loch im Dach
    bild.rechteck(IX - (1 if not dreht else 1), unten, 3, 1, FELL)
    return kopfy


def muetze(bild, x, y):
    x, y = round(x), round(y)
    bild.rechteck(x - 2, y, 6, 1, (255, 255, 255))
    bild.rechteck(x - 1, y - 1, 4, 1, (235, 40, 60))
    bild.rechteck(x, y - 2, 2, 1, (255, 225, 80))


def extra(bild, f, leer):
    iglu(bild, f)
    giraffe(bild, f)
    if KLOPFT + 6 <= f < KRIECHT + 4:                   # ein Pinguin schaut heraus
        pinguin(bild, IX - 13, 13, f, True)
    if f >= PLOPP + 8:                                  # und beide kommen nachsehen
        for n, zx in enumerate((58, 51)):
            t = PLOPP + 8 + 8 * n
            if f >= t:
                p = weich(f, t, t + 16)
                hoch = (f // 4) % 2 if 0 < p < 1 else round(2 * abs(math.sin(f * 0.22 + n))) if f >= SITZT else 0
                if n == 0 and WIRFT - 4 <= f < WIRFT + 4:
                    hoch = 2
                pinguin(bild, zx + 10 * (1 - p), 13 - hoch, f, True, 9 * n, froh=f >= SITZT + 6)
    ky = hals(bild, f)
    if f >= WIRFT - 24:
        if f < WIRFT:
            muetze(bild, 58, 7)
        elif f < SITZT:
            mx, my = wurf((f - WIRFT) / (SITZT - WIRFT), 58, 6, IX, 1, 1)
            muetze(bild, mx, max(1, my))
    if f >= SITZT:
        muetze(bild, IX, ky + 1)
    platzer(bild, f, PLOPP, IX, 5, EIS_H, 9, 12)


bilder = szene("kammer", [], [eff("ausruf", KLOPFT, 10, 18, 3), eff("herz", SITZT + 4, 26, 26, 3), eff("herz", SITZT + 30, 26, 47, 4)], ende=ENDE, hinten=hinten, extra=extra)
