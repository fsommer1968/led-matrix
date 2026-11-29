"""Thermalbad: ruhiger Abend zwischen den Jahren im verschneiten Garten. Ein türkis leuchtendes
Außenbecken dampft vor sich hin, der Dampf steigt in wenigen weichen Schwaden auf und verliert sich
über der verschneiten Hecke; vorn rechts blubbert die Sprudeldüse, links und rechts am Becken leuchten
zwei Laternen mit Schneehaube. Drei Köpfe mit Wollmützen und Schneehäubchen schauen aus dem Wasser.
Wenige große Flocken sinken langsam herab – eine davon landet genau auf der Nase des mittleren
Badegasts. Er schielt darauf, bläst die Backen auf und pustet sie weg, die Flocke wirbelt hoch und
schmilzt im Wasser; die beiden anderen lachen, dass ihre Köpfe wackeln. Dann wird es wieder still.
Kein Text – 255 Bilder.

0–44     Stille: Dampf, Sprudel, ein paar Flocken, jeder blinzelt mal
44–104   eine Flocke sinkt pendelnd herab und landet auf der mittleren Nase
104–132  er schielt auf die Flocke (kurz guckt er weg und wieder hin)
126–134  er bläst die Backen auf
134–179  er pustet: ein Atemwölkchen, die Flocke wirbelt nach links oben und sinkt ins Wasser
138–184  die beiden anderen lachen, die Köpfe hüpfen, das Wasser kräuselt sich um sie
184–255  wieder Stille

Die Runde schließt ohne Sprung: Dampf, Sprudel, Flocken, Laternen und Sterne laufen in Takten,
die 255 teilen (5, 15, 51, 85), und am Ende schauen alle drei wieder still aus dem Wasser.

Sparsam gezeichnet (29.11.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum ein Himmel aus zwei Bändern, eine glatte Hecke ohne
Bäume, ein einfarbiges Becken mit einfarbigem Rand, als Dampf ein Dunstschleier über dem ganzen
Becken (eine große Fläche) und nur drei breite, waagerechte Schwaden in drei Stufen (gleiche
Nachbarspalten), zwei Sterne, nur vier große Flocken und zwei gleiche Laternen, deren Spalten
untereinander gleich sind.

Braun-Regel (Matrix 25.11.2026): Braun leuchtet auf den LEDs orange, darum sind Dach und Fuß der
Laternen sehr dunkel (BRAUN und HELLBRAUN) und liegen zwischen Schneehaube, Licht und dem
helleren Schnee, nie auf ebenso dunklem Grund. Die Haut ist blass (HAUT).
"""
import math

from basis import B, BRAUN, HAUT, HELLBRAUN, NACHTBLAU, Bild, dimmen

NAME = "thermalbad"
TITEL = "Abends im Thermalbad"
MODELL = "Opus 5.5 hoch"

# ── Farben ─────────────────────────────────────────────────────────
HIMMEL_UNTEN = (8, 12, 46)                     # über der Hecke etwas heller (Abend)
HECKE = (0, 40, 24)
HECKE_SCHNEE = (60, 80, 110)
KANTE = (215, 225, 250)                        # Schneeoberfläche, Beckenrand
BODEN = (64, 74, 120)                          # Schnee im Garten, gedämpft (große Fläche)
WASSER = (0, 120, 110)                         # türkis, gedämpft (große Fläche)
WELLE = (60, 210, 190)                         # Kräuseln um die Hälse
SPRUDEL = [(150, 255, 235), (90, 220, 200)]    # Sprudeldüse: Blasen, Fleck
DAMPF = [(125, 150, 155), (85, 105, 115), (48, 60, 76)]           # dicht, mittel, dünn
HAUCH = [(210, 215, 240), (130, 135, 165), (62, 66, 96)]
FLOCKE = (255, 255, 255)
LICHT = [(255, 170, 30), (255, 140, 10)]       # Laternenlicht, flackert in zwei Stufen
STERN = (255, 240, 200)
STERNE = [(7, 1, 0, 51), (58, 2, 40, 85)]          # x, y, Phase, Periode (teilt 255)
AUGE = (50, 25, 10)
MUND = (110, 0, 35)

# ── Szene ──────────────────────────────────────────────────────────
HECKE_Y = 6                                    # Hecke in den Zeilen 6–7, Schneekante in Zeile 8
BODEN_Y = 8
BECKEN_X0, BECKEN_X1 = 14, 50                  # Wasser in den Spalten 14–49 …
WASSER_Y0, WASSER_Y1 = 9, 14                   # … und Zeilen 9–13, Rand drumherum
KOPF_Y = 4                                     # oberste Zeile der Köpfe (Schneehäubchen)
HALS_Y = 10                                    # hier geht der Hals ins Wasser
LATERNEN = (9, 52)                             # linke Spalte der Laternen (3 breit)
DUESE = (45, 12)                               # Sprudeldüse vorn rechts im Becken

