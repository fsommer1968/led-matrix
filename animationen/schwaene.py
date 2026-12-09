"""Schwäne am eisfreien Ufer: Zwei Schwäne schwimmen im offenen Wasser, die Hälse zum Herz geneigt.
Der eine nimmt flügelschlagend Anlauf, hebt ab, setzt auf dem Eis auf, schlittert mit rudernden
Flügeln weiter, die Füße rutschen ihm weg und er landet auf dem Hintern, Füße in der Luft, Sterne
kreisen um den Kopf; der andere schlägt vor Vergnügen mit den Flügeln. Dann rappelt er sich auf,
watschelt zurück, plumpst ins Wasser und schwimmt wieder zum Partner – 255 Bilder, nahtlose Runde.

Sparsam gezeichnet: Jedes Bild wird einzeln und spaltenweise komprimiert, die Matrix speichert nur
80 KB. Darum Himmel, Wasser und Eis als ruhige Flächen mit gleichen Nachbarspalten, ein flacher
Waldsaum mit drei Fichten, zwei Sterne, Mond, Stern und Eisglanz in den Spalten der Fichten,
keine Spiegelungen; die Bytes gehen an die Schwäne.
Füße orange wie der Schnabel (echte Schwanenfüße sind schwarz und wären auf LEDs unsichtbar).
"""
import math

from basis import GELB, NACHTBLAU, ORANGE, ROT, SCHWARZ, WEISS, Bild, dimmen

NAME = "schwaene"
TITEL = "Schwan auf dem Eis"
MODELL = "Fable xhigh"

SAUM = (0, 48, 24)                             # Waldsaum am anderen Ufer
HAUBE = (150, 165, 205)                        # Schnee auf den Fichtenspitzen
WASSER = (0, 8, 52)
WELLE = (0, 60, 150)
EIS = (50, 95, 135)                            # große Fläche, gedämpft
EISRAND = (150, 195, 235)                      # hintere Kante und Bruchkante zum Wasser
GLANZ = (95, 145, 190)
SCHATTEN = (150, 165, 205)                     # Flügelkante im weißen Gefieder
MOND = (240, 230, 170)
STERN = (255, 240, 200)
# Sterne, Fichten, Glanz und Wellen teilen sich Spalten (Mond über Fichte, Stern über Fichte,
# Glanz unter Fichte): Jede zusätzliche Spalte, die von ihren Nachbarn abweicht, kostet Bytes.
STERNE = [(21, 1, 0, 51), (58, 0, 30, 85)]     # x, y, Phase, Periode (Teiler von 255)
FICHTEN = [3, 20, 41]

UFER_Y = 8                                     # Waldsaum Zeilen 8 und 9
SEE_Y = 10                                     # ab hier Wasser bzw. Eis
KANTE_X = 32                                   # links davon offenes Wasser, rechts Eis
BAUCH = 12                                     # unterste Zeile eines schwimmenden Schwans
FUSS = 13                                      # Zeile der Füße auf dem Eis

FARBEN = {"w": WEISS, "s": SCHATTEN, "o": ORANGE, "k": SCHWARZ}

# Alle Schwäne blicken nach rechts, 15 Spalten breit, der Rumpf liegt immer in den Spalten 2–10
# (gespiegelt: 4–12). w weiß, s Flügelkante, o Schnabel und Füße, k schwarzer Höcker.
KOPF = ["........ww.....",
        "........wkoo...",
        ".......w.......",
        ".......w.......",
        "........w......"]
RUMPF = ["..w..wwwww.....",
         "..wwwsssswww...",
         "..wwwwwwwww....",
         "...wwwwwww....."]
SCHWIMMT = KOPF + RUMPF
# Flügel hochgerissen (über die oberen Zeilen gelegt)
FLUEGEL = ["....s..........",
           "...sw..........",
           "...ww..........",
           "...www.........",
           "....ww.........",
           "..w.wwwwww.....",
           "..wwwwwwwww...."]
