"""Eisbrecher: Eine geschlossene Eisfläche im hohen Norden zur blauen Stunde, schräg von vorn gesehen.
Ein roter Eisbrecher mit weißem Aufbau und rauchendem Schornstein fährt von links herein; immer
wieder hebt sich sein Bug aufs Eis, kracht hinunter, Eisbrocken spritzen, vorn reißt ein Spalt auf.
Hinter dem Bug bricht das Eis in große Schollen, die zur Seite kippen, dunkles Wasser bleibt als
Rinne, einzelne Schollen treiben darin. Zwei Robben auf der Scholle vorn heben erschrocken die Köpfe
und hüpfen vor dem Schiff ins Wasser, tauchen hinter dem Heck wieder auf, schwimmen zurück und
ziehen sich auf ihr Eis. Das Schiff verschwindet rechts, die Rinne friert langsam wieder zu
(erst eine dunkle Haut, dann neues Eis), bis die Fläche wieder geschlossen ist. Die Runde geht
ohne Sprung in sich über – 255 Bilder.

Sparsam gezeichnet (29.11.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum waagerechte Bänder (Himmel, Eis hinten, Rinne, Eis
vorn – alle Spalten gleich), die Ränder der Rinne in großen Schollen von fünf bis neun Spalten,
gedämpfte Eisfarben, zwei Sterne, das Schiff dagegen kräftig rot und weiß. Anders als Wal
(offenes Meer, Eisberge), Robbe (violette Dämmerung, Blick unters Eis) und Polarlicht (Berge,
Nordlicht): flache Eisfläche, das Schiff ist die Hauptfigur. Was sich bei geschlossenem Eis
wiederholt (Sterne, Robbe hebt den Kopf), hat eine Periode, die in 255 aufgeht; Schiff, Rauch und
offene Rinne gibt es nur mitten in der Runde.
"""
import math
import random

from basis import B, Bild, dimmen

NAME = "eisbrecher"
TITEL = "Eisbrecher im Packeis"
MODELL = "Opus 5.5 hoch"

HIMMEL = (0, 6, 34)                            # oben: tiefes Blau
DAEMMER = (0, 22, 70)                          # zwei Streifen: blaue Stunde
DAEMMER_HELL = (24, 54, 110)
FERNE = (110, 140, 195)                        # ferner Eisrand am Horizont (nur eine Zeile)
EIS_HINTEN = (46, 66, 112)                     # große Flächen: gedämpft
EIS_VORN = (64, 88, 138)
SCHOLLE_HELL = (150, 180, 230)                 # gekippte Scholle fängt das Licht
SCHOLLE_A = (88, 116, 170)                     # liegende Schollen am Rand der Rinne
SCHOLLE_B = (34, 50, 92)
WASSER = (0, 10, 36)                           # offene Rinne: dunkel
WASSER_VORN = (0, 20, 56)
HAUT = (14, 26, 60)                            # frisch gefrorene dunkle Haut
NEUEIS = (30, 46, 88)
GISCHT = (200, 225, 255)
RUMPF = (235, 20, 10)                          # Schiff: kräftig
WASSERLINIE = (90, 0, 12)
AUFBAU = (240, 245, 255)
FENSTER = (255, 200, 40)
MAST = (150, 150, 165)
RAUCH = [(170, 170, 182), (110, 110, 124), (64, 64, 78)]
ROBBE = (34, 36, 50)                           # dunkle Robben auf hellem Eis
ROBBE_RUECKEN = (120, 126, 150)                # glänzender Rücken
ROBBE_KOPF = (130, 138, 160)                   # nasser Kopf im dunklen Wasser
AUGE = (0, 0, 0)
STERN = (255, 240, 200)
STERNE = [(22, 0, 0, 51), (47, 1, 30, 85)]     # x, y, Phase, Periode (teilt 255)

ZEILE_HINTEN, ZEILE_RINNE, ZEILE_VORN = 10, 11, 13   # Rand hinten, Rinne (zwei Zeilen), Rand vorn

# Schiff (Blick nach rechts), 26 breit, Zeilen 2–11: r Rumpf, d Wasserlinie, w Aufbau,
# f Fenster, m Mast; der Schornstein rot mit weißem Ring
SCHIFF = [".........rrr........m.....",
          ".........www........m.....",
          ".........rrr.wwwwww.m.....",
          ".......wwwwwwffffwwwm.....",
          ".......wwwwwwwwwwwwwm.....",
          "....wwwwwwwwwwwwwwwwm.rrrr",
          "rrrrrrrrrrrrrrrrrrrrrrrrrr",
          "rrrrrrrrrrrrrrrrrrrrrrrrr.",
          ".rrrrrrrrrrrrrrrrrrrrrr...",
          "..ddddddddddddddddddd....."]
