"""Figuren und Kniffe der zweiundsechzigsten Welle in hellen Farben: große Ziffern 0, 1 und 4, Ei, Schwanenkind, Segelboot, Kerze mit Gesicht, die sich neigen kann, Flämmchen, Stäbe, großes Bärengesicht mit Tatzen vor den Augen, Maus von vorn in drei Größen (sitzend, stehend, riesig) und Batterie."""
import math

from _buehne import scheibe
from _form import mal, oval, strich
from _stell import zu

NULL = [".yyyyy.", "yyyyyyy", "yy...yy", "yy...yy", "yy...yy", "yy...yy", "yy...yy", "yy...yy", "yyyyyyy", ".yyyyy."]
EINS = ["...yy.", "..yyy.", ".yyyy.", "yy.yy.", "...yy.", "...yy.", "...yy.", "...yy.", ".yyyyy", ".yyyyy"]
EI = ["..eee..", ".eeeee.", ".eeseee", "eeeeeee", "eseeese", "eeeeeee", "eeeseee", "eeeeeee", ".eeeee.", "..eee.."]
KSCHWAN = [".www...", "owkw...", "...w.w.", ".wwwwww", ".wwwww."]
KZWEI = [".yyy...", "yy.yy..", "..yy...", ".yy....", "yyyyy.."]
BOOT = ["......m....", ".....lml...", "....llmll..", "...lllmlll.", "..llllmlll.", ".lllllmllll", "......m....", "rrrrrrrrrrr", ".rkrrrrkrr.", "..rrrrrrr.."]
VIERB = ["......yy...", ".....yyy...", "....yyyy...", "...yy.yy...", "..yy..yy...", ".yyyyyyyy..", ".yyyyyyyy..", "......yy...", "......yy...", "......yy..."]
BOOTF = {"m": (230, 160, 100), "l": (255, 244, 214), "r": (240, 60, 70), "k": (24, 14, 40), "y": (255, 214, 60), "w": (255, 255, 255)}