# Hals zum Herz geneigt: Bogen nach vorn, Kopf hängt herab
HERZ = ["..........ww...",
        ".........w.ww..",
        "........w..wk..",
        "........w...o..",
        "........w......"] + RUMPF
# Anlauf und Flug: Hals nach vorn gestreckt, Flügel oben und unten
FLUG_AUF = ["....s..........",
            "...sw..........",
            "...ww......ww..",
            "...www.....wkoo",
            "....ww....w....",
            "..w.www..w.....",
            "..wwwwwwww.....",
            "..wwwwwwwww....",
            "...wwwwwww....."]
FLUG_AB = ["...........ww..",
           "...........wkoo",
           "..........w....",
           "..w..wwwww.....",
           "..wwwwwwwww....",
           "..wwwwswwww....",
           "...wwwswww.....",
           "...wwws........",
           "....ws........."]                    # Bauch in der drittletzten Zeile
# auf dem Eis: stehen und watscheln (Fußzeilen wechseln)
BEINE = [[".....o..o......", ".....oo.oo....."],
         [".....o..oo.....", ".....oo........"],
         [".....o..o......", ".....oo.oo....."],
         ["....oo..o......", "........oo....."]]
STEHT = [SCHWIMMT + b for b in BEINE]
# schlittern: nach hinten gelehnt, Füße voraus, Flügel rudern
RUTSCHT = [["..s............",
            ".sw....ww......",
            ".ww....wkoo....",
            ".www..w........",
            "..ww..w........",
            "..wwwww........",
            "..wwwwwwww.....",
            "..wwwwwwwww....",
            "...wwwwwww.....",
            "......o..o.....",
            ".......oo.oo..."],
           ["...............",
            ".......ww......",
            ".......wkoo....",
            "......w........",
            "ss....w........",
            ".sww.ww........",
            "..wwwwwwww.....",
            "..wwwwwwwww....",
            "...wwwwwww.....",
            ".......o..o....",
            "........oo.oo.."]]
# auf dem Hintern: Füße in der Luft, ein Flügel absteht, Hals wackelt
SITZT = [["......ww.......",
          "......wkoo.....",
          "......w......oo",
          ".s....w......oo",
          ".ss..ww.....o..",
          "..swwwwwww.o.oo",
          "..wwwwwwwwwwooo",
          "..wwwwwwwwww...",
          "...wwwwwww....."],
         [".....ww........",
          ".....wkoo......",
          "......w......oo",
          ".s....w......oo",
          ".ss..ww.....o..",
          "..swwwwwww.o.oo",
          "..wwwwwwwwwwooo",
          "..wwwwwwwwww...",
          "...wwwwwww....."]]
HERZCHEN = ["r.r", "rrr", ".r."]

FICHTE = [(0, -2, HAUBE), (-1, -1, SAUM), (0, -1, SAUM), (1, -1, SAUM)]
EISGLANZ = [(40, 12, 3), (41, 14, 2)]                                # x, y, Länge
RUHE_WELLEN = [[(19, 14)], [(20, 11)]]                               # zwei Lagen im Wechsel


def weich(t):
    t = max(0.0, min(1.0, t))
    return t * t * (3 - 2 * t)


def kante(y):
    """Bruchkante des Eises: eine Stufe (zwei Spalten statt drei)."""
    return KANTE_X + (y >= SEE_Y + 3)


