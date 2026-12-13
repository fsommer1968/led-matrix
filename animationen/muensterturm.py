"""Über den verschneiten Dächern der Altstadt ragt der durchbrochene Münsterturm in den Winterhimmel. Um Mitternacht schwingt die große Glocke, Töne steigen auf, und die Tauben flattern von den Dächern."""
from szene import eff, szene
from _winterbild import winterhimmel

NAME = "muensterturm"
TITEL = "Der Münsterturm"
MODELL = "Opus 5.5"

LAEUTEN = 50
STEIN, DUNKEL, SCHNEE = (175, 80, 65), (90, 35, 35), (235, 240, 255)
DAECHER = ((0, 11, 9), (8, 10, 8), (17, 12, 9), (39, 11, 8), (47, 10, 9), (55, 12, 9))


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=True, boden=15)
        for x0, y0, w in DAECHER:                       # Häuser der Altstadt
            b.rechteck(x0, y0 + 1, w, 15 - y0, (70, 45, 40))
            for d in range((w + 1) // 2):
                b.rechteck(x0 + d, y0 + 1 - d // 2, w - 2 * d, 1, SCHNEE)
            b.setze(x0 + w // 2, y0 + 3, (255, 200, 80))
        b.rechteck(29, 10, 7, 6, STEIN)                 # Turm: viereckiger Unterbau
        b.rechteck(30, 6, 5, 4, STEIN)                  # achteckige Glockenstube
        b.rechteck(31, 7, 3, 3, DUNKEL)
        for y in range(0, 6):                           # durchbrochener Helm
            w = 1 + 2 * (y // 2)
            for x in range(32 - w // 2, 32 + w // 2 + 1):
                b.setze(x, y, STEIN if (x + y) % 2 == 0 or x in (32 - w // 2, 32 + w // 2) else DUNKEL)
        b.setze(32, 0, (255, 210, 0))
        b.rechteck(31, 12, 3, 4, DUNKEL)                # Portal
    if f >= LAEUTEN:                                    # Glocke schwingt
        s = (f // 6) % 2
        bild.rechteck(31 + s, 7, 2, 2, (255, 200, 60))
        bild.setze(32, 9, (255, 200, 60))
    else:
        bild.rechteck(31, 7, 3, 2, (200, 150, 50))


def extra(bild, f, leer):
    u = f - LAEUTEN - 20
    if u < 0:
        return
    for k, (x0, y0, dx) in enumerate(((10, 8, -1), (20, 9, 1), (45, 8, 1), (52, 7, -1), (6, 9, 1))):
        p = u - k * 12
        if 0 <= p < 70:                                 # Tauben
            x, y = x0 + dx * p // 3, y0 - p // 5
            fl = (f // 3) % 2
            bild.setze(x, y, (200, 200, 215))
            bild.setze(x - 1, y - fl, (160, 160, 180))
            bild.setze(x + 1, y - fl, (160, 160, 180))


bilder = szene("kammer", [], [eff("note", t, 30, 40 if t % 40 else 24, 6) for t in range(LAEUTEN, 220, 20)],
               ende=240, hinten=hinten, extra=extra)
