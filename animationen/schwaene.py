"""Schwäne am See: Nachts im Winterwald liegt ein See, links offenes dunkles Wasser mit Schilf am
verschneiten Ufer, rechts ist er zugefroren. Zwei weiße Höckerschwäne (orange Schnäbel mit schwarzem
Höcker) gleiten ruhig durchs Wasser. Der vordere will aufs Eis: Er schwimmt zur Eiskante, stemmt
sich flatternd hinauf und watschelt stolz los – bis ihm die Füße wegrutschen. Mit gespreizten
Flügeln und Füßen schlittert er dahin, dreht sich um sich selbst, plumpst auf den Bauch und
schlittert, den Hals lang vorgestreckt, bis an die Kante. Dort kippt er kopfüber ins Wasser (kurz
ragt nur noch der Bürzel heraus), taucht auf, schüttelt sich und schwimmt zurück. Der andere hat
sich derweil würdevoll abgewandt, den Schnabel hoch erhoben. Kein Text – 255 Bilder.

0–44     der vordere Schwan schwimmt zur Eiskante, 44–54 schaut er hinauf
54–72    er stemmt sich flatternd aufs Eis, 72–114 watschelt er los
114–132  die Füße rutschen weg, er schlittert mit gespreizten Flügeln
132–147  er dreht sich um sich selbst, 147–151 plumpst er auf den Bauch
151–186  Bauchrutscher bis an die Kante, 186–200 liegt er da und schaut hinunter
200–222  kopfüber ins Wasser, Bürzel hoch, Spritzer und Ringe, er taucht auf und schüttelt sich
222–255  er schwimmt zurück und dreht wieder um
142–216  der hintere Schwan wendet sich würdevoll ab

Die Runde schließt ohne Sprung: Am Ende schwimmt der vordere Schwan wieder an seinem Startplatz,
der hintere treibt auf einer Sinusbahn mit der Rundenlänge; Sterne im Takt von 51 und 85 Bildern.

Sparsam gezeichnet (29.11.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum Himmel, Waldsaum, Ufer, Wasser und Eis als einfarbige
waagerechte Flächen, die Eiskante in nur drei Stufen, drei gleiche Fichtenspitzen, zwei Sterne,
kein Schneefall. Die Schwäne sind fast reinweiß vor dunklem Himmel und Wasser; das Eis gedämpft
hellblau, damit sie sich auch dort abheben. Schilf sehr dunkelbraun (Braun leuchtet auf den LEDs
sonst orange), die Kolben tragen Schnee, das Ufer darunter ist hell.
"""
import math

from basis import B, H, HELLBRAUN, Bild, dimmen

NAME = "schwaene"
TITEL = "Schwan auf dem Eis"
MODELL = "Opus 5.5 hoch"

RUNDE = 255

# ── Farben ─────────────────────────────────────────────────────────
HIMMEL = [(3, 6, 30)] * 3 + [(8, 16, 52)] * 3                   # Zeilen 0–5, zwei deutliche Stufen
SAUM = (0, 36, 22)                                              # Waldsaum am anderen Ufer
UFER = (70, 80, 120)                                            # Schnee am anderen Ufer, gedämpft
WASSER = (0, 14, 42)
WELLE = (25, 55, 100)                                           # Kielwasser, Ringe
EIS = (55, 90, 140)                                             # gedämpft hellblau
EISKANTE = (130, 170, 220)
SCHNEE = (105, 115, 155)                                        # Ufer vorn links, Schnee auf dem Schilf
SCHILF = HELLBRAUN
KOLBEN = (70, 28, 0)
STERN = (255, 240, 200)
STERNE = [(34, 1, 0, 51), (46, 4, 30, 85)]                      # x, y, Phase, Periode (teilt 255)
MOND = (240, 230, 175)
SPRITZER = (170, 210, 255)
STAUB = (200, 215, 245)

FARBEN = {"w": (240, 242, 255), "g": (150, 160, 195), "o": (255, 80, 0), "k": (0, 0, 0),
          "f": (0, 0, 0), "F": (90, 90, 105)}            # f Füße auf dem Eis, F in der Luft vor Dunkel

# ── Schwäne (Blick nach rechts; w weiß, g Flügelschatten, o Schnabel, k Höcker, f Füße) ──
SCHWIMMT = ["......wwk.",
            "......wwoo",
            ".....w....",
            ".....w....",
            ".gww.w....",
            "wwwwwww...",
            ".wwwwww..."]