def kulisse(f):
    bild = Bild(NACHTBLAU)
    for x, y, phase, periode in STERNE:
        bild.setze(x, y, dimmen(STERN, 1.0 if (f + phase) % periode < periode * 0.6 else 0.5))
    bild.figur(2, 0, [".mm", "mm.", ".mm"], {"m": MOND})
    bild.rechteck(0, UFER_Y, 64, 2, SAUM)
    for x in FICHTEN:
        for dx, dy, farbe in FICHTE:
            bild.setze(x + dx, UFER_Y + dy, farbe)
    bild.rechteck(0, SEE_Y, 64, 6, WASSER)
    for y in range(SEE_Y, 16):
        k = kante(y)
        bild.rechteck(k + 1, y, 64 - k - 1, 1, EIS)
        bild.setze(k, y, EISRAND)
    bild.rechteck(KANTE_X + 1, SEE_Y, 64 - KANTE_X - 1, 1, EISRAND)
    for x, y, n in EISGLANZ:
        bild.rechteck(x, y, n, 1, GLANZ)
    for x, y in RUHE_WELLEN[(f // 16) % 2]:                          # ruhige Wellen, wechseln langsam
        bild.rechteck(x, y, 2, 1, WELLE)
    return bild


def schwan(bild, zeilen, x0, unten, links=False):
    bild.figur(x0, unten - len(zeilen) + 1, zeilen, FARBEN, spiegeln=links)


def mit_fluegel(zeilen):
    """Legt den hochgerissenen Flügel über einen Schwan mit normalem Hals."""
    neu = []
    for i, zeile in enumerate(zeilen):
        if i < len(FLUEGEL):
            zeile = "".join(a if a != "." else b for a, b in zip(FLUEGEL[i], zeile))
        neu.append(zeile)
    return neu


SCHWIMMT_FLATTERT = mit_fluegel(SCHWIMMT)
STEHT_FLATTERT = mit_fluegel(STEHT[0])


def kielwelle(bild, x0, links):
    """Kleine Bugwelle vor und Kielwasser hinter dem schwimmenden Schwan."""
    vorn, hinten = (x0 + 3, x0 + 14) if links else (x0 + 11, x0)
    bild.setze(vorn, BAUCH, WELLE)
    bild.rechteck(min(hinten, hinten + (1 if links else -1)), BAUCH + 1, 2, 1, WELLE)


def spritzer(bild, punkte, farbe=WEISS):
    for x, y in punkte:
        bild.setze(x, y, farbe)


def partner(bild, f):
    """Der zweite Schwan bleibt links im Wasser, neigt den Hals zum Herz und flattert vor Vergnügen."""
    if f >= 244 or f < 8:
        schwan(bild, HERZ, 1, BAUCH)
    elif 92 <= f < 140 and (f // 4) % 2:
        schwan(bild, SCHWIMMT_FLATTERT, 1, BAUCH)
    else:
        schwan(bild, SCHWIMMT, 1, BAUCH)


def held(bild, f):
    if f >= 244 or f < 8:                                            # Herz: beide neigen die Hälse
        schwan(bild, HERZ, 12, BAUCH, links=True)
        t = (f - 248) % 255
        if t < 12:                                                   # Herzchen steigt auf
            bild.figur(13, 2 - min(2, t // 3), HERZCHEN, {"r": ROT if t < 9 else dimmen(ROT, 0.5)})
    elif f < 12:
        schwan(bild, SCHWIMMT, 12, BAUCH, links=True)
    elif f < 22:                                                     # dreht sich zum Eis
        schwan(bild, SCHWIMMT, 14, BAUCH)
    elif f < 44:                                                     # Anlauf: flügelschlagend übers Wasser
        t = (f - 22) / 22
        x0 = 14 + round(11 * t * t)
        bauch = BAUCH - round(2 * t)
        if ((f - 22) // 3) % 2 == 0:
            schwan(bild, FLUG_AUF, x0, bauch)
        else:
            schwan(bild, FLUG_AB, x0, bauch + 2)
        spritzer(bild, [(x0 + 1 - 3 * k, BAUCH - (f + k) % 2) for k in range(1 + (f > 30))], EISRAND)
        bild.rechteck(x0 - 3, BAUCH + 1, 4, 1, WELLE)
    elif f < 54:                                                     # hebt ab und fliegt über die Kante
        t = (f - 44) / 10
        x0 = 25 + round(8 * t)
        bauch = (10, 9, 9, 8, 8, 8, 9, 9, 10, 10)[f - 44]
        if ((f - 44) // 3) % 2 == 0:
            schwan(bild, FLUG_AUF, x0, bauch)
        else:
            schwan(bild, FLUG_AB, x0, bauch + 2)
    elif f < 82:                                                     # setzt auf und schlittert
        t = (f - 54) / 28
        x0 = 33 + round(10 * (1 - (1 - t) ** 1.6))
        schwan(bild, RUTSCHT[((f - 54) // 4) % 2], x0, FUSS)
        spritzer(bild, [(x0 + 12 + (f % 2), FUSS - 1 - (f % 3 == 0))], EISRAND)
        if f < 76:                                                   # Schleifspur hinter den Füßen
            bild.rechteck(x0 + 1 - f % 2, FUSS, 4, 1, EISRAND)
    elif f < 88:                                                     # die Füße fliegen hoch
        x0 = 43 + (f - 82) // 4
        schwan(bild, SITZT[0], x0, FUSS - (1, 2, 2, 2, 1, 0)[f - 82])
    elif f < 140:                                                    # plumpst auf den Hintern, rutscht aus
        t = (f - 88) / 18
        x0 = 44 + round(3 * (1 - (1 - min(1, t)) ** 2))
        schwan(bild, SITZT[(f // 6) % 2 if f >= 104 else 0], x0, FUSS)
        if f < 93:                                                   # Aufprall
            d = f - 88
            spritzer(bild, [(x0 - d, FUSS - d // 2), (x0 + 1, FUSS - 2 - d), (x0 + 13 + d // 2, FUSS + 1)], EISRAND)
        elif f < 106:
            spritzer(bild, [(x0 + 12 + f % 2, FUSS)], EISRAND)
            bild.rechteck(x0 - 2 + f % 2, FUSS, 3, 1, EISRAND)       # Schleifspur hinter dem Hintern
        if f >= 100:                                                 # Sterne kreisen um den Kopf
            for k in range(3):
                w = f * 0.32 + k * 2.1
                bild.setze(x0 + 6.5 + 4.2 * math.cos(w), 3.4 + 1.4 * math.sin(w), GELB)
    elif f < 158:                                                    # rappelt sich auf, schüttelt sich
        flattert = 143 <= f < 155 and ((f - 143) // 3) % 2 == 0
        schwan(bild, STEHT_FLATTERT if flattert else STEHT[0], 47, FUSS)
    elif f < 210:                                                    # watschelt zurück zur Kante
        t = max(0.0, (f - 160) / 50)
        x0 = 45 - round(16 * t)
        schwan(bild, STEHT[((f - 160) // 4) % 4 if f >= 160 else 0], x0, FUSS, links=True)
    elif f < 220:                                                    # rutscht ins Wasser
        t = (f - 210) / 10
        x0 = 29 - round(8 * t)
        if f < 213:
            schwan(bild, STEHT[0], x0, FUSS, links=True)
        else:
            schwan(bild, SCHWIMMT, x0, BAUCH, links=True)
            d = f - 213
            spritzer(bild, [(x0 + 2 - d // 2, BAUCH - 1 - d % 3), (x0 + 13 + d // 2, BAUCH - d % 2)], EISRAND)
            bild.rechteck(x0 + 1, BAUCH + 1, 3, 1, WELLE)
            bild.rechteck(x0 + 12, BAUCH + 1, 3, 1, WELLE)
    else:                                                            # schwimmt zum Partner zurück
        x0 = 21 - round(9 * weich((f - 220) / 20))
        schwan(bild, SCHWIMMT, x0, BAUCH, links=True)
        if f < 240:
            kielwelle(bild, x0, True)


def bilder():
    liste = []
    for f in range(255):
        bild = kulisse(f)
        partner(bild, f)
        held(bild, f)
        liste.append(bild)
    return liste
