"""Eiszapfen: Morgensonne an der Dachrinne. Unter dem verschneiten Dachrand hängt eine Reihe
Eiszapfen vor dem Morgenrot und glitzert; Schmelzwasser rinnt an ihnen herab, und von den Spitzen
fallen Tropfen in den Schnee. Hinten steht die Dorfkirche, rechts geht die Sonne auf. Am großen
Zapfen bleibt der Tropfen hängen und gefriert – so wächst er Stück für Stück, bis er zu schwer
wird, abbricht und im Schnee zersplittert; aus dem Stumpf wächst er wieder nach. Die Runde geht
ohne Sprung in sich über – 255 Bilder.

Sparsam gezeichnet (26.11.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum ein Himmel aus waagerechten Streifen und ein
durchgehender Waldkamm (alle Spalten gleich), kleine Zapfen in nur drei Längen (gleiche Spalten
sind Kopien), eine einzige Kirche statt eines ganzen Dorfs (ein Haus kostet rund 17 KB, schon ein
einzelnes stehendes Pixel 2 KB), wenige Tropfen und Funken zugleich. Alles läuft über Reste von
255, darum schließt die Runde.
"""
import random

from basis import B, WEISS, Bild

NAME = "eiszapfen"
TITEL = "Eiszapfen in der Morgensonne"

RUNDE = 255
SCHNEE = (215, 225, 250)                       # Schnee auf dem Dachrand und Schneekante am Boden
RINNE = (60, 26, 6)                            # Dachrinne (Kupfer, dunkel)
HIMMEL = [(2, (10, 16, 62)), (7, (50, 18, 66)), (9, (110, 28, 52)), (11, (150, 56, 16))]     # ab Zeile, Farbe
WALD = (0, 34, 22)                             # Waldkamm am Horizont, durchgehend
SONNE = (255, 205, 40)
STRAHL = (255, 150, 20)
BODEN = (105, 118, 165)
EIS = (50, 135, 220)                           # Zapfen: blaue Ränder …
EIS_HELL = (150, 210, 240)                     # … helle Mitte und Spitze; nicht ganz hell, damit das Glitzern auffällt
WASSER = (0, 70, 255)
GLITZER = (255, 240, 170)
STEIN = (24, 24, 40)                           # Kirche im Gegenlicht, fast schwarz
FENSTER = (255, 170, 30)

OBEN = 2                                       # erste Zeile unter der Rinne
BODEN_Y = 14
SONNE_X = 52
KIRCHE_X = 6
ZAPFEN = [(2, 4), (12, 5), (19, 7), (35, 5), (42, 7), (48, 4), (56, 5), (61, 7)]             # x, Länge
HAENGT = 6                                     # so lange hängt ein Tropfen an der Spitze, bevor er fällt
GROSS_X = 27                                   # der große Zapfen: wächst, bricht ab, wächst nach
STUMPF, VOLL = 3, 10
WACHS_AB = 238                                 # ab hier (Bild) wächst der Stumpf wieder
SCHRITT = 30                                   # alle 30 Bilder gefriert ein Tropfen an der Spitze
SCHWER_AB, RISS_AB, FALL_AB = 215, 233, 235    # gezählt ab WACHS_AB: schwerer Tropfen, Riss, Sturz
AUFPRALL = 5                                   # so viele Bilder nach dem Abbrechen trifft die Spitze den Schnee
SPLITTER = [(0, -1.3, 1.5), (0, 0.9, 1.7), (1, -0.6, 1.9), (2, 1.5, 1.3), (3, -1.9, 1.1), (3, 0.4, 2.0)]   # ab, vx, vy
SCHWERKRAFT = 0.3
# Sonnenstrahlen (dx, dy zur Sonnenmitte): kurze stehen immer, lange leuchten alle 51 Bilder auf
STRAHLEN_KURZ = [(0, -6), (-4, -4), (4, -4), (-6, -2), (6, -2)]
STRAHLEN_LANG = [(0, -7), (-5, -5), (5, -5), (-7, -3), (7, -3)]


