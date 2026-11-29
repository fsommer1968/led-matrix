"""Hirsch: Mondnacht auf einer verschneiten Lichtung zwischen dunklen Tannen. Ein großer Rothirsch
tritt langsam hinter den Tannen hervor auf die Lichtung, bleibt stehen und hebt den Kopf, sein
Atem dampft in kleinen Wolken. Er schüttelt das mächtige Geweih, der Schnee darauf rieselt herab,
dann röhrt er mit gestrecktem Hals (großer Atemstoß) und zieht gemächlich nach rechts hinter die
Tannen weiter – 255 Bilder, die Runde schließt ohne Sprung (erstes und letztes Bild zeigen
dieselbe leere Lichtung).

Das Fell ist sehr dunkel (Braun leuchtet auf den LEDs orange) und steht vor dem mondhellen
Schneehang, nicht vor den Tannen; das Geweih ist beige mit hellen Spitzen.

Sparsam gezeichnet (29.11.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum Himmel und Schneehang in waagerechten Streifen,
vier gleiche Tannen, drei Sterne, kein Schneefall außer dem vom Geweih.

0–12     leere Lichtung
12–76    der Hirsch tritt hinter den linken Tannen hervor und schreitet auf die Lichtung
76–106   bleibt stehen, hebt den Kopf; Atemwolken
106–134  schüttelt das Geweih, der Schnee rieselt herab
148–174  röhrt: Hals gestreckt, großer Atemstoß
190–252  zieht nach rechts hinter die Tannen weiter
"""
import math

from basis import B, NACHTBLAU, Bild, dimmen

NAME = "hirsch"
TITEL = "Hirsch auf der Lichtung"
MODELL = "Opus 5.5 hoch"

STERN = (255, 240, 200)
STERNE = [(20, 1, 0, 51), (29, 3, 30, 85), (56, 1, 17, 51)]          # x, y, Phase, Periode (teilt 255)
MOND = (240, 230, 175)
HORIZONT = 4                                   # Oberkante des Schneehangs hinter der Lichtung
KANTE = (215, 225, 250)
HANG = (78, 90, 140)                           # mondheller Hang (große Fläche gedämpft)
BODEN = (105, 118, 165)                        # vorn, etwas heller
TANNE = (0, 70, 30)
STAMM = (33, 19, 8)
TANNEN = (3, 12, 51, 60)                       # alle gleich geformt (Kopien kosten wenig)

FELL = (40, 15, 2)                             # sehr dunkel: auf den LEDs Rotbraun
MAEHNE = (34, 26, 26)                          # Halsmähne grau-dunkel
LAUF = (26, 10, 2)
SPIEGEL = (150, 125, 90)
GEWEIH = (200, 180, 140)
SPITZE = (235, 225, 200)
AUGE = (140, 140, 160)
SCHNEE = (220, 230, 255)
ATEM = [(170, 180, 215), (115, 124, 165), (70, 78, 112)]         # Atemwolke verblasst in Stufen

# Ganze Figur ohne Läufe (Blick nach rechts), Zeilen 0–10; Läufe darunter (Zeilen 11–14).
# g Geweih, t Geweihspitze, w Schnee auf dem Geweih, h Kopf, a Auge, m Mähne, f Fell, s Spiegel
KOPF_HOCH = [
    "........t.t.....t.t...",
    ".......w.g.t...wgg....",
    "..........gg..wg..t...",
    "............gg.g.g....",
    "............mgghhh....",
    "............mmhahhhh..",
    "...........mmmm.......",
    "...ffffffffmmmm.......",
    "..sfffffffffmmm.......",
    "..sffffffffffff.......",
    "...ffffffffffff.......",
]
KOPF_VOR = [                                   # beim Schreiten: Kopf vorgestreckt, etwas tiefer
    "......................",
    "..........t.t.....t.t.",
    ".........w.g.t...wgg..",
    "............gg..wg..t.",
    "..............gg.g.g..",
    "..............mgghhh..",
    ".............mmmhahhhh",
    "...ffffffffmmmmm......",
    "..sfffffffffmmm.......",
    "..sffffffffffff.......",
    "...ffffffffffff.......",
]
ROEHRT = [                                     # Hals gestreckt, Maul offen, Geweih in den Nacken gelegt
    "......................",
    ".......t.t............",
    "........g.t.t.........",
    ".........gg.g.t.......",
    "...........ggg.....h..",
    "............gghahhh...",
    "...........mmmmhh.....",
    "...ffffffffmmmm..h....",
    "..sfffffffffmmm.......",
    "..sffffffffffff.......",
    "...ffffffffffff.......",
]
FIGUREN = {"hoch": KOPF_HOCH, "vor": KOPF_VOR, "roehrt": ROEHRT}
MAUL = {"hoch": (20, 5), "vor": (22, 6), "roehrt": (19, 6)}          # vor der Nase
LAEUFE = {
    "steht": ["...ff......ff...", "...l.l.....l.l..", "...l.l.....l.l..", "...l.l.....l.l.."],
    "a":     ["...ff......ff...", "..l...l...l..l..", "..l...l..l....l.", "..l....l.l....l."],
    "b":     ["...ff......ff...", "...l.l.....l.l..", "...l.l.....l.l..", "...l.l.....l.l.."],
    "c":     ["...ff......ff...", "....ll......ll..", "....ll......ll..", "....ll......ll.."],
}
SCHRITT = ["a", "b", "c", "b"]
FARBEN = {"f": FELL, "h": FELL, "m": MAEHNE, "l": LAUF, "s": SPIEGEL, "g": GEWEIH,
          "t": SPITZE, "a": AUGE, "w": SCHNEE}
