"""Elch: ein klarer Wintertag im hohen Norden, flaches Land mit fernem Fichtensaum, eine Hängebirke,
tief stehende Sonne. Ein großer Elch mit breitem Schaufelgeweih, langer überhängender Nase und
Kinnbart stapft von links durch den tiefen Schnee: Die Läufe versinken bis über die Knie, bei jedem
Schritt zieht er einen Lauf heraus und wirft Schnee auf, hinter ihm bleibt eine Spur aus Löchern.
An der Birke bleibt er stehen, zieht mit dem Maul einen Zweig herunter und frisst; dabei
rieselt ihm Schnee aus den Zweigen aufs Geweih. Er schüttelt das Schaufelgeweih, der Schnee stiebt in
einer Wolke davon und rieselt herab, dann stapft er weiter nach rechts. Hinter ihm fegt der Wind
über die Ebene und verweht die Spur – 255 Bilder, die Runde schließt ohne Sprung (erstes und letztes
Bild zeigen dieselbe leere, glatte Ebene).

Das Fell ist sehr dunkel (Braun leuchtet auf den LEDs orange) und steht vor hellem Schnee und Himmel;
das Geweih ist beige mit hellen Enden.

Sparsam gezeichnet (29.11.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum Himmel, Waldsaum und Schnee in waagerechten Streifen
mit nur drei Fichtenspitzen, eine Birke mit senkrecht hängenden Zweigen (wenige verschiedene
Spalten), die Spur als Loch an Loch im festen Viertakt, kein Schneefall außer dem aus Zweigen und
Geweih.

0–8      leere Ebene
8–88     der Elch stapft von links heran
92–132   frisst an der Birke, Schnee rieselt ihm aufs Geweih
140–168  schüttelt das Geweih, Schneewolke
176–252  stapft nach rechts weiter; ab 196 verweht der Wind die Spur
"""
import math
import random

from basis import B, Bild

NAME = "elch"
TITEL = "Elch im tiefen Schnee"
MODELL = "Opus 5.5 hoch"

# ── Landschaft ─────────────────────────────────────────────────────
HIMMEL = [(0, 3, (35, 75, 155)), (3, 3, (60, 100, 175)), (6, 2, (105, 135, 195))]   # Zeile, Höhe, Farbe
SONNE = (255, 228, 150)
SONNE_XY = (20, 4)
SAUM = (40, 70, 90)                            # ferner Fichtensaum im Dunst
FICHTEN = (7, 37, 42)
FELD = (130, 140, 185)                         # Schneeebene hinter dem Elch
RAND = 12                                      # Zeile der Schneekante vorn (darunter versinken die Läufe)
KANTE = (215, 225, 250)
BODEN = (150, 160, 205)                        # tiefer Schnee vorn
SPUR = (80, 95, 150)                           # Loch im Schnee
SPUR_TIEF = (110, 122, 175)
FLOCKE = (235, 240, 255)
FLOCKE_MATT = (160, 170, 215)
BIRKE = (200, 205, 215)
RINDE = (20, 20, 25)
ZWEIG = (55, 28, 48)                           # Birkenzweige: dunkles Rotviolett

# ── Elch (Blick nach rechts), Zeilen 0–8, Läufe 9–11 ───────────────
# g Geweih, t Geweihenden, w Schnee auf dem Geweih, e Ohr, f Fell, h Kopf, a Auge, n Nase, b Kinnbart
KOERPER = [
    "........tt.t.t....t.t.tt",
    "........ggggggg..ggggggg",
    "..........gggggggggg....",
    ".......ffffffeehhh......",
    "..fffffffffffffhhhhh....",
    "..fffffffffffffhhahhh...",
    "..ffffffffffffbbhhhhhhn.",
    "..fffffffffffbb....nnnnn",
    "...ffffffffff.b.....nnn.",
]
VERSCHNEIT = [                                 # Schnee auf den Schaufeln, Stück für Stück
    (0, 12), (1, 20), (0, 18), (1, 13), (0, 22), (1, 15), (0, 10), (1, 18),
]
HALS = 14                                      # ab dieser Spalte wackelt der Kopf beim Schütteln
LAEUFE = {
    "steht": ["...ff......ff...", "...ff......ff...", "...ff......ff..."],
    "a":     ["...ff......ff...", "...ff.......ff..", "..ff............"],   # vorn herausgezogen
    "b":     ["...ff......ff...", "...ff......ff...", "...ff......ff..."],
    "c":     ["...ff......ff...", "....ff.....ff...", "...........ff..."],   # hinten herausgezogen
}
SCHRITT = ["a", "b", "c", "b"]
FELL = (40, 16, 3)
LAUF = (28, 11, 2)
FARBEN = {"f": FELL, "h": FELL, "e": FELL, "b": (30, 12, 3), "n": (55, 38, 30), "a": (150, 150, 170),
          "g": (190, 170, 130), "t": (230, 220, 195), "w": FLOCKE}