def kerze(b, x, y, f, an, froh=True, weit=0, versatz=0, farbe=(240, 56, 70), matt=(126, 50, 96)):
    """Dicke Kerze mit Gesicht, 5 breit und 7 hoch, darüber ein Docht; weit = so viele Spalten neigt sie sich oben zur Seite. Liefert den Ort des Dochts."""
    c, k = farbe if an else matt, (30, 12, 40)
    x, y = round(x), round(y)
    kopf = 0
    lid = zu(f, 50, 12 + versatz) or an and froh and (f // 10 + versatz) % 3 == 0
    for r in range(7):
        kopf = s = round(weit * (r / 6) ** 1.6)
        b.rechteck(x - 2 + s, y - r, 5, 1, tuple(min(255, v + 50) for v in c) if r == 6 else c)
        if r == 4:
            for d in (-1, 1):
                b.setze(x + d + s, y - r, tuple(v * 3 // 5 for v in c) if lid else k)
        if r == 2 and an:                               # lachender Mund
            b.rechteck(x - 1 + s, y - r, 3, 1, k)
        elif r == 1 and an:
            b.setze(x + s, y - r, k)
        elif r == 2:                                    # hängende Mundwinkel
            b.setze(x + s, y - r, k)
        elif r == 1:
            b.setze(x - 1 + s, y - r, k)
            b.setze(x + 1 + s, y - r, k)
    b.setze(x + kopf, y - 7, (150, 130, 160))
    return x + kopf, y - 7


def flaemmchen(b, x, y, f, versatz=0):
    """Dicke Flamme, 3 breit und 5 hoch, ihr Fuß auf (x, y)."""
    x, y = round(x), round(y)
    s = (f // 4 + versatz) % 2
    for dy, breit in enumerate((3, 3, 3, 1)):
        b.rechteck(x - breit // 2, y - dy, breit, 1, (255, 130, 40))
    b.rechteck(x, y - 2, 1, 2, (255, 226, 90))
    b.setze(x, y, (255, 250, 210))
    b.setze(x + (1 if s else 0) * (1 if versatz % 2 else -1), y - 4, (255, 130, 40)) if s else b.setze(x, y - 4, (255, 170, 50))


def stab(b, cx, cy, winkel, laenge, farbe):
    """Gerader Stab, zwei Bildpunkte dick, seine Mitte bei (cx, cy); winkel in Grad, 0 = waagerecht."""
    w = math.radians(winkel)
    dx, dy = math.cos(w) * laenge / 2, math.sin(w) * laenge / 2
    strich(b, [(cx - dx, cy - dy), (cx + dx, cy + dy)], farbe, 2)


BRAUN, HELL, DUNKEL = (196, 118, 58), (246, 210, 160), (30, 14, 36)


def baergesicht(b, x, y, augen="auf", mund="froh", nase=DUNKEL, blick=0):
    """Großes Bärengesicht, 27 breit, füllt fast die ganze Höhe; y = Mitte (8); augen: auf, zu, froh, schielt, weit; mund: froh, lacht, o."""
    x, y = round(x), round(y)
    for s in (-1, 1):
        scheibe(b, x + s * 11, y - 5, 3.3, BRAUN)
        scheibe(b, x + s * 11, y - 5, 1.4, (240, 150, 140))
    oval(b, x, y + 0.5, 13, 7.6, BRAUN)
    oval(b, x, y + 4, 6, 3.4, HELL)
    for s in (-1, 1):
        ex = x + s * 6
        if augen in ("froh", "zu"):
            b.rechteck(ex - 1, y - 2 + (augen == "zu"), 3, 1, DUNKEL)
            if augen == "froh":
                b.setze(ex - 2, y - 1, DUNKEL)
                b.setze(ex + 2, y - 1, DUNKEL)
        elif augen == "schielt":                        # weiße Augen, beide Pupillen schielen nach innen
            oval(b, ex, y - 2, 2, 2, (255, 255, 255))
            b.rechteck(ex - s - (s > 0), y - 3, 2, 2, DUNKEL)
        elif augen == "weit":
            oval(b, ex, y - 2, 2, 2, (255, 255, 255))
            b.rechteck(ex + blick, y - 2, 2, 2, DUNKEL)
        else:
            b.rechteck(ex - 1, y - 3, 3, 3, DUNKEL)
            b.setze(ex, y - 3, (255, 255, 255))
    if nase:
        b.rechteck(x - 1, y + 1, 3, 2, nase)
    if mund == "lacht":
        b.rechteck(x - 3, y + 4, 7, 1, DUNKEL)
        b.rechteck(x - 2, y + 5, 5, 2, (170, 30, 70))
        b.rechteck(x - 1, y + 6, 3, 1, (255, 130, 160))
    elif mund == "o":
        b.rechteck(x - 1, y + 5, 3, 2, DUNKEL)
    else:
        b.setze(x, y + 3, DUNKEL)
        b.rechteck(x - 2, y + 5, 5, 1, DUNKEL)
        b.setze(x - 3, y + 4, DUNKEL)
        b.setze(x + 3, y + 4, DUNKEL)


def tatze(b, x, y, seite):
    """Bärentatze von außen mit vier Fingern, 9 breit und 8 hoch, um (x, y); der Arm kommt schräg von unten (seite -1 links, 1 rechts)."""
    x, y = round(x), round(y)
    hell, rand = (240, 178, 112), (128, 68, 34)
    strich(b, [(x + 2 * seite - 1, y + 3), (x + 12 * seite - 1, y + 13)], rand, 5)
    strich(b, [(x + 2 * seite, y + 3), (x + 12 * seite, y + 13)], BRAUN, 3)
    b.rechteck(x - 4, y - 2, 9, 6, hell)
    b.rechteck(x - 3, y + 4, 7, 1, hell)
    for k in range(4):                                  # die Fingerspitzen
        b.rechteck(x - 4 + 2 * k + (k > 1), y - 3, 2, 1, hell)
    for dx in (-2, 0, 2):
        b.rechteck(x + dx, y - 2, 1, 3, (186, 108, 56))


MAUSSITZT = ["aa...aa", "aabbbaa", ".bbbbb.", ".kbbbk.", ".bbabb.", "..bbb.."]
MAUSGROSS = [".aa...aa.", ".aabbbaa.", "..bbbbb..", ".bkbbbkb.", ".bbbabbb.", ".bbbbbbb.", "..bbbbb..", "..bb.bb.."]
MGF = {"a": (255, 120, 160), "b": (206, 210, 232), "k": (18, 12, 34), "r": (150, 24, 60), "z": (255, 110, 140)}


def mausgross(b, x, y, f, mund="zu", zu_=False):
    """Größere Maus von vorn, 9 breit und 8 hoch; mund: zu, zunge (weit offen mit Zunge), o, froh."""
    z = list(MAUSGROSS)
    if zu_ or zu(f, 46, 14):
        z[3] = ".bbbbbbb."
    if mund == "zunge":
        z[5], z[6], z[7] = ".bbkkkbb.", "..bzzzb..", "..bbzbb.."
    elif mund == "o":
        z[5] = ".bbkkkbb."
    elif mund == "froh":
        z[5], z[6] = ".bkbbbkb.", "..bkkkb.."
    mal(b, x + 0.5, y, z, MGF)


def batterie(b, x, y, felder, farbe, blinkt=False):
    """Liegende Batterie, 16 breit und 7 hoch, linke obere Ecke (x, y), mit felder von 4 vollen Feldern."""
    r = (226, 232, 255)
    b.rechteck(x, y, 15, 1, r)
    b.rechteck(x, y + 6, 15, 1, r)
    b.rechteck(x, y, 1, 7, r)
    b.rechteck(x + 14, y, 1, 7, r)
    b.rechteck(x + 15, y + 2, 1, 3, r)
    if not blinkt:
        for k in range(felder):
            b.rechteck(x + 2 + 3 * k, y + 2, 2, 3, farbe)


def mausgesicht(b, cx, y, augen="auf", mund="zu"):
    """Riesiges Mausgesicht von vorn, 37 breit, füllt die ganze Höhe; y verschiebt es; augen: auf, weit, zu, ohne; mund: zu, o."""
    grau, rosa = (188, 192, 216), (255, 130, 165)
    for s in (-1, 1):
        scheibe(b, cx + s * 13, 3 + y, 5.3, grau)
        scheibe(b, cx + s * 13, 3 + y, 3.3, rosa)
    oval(b, cx, 9 + y, 13, 8, grau)
    for s in (-1, 1):
        ex = cx + s * 6
        if augen == "weit":
            oval(b, ex, 7 + y, 3, 3, (255, 255, 255))
            b.rechteck(ex - 1, 6 + y, 2, 3, DUNKEL)
        elif augen == "zu":
            b.rechteck(ex - 2, 7 + y, 5, 1, DUNKEL)
        elif augen == "auf":
            b.rechteck(ex - 1, 5 + y, 3, 4, DUNKEL)
            b.setze(ex + 1, 5 + y, (255, 255, 255))
        for k in (0, 1):
            strich(b, [(cx + s * 9, 11 + k + y), (cx + s * 18, 10 + 2 * k + y)], (236, 240, 255))
    b.rechteck(cx - 2, 10 + y, 4, 2, rosa)
    b.setze(cx - 2, 10 + y, (255, 200, 215))
    if mund == "o":
        b.rechteck(cx - 1, 13 + y, 2, 2, (120, 20, 60))
    else:
        b.rechteck(cx - 3, 13 + y, 6, 1, DUNKEL)
