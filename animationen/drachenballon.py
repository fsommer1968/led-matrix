"""Der kleine Drache pustet einen Luftballon auf, von seinem heißen Atem wird er immer größer und hebt ihn hoch über das Dorf bis mitten ins Feuerwerk. Dann geht dem Ballon die Luft aus, und der Drache zischt im Zickzack zurück, wo ihm zum Schluss ein kleines eigenes Feuerwerk entwischt."""
import math

from szene import blume, eff, szene
from _pfad import pfad

NAME = "drachenballon"
TITEL = "Der Drachenballon"
MODELL = "Opus 5.6"

HIMMEL, TAL, HUEGEL, KANTE = (6, 10, 46), (84, 100, 160), (200, 212, 240), (250, 252, 255)
WAND, DACH, LICHT = (120, 40, 30), (225, 232, 250), (255, 200, 60)
BALLON, GLANZ, GLUT, LUFT = (255, 40, 140), (255, 190, 225), (255, 130, 30), (170, 190, 240)
F = {"g": (0, 200, 50), "b": (190, 255, 90), "z": (255, 150, 0), "w": (255, 255, 255), "k": (5, 10, 5), "r": (230, 20, 40), "c": (120, 235, 80)}
# der kleine Drache, Blick nach rechts; das Maul ist in Spalte 8, Zeile 4
OBEN = {"pustet": ["..z.z....", "..gggg...", ".ggggkkg.", ".gggccccg", "z.ggccccg"],
        "holt": ["..z.z....", "..gggg...", ".ggggwwg.", ".ggggwkgg", "z.gggggr."],
        "staunt": ["..z.z....", "..gggwww.", ".ggggwkw.", ".ggggwwwg", "z.ggggggg"],
        "froh": ["..z.z....", "..ggggg..", ".ggggkgg.", ".gggkgkgg", "z.ggggggg"],
        "lacht": ["..z.z....", "..ggggg..", ".ggggkgg.", ".gggkgkgg", "z.ggrrrrg"]}
PUPILLE = ((5, 1), (6, 1), (7, 2), (6, 3), (5, 3), (5, 2))       # nach dem Zickzack dreht sich ihm alles
LEIB = [".zggbbg...", "g.ggbbbg..", "ggggbbbg..", ".gggbbbg.."]
BEINE = ("..gg.gg...", ".gg...gg..", "...gggg...")
# das Dorf in drei Größen, je höher er steigt, desto kleiner wird es
HAUS = (["..ddd..", ".ddddd.", "ddddddd", ".wlwlw.", ".wwwww."], [".ddd.", "ddddd", ".wlw.", ".www."], [".dd.", "dddd", "wllw"])
HF = {"w": WAND, "d": DACH, "l": LICHT}
PUSTE, HEBT, STEIGT, HOCH, ZISCHT, PLUMPS, HICKS, KNALL, ENDE = 10, 66, 78, 116, 160, 214, 226, 233, 252
MAX_R, HOEHE = 3.9, 44
WEG = [(STEIGT, 6, 4), (STEIGT + 12, 8, 3), (HOCH, 17, 3.2), (ZISCHT, 23, 3.2), (ZISCHT + 11, 44, 1), (ZISCHT + 13, 44, 1), (ZISCHT + 25, 9, 3), (ZISCHT + 27, 9, 3), (ZISCHT + 38, 41, 0), (ZISCHT + 40, 41, 0), (PLUMPS, 11, 4)]
FEUERWERK = ((104, 52, 5, (255, 210, 0), 5), (116, 7, 5, (90, 200, 255), 5), (128, 47, 4, (90, 255, 120), 4), (138, 58, 5, (255, 70, 60), 5), (146, 9, 4, (255, 210, 0), 5))


def hoehe(f):
    """So weit ist der Hügel unter ihm weggesunken."""
    p = min(1, max(0, (f - STEIGT) / (HOCH - STEIGT))) if f < ZISCHT else 1 - min(1, (f - ZISCHT) / (PLUMPS - ZISCHT))
    return HOEHE * p * p if f < ZISCHT else HOEHE * p


def hinten(bild, f, leer):
    c = hoehe(f)
    n = 0 if c < 7 else 1 if c < 22 else 2              # das ferne Dorf schrumpft, der nahe Hügel versinkt ganz
    d = (0, 1, 3)[n]
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, HIMMEL)
    for t, x, y, farbe, r in FEUERWERK:
        blume(bild, f, t, x, y, farbe, r)
    for b in (bild, leer):
        b.rechteck(0, 12 + d, 64, 4, TAL)
        for k in range(3):
            b.figur((37, 40, 42)[n] + (9, 7, 6)[n] * k, 12 + d - len(HAUS[n]), HAUS[n], HF)
        y = 14 + round(c)
        b.rechteck(0, y, 28, 4, HUEGEL)
        b.rechteck(28, y + 1, 4, 3, HUEGEL)
        b.rechteck(0, y, 28, 1, KANTE)


def groesse(f):
    """Halbmesser des Ballons: vier heiße Atemzüge, dann bleibt er prall, zuletzt schrumpft er."""
    if f < HEBT:
        n, u = divmod(max(0, f - PUSTE), 14)
        return 0.9 + (MAX_R - 0.9) * min(4, n + min(1, max(0, (u - 6) / 7))) / 4
    if f < ZISCHT:
        return MAX_R
    return max(0.6, MAX_R * (1 - (f - ZISCHT) / (PLUMPS - ZISCHT)) ** 0.8)


