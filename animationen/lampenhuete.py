"""Die Laternen strahlen so hell, dass man am Silvesterhimmel nichts sieht, da wirft die Maus einer nach der anderen einen Partyhut über, es wird dunkler und dunkler, und die Sterne kommen heraus. Zuletzt bekommt sogar der Mond einen Hut über die Augen, und nun leuchtet das Feuerwerk so schön wie nie."""
from basis import mischen
from szene import szene
from _buehne import huepft, scheibe, weich
from _figurinen import bogen
from _form import mal
from _gestalten import maus
from _raffen import gerafft
from _strahlen import strahlen

NAME = "lampenhuete"
TITEL = "Hüte für die Laternen"
MODELL = "Opus 5.6"

HELL, DUNKEL = (126, 122, 200), (8, 10, 44)
SCHNEE, SCHATTEN = (228, 234, 250), (124, 140, 200)
LATERNEN = (8, 22, 36)
MOND = (56, 8)
HUT = ["...b...", "..aaa..", "..aba..", ".aaaaa.", ".aabaa."]
FARBEN = (((255, 70, 100), (255, 225, 90)), ((70, 170, 255), (255, 255, 255)), ((90, 220, 120), (255, 120, 210)), ((220, 110, 255), (255, 225, 90)))
SCHAUT = 22
WIRFT = (30, 58, 86, 118)                               # Laterne für Laterne, zuletzt der Mond
FLUG = 14
FEUER, ENDE = 148, 254
STERNE = ((3, 2), (15, 1), (29, 3), (44, 2), (15, 9), (61, 1))


def bedeckt(f):
    return sum(f >= t + FLUG for t in WIRFT)


def himmel(f):
    n = bedeckt(f)
    return mischen(HELL, DUNKEL, (0, 0.35, 0.65, 0.88, 1)[n])


def hut(b, x, y, k):
    """Partyhut mit Bommel, 7 breit und 5 hoch; y = unterste Zeile."""
    a, c = FARBEN[k]
    mal(b, x + 0.5, y, HUT, {"a": a, "b": c})


def hinten(bild, f, leer):
    n = bedeckt(f)
    for b, g in ((bild, f), (leer, 0)):
        b.rechteck(0, 0, 64, 14, himmel(g))
        b.rechteck(0, 14, 64, 1, SCHNEE)
        b.rechteck(0, 15, 64, 1, SCHATTEN)
    for k, (x, y) in enumerate(STERNE):                 # mit jedem Hut kommen mehr Sterne heraus
        if n >= 1 + k // 2:
            bild.setze(x, y, (255, 250, 210) if (f // 9 + k) % 4 else (150, 150, 200))
    for q in range(9):
        strahlen(bild, f, FEUER + 11 * q, (15, 29, 4, 44, 22, 9, 37, 16, 30)[q], (4, 4, 5, 4, 4, 5, 4, 5, 4)[q],
                 ((255, 250, 210), ((255, 90, 120), (110, 190, 255), (255, 205, 60), (225, 120, 255), (120, 240, 140))[q % 5]), 4, DUNKEL, 28)


def laterne(b, x, f, k):
    zu_ = f >= WIRFT[k] + FLUG
    if not zu_:                                         # heller Schein ringsum
        g = himmel(f)
        scheibe(b, x, 7, 4, mischen(g, (255, 236, 150), 0.4))
        scheibe(b, x, 7, 2.6, mischen(g, (255, 236, 150), 0.75))
    b.rechteck(x, 9, 1, 5, (90, 100, 160))
    b.rechteck(x - 1, 13, 3, 1, (90, 100, 160))
    b.rechteck(x - 1, 6, 3, 3, (255, 248, 200) if not zu_ else (70, 66, 110))
    b.rechteck(x - 1, 5, 3, 1, (90, 100, 160))
    if zu_:
        wackel = 1 if f < WIRFT[k] + FLUG + 8 and (f // 2) % 2 else 0
        hut(b, x + wackel, 8, k)


def extra(bild, f, leer):
    # der Mond
    mx, my = MOND
    scheibe(bild, mx, my, 4, (255, 238, 150))
    blinzelt = f % 60 in (20, 21, 22)
    for dx in (-2, 2):
        if not blinzelt:
            bild.rechteck(mx + dx, my - 1, 1, 2, (150, 90, 40))
    bild.rechteck(mx - 1, my + 2, 3, 1, (220, 90, 70))
    if f >= WIRFT[3] + FLUG:                            # spitzer Hut mit Krempe, bis über die Augen
        bild.setze(mx - 2, my + 2, (220, 90, 70))
        bild.setze(mx + 2, my + 2, (220, 90, 70))
        c, d = FARBEN[3]
        for n, br in enumerate((1, 1, 3, 3, 5, 5, 7)):
            bild.rechteck(mx - br // 2, my - 6 + n - 1, br, 1, c)
        bild.setze(mx, my - 7, d)
        for dx, dy in ((0, -4), (-1, -2), (2, -1), (-3, -1)):
            bild.setze(mx + dx, my + dy, (255, 255, 255))
        bild.rechteck(mx - 5, my, 11, 1, (150, 60, 200))
    for k, x in enumerate(LATERNEN):
        laterne(bild, x, f, k)
    # die Maus trägt die Hüte als Stapel vor sich her und wirft
    laeuft = False
    ziele = (15, 29, 29, 45)
    if f < SCHAUT:
        x, laeuft = -8 + 23 * weich(f, 2, SCHAUT - 4), f < SCHAUT - 4
    else:
        x = 15
        for k in range(1, 4):
            t = WIRFT[k - 1] + FLUG
            von, nach = ziele[k - 1], ziele[k]
            if f >= t:
                x = von + (nach - von) * weich(f, t, WIRFT[k] - 4)
                laeuft = t < f < WIRFT[k] - 4 and von != nach
    if f > WIRFT[3] + FLUG:
        x = 45
    froh = f > WIRFT[3] + FLUG + 4
    wirft = any(t - 3 <= f < t + 4 for t in WIRFT)
    y = 13 - (huepft(f, 1, 4) if laeuft else huepft(f, 2, 8) if froh else 1 if wirft else 0)
    links = f < WIRFT[0] + 4 and f > SCHAUT - 6
    links = links or WIRFT[1] - 6 < f < WIRFT[1] + 6
    maus(bild, x, y, f, links=links)
    rest = [k for k in range(4) if f < WIRFT[k]]
    for n, k in enumerate(rest):                        # der Stapel Hüte auf ihrem Kopf, spitz zu
        a, c = FARBEN[k]
        yy = round(y) - 5 - n
        bild.rechteck(round(x) - 2, yy, 5, 1, a)
        if n == len(rest) - 1:
            bild.rechteck(round(x) - 1, yy - 1, 3, 1, a)
            bild.setze(round(x), yy - 2, c)
    for k, t in enumerate(WIRFT):                       # ein Hut fliegt
        if t <= f < t + FLUG:
            zx, zy = (LATERNEN[k], 8) if k < 3 else (MOND[0], 7)
            hx, hy = bogen((f - t) / FLUG, x, 8, zx, zy, 3 if k < 3 else 1)
            hut(bild, hx, max(4, hy), k)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