T_KOMMT, T_STEHT, T_FRISST, T_SATT = 8, 88, 92, 132
T_SCHUETTELN, T_GESCHUETTELT, T_GEHT = 140, 168, 176
X_START = -24
TEMPO = 88 / ((T_STEHT - T_KOMMT) + (252 - T_GEHT))
X_HALT = round(X_START + (T_STEHT - T_KOMMT) * TEMPO)
BIRKE_X = X_HALT + 30                          # der unterste linke Zweig hängt vor dem Maul
WIND, WIND_TEMPO = 196, 1.25


def elch_x(f):
    if f < T_STEHT:
        return X_START + (f - T_KOMMT) * TEMPO
    if f < T_GEHT:
        return X_HALT
    return X_HALT + (f - T_GEHT) * TEMPO


def schritt(f):
    if T_STEHT <= f < T_GEHT:
        return "steht"
    t = f - T_KOMMT if f < T_STEHT else f - T_GEHT
    return SCHRITT[(t // 4) % 4]


def spur_bis(f):
    """Bis zu dieser Spalte reicht die Spur: bis unter den vorderen Lauf (bei Stillstand bleibt sie)."""
    return round(elch_x(min(f, 252))) + 12 if f >= T_KOMMT else -99


def landschaft(bild):
    for y0, h, farbe in HIMMEL:
        bild.rechteck(0, y0, B, h, farbe)
    bild.kreis(*SONNE_XY, 1.6, SONNE)
    bild.rechteck(0, 8, B, RAND - 8, FELD)
    bild.rechteck(0, 7, B, 2, SAUM)                                # ferner Waldsaum im Dunst
    for x in FICHTEN:                                              # ein paar Fichtenspitzen ragen heraus
        bild.rechteck(x - 1, 6, 3, 1, SAUM)
        bild.setze(x, 5, SAUM)
    bild.rechteck(0, RAND, B, 1, KANTE)
    bild.rechteck(0, RAND + 1, B, 15 - RAND, BODEN)


def birke(bild, x, zug=0):
    """Hängebirke: weißer Stamm mit schwarzen Querstrichen; die Krone reicht über den oberen Rand
    hinaus, nur ihre langen Zweige hängen senkrecht herab (jede zweite Spalte gleich, das kostet
    wenig). zug zieht den äußersten linken Zweig herunter."""
    bild.rechteck(x, 0, 2, RAND, BIRKE)
    for y in (2, 5, 8, 10):
        bild.rechteck(x, y, 2, 1, RINDE)
    for dx in (-6, -4, -2, 3, 5, 7):
        bild.rechteck(x + dx, 0, 1, 6 + (zug if dx == -6 else 0), ZWEIG)


def elch(bild, x, schritt_name, kopf_dx=0, schnee=0, kauen=False):
    zeilen = [list(z) for z in KOERPER]
    for zeile, spalte in VERSCHNEIT[:schnee]:
        zeilen[zeile][spalte] = "w"
    if kauen:
        zeilen[8][21] = "."
    for dy, zeile in enumerate(zeilen):
        z = "".join(zeile)
        if dy < 3:                                                 # Geweih wackelt ganz mit
            bild.figur(x + kopf_dx, dy, [z], FARBEN)
        else:
            bild.figur(x, dy, [z[:HALS]], FARBEN)
            if kopf_dx > 0:                                        # Hals füllen, keine Lücke
                bild.figur(x + HALS, dy, [z[HALS]], FARBEN)
            bild.figur(x + HALS + kopf_dx, dy, [z[HALS:]], FARBEN)
    bild.figur(x, 9, LAEUFE[schritt_name], {"f": LAUF})


def spritzer(bild, lx, t):
    """Aufgeworfener Schnee, wenn ein Lauf aus dem tiefen Schnee gezogen wird (t = 0…5)."""
    for vx, vy in ((-0.5, -0.9), (0.4, -1.1), (0.9, -0.7)):
        y = RAND - 1 + vy * t + 0.22 * t * t
        if y < RAND:
            bild.setze(lx + vx * t, y, FLOCKE if t < 3 else FLOCKE_MATT)


def bilder():
    zufall = random.Random(135)
    # Schneewolke beim Schütteln: Start, x und y am Geweih (in der Figur), Tempo seitwärts und hoch
    # (in drei Stößen, im Takt des Schüttelns)
    wolke = []
    for stoss in range(3):
        for _ in range(7):
            wx = 8 + zufall.randrange(16)
            wolke.append((T_SCHUETTELN + 2 + 8 * stoss + zufall.randrange(3), wx, zufall.randrange(3),
                          (wx - 16) * 0.15 + zufall.uniform(-0.4, 0.4), zufall.uniform(-0.3, 0.1)))
    # Schnee, der beim Fressen aus den Zweigen aufs Geweih rieselt: Start, x in der Figur
    rieseln = [(T_FRISST + 6 + 4 * i, 12 + (i * 5) % 11) for i in range(len(VERSCHNEIT))]
    liste = []
    for f in range(255):
        bild = Bild()
        landschaft(bild)
        front = (f - WIND) * WIND_TEMPO if f >= WIND else -99
        for sx in range(0, min(B, spur_bis(f)), 4):              # Spur: Loch an Loch im festen Takt
            if sx > front:
                bild.rechteck(sx, RAND, 2, 1, SPUR)
                bild.rechteck(sx, RAND + 1, 2, 1, SPUR_TIEF)
        if -6 < front < B + 6:                                     # Schneefahnen an der Windfront
            for k, y in ((0, RAND - 1), (-5, RAND - 2), (-11, RAND - 1)):
                bild.rechteck(round(front) + k, y, 2, 1, FLOCKE)
        zug = 1 + (f // 5) % 2 if T_FRISST <= f < T_SATT else 0
        birke(bild, BIRKE_X, zug)
        if T_KOMMT <= f < 253:
            x = round(elch_x(f))
            name = schritt(f)
            dx = (0, 1, 0, -1)[(f // 2) % 4] if T_SCHUETTELN <= f < T_GESCHUETTELT else 0
            if T_FRISST <= f < T_SATT:
                dx = 1
            schnee = sum(1 for start, _ in rieseln if f >= start + 5) if f < T_SCHUETTELN + 3 else 0
            elch(bild, x, name, dx, schnee, kauen=T_FRISST <= f < T_SATT and (f // 3) % 2 == 0)
            if name != "steht":                                    # Schnee spritzt beim Herausziehen
                t = (f - (T_KOMMT if f < T_STEHT else T_GEHT)) % 16
                if t < 6:
                    spritzer(bild, x + 13, t)
                elif 8 <= t < 14:
                    spritzer(bild, x + 4, t - 8)
        for start, rx in rieseln:                                  # rieselt aus den Zweigen aufs Geweih
            t = f - start
            if 0 <= t < 5:
                bild.setze(X_HALT + 1 + rx + math.sin(t) * 0.5, t * 0.3 - 1, FLOCKE)
        for start, wx, wy, vx, vy in wolke:                        # Schneewolke vom Geweih
            t = f - start
            if 0 <= t:
                bremse = 1 - math.exp(-t / 5)                      # stiebt auseinander, bleibt stehen …
                y = wy + vy * 5 * bremse + 0.2 * t                 # … und rieselt langsam herab
                x = X_HALT + wx + vx * 5 * bremse + math.sin(t / 4 + wx) * 0.7
                if y < RAND:
                    bild.setze(x, y, FLOCKE if t < 10 else FLOCKE_MATT)
        liste.append(bild)
    return liste