SCHIFF_Y = 2
SCHIFF_FARBEN = {"r": RUMPF, "d": WASSERLINIE, "w": AUFBAU, "f": FENSTER, "m": MAST}
BUG_AB = 19                                    # ab dieser Spalte hebt sich der Bug
BRUCH = 21                                     # hier bricht das Eis (unter dem überhängenden Bug)
TEMPO = 0.5                                    # Spalten je Bild
START = -27                                    # Heck bei Bild 0 (Schiff ganz links draußen)
TAKT = 16                                      # alle 16 Bilder hebt sich der Bug und kracht aufs Eis

OFFEN, HAUT_BIS, NEU_BIS = 84, 96, 104         # so lange nach dem Bruch: Wasser, dunkle Haut, neues Eis

# Robben (Blick nach links), 8 breit: r Fell, g glänzender Rücken, a Auge
R_LIEGT = [".gg.....", "argggggg", "rrrrrrrr"]
R_KOPF_HOCH = [".gg.....", "arg.....", ".rrggggg", "rrrrrrrr"]
R_SPRUNG = [".ggggggg", "arrrrrrr"]
R_KOPF = ["agg.", "gggg"]                      # schwimmt, nur der Kopf schaut heraus
R_FARBEN = {"r": ROBBE, "g": ROBBE_RUECKEN, "a": AUGE}
R_PLATZ = (43, 52)                             # Liegeplätze auf der Scholle vorn


def heck(f):
    return round(START + TEMPO * f)


def bruchzeit(x):
    """Bild, in dem die Bruchkante unter dem Bug Spalte x erreicht."""
    return (x - START - BRUCH) / TEMPO


def schollen():
    """Teilt die Ränder der Rinne in große Schollen (5–9 Spalten); die Robbenscholle vorn ist eine."""
    z = random.Random(110)
    liste, x = [], 0
    while x < B:
        if x <= 41 < x + 9:
            b = 41 - x if 41 - x >= 4 else 41 - x + 16    # Robbenscholle beginnt bei Spalte 41
        else:
            b = z.randint(5, 9)
        b = max(1, min(b, B - x))
        liste.append((x, b, z.randrange(3), z.randrange(3), z.randrange(9)))
        x += b
    return liste


SCHOLLEN = schollen()
TREIBEN = [(6, 4, 11, SCHOLLE_A), (17, 3, 12, SCHOLLE_HELL),
           (58, 4, 11, SCHOLLE_A)]             # treibende Schollen in der Rinne (nicht, wo die Robben schwimmen)


def eiszustand(f, tb, spaet=0):
    """0 geschlossen, 1 offen, 2 dunkle Haut, 3 neues Eis (danach wieder geschlossen)."""
    t = f - tb - spaet
    if f < tb:
        return 0
    if t < OFFEN:
        return 1
    if t < HAUT_BIS:
        return 2
    if t < NEU_BIS:
        return 3
    return 0


def landschaft(bild, f):
    bild.rechteck(0, 5, B, 1, DAEMMER)
    bild.rechteck(0, 6, B, 1, DAEMMER_HELL)
    bild.rechteck(0, 7, B, 1, FERNE)
    bild.rechteck(0, 8, B, 4, EIS_HINTEN)
    bild.rechteck(0, 12, B, 4, EIS_VORN)
    for x, y, phase, periode in STERNE:                              # wenige Sterne, funkeln langsam
        bild.setze(x, y, dimmen(STERN, 1.0 if (f + phase) % periode < periode * 0.6 else 0.5))
    # die Rinne: Spalte für Spalte, je nach Scholle verschieden spät zugefroren
    for x0, b, hinten, vorn, spaet in SCHOLLEN:
        for x in range(x0, x0 + b):
            zustand = eiszustand(f, bruchzeit(x), spaet)
            if zustand:
                farbe = {1: None, 2: HAUT, 3: NEUEIS}[zustand]
                bild.setze(x, 11, farbe or WASSER)
                bild.setze(x, 12, farbe or WASSER_VORN)
        # die Ränder: die Scholle bricht, wenn die Bruchkante ihre Mitte erreicht, und kippt weg
        tb = bruchzeit(x0 + b / 2)
        zustand = eiszustand(f, tb, spaet)
        t = f - tb
        if not zustand:
            continue
        if t < 6:                                                    # steht schräg, fängt das Licht
            bild.rechteck(x0, 9, b, 2, SCHOLLE_HELL)
            bild.rechteck(x0, 13, b, 2, SCHOLLE_HELL)
        elif t < 10:
            bild.rechteck(x0, 10, b, 1, SCHOLLE_HELL)
            bild.rechteck(x0, 13, b, 1, SCHOLLE_HELL)
        elif zustand in (1, 2):                                      # liegt am Rand, Fuge dazwischen
            farben = (SCHOLLE_A, WASSER, SCHOLLE_B)
            bild.rechteck(x0, ZEILE_HINTEN, b, 1, farben[hinten] if zustand == 1 else NEUEIS)
            bild.rechteck(x0, ZEILE_VORN, b, 1, (SCHOLLE_A, WASSER_VORN, SCHOLLE_B)[vorn] if zustand == 1 else NEUEIS)
            bild.setze(x0, ZEILE_HINTEN, WASSER if zustand == 1 else HAUT)
            bild.setze(x0, ZEILE_VORN, WASSER_VORN if zustand == 1 else HAUT)
    for x, b, y, farbe in TREIBEN:                                   # treibende Schollen
        tb = bruchzeit(x)
        if f >= tb + 12 and eiszustand(f, tb) in (1, 2):
            dx = round(math.sin((f - tb) / 14))
            bild.rechteck(x + dx, y, b, 1, farbe if eiszustand(f, tb) == 1 else NEUEIS)