def ballon(bild, mx, my, r, w, heiss=False):
    """Der Ballon steckt mit dem Mundstück bei (mx, my); w = Richtung in Grad, 90 ist oben."""
    c, s = math.cos(math.radians(w)), -math.sin(math.radians(w))
    cx, cy = mx + (r + 1.2) * c, my + (r + 1.2) * s
    bild.setze(mx + c, my + s, BALLON)
    for y in range(int(cy - r - 1), int(cy + r + 2)):
        for x in range(int(cx - r - 1), int(cx + r + 2)):
            d = math.hypot(x - cx, y - cy)
            if d <= r + 0.2:
                bild.setze(x, y, GLUT if heiss and d < r * 0.55 else BALLON)
    if r > 1.6:
        bild.setze(cx - r * 0.4, cy - r * 0.5, GLANZ)
    if r > 3:
        bild.setze(cx - r * 0.4 + 1, cy - r * 0.5, GLANZ)


def drache(bild, f, x, y, art, bein=0, links=False):
    x, y = round(x), round(y)
    bild.figur(x + links, y, [z + "." for z in OBEN["staunt" if art == "wirr" else art]] + LEIB + [BEINE[bein]], F, spiegeln=links)
    if art == "wirr":                                   # die Augen kreiseln
        dx, dy = PUPILLE[(f // 2) % 6]
        bild.setze(x + (10 - dx if links else dx), y + 2, F["w"])
        for a in range(5, 8):
            for b in range(1, 4):
                bild.setze(x + (10 - a if links else a), y + b, F["k"] if (a, b) == (dx, dy) else F["w"])
    return (x + 2 if links else x + 8), y + 4


def zackt(f):
    """Ort und Richtung auf dem Zickzackflug."""
    x, y = pfad(f, WEG)
    x2, _ = pfad(f + 3, WEG)
    return x, y, x2 < x


def extra(bild, f, leer):
    if f < STEIGT:                                      # vier Mal Luft holen, vier Mal pusten
        n, u = divmod(max(0, f - PUSTE), 14)
        pustet = PUSTE <= f < HEBT and n < 4 and u >= 5
        art = "staunt" if f >= HEBT + 2 else "pustet" if pustet else "holt" if f >= PUSTE and n < 4 else "froh"
        zieht = min(1, max(0, (f - HEBT) / (STEIGT - HEBT)))
        r = groesse(f)
        mx, my = drache(bild, f, 6, 4, art, 0)
        w = 6 + 4 * n + 28 * zieht if f >= PUSTE else 0
        ballon(bild, mx, my, r + (0.3 if pustet and u in (11, 12) else 0), min(46, w), pustet)
        return
    if f < ZISCHT:
        x, y = pfad(f, WEG)
        y += math.sin((f - STEIGT) * 0.2) * (0.5 if f >= HOCH else 0)
        art = "staunt" if f < STEIGT + 22 else "froh"
        mx, my = drache(bild, f, x, y, art, (f // 6) % 2)
        ballon(bild, mx, my, MAX_R, 45 + 5 * math.sin(f * 0.13))
        return
    if f < PLUMPS:
        for k in range(1, 6):                           # die Luft zischt hinaus
            if f - 2 * k >= ZISCHT - 2:
                x, y, links = zackt(f - 2 * k)
                bild.rechteck(round(x) + (9 if links else 0), round(y) + 5 + (k % 2) * 2, 1 if k > 3 else 2, 1, LUFT)
        x, y, links = zackt(f)
        mx, my = drache(bild, f, x, y, "wirr" if f >= ZISCHT + 4 else "staunt", 1 + (f // 3) % 2 if f % 6 > 1 else 0, links)
        ballon(bild, mx, my, groesse(f), (165 if links else 15) + 14 * math.sin(f * 0.9))
        return
    u = f - PLUMPS
    lacht = f >= KNALL
    y = 4 - (round(1.8 * abs(math.sin((f - KNALL) * 0.3))) if lacht else 0)
    art = "lacht" if lacht else "staunt" if f >= HICKS - 1 else "wirr"
    drache(bild, f, 11, y, art, 0)
    if u < 7:                                           # er plumpst in den Schnee
        for s in (-1, 1):
            for k in range(3):
                bild.setze(16 + s * (5 + u * 0.8 + k), 13 - 4 * math.sin(math.pi * u / 7) + k, KANTE)
    if f < HICKS:                                       # Sternchen kreisen um den Kopf
        for k in range(3):
            w = f * 0.35 + k * 2.1
            bild.setze(15 + 6 * math.cos(w), 3 + 1.6 * math.sin(w), LICHT)
    bild.figur(24, 12, [".rrr", "rr.r"], {"r": BALLON})      # der schlappe Ballon liegt daneben
    if HICKS <= f < KNALL:                              # hicks: ein Funke entwischt
        p = (f - HICKS) / (KNALL - HICKS)
        bild.rechteck(round(20 + 10 * p), round(8 - 5 * p), 2, 2, GLUT)
        bild.setze(19 + 10 * p, 9 - 5 * p, LICHT)
    blume(bild, f, KNALL, 30, 5, (255, 210, 0), 5)


bilder = szene("kammer", [], [eff("ausruf", HEBT + 2, 12, 4, 0), eff("herz", KNALL + 4, 17, 6, 4)], ende=ENDE, hinten=hinten, extra=extra)