RUECKBLICK = ["...kww....",                                    # schüttelt sich: Kopf nach hinten
              "..ooww....",
              ".....w....",
              ".....w....",
              ".gww.w....",
              "wwwwwww...",
              ".wwwwww..."]
STOLZ = ["........o.",                                          # Schnabel hoch erhoben
         "......wko.",
         "......ww..",
         ".....w....",
         ".....w....",
         ".gww.w....",
         "wwwwwww...",
         ".wwwwww..."]
KLETTERT = [".......wwk.",
            ".......wwoo",
            "w.....w....",
            "ww...w.....",
            ".wwwwww....",
            "..wwwww....",
            "...f.f....."]
FLATTERT = ["w......wwk.",
            ".w.....wwoo",
            ".ww...w....",
            "..ww.w.....",
            "..wwwww....",
            "...wwww....",
            "....f.f...."]
GEHT = [["......wwk.",
         "......wwoo",
         ".....w....",
         ".....w....",
         ".gww.w....",
         "wwwwwww...",
         ".wwwwww...",
         "...f.f...."],
        ["......wwk.",
         "......wwoo",
         ".....w....",
         ".....w....",
         "gww..w....",
         "wwwwwww...",
         ".wwwwww...",
         "..f...f..."]]
RUTSCHT = [["w...........",                                     # Flügel hoch, Füße gespreizt
            "ww......wwk.",
            ".ww.....wwoo",
            "..ww...w....",
            "...ww..w....",
            "...wwwwww...",
            "....wwwww...",
            "....f...f...",
            "...f.....f.."],
           ["............",                                     # Flügel ausgebreitet
            "........wwk.",
            "........wwoo",
            ".......w....",
            "ww.....w....",
            ".wwwwwwwww..",
            "...wwwwww...",
            "...f....f...",
            "..f......f.."]]
VORN = ["..wkw..",                                              # beim Drehen: von vorn …
        "..wow..",
        "...w...",
        "w..w..w",
        "ww.w.ww",
        ".wwwww.",
        "..www..",
        ".f...f.",
        "f.....f"]
HINTEN = ["..ww...",                                            # … und von hinten
          "..ww...",
          "...w...",
          "w..w..w",
          "ww.w.ww",
          ".wwwww.",
          "..www..",
          ".f...f.",
          "f.....f"]
BAUCH = [".w............",                                      # platt auf dem Bauch, Hals lang
         "f.ww..........",
         ".fwwwwww...wk.",
         "..wwwwwwwwwwoo"]
KIPPT = ["F........",                                           # kippt kopfüber ins Wasser
         ".F.......",
         ".www.....",
         "..wwww...",
         "...wwwww.",
         "......wwo"]
BUERZEL = ["F..",                                               # nur der Bürzel ragt heraus
           "FF.",
           "ww.",
           "www"]

# ── Ablauf ─────────────────────────────────────────────────────────
VORN_Y = 13                                     # Wasserlinie bzw. Füße auf dem Eis
HINTEN_Y = 11                                   # der hintere Schwan
SCHWIMMT_BIS, SCHAUT_BIS, KLETTERT_BIS, WATSCHELT_BIS = 44, 54, 72, 114
RUTSCHT_BIS, DREHT_BIS, PLUMPS_BIS, SCHLITTERT_BIS, LIEGT_BIS = 132, 147, 151, 186, 200
KIPPT_BIS, BUERZEL_BIS, TAUCHT_BIS, SCHUETTELT_BIS, ZURUECK_BIS = 203, 209, 215, 222, 250
START_X, KANTE_X, AUF_EIS_X, WATSCHEL_X, RUTSCH_X, DREH_X = 16, 25, 32, 41, 50, 52
BAUCH_X, ENDE_X, TAUCH_X, IM_WASSER_X = 48, 32, 28, 24
HINTEN_X = 7                                    # der hintere Schwan treibt um diese Stelle
WEG_VON, WEG_BIS = 142, 216                     # … und wendet sich würdevoll ab


def kante(y):
    """Erste Eisspalte in Zeile y (die Eiskante läuft in drei Stufen schräg, wie in der Ferne)."""
    return 36 - (y - 9) // 3


def kulisse():
    bild = Bild(HIMMEL[0])
    for y, farbe in enumerate(HIMMEL):
        bild.rechteck(0, y, B, 1, farbe)
    bild.kreis(55, 2, 1.6, MOND)
    bild.rechteck(0, 6, B, 2, SAUM)
    for x in (11, 27, 45):                                        # drei gleiche Fichtenspitzen
        bild.setze(x, 4, SAUM)
        bild.rechteck(x - 1, 5, 3, 1, SAUM)
    bild.rechteck(0, 8, B, 1, UFER)
    for y in range(9, H):                                         # offenes Wasser, dann Eis
        k = kante(y)
        bild.rechteck(0, y, k, 1, WASSER)
        bild.rechteck(k, y, B - k, 1, EIS)
        bild.setze(k, y, EISKANTE)
    bild.rechteck(0, 13, 6, 3, SCHNEE)                            # verschneites Ufer vorn links
    return bild