def schiff(bild, f):
    x0 = heck(f)
    if x0 > B or x0 < -len(SCHIFF[0]):
        return
    phase = f % TAKT
    hoch = 1 if 9 <= phase < 14 else 0
    for dy, zeile in enumerate(SCHIFF):
        for dx, c in enumerate(zeile):
            if c != ".":
                bild.setze(x0 + dx, SCHIFF_Y + dy - (hoch if dx >= BUG_AB else 0), SCHIFF_FARBEN[c])
    bug = x0 + len(SCHIFF[0]) - 1
    bild.setze(x0 + 20 + f % 2, 12, GISCHT)                          # Bugwelle
    bild.setze(x0 - 1 - (f // 2) % 2, 11, GISCHT)                    # Schraubenwasser am Heck
    if phase >= 14:                                                  # Bug kracht aufs Eis
        t = phase - 14
        bild.linie(x0 + BRUCH, 11, bug + 3, 11, WASSER)              # vorn reißt ein Spalt auf
        for vx, vy in ((1, -2), (2, -1), (3, -2)):
            bild.setze(bug + vx + t, 9 + vy - t, GISCHT)


def rauch(bild, f):
    """Alle 6 Bilder eine Wolke aus dem Schornstein; sie bleibt stehen, das Schiff fährt weiter."""
    for start in range(f - 23, f + 1):
        if start % 6:
            continue
        a = f - start
        x = heck(start) + 9 - a // 4
        y = 1 if a < 8 else 0
        breite = 2 if a < 8 else 3
        bild.rechteck(x, y, breite, 1, RAUCH[min(2, a // 8)])


def robben(bild, f):
    for k, platz in enumerate(R_PLATZ):
        sprung = 96 + 4 * k                                          # hüpft vor dem Bug ins Wasser
        auf = 146 + 3 * k                                            # taucht hinter dem Heck auf
        raus = 164 + 4 * k                                           # zieht sich aufs Eis
        ziel = platz - 5                                             # landet in der Rinne
        if f < 84 or f >= raus + 6:
            if (f + 30 + 40 * k) % 85 < 6:                          # hebt ab und zu den Kopf
                bild.figur(platz, 11, R_KOPF_HOCH, R_FARBEN)
            else:
                bild.figur(platz, 12, R_LIEGT, R_FARBEN)
        elif f < sprung:                                             # schreckt auf
            bild.figur(platz, 11, R_KOPF_HOCH, R_FARBEN)
        elif f < sprung + 6:                                         # Sprung im Bogen
            t = f - sprung
            x = round(platz + (ziel - platz) * t / 6)
            y = round(12 - 3 * math.sin(math.pi * t / 6))
            bild.figur(x, y, R_SPRUNG, R_FARBEN)
        elif f < sprung + 12:                                        # Platsch
            t = f - sprung - 6
            for vx in (-1, 6):
                bild.setze(ziel + vx + (t // 2) * (1 if vx > 0 else -1), 12, GISCHT)
            if t < 3:
                bild.setze(ziel + 2, 11 - t, GISCHT)
        elif f < auf:
            pass                                                     # taucht unter dem Schiff durch
        elif f < raus:                                               # schwimmt zurück zum Liegeplatz
            start = ziel - 12 + 3 * k
            x = round(start + (platz - start) * (f - auf) / (raus - auf))
            bild.figur(x, 11, R_KOPF, {"g": ROBBE_KOPF, "a": AUGE}, spiegeln=True)
            bild.setze(x - 1 - (f // 3) % 2, 11, GISCHT)                 # Bugwelle der Robbe
            bild.setze(x - 2 - (f // 3) % 2, 12, GISCHT)
        else:                                                        # hopst aufs Eis
            bild.figur(platz, 11, R_KOPF_HOCH, R_FARBEN)


def bilder():
    liste = []
    for f in range(255):
        bild = Bild(HIMMEL)
        landschaft(bild, f)
        rauch(bild, f)
        schiff(bild, f)
        robben(bild, f)
        liste.append(bild)
    return liste