# Köpfe: linke Spalte, Mütze, Blinzeln (Bilder)
KOEPFE = [
    dict(x=19, muetze=(230, 0, 20), blinzeln=(60, 200)),
    dict(x=28, muetze=(255, 200, 0), blinzeln=(20, 236)),
    dict(x=36, muetze=(0, 80, 255), blinzeln=(30, 220)),
]
NASE = (KOEPFE[1]["x"] + 2, KOPF_Y + 4)                 # hier landet die Flocke

# Ablauf
FLOCKE_START, LANDET = 44, 104
SCHIELT, WEG, WIEDER = 108, 116, 119           # schielt, guckt kurz weg, schielt wieder
BACKEN, PUSTET = 126, 134
LACHEN = (138, 184)

# Hintergrundflocken: Spalte, Phase (Takt 85 Bilder)
FLOCKEN = [(11, 0), (24, 30), (42, 55), (56, 70)]

# Dampfschwaden: Mitte, Breite, Phase (Takt 85 Bilder)
SCHWADEN = [(22, 9, 0), (41, 9, 28), (31, 8, 57)]


def kopf(blick="", mund="", backen=False):
    """Zeilen eines Kopfs, 4 breit (mit Backen 6). w Schneehäubchen, m Mütze, h Haut, a Auge, o Mund.
    blick: "" geradeaus, "schielt", "zu" (blinzelt); mund: "" zu, "lacht", "pustet"."""
    z = [".ww.", "wwww", "mmmm",
         {"": "ahha", "schielt": "haah", "zu": "hhhh"}[blick],
         "hhhh",
         {"": "hhhh", "lacht": "hooh", "pustet": "hohh"}[mund],
         ".hh."]                                # Hals, sonst unter Wasser
    if backen:
        z = ["." + r + "." for r in z]
        z[5] = "hhoohh"
        return z, -1
    return z, 0


def landschaft(bild):
    bild.rechteck(0, 3, B, HECKE_Y - 3, HIMMEL_UNTEN)
    bild.rechteck(0, HECKE_Y, B, BODEN_Y - HECKE_Y, HECKE)
    bild.rechteck(0, HECKE_Y, B, 1, HECKE_SCHNEE)
    bild.rechteck(0, BODEN_Y, B, 1, KANTE)
    bild.rechteck(0, BODEN_Y + 1, B, 16 - BODEN_Y - 1, BODEN)
    # Becken: Rand aus Schnee, türkis leuchtendes Wasser
    bild.rechteck(BECKEN_X0 - 1, WASSER_Y0 - 1, BECKEN_X1 - BECKEN_X0 + 2, WASSER_Y1 - WASSER_Y0 + 2, KANTE)
    bild.rechteck(BECKEN_X0, WASSER_Y0, BECKEN_X1 - BECKEN_X0, WASSER_Y1 - WASSER_Y0, WASSER)


def laterne(bild, x, f, i):
    """Laterne auf dem Schnee neben dem Becken: Schneehaube, Dach, Licht (flackert kurz), Fuß."""
    bild.rechteck(x, 9, 3, 1, KANTE)
    bild.rechteck(x, 10, 3, 1, BRAUN)
    licht = LICHT[1] if (f + 7 * i) % 51 < 6 else LICHT[0]
    bild.rechteck(x, 11, 3, 2, licht)
    bild.rechteck(x, 13, 3, 1, HELLBRAUN)


def dampf(bild, f):
    """Über dem ganzen Becken liegt ein Dunstschleier (eine große Fläche, kostet fast nichts);
    daraus lösen sich Schwaden, steigen alle 9 Bilder eine Zeile höher, werden breiter und in
    Stufen dünner."""
    bild.rechteck(BECKEN_X0 - 1, 7, BECKEN_X1 - BECKEN_X0 + 2, 1, DAMPF[1])
    bild.rechteck(BECKEN_X0 + 1, 6, BECKEN_X1 - BECKEN_X0 - 2, 1, DAMPF[2])
    for mitte, breite, phase in SCHWADEN:
        a = (f + phase) % 85
        if a >= 63:
            continue
        y = 6 - a // 9
        stufe = 1 if a < 6 else (0 if y >= 4 else 1 if y >= 2 else 2)
        b = breite + a // 24
        x0 = mitte - b // 2 + a // 30
        x0, x1 = max(BECKEN_X0 - 1, x0), min(BECKEN_X1 + 1, x0 + b)
        bild.rechteck(x0, y, x1 - x0, 1, DAMPF[stufe])
        bild.rechteck(x0 + 1, y - 1, x1 - x0 - 2, 1, DAMPF[stufe])          # oben abgerundet


