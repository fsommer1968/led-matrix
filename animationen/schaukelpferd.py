"""Um Mitternacht springt das Schaukelpferd von seinen Kufen und galoppiert mit dem Teddy durch die Nacht. Am Morgen steht es wieder da, als wäre nichts gewesen."""
from basis import GELB, ROT
from szene import eff, gestalt, szene, zwischen

NAME = "schaukelpferd"
TITEL = "Das Schaukelpferd"
MODELL = "Opus 5.5"

BRAUN = (170, 85, 20)
WACH, WEG, ZURUECK, DA = 50, 86, 172, 206


def ross(bild, x, y, f, lauf, links=False):
    """Das Pferd mit dem Teddy im Sattel."""
    z, farben = gestalt("schimmel", "geht" if lauf else "steht", f // 4 % 2 if lauf else 0)
    farben = dict(farben)
    for dy, zeile in enumerate(z):
        for k, c in enumerate(zeile):
            if c == ".":
                continue
            farbe = farben[c]
            if sum(farbe) > 500 and (k * 3 + dy * 5) % 11 == 0:
                farbe = (190, 195, 215)          # Apfelschimmel
            q = len(zeile) - 1 - k if links else k
            bild.setze(x + q, y + dy, farbe)
    t = ["b.b", "bbb", "bkb", "rrr", "bbb"]
    tf = {"b": (190, 95, 20), "k": (0, 0, 0), "r": ROT}
    bild.figur(x + (6 if links else 4), y - 1, t, tf)


def kufen(bild, x, kipp):
    for k in range(15):
        hoch = 1 if k in (0, 14) else 0
        auf = 1 if kipp == 0 and k >= 12 or kipp == 2 and k <= 2 else 0
        bild.setze(x + k, 13 - hoch - auf, BRAUN)


def hinten(bild, f, leer):
    for b in (bild, leer):                      # Fenster
        b.rechteck(2, 1, 13, 8, (120, 60, 16))
        tag = f >= 216
        b.rechteck(3, 2, 11, 6, (0, 4, 40) if not tag else (255, 150, 70))
        b.rechteck(8, 1, 1, 8, (120, 60, 16))
    if f < 216:
        bild.rechteck(10, 3, 2, 3, GELB)         # Mond
        bild.setze(10, 3, (0, 4, 40))
    else:
        bild.rechteck(10, 5, 3, 3, GELB)


def extra(bild, f, leer):
    kipp = f // 6 % 4 if 20 <= f < WACH else 1
    kufen(bild, 25, kipp)
    if f < WACH:
        ross(bild, 26 + {0: -1, 1: 0, 2: 1, 3: 0}[kipp], 2, f, False)
    elif f < WACH + 28:                         # es horcht und springt herunter
        u = f - WACH
        p = max(0, min(1, (u - 14) / 14))
        ross(bild, round(26 + 8 * p), round(2 + 1 * p - 12 * p * (1 - p)), f, False)
    elif f < WEG:
        ross(bild, 34, 3, f, False)
    elif f < WEG + 36:
        x = zwischen(f, WEG, WEG + 34, 34, 68)
        ross(bild, round(x), 3 - f // 4 % 2, f, True)
    elif f < ZURUECK:                           # draußen vor dem großen Mond
        bild.rechteck(0, 0, 64, 16, (0, 2, 26))
        bild.kreis(32, 8, 8, (255, 215, 90))
        for x, y in ((5, 3), (12, 11), (54, 2), (59, 12), (47, 14)):
            bild.setze(x, y, (150, 150, 170))
        ross(bild, round(zwischen(f, WEG + 36, ZURUECK, -10, 60)), 2 - f // 4 % 2, f, True)
    elif ZURUECK <= f < ZURUECK + 34:
        x = zwischen(f, ZURUECK, ZURUECK + 32, -16, 22)
        ross(bild, round(x), 3 - f // 4 % 2 - (1 if f > ZURUECK + 26 else 0), f, True)
    elif f >= DA:
        ross(bild, 26, 2, f, False)


bilder = szene("kammer", [], [eff("stern", WACH, 20, 48, 2), eff("ausruf", WACH + 4, 14, 44, 0), eff("rauch", WEG + 4, 26, 38, 12), eff("rauch", ZURUECK + 6, 20, 8, 12), eff("funken", DA, 18, 33, 3), eff("herz", 226, 24, 48, 1)], hinten=hinten, extra=extra)