def schilf(bild):
    """Schilf vorn am Ufer: drei gleiche Halme mit Kolben, Schnee obenauf (gleiche Spalten sind
    billig; verschieden hohe Halme kosteten rund 4 KB)."""
    for x in (1, 3, 5):
        bild.rechteck(x, 7, 1, 6, SCHILF)
        bild.rechteck(x, 5, 1, 2, KOLBEN)
        bild.setze(x, 4, SCHNEE)


def schwan(bild, x0, unten, zeilen, links=False, tauchen=0, wasserlinie=None):
    """Zeichnet einen Schwan, dessen unterste Zeile in `unten` liegt; was unter der Wasserlinie über
    offenem Wasser liegt, bleibt unsichtbar."""
    breite = max(len(z) for z in zeilen)
    y0 = unten - len(zeilen) + 1 + tauchen
    for dy, zeile in enumerate(zeilen):
        y = y0 + dy
        for dx, c in enumerate(zeile):
            if c == ".":
                continue
            x = x0 + (breite - 1 - dx if links else dx)
            if wasserlinie is not None and y > wasserlinie and x < kante(min(y, H - 1)):
                continue
            bild.setze(x, y, FARBEN[c])


def teilchen(bild, f, start, cx, cy, wurf, farbe):
    """Spritzer oder Eisstaub: Teilchen fliegen im Bogen und fallen wieder."""
    t = f - start
    for vx, vy in wurf:
        x = cx + vx * t
        y = cy - vy * t + 0.12 * t * t
        if y <= cy + 1:
            bild.setze(x, y, farbe)