def sprudel(bild, f):
    """Die Düse blubbert: heller Fleck, Blasen platzen im Fünfertakt rundherum."""
    x, y = DUESE
    bild.rechteck(x - 1, y, 4, 1, SPRUDEL[1])
    muster = [[(0, -1), (1, 0)], [(1, -1), (-2, 0)], [(-1, -1), (3, 0)], [(2, -1), (0, 0)], [(1, 1), (-1, -1)]]
    for dx, dy in muster[(f // 3) % 5]:
        bild.setze(x + dx, y + dy, SPRUDEL[0])


def hauch(bild, x, y, a):
    """Atemwölkchen beim Pusten, a Bilder alt: zieht vom Gesicht nach links oben und wird dünner."""
    if 0 <= a < 3:
        bild.setze(x, y, HAUCH[0])
    elif 3 <= a < 7:
        bild.rechteck(x - 2, y - 1, 2, 1, HAUCH[1])
    elif 7 <= a < 11:
        bild.rechteck(x - 4, y - 2, 3, 1, HAUCH[2])


def flocke_bahn(f):
    """Wo die besondere Flocke ist: (x, y), oder None."""
    nx, ny = NASE
    if FLOCKE_START <= f < LANDET:             # sinkt pendelnd herab, genau auf die Nase
        t = (f - FLOCKE_START) / (LANDET - FLOCKE_START)
        return nx + round(2 * math.sin(3 * math.pi * t)), -1 + round((ny + 1) * t)
    if LANDET <= f <= PUSTET:
        return nx, ny
    t = f - PUSTET - 1
    if 0 <= t < 5:                             # weggepustet: wirbelt nach links oben …
        return nx - t, ny - 1 - t
    y = ny - 5 + (t - 5) * 0.2                 # … und sinkt pendelnd zwischen die Köpfe
    return (nx - 4 + round(math.sin((t - 5) / 5)), y) if 5 <= t and y < HALS_Y else None


SCHMILZT = next(f for f in range(PUSTET + 6, 255) if flocke_bahn(f) is None)   # … ins Wasser


def bilder():
    liste = []
    for f in range(255):
        bild = Bild(NACHTBLAU)
        for x, y, phase, periode in STERNE:
            bild.setze(x, y, dimmen(STERN, 1.0 if (f + phase) % periode < periode * 0.6 else 0.5))
        landschaft(bild)
        dampf(bild, f)
        sprudel(bild, f)
        for i, x in enumerate(LATERNEN):
            laterne(bild, x, f, i)
        for i, p in enumerate(KOEPFE):
            blick, mund, backen, hoch = "", "", False, 0
            if any(b <= f < b + 3 for b in p["blinzeln"]):
                blick = "zu"
            if i == 1:
                if SCHIELT <= f < WEG or WIEDER <= f < PUSTET:
                    blick = "schielt"
                if BACKEN <= f < PUSTET:
                    backen = True
                elif PUSTET <= f < PUSTET + 6:
                    mund = "pustet"
            elif LACHEN[0] <= f < LACHEN[1]:
                if ((f - LACHEN[0]) // 4 + i) % 2 == 0:
                    mund, hoch = "lacht", 1
                else:
                    mund = "lacht"
            zeilen, dx = kopf(blick, mund, backen)
            farben = {"w": KANTE, "m": p["muetze"], "h": HAUT, "a": AUGE, "o": MUND}
            x0, y0 = p["x"] + dx, KOPF_Y - hoch
            for dy, zeile in enumerate(zeilen):
                for k, c in enumerate(zeile):
                    if c != "." and y0 + dy < HALS_Y:
                        bild.setze(x0 + k, y0 + dy, farben[c])
            # Wasser kräuselt sich um den Hals, beim Lachen stärker
            weit = hoch or (f + 17 * i) % 51 < 20
            bild.rechteck(p["x"] - weit, HALS_Y, 4 + 2 * weit, 1, WELLE)
        if PUSTET <= f < PUSTET + 11:
            hauch(bild, KOEPFE[1]["x"] - 1, NASE[1], f - PUSTET)
        for x, phase in FLOCKEN:                    # große Flocken sinken langsam
            a = (f + phase) % 85
            y = -1 + a * 0.12
            if y < BODEN_Y:
                bild.setze(x + round(math.sin(2 * math.pi * a / 42.5)), y, FLOCKE)
        pos = flocke_bahn(f)
        if pos:
            bild.setze(pos[0], pos[1], FLOCKE)
        elif SCHMILZT <= f < SCHMILZT + 4:         # kleiner Kringel, wo sie ins Wasser fällt
            x = flocke_bahn(SCHMILZT - 1)[0]
            bild.setze(x - 1, HALS_Y, WELLE)
            bild.setze(x + 1, HALS_Y, WELLE)
        liste.append(bild)
    return liste
