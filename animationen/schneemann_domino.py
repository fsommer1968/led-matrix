"""Die Kinder haben eine lange Reihe kleiner Schneemänner gebaut, und der Hund stupst den ersten neugierig mit der Nase an. Einer nach dem anderen kippt um wie ein Dominostein, nur der große Schneemann am Ende bleibt stehen, und als die Kinder zurückkommen, sitzt der Hund ganz unschuldig daneben."""
import math

from szene import eff, gestalt, szene

NAME = "schneemann_domino"
TITEL = "Schneemann-Domino"
MODELL = "Opus 5.5"

HIMMEL, BODEN, KANTE = (4, 6, 30), (95, 110, 160), (140, 155, 205)
REIHE = [14 + 5 * i for i in range(6)]              # linke Kanten der kleinen Schneemänner
GROSS = 46
STUPS, TAKT, FALL = 46, 6, 8
ANSTOSS = STUPS + TAKT * (len(REIHE) - 1) + FALL      # der letzte trifft den großen
GEHT, SITZT, KINDER = 112, 150, 152
HUETE = ((255, 0, 0), (255, 210, 0), (0, 110, 255), (255, 0, 160), (0, 220, 140), (255, 120, 0))
KLEIN = [".h.", "www", ".w.", "www", "wkw", "www"]


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 13, HIMMEL)
        b.rechteck(0, 13, 64, 3, BODEN)
        b.rechteck(0, 13, 64, 1, KANTE)
        for sx, sy in ((5, 2), (24, 1), (39, 4), (60, 2)):
            b.setze(sx, sy, (150, 150, 190))


def kippen(bild, x0, zeilen, farben, a):
    """Zeichnet die Figur um a Grad nach rechts gekippt, Drehpunkt unten rechts (Unterkante auf Zeile 13)."""
    h, w = len(zeilen), len(zeilen[0])
    c, s = math.cos(math.radians(a)), math.sin(math.radians(a))
    px, py = x0 + w, 14
    for ty in range(14 - max(h, w) - 1, 14):
        for tx in range(x0 - 1, x0 + w + h + 1):
            u, v = tx + 0.5 - px, ty + 0.5 - py
            sx, sy = math.floor(u * c + v * s + w), math.floor(-u * s + v * c + h)
            if 0 <= sx < w and 0 <= sy < h and zeilen[sy][sx] != ".":
                bild.setze(tx, ty, farben[zeilen[sy][sx]])


def extra(bild, f, leer):
    for i, x in reversed(list(enumerate(REIHE))):        # rückwärts: jeder Kopf liegt auf dem Fuß des nächsten
        p = min(1, max(0, (f - STUPS - TAKT * i) / FALL))
        farben = {"w": (255, 255, 255), "k": (30, 30, 40), "h": HUETE[i]}
        kippen(bild, x, KLEIN, farben, 88 * p * p)
    # der große Schneemann wackelt nach dem Stoß, fällt aber nicht
    zeilen, farben = gestalt("schneemann")
    wackeln = 0
    if ANSTOSS <= f < ANSTOSS + 24:
        wackeln = round(math.sin((f - ANSTOSS) * 0.8) * (1.6 - (f - ANSTOSS) / 15))
    bild.figur(GROSS + wackeln, 2, zeilen[:5], farben)
    bild.figur(GROSS, 7, zeilen[5:], farben)
    # Hund: kommt, stupst, staunt, trottet ans Ende und setzt sich mit dem Rücken zum Geschehen
    if f < STUPS - 6:
        x = -13 + 14 * f / (STUPS - 6)
        bild.figur(round(x), 8, *gestalt("hund", "geht", (f // 4) % 2))
    elif f < GEHT:
        x = 2 if STUPS - 3 <= f < STUPS + 2 else 1        # Nase vor: Stups
        if f > STUPS + 10:
            x = 0
        bild.figur(x, 8, *gestalt("hund"))
    elif f < SITZT:
        x = 50 * (f - GEHT) / (SITZT - GEHT)
        bild.figur(round(x), 8, *gestalt("hund", "geht", (f // 3) % 2))
    else:
        schaut = 196 <= f < 206                          # kurzer Blick zurück
        bild.figur(55, 6, *gestalt("hund", "sitzt"), spiegeln=schaut)
        if 180 <= f < 228 and not schaut:                # pfeift unschuldig vor sich hin
            bild.figur(60, (f // 10) % 2, ["xxx", "x.x", "x.x", "xx.", "xx."], {"x": (0, 255, 170)})
    # die Kinder kommen zurück und sehen die Bescherung
    if f >= KINDER:
        for i, name in enumerate(("kind_gelb", "kind_rot")):
            ziel = 6 * i - 1
            x = min(ziel, ziel - 16 + (f - KINDER) * 0.6)
            steht = x >= ziel
            bild.figur(round(x), 6, *gestalt(name, "steht" if steht else "geht", (f // 5) % 2 if not steht else 0))


bilder = szene("kammer", [],
    [eff("ausruf", STUPS + 6, 14, 10, 1), eff("ausruf", ANSTOSS + 2, 14, 50, 0), eff("frage", 184, 26, 7, 0)],
    ende=240, extra=extra, hinten=hinten)