# Schnee, der beim Schütteln vom Geweih fällt: Start (Bild), x in der Figur, Startzeile, Drift
RIESELN = [(110, 7, 1, -0.10), (112, 15, 2, 0.12), (114, 16, 1, 0.05), (117, 9, 0, -0.06),
           (119, 18, 0, 0.10), (122, 12, 3, -0.08), (125, 17, 1, 0.04), (128, 10, 1, -0.05)]

T_KOMMT, T_STEHT, T_HEBT = 12, 76, 84
T_SCHUETTELN, T_GESCHUETTELT = 106, 134
T_ROEHREN, T_GEROEHRT, T_GEHT = 148, 174, 190
X_START, TEMPO = -24, 0.7
X_HALT = round(X_START + (T_STEHT - T_KOMMT) * TEMPO)


def tanne(bild, x):
    """Tanne aus Stufen (je drei Zeilen), Schnee an den Astenden und auf der Spitze."""
    for k in range(14):
        halb = min(5, k // 3 + k % 3)
        bild.rechteck(x - halb, k, 2 * halb + 1, 1, TANNE)
        if k % 3 == 2:
            bild.setze(x - halb, k, KANTE)
            bild.setze(x + halb, k, KANTE)
    bild.setze(x, 14, STAMM)
    bild.setze(x, 0, KANTE)


def hirsch_x(f):
    if f < T_STEHT:
        return X_START + (f - T_KOMMT) * TEMPO
    if f < T_GEHT:
        return X_HALT
    return X_HALT + (f - T_GEHT) * TEMPO


def hirsch(bild, x, figur, laeufe, kopf_dx, schnee):
    farben = dict(FARBEN)
    if not schnee:
        farben["w"] = None
    zeilen = FIGUREN[figur]
    bild.figur(x + kopf_dx, 0, zeilen[:7], farben)                 # Kopf und Geweih (wackeln beim Schütteln)
    bild.figur(x, 7, zeilen[7:], farben)
    bild.figur(x, 11, LAEUFE[laeufe], farben)


def wolke(bild, mx, my, alter, gross=False):
    """Atemwolke: quillt vor der Nase auf, steigt leicht, verblasst in drei Stufen."""
    stufe = alter // (5 if gross else 3)
    if stufe > 2:
        return
    x = mx + alter * (0.6 if gross else 0.35)
    y = my - alter * 0.2
    farbe = ATEM[stufe]
    bild.setze(x, y, farbe)
    if alter >= 2:
        bild.setze(x + 1, y, farbe)
    if gross and alter >= 4:
        bild.setze(x, y - 1, farbe)
        bild.setze(x + 1, y - 1, farbe)
        bild.setze(x + 2, y, farbe)


def bilder():
    liste = []
    for f in range(255):
        bild = Bild(NACHTBLAU)
        for sx, sy, phase, periode in STERNE:
            bild.setze(sx, sy, dimmen(STERN, 1.0 if (f + phase) % periode < periode * 0.6 else 0.5))
        bild.kreis(45, 2, 2.2, MOND)                                 # Mond geht über dem Hang auf
        bild.rechteck(0, HORIZONT, B, 1, KANTE)
        bild.rechteck(0, HORIZONT + 1, B, 13 - HORIZONT, HANG)
        bild.rechteck(0, 14, B, 2, BODEN)
        if T_KOMMT <= f < 253:
            x = round(hirsch_x(f))
            if f < T_HEBT or f >= T_GEHT:
                figur = "vor"
            elif T_ROEHREN <= f < T_GEROEHRT:
                figur = "roehrt"
            else:
                figur = "hoch"
            laeufe = SCHRITT[(f // 4) % 4] if f < T_STEHT or f >= T_GEHT else "steht"
            dx = (0, 1, 0, -1)[(f // 2) % 4] if T_SCHUETTELN + 2 <= f < T_GESCHUETTELT - 4 else 0
            if T_HEBT <= f < T_HEBT + 3:                             # hebt den Kopf (Zwischenstufe)
                dx = 1
            hirsch(bild, x, figur, laeufe, dx, schnee=f < T_SCHUETTELN + 4)
            mx, my = x + MAUL[figur][0], MAUL[figur][1]
            if T_ROEHREN + 2 <= f < T_GEROEHRT + 6:                  # Röhren: Stoß um Stoß
                for start in range(T_ROEHREN + 2, min(f + 1, T_GEROEHRT - 6), 3):
                    wolke(bild, mx, my, f - start, gross=True)
            else:
                wolke(bild, mx, my, (f + 7) % 22)                    # ruhiger Atem
            for start, rx, ry, drift in RIESELN:                     # Schnee rieselt vom Geweih
                t = f - start
                if 0 <= t:
                    y = ry + t * 0.6
                    if y < 14:
                        bild.setze(X_HALT + rx + t * drift + math.sin(t / 3) * 0.6, y, SCHNEE)
        for tx in TANNEN:                                            # Tannen vor dem Hirsch
            tanne(bild, tx)
        liste.append(bild)
    return liste