def halb_gross(d, laenge):
    """Halbe Breite des großen Zapfens in der Tiefe d: Wurzel fünf, dann drei, Spitze ein Pixel."""
    if d < 2:
        return 2
    return 1 if d < max(STUMPF, round(laenge * 0.6)) else 0


def halb_klein(d, laenge):
    return 1 if d < round(laenge * 0.5) else 0


def zapfen(bild, x, y0, halbe):
    for d, halb in enumerate(halbe):
        bild.rechteck(x - halb, y0 + d, 2 * halb + 1, 1, EIS)
        bild.setze(x, y0 + d, EIS_HELL)


def funke(bild, x, y, t):
    """Glitzern, vier Bilder lang: weißer Punkt, in der Mitte mit kurzem Kreuz."""
    if 1 <= t <= 2:
        for dx, dy in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            bild.setze(x + dx, y + dy, GLITZER)
    bild.setze(x, y, WEISS)


def kulisse(bild, f):
    """Morgenhimmel in Streifen, Sonne mit Strahlen hinter dem Waldkamm, Dorfkirche."""
    for y, farbe in HIMMEL:
        bild.rechteck(0, y, B, BODEN_Y - y, farbe)
    bild.kreis(SONNE_X, 13, 4.6, SONNE)
    for dx, dy in STRAHLEN_KURZ + (STRAHLEN_LANG if f % 51 >= 34 else []):
        bild.setze(SONNE_X + dx, 13 + dy, STRAHL)
    bild.rechteck(0, 13, B, 1, WALD)
    x = KIRCHE_X
    bild.rechteck(x, 8, 3, 6, STEIN)                                 # Turm mit Schneehaube
    bild.rechteck(x, 7, 3, 1, SCHNEE)
    bild.rechteck(x + 1, 5, 1, 2, SCHNEE)
    bild.setze(x + 1, 9, FENSTER)
    bild.rechteck(x + 3, 12, 6, 2, STEIN)                            # Schiff
    bild.rechteck(x + 3, 11, 7, 1, SCHNEE)
    bild.setze(x + 5, 12, FENSTER)
    bild.setze(x + 7, 12, FENSTER)


def rahmen(bild):
    """Schnee am Boden, Dachrand mit Schnee und Rinne."""
    bild.rechteck(0, BODEN_Y, B, 1, SCHNEE)
    bild.rechteck(0, BODEN_Y + 1, B, 1, BODEN)
    bild.rechteck(0, 0, B, 1, SCHNEE)
    bild.rechteck(0, 1, B, 1, RINNE)


def fallzeit(y0):
    """So viele Bilder braucht ein Tropfen von der Zeile y0 bis in den Schnee."""
    return next(n for n in range(1, 40) if y0 + round(0.13 * n * n) >= BODEN_Y)