def welle(bild, x, y, f):
    """Kielwasser: zwei helle Punkte hinter dem Schwan, die sich abwechseln."""
    if x < kante(y):
        bild.setze(x - (f // 4) % 2, y, WELLE)
        bild.setze(x - 3 + (f // 4) % 2, y, WELLE)


def gleiten(f, a, b, x_a, x_b, kurve=1.0):
    u = min(1.0, max(0.0, (f - a) / (b - a)))
    return x_a + (x_b - x_a) * u ** kurve


def vorderer(bild, f):
    if f < SCHWIMMT_BIS:                                              # schwimmt zur Kante
        x = round(gleiten(f, 0, SCHWIMMT_BIS, START_X, KANTE_X))
        welle(bild, x, VORN_Y + 1, f)
        schwan(bild, x, VORN_Y, SCHWIMMT, wasserlinie=VORN_Y)
    elif f < SCHAUT_BIS:                                              # schaut aufs Eis
        schwan(bild, KANTE_X, VORN_Y, SCHWIMMT, wasserlinie=VORN_Y)
    elif f < KLETTERT_BIS:                                            # stemmt sich flatternd hinauf
        x = round(gleiten(f, SCHAUT_BIS, KLETTERT_BIS, KANTE_X, AUF_EIS_X))
        schwan(bild, x, VORN_Y, FLATTERT if (f // 3) % 2 else KLETTERT, wasserlinie=VORN_Y)
        if f < KLETTERT_BIS - 6:
            teilchen(bild, f, SCHAUT_BIS + (f - SCHAUT_BIS) // 6 * 6, 33, 12,
                     ((-0.6, 0.7), (0.3, 0.9)), SPRITZER)
    elif f < WATSCHELT_BIS:                                           # watschelt stolz los
        x = round(gleiten(f, KLETTERT_BIS, WATSCHELT_BIS, AUF_EIS_X, WATSCHEL_X))
        schwan(bild, x, VORN_Y, GEHT[(f // 4) % 2])
    elif f < RUTSCHT_BIS:                                             # Füße rutschen weg
        x = round(gleiten(f, WATSCHELT_BIS, RUTSCHT_BIS, WATSCHEL_X, RUTSCH_X, 1.6))
        schwan(bild, x, VORN_Y, RUTSCHT[(f // 2) % 2])
    elif f < DREHT_BIS:                                               # dreht sich um sich selbst
        x = round(gleiten(f, RUTSCHT_BIS, DREHT_BIS, RUTSCH_X, DREH_X))
        phase = (f - RUTSCHT_BIS) // 2 % 4
        if phase == 0:
            schwan(bild, x + 2, VORN_Y, VORN)
        elif phase == 1:
            schwan(bild, x, VORN_Y, RUTSCHT[0], links=True)
        elif phase == 2:
            schwan(bild, x + 2, VORN_Y, HINTEN)
        else:
            schwan(bild, x, VORN_Y, RUTSCHT[1])
    elif f < PLUMPS_BIS:                                              # plumpst auf den Bauch
        hoch = (2, 1, 0, 0)[f - DREHT_BIS]
        schwan(bild, BAUCH_X, VORN_Y - hoch, BAUCH, links=True)
        teilchen(bild, f, DREHT_BIS + 1, BAUCH_X + 6, 13, ((-0.8, 0.6), (0.9, 0.7), (0.2, 1.0)), STAUB)
    elif f < SCHLITTERT_BIS:                                          # Bauchrutscher bis zur Kante
        u = (f - PLUMPS_BIS) / (SCHLITTERT_BIS - PLUMPS_BIS)
        x = round(BAUCH_X + (ENDE_X - BAUCH_X) * (1 - (1 - u) ** 2))
        schwan(bild, x, VORN_Y, BAUCH, links=True)
        if u < 0.8 and f % 3:
            bild.setze(x + 14 + (f % 2), 13, STAUB)
    elif f < LIEGT_BIS:                                               # liegt da und schaut hinunter
        schwan(bild, ENDE_X, VORN_Y, BAUCH, links=True)
    elif f < KIPPT_BIS:                                               # kippt kopfüber
        schwan(bild, TAUCH_X, VORN_Y + 1, KIPPT, links=True, wasserlinie=VORN_Y)
    elif f < BUERZEL_BIS:                                             # nur der Bürzel ragt heraus
        schwan(bild, TAUCH_X + 2, VORN_Y, BUERZEL, links=True)
        teilchen(bild, f, KIPPT_BIS, TAUCH_X + 1, 12,
                 ((-0.9, 0.8), (-0.3, 1.1), (0.4, 1.0), (0.8, 0.6)), SPRITZER)
    elif f < SCHUETTELT_BIS:                                          # taucht auf, schüttelt sich
        tauchen = max(0, TAUCHT_BIS - f) // 2
        zeilen = RUECKBLICK if f >= TAUCHT_BIS and (f // 2) % 2 else SCHWIMMT
        schwan(bild, IM_WASSER_X, VORN_Y, zeilen, links=True, tauchen=tauchen, wasserlinie=VORN_Y)
        if f >= TAUCHT_BIS:                                           # Tropfen fliegen vom Kopf
            teilchen(bild, f, TAUCHT_BIS, IM_WASSER_X + 2, 8, ((-0.6, 0.5), (0.7, 0.6)), SPRITZER)
    else:                                                             # schwimmt zurück
        x = round(gleiten(f, SCHUETTELT_BIS, ZURUECK_BIS, IM_WASSER_X, START_X))
        links = f < ZURUECK_BIS
        if links and f < ZURUECK_BIS - 2:
            welle(bild, x + 12, VORN_Y + 1, f)
        schwan(bild, x, VORN_Y, SCHWIMMT, links=links, wasserlinie=VORN_Y)
    if KIPPT_BIS <= f < SCHUETTELT_BIS + 8:                           # Ringe laufen aus
        r = (f - KIPPT_BIS) // 3
        for x in (TAUCH_X - 1 - r, TAUCH_X + 4 + r):
            if x < kante(VORN_Y + 1):
                bild.setze(x, VORN_Y + 1, WELLE)


def hinterer(bild, f):
    x = HINTEN_X + round(2 * math.sin(2 * math.pi * f / RUNDE))
    if WEG_VON <= f < WEG_BIS:
        schwan(bild, x, HINTEN_Y, STOLZ, links=True, wasserlinie=HINTEN_Y)
    else:
        schwan(bild, x, HINTEN_Y, SCHWIMMT, wasserlinie=HINTEN_Y)


def bilder():
    grund = kulisse()
    liste = []
    for f in range(RUNDE):
        bild = Bild()
        bild.px = [zeile[:] for zeile in grund.px]
        for x, y, phase, periode in STERNE:                           # wenige Sterne, funkeln langsam
            bild.setze(x, y, dimmen(STERN, 1.0 if (f + phase) % periode < periode * 0.6 else 0.5))
        hinterer(bild, f)
        vorderer(bild, f)
        schilf(bild)
        liste.append(bild)
    return liste