def bilder():
    z = random.Random(29)
    tropfen = []                                                     # (Zapfen, Startbild): je Zapfen drei Tropfen
    for i in range(len(ZAPFEN)):
        phase = z.randrange(85)
        for k in range(3):
            tropfen.append((i, (phase + 85 * k + z.randrange(-10, 11)) % RUNDE))
    funken = [(z.randrange(RUNDE), z.randrange(len(ZAPFEN) + 3), z.random()) for _ in range(60)]

    liste = []
    for f in range(RUNDE):
        u = (f - WACHS_AB) % RUNDE                                   # Zeit im Leben des großen Zapfens
        bild = Bild()
        kulisse(bild, f)
        for x, lang in ZAPFEN:
            zapfen(bild, x, OBEN, [halb_klein(d, lang) for d in range(lang)])

        # der große Zapfen: je Schritt rinnt Wasser herab, hängt als Tropfen an der Spitze und gefriert
        laenge = STUMPF + sum(1 for k in range(VOLL - STUMPF) if u >= 4 + SCHRITT * k + 20)
        faellt = u >= FALL_AB
        if faellt:                                                   # das abgebrochene Stück stürzt in den Schnee
            tt = u - FALL_AB + 1
            y = OBEN + STUMPF + round(0.11 * tt * tt)
            zapfen(bild, GROSS_X, y, [halb_gross(d, VOLL) for d in range(STUMPF, VOLL)])
            bild.rechteck(GROSS_X, y + VOLL - STUMPF, 1, 2, WASSER)
            laenge = STUMPF
        zapfen(bild, GROSS_X, OBEN, [halb_gross(d, laenge) for d in range(laenge)])
        spitze = OBEN + laenge
        t = (u - 4) % SCHRITT if 4 <= u < SCHWER_AB else -1
        if 0 <= t < laenge:
            bild.setze(GROSS_X, OBEN + t, WASSER)                    # rinnt herab
        elif laenge <= t < 15:
            bild.setze(GROSS_X, spitze, WASSER)                      # hängt
        elif 15 <= t < 18:
            bild.setze(GROSS_X, spitze, EIS)                         # gefriert …
        elif 18 <= t < 20:
            funke(bild, GROSS_X, spitze, 1)                          # … und blitzt auf
        if SCHWER_AB <= u < FALL_AB:                                 # der letzte Tropfen wird zu schwer
            t = u - SCHWER_AB
            if t < VOLL:
                bild.setze(GROSS_X, OBEN + t, WASSER)
            else:
                bild.rechteck(GROSS_X, spitze, 1, 2 if t >= VOLL + 4 else 1, WASSER)
            if u >= RISS_AB:
                bild.rechteck(GROSS_X - 2, OBEN + STUMPF, 5, 1, WEISS)
        rahmen(bild)

        # Aufprall: Schnee stiebt, Splitter fliegen auf, bleiben kurz liegen und tauen weg
        p = u - FALL_AB + 1 - AUFPRALL if faellt else (u + RUNDE - FALL_AB + 1 - AUFPRALL)
        if 0 <= p < 4:
            weit = 1 + p // 2
            bild.setze(GROSS_X - weit, BODEN_Y - 1, SCHNEE)
            bild.setze(GROSS_X + weit, BODEN_Y - 1, SCHNEE)
        if 0 <= p < 16:
            bild.rechteck(GROSS_X - 1, BODEN_Y, 3, 1, BODEN)         # Loch im Schnee
        for dt, vx, vy in SPLITTER:
            t = p - dt
            flug = 2 * vy / SCHWERKRAFT
            if 0 <= t < flug:
                bild.setze(GROSS_X + vx * t, BODEN_Y - 1 - (vy * t - SCHWERKRAFT / 2 * t * t), EIS_HELL)
            elif flug <= t < flug + 12:
                bild.setze(GROSS_X + vx * flug, BODEN_Y - 1, EIS_HELL if t < flug + 8 else EIS)

        # Tropfen der kleinen Zapfen: rinnen herab, hängen, fallen, platschen in den Schnee
        for i, start in tropfen:
            x, lang = ZAPFEN[i]
            t = (f - start) % RUNDE
            y0 = OBEN + lang
            if t < lang:
                bild.setze(x, OBEN + t, WASSER)
            elif t < lang + HAENGT:
                bild.setze(x, y0, WASSER)
            else:
                t -= lang + HAENGT
                y = y0 + round(0.13 * t * t)
                if y < BODEN_Y:
                    bild.setze(x, y, WASSER)
                else:
                    p = t - fallzeit(y0)
                    if p < 2:
                        bild.setze(x - 1, BODEN_Y - 1, SCHNEE)
                        bild.setze(x + 1, BODEN_Y - 1, SCHNEE)
                    if p < 8:
                        bild.setze(x, BODEN_Y, BODEN)                # kleines Loch im Schnee

        # Glitzern
        for start, i, tiefe in funken:
            t = (f - start) % RUNDE
            if t < 4:
                if i >= len(ZAPFEN):
                    if not faellt:
                        funke(bild, GROSS_X, OBEN + int(tiefe * laenge), t)
                else:
                    x, lang = ZAPFEN[i]
                    funke(bild, x, OBEN + int(tiefe * lang), t)
        liste.append(bild)
    return liste
