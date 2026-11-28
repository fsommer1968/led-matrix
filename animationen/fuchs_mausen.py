"""Fuchs beim Mausen: verschneite Lichtung vor dem dunklen Waldsaum, Mond und drei Sterne, vorn
rechts eine verschneite Tanne. Eine Maus guckt aus dem Schnee und taucht ab, als ein Fuchs von links
heranschnürt. Er bleibt stehen, reckt den Hals und spitzt die Lauscher – unter dem Schnee raschelt
es –, schleicht näher, duckt sich, wackelt mit dem Hinterteil und springt im hohen Bogen vor dem
Mond vorbei kopfüber in den Schnee (Mäusesprung). Die Maus ist da längst unter dem Schnee
weitergehuscht. Erst strampeln noch die Hinterläufe, dann schaut nur die Rute heraus und wedelt,
während er gräbt; daneben guckt die Maus aus dem Schnee, sieht zu und kichert. Der Fuchs kommt mit
einer Schneehaube wieder hoch, schüttelt sich, schaut ins leere Loch und trottet mit hängendem Kopf
hinter der Tanne davon. Die Maus guckt ihm aus seinem Loch nach; ein Windstoß verweht Loch und
Spuren – Anfang und Ende zeigen dieselbe leere Lichtung, 255 Bilder.

Der Fuchs ist mit Absicht leuchtend orange (auf den LEDs gewollt).

Sparsam gezeichnet (27.11.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum einfarbiger Himmel und Schnee, ein durchgehender
Waldsaum mit nur zwei gleichen Fichten abseits vom Fuchs (jede Schräge kostet je Spalte), eine
einzige Tanne vorn, drei Sterne, kein Schneefall; die Spuren liegen im festen Vierertakt (gleiche
Spalten wiederholen sich), der Fuchs hat einen geraden Rücken.
"""
from basis import B, H, NACHTBLAU, WEISS, Bild, dimmen

NAME = "fuchs_mausen"
TITEL = "Fuchs beim Mäusesprung"

SY = 12                                        # Oberkante des Schnees; darunter drei Zeilen Schnee
KANTE = (215, 225, 250)
BODEN = (78, 90, 140)                          # große Fläche gedämpft
SPUR = (105, 118, 175)                         # Trittsiegel in der Kante
LOCH = (20, 26, 60)                            # das Schneeloch: dunkel
SAUM_OBEN = 9                                  # Waldsaum hinten: Zeilen 9 bis 11, durchgehend
WALD = (0, 52, 26)
FICHTEN = [(27, 4), (49, 4)]                   # Mitte x, Höhe über dem Saum (gleich geformt, abseits vom Fuchs)
TANNE_X, TANNE_HOCH = 60, 10                   # vorn rechts: verschneite Tanne, der Fuchs geht dahinter ab
TANNE = (0, 115, 45)
STAMM = (33, 19, 8)
MOND = (240, 230, 170)
MOND_X, MOND_Y = 31, 2                         # der Fuchs springt am höchsten Punkt vor dem Mond vorbei
STERN = (255, 240, 200)
STERNE = [(13, 1, 0, 51), (43, 1, 30, 85), (52, 3, 20, 51)]          # x, y, Phase, Periode (teilen 255)
FUCHS = (255, 105, 0)                          # leuchtend orange
FUCHS_DUNKEL = (160, 60, 0)                    # abgewandte Läufe
NASE = (60, 30, 15)
MAUS = (150, 150, 165)
MAUS_OHR = (255, 110, 150)
FARBEN = {"f": FUCHS, "t": FUCHS, "e": FUCHS, "d": FUCHS_DUNKEL, "w": WEISS, "a": NASE, "k": NASE,
          "m": MAUS, "o": MAUS_OHR, "x": (10, 10, 20)}

# Fuchs (Blick nach rechts): f Fell, t Rute, w weiß, d abgewandte Läufe, e Lauscher, a Auge, k Nase
TRAB_A = ["............e.e.",
          "...........ffff.",
          "...........fafwk",
          ".ttt.ffffffffww.",
          "wttttffffffff...",
          "wwttt.d.f.d.f...",
          ".....d..f.d..f.."]
STEHT = ["............e.e.",
         "...........ffff.",
         "...........fafwk",
         ".ttt.ffffffffww.",
         "wttttffffffff...",
         "wwttt.d.f.d.f...",
         "......d.f.d.f..."]
LAUSCHT = ["............e.e.",                # reckt den Hals
           "...........ffff.",
           "...........fafwk",
           "...........ffww.",
           ".ttt.ffffffffw..",
           "wttttffffffff...",
           "wwttt.d.f.d.f...",
           "......d.f.d.f..."]
OHR = ["...........e..e.",                    # … und dreht einen Lauscher
       "...........ffff.",
       "...........fafwk",
       "...........ffww.",
       ".ttt.ffffffffw..",
       "wttttffffffff...",
       "wwttt.d.f.d.f...",
       "......d.f.d.f..."]
FIXIERT = [".ww..............",               # Kopf gesenkt und vorgestreckt, Rute steif nach oben
           ".ttt.........e.e.",
           "..ttt.......ffff.",
           "..tttffffffffafwk",
           "...ttffffffffww..",
           "......d.f.d.f....",
           "......d.f.d.f...."]
SCHLEICHT = [".ww..............",             # … und hebt die Vorderpfote
             ".ttt.........e.e.",
             "..ttt.......ffff.",
             "..tttffffffffafwk",
             "...ttffffffffww..",
             "......d.f.d.ff...",
             "......d.f.d......"]
DUCKT = [".ww..............",                 # geduckt zum Sprung
         ".ttt.............",
         "..ttt........e.e.",
         "..tttfff....ffff.",
         "...ttffffffffafwk",
         ".....ffffffffww..",
         "......dff.dff...."]
DUCKT_2 = ["..ww.............",               # … und wackelt mit dem Hinterteil
           "..ttt............",
           "...ttt.......e.e.",
           "...ttfff....ffff.",
           "...ttffffffffafwk",
           ".....ffffffffww..",
           ".....dff..dff...."]
ABSPRUNG = [".........e.e.",                  # stößt sich ab, schräg nach oben
            "........ffff.",
            "........fafwk",
            ".......fffww.",
            ".....ffff.d..",
            "...fffff.d...",
            ".tfffff......",
            "wttt.fd......",
            "wwt.f.d......"]
FLUG = ["...........e.e..",                   # gestreckt im Steigen
        "..........ffff..",
        "......fffffafwk.",
        "..ttffffffffww..",
        "wttt.d.....dd...",
        "ww..d..........."]
GIPFEL = ["......fffff.....",                 # höchster Punkt: Rücken rund, die Nase zeigt schon nach unten
          "wtttfffffffff...",
          "wwtttff.dd.ffe.e",
          "...........ffff.",
          "...........fafwk",
          "............ww.."]
STURZ = ["ww...........",                     # schräg nach unten, Vorderpfote voraus
         "wtt..........",
         ".ttt.........",
         "..tfff.......",
         ".d.ffff......",
         "..d.ffff.e...",
         ".....fffffe..",
         "......ffaff..",
         ".......dfww..",
         "........d.k.."]
KOPFUEBER = ["..ww..",                        # senkrecht, Kopf voran (Bauch links, Rücken rechts)
             "..tt..",
             "..ttt.",
             "d.ttt.",
             ".dfff.",
             "..fff.",
             "..fffe",
             "..fff.",
             "..fafe",
             "..wwf.",
             "..k..."]
# die Hinterläufe strampeln noch über dem Schnee
STRAMPELT_A = ["......ww.",
               "..f...tt.",
               "..f..ttt.",
               "d.f..ttt.",
               ".dfffff..",
               "..fffff.."]
STRAMPELT_B = ["......ww.",
               "...d..tt.",
               "...d.ttt.",
               "ff.d.ttt.",
               "..fffff..",
               "..fffff.."]
STRAMPELT_C = ["......ww.",                   # … und erlahmen
               "......tt.",
               ".....ttt.",
               ".....ttt.",
               ".dfffff..",
               "..fffff.."]
# nur die Rute schaut aus dem Loch: gerade, nach links und nach rechts gebogen
RUTE_M = [".ww.",
          ".ww.",
          ".tt.",
          "tttt",
          "tttt",
          "tttt",
          ".tt."]
RUTE_L = ["ww....",
          "wwt...",
          ".ttt..",
          "..ttt.",
          "..tttt",
          "..tttt",
          "...tt."]
RUTE_R = ["....ww",
          "...tww",
          "..ttt.",
          ".ttt..",
          "tttt..",
          "tttt..",
          ".tt..."]
RAUS = ["ww...........",                      # stemmt sich rückwärts heraus, Kopf noch im Loch
        "wtttfff......",
        ".ttfffffff...",
        "...ffffffff..",
        "...d.f..ffff.",
        "...d.f...fff."]
SITZT = [".....e.e..",
         ".....ffff.",
         ".....fafwk",
         ".....ffww.",
         "....fffw..",
         "...ffffw..",
         "..fffff...",
         "wttfff.f.."]
HAUBE = ["....wwww..",                        # mit Schneehaube auf Kopf und Nase
         "....wwwww.",
         ".....fafww",
         ".....ffww.",
         "....fffw..",
         "...ffffw..",
         "..fffff...",
         "wttfff.f.."]
SCHUETTELT = ["....e.e...",                   # schüttelt den Kopf
              "....ffff..",
              "....fafwk.",
              "....ffww..",
              "....fffw..",
              "...ffffw..",
              "..fffff...",
              "wttfff.f.."]
INS_LOCH = ["..........",                     # beugt sich über das Loch
            "......e.e.",
            ".....ffff.",
            "....fffafw",
            "....ffffwk",
            "...ffff...",
            "..fffff...",
            "wttfff.f.."]
TRAURIG = ["..........",                      # Kopf hängt, Ohren angelegt
           "..........",
           "....effff.",
           ".....fafwk",
           "....fffww.",
           "...ffffw..",
           "..fffff...",
           "wttfff.f.."]
TROTTET_A = ["............e....",             # zieht ab: Kopf und Rute hängen, Ohren angelegt
             ".....fffffffffff.",
             ".ttttffffffffafwk",
             "wtttt.d.f.d.f.ww.",
             "wwt..d..f.d..f..."]
TROTTET_B = ["............e....",
             ".....fffffffffff.",
             ".ttttffffffffafwk",
             "wtttt.d.f.d.f.ww.",
             "wwt...d.f.d.f...."]
MAUS_GUCKT = ["o.o",
              "mmm",
              "xmx"]

# Drehbuch
STAND_X, SPRUNG_X = 2, 8                       # hier bleibt der Fuchs stehen, von hier springt er (linke Spalte)
LOCH_X = 42                                    # Mitte des Schneelochs
MAUS_X = 52                                    # dorthin huscht die Maus unter dem Schnee
TEMPO = 0.6
ANKUNFT, LAUSCHEN, FIXIEREN, SCHLEICHEN, DUCKEN = 30, 36, 56, 62, 80
SPRUNG, STRAMPELN, VERSINKEN, RUTE = 92, 107, 118, 121
RAUS_AB, SITZ_AB, GEHT_AB, WIND_AB = 162, 172, 210, 237
SITZ_X = LOCH_X - 11
GEHT_TEMPO = 1.1
MAEUSE = [(3, 21, LOCH_X - 1),                 # von, bis, x: guckt aus dem Schnee, bis der Fuchs kommt
          (142, 164, MAUS_X),                  # sieht dem Graben zu
          (226, 243, LOCH_X - 1)]              # guckt dem Fuchs aus seinem Loch nach
# Mäusesprung, Bild für Bild: Figur, linke Spalte, obere Zeile. Der Fuchs dreht sich über den
# höchsten Punkt und taucht mit der Nase voran ein (die senkrechte Figur steckt gleich im Schnee).
FLUGBAHN = [(ABSPRUNG, 10, 3), (ABSPRUNG, 12, 2), (ABSPRUNG, 14, 1),
            (FLUG, 14, 1), (FLUG, 16, 0), (FLUG, 18, 0),
            (GIPFEL, 19, 0), (GIPFEL, 21, 0), (GIPFEL, 23, 0),
            (STURZ, 28, 0), (STURZ, 30, 1), (STURZ, 31, 2),
            (KOPFUEBER, LOCH_X - 3, 2), (KOPFUEBER, LOCH_X - 3, 4), (KOPFUEBER, LOCH_X - 3, 6)]
EINTAUCHEN = SPRUNG + 12                       # ab hier gibt es das Loch
BOGEN = [2, 4, 5, 5, 4, 2, 0]                  # Flughöhe aufstiebenden Schnees, Bild für Bild
# Schneefahnen im Wind: Abstand zur Front, Höhe über dem Schnee, Länge, Farbe
FAHNEN = [(0, 1, 4, KANTE), (-4, 3, 3, SPUR), (-8, 2, 4, KANTE), (-13, 1, 3, SPUR), (-16, 4, 2, SPUR),
          (-20, 2, 2, SPUR)]
assert SPRUNG + len(FLUGBAHN) == STRAMPELN


def zeichne(bild, x0, y0, zeilen, unter=H):
    """Sprite aus Zeichen; '.' = durchsichtig. Zeilen ab `unter` bleiben weg (stecken im Schnee)."""
    for dy, zeile in enumerate(zeilen):
        if y0 + dy >= unter:
            break
        for dx, c in enumerate(zeile):
            if c != ".":
                bild.setze(x0 + dx, y0 + dy, FARBEN[c])


def auf_schnee(bild, x0, zeilen):
    zeichne(bild, x0, SY - len(zeilen), zeilen)


def grund(bild, f):
    for x, y, phase, periode in STERNE:                              # wenige Sterne, funkeln langsam
        bild.setze(x, y, dimmen(STERN, 1.0 if (f + phase) % periode < periode * 0.6 else 0.5))
    bild.kreis(MOND_X, MOND_Y, 2.2, MOND)
    bild.rechteck(0, SAUM_OBEN, B, SY - SAUM_OBEN, WALD)             # hinten: dunkler Waldsaum
    for x, h in FICHTEN:                                             # … aus dem Fichten ragen
        for k in range(h):
            bild.rechteck(x - k, SAUM_OBEN - h + k, 2 * k + 1, 1, WALD)
    bild.rechteck(0, SY, B, 1, KANTE)
    bild.rechteck(0, SY + 1, B, H - SY - 1, BODEN)


def tanne(bild):
    """Tanne vorn aus Stufen (je drei Zeilen), Schnee auf Spitze und Astenden."""
    for k in range(TANNE_HOCH):
        halb = k // 3 + k % 3
        y = SY - 1 - TANNE_HOCH + k
        bild.rechteck(TANNE_X - halb, y, 2 * halb + 1, 1, TANNE)
        if k % 3 == 2:
            bild.setze(TANNE_X - halb, y, KANTE)
            bild.setze(TANNE_X + halb, y, KANTE)
    bild.setze(TANNE_X, SY - 1, STAMM)
    bild.setze(TANNE_X, SY - 1 - TANNE_HOCH, KANTE)


def fuchs(bild, f, geht_x):
    if f < ANKUNFT:                                                  # schnürt heran
        auf_schnee(bild, round(-16 + f * TEMPO), TRAB_A if (f // 3) % 2 else STEHT)
    elif f < LAUSCHEN:
        auf_schnee(bild, STAND_X, STEHT)
    elif f < FIXIEREN:                                               # lauscht, die Ohren spielen
        u = f - LAUSCHEN
        auf_schnee(bild, STAND_X, OHR if u % 8 >= 5 else LAUSCHT)
    elif f < SCHLEICHEN:
        auf_schnee(bild, STAND_X - 1, FIXIERT)
    elif f < DUCKEN:                                                 # schleicht näher
        u = f - SCHLEICHEN
        auf_schnee(bild, STAND_X - 1 + u // 3, SCHLEICHT if (u // 3) % 2 == 0 else FIXIERT)
    elif f < SPRUNG:                                                 # duckt sich, wackelt
        u = f - DUCKEN
        auf_schnee(bild, SPRUNG_X - 1, DUCKT_2 if u >= 3 and (u // 2) % 2 else DUCKT)
    elif f < STRAMPELN:                                              # Mäusesprung im hohen Bogen
        figur, x, y = FLUGBAHN[f - SPRUNG]
        zeichne(bild, x, y, figur, unter=SY)
    elif f < VERSINKEN:                                              # die Hinterläufe strampeln
        zeichne(bild, LOCH_X - 4, SY - 5, STRAMPELT_A if (f // 2) % 2 else STRAMPELT_B)
    elif f < RUTE:
        zeichne(bild, LOCH_X - 4, SY - 5, STRAMPELT_C)
    elif f < RAUS_AB:                                                # nur die Rute schaut heraus
        u = f - RUTE
        if u < 22 or 28 <= u < 36:                                   # gräbt: die Rute wedelt
            figur, dx = ((RUTE_L, -3), (RUTE_M, -2), (RUTE_R, -2), (RUTE_M, -2))[(u // 2) % 4]
        else:
            figur, dx = RUTE_M, -2
        zeichne(bild, LOCH_X + dx, SY - len(figur) + 1, figur)
    elif f < SITZ_AB:                                                # stemmt sich heraus
        u = f - RAUS_AB
        if u < 4:
            zeichne(bild, LOCH_X - 4, SY - 5 - u // 2, STRAMPELT_B if u % 2 else STRAMPELT_A, unter=SY + 1)
        else:                                                        # zieht den Kopf mit einem Ruck heraus
            auf_schnee(bild, LOCH_X - 12 - (u >= 7), RAUS)
    elif f < GEHT_AB:                                                # sitzt da, schüttelt sich, findet nichts
        u = f - SITZ_AB
        if u < 8:
            figur = HAUBE
        elif u < 16:
            figur = SCHUETTELT if (u // 2) % 2 else SITZT
            bild.setze(SITZ_X + 4 - (u - 8), SY - 9 + (u - 8) // 2, WEISS)       # die Haube fliegt davon
            bild.setze(SITZ_X + 9 + (u - 8), SY - 9 + (u - 8) // 2, WEISS)
        elif u < 20:
            figur = SITZT
        elif u < 30:
            figur = INS_LOCH
        else:
            figur = TRAURIG
        auf_schnee(bild, SITZ_X, figur)
    elif geht_x < B:                                                 # trottet nach rechts davon
        auf_schnee(bild, geht_x, TROTTET_A if (f // 4) % 2 else TROTTET_B)


def bilder():
    liste = []
    for f in range(255):
        bild = Bild(NACHTBLAU)
        grund(bild, f)
        wind_x = (f - WIND_AB) * 5 if f >= WIND_AB else -1           # so weit hat der Wind schon geglättet

        # Spuren im Vierertakt, so weit die Vorderpfoten gekommen sind: vom linken Rand bis zum
        # Absprung, später vom Sitzplatz am Loch bis zum rechten Rand
        if f < ANKUNFT:
            vorn = round(-16 + f * TEMPO) + 13
        elif f < DUCKEN:
            vorn = STAND_X + 13 + max(0, f - SCHLEICHEN) // 3
        else:
            vorn = SPRUNG_X + 12
        geht_x = round(SITZ_X - 3 + (f - GEHT_AB) * GEHT_TEMPO) if f >= GEHT_AB else None
        for x in range(1, B, 4):
            if x <= wind_x:
                continue
            if x < vorn or (geht_x is not None and SITZ_X < x < geht_x + 13 and abs(x - LOCH_X) > 3):
                bild.setze(x, SY, SPUR)

        # Schneeloch mit aufgeworfenem Rand; der Wind weht es in zwei Stufen zu
        if f >= EINTAUCHEN:
            if wind_x < LOCH_X - 3:
                bild.rechteck(LOCH_X - 2, SY, 5, 1, LOCH)
                bild.rechteck(LOCH_X - 1, SY + 1, 3, 1, LOCH)
                breit = 2 if f >= RUTE + 12 else 1                   # beim Graben wächst der Rand
                bild.rechteck(LOCH_X - 2 - breit, SY - 1, breit, 1, KANTE)
                bild.rechteck(LOCH_X + 3, SY - 1, breit, 1, KANTE)
            elif wind_x < LOCH_X + 5:
                bild.rechteck(LOCH_X - 1, SY, 3, 1, LOCH)
            elif wind_x < LOCH_X + 12:
                bild.setze(LOCH_X, SY, SPUR)

        # es raschelt unter dem Schnee: ein Buckel zuckt – und wandert beim Sprung nach rechts davon
        if ANKUNFT <= f < SPRUNG and f % 12 < 7:
            bild.rechteck(LOCH_X - 1 + (f // 2) % 2, SY - 1, 2, 1, KANTE)
        elif SPRUNG <= f < EINTAUCHEN + 2:
            x = LOCH_X + round((MAUS_X - LOCH_X) * min(1, (f - SPRUNG) / (EINTAUCHEN - SPRUNG - 2)))
            bild.rechteck(x, SY - 1, 2, 1, KANTE)

        # Maus
        for von, bis, x in MAEUSE:
            if von <= f < bis:
                hoch = min(3, f - von + 1, bis - f)
                if x == MAUS_X and von + 8 <= f < bis - 6 and (f // 2) % 2:      # … und kichert
                    hoch = 2
                zeichne(bild, x, SY - hoch, MAUS_GUCKT, unter=SY)

        fuchs(bild, f, geht_x)

        if EINTAUCHEN <= f < EINTAUCHEN + 7:                         # Schnee stiebt beim Eintauchen
            u = f - EINTAUCHEN
            for k in (-1, 1):
                bild.setze(LOCH_X + k * (3 + u), SY - 2 - BOGEN[u] // 2, WEISS)
                bild.setze(LOCH_X + k * (3 + u // 2), SY - 2 - BOGEN[u], WEISS)
        u = f - RUTE
        if 0 <= u < 22 or 28 <= u < 36:                              # beim Graben fliegen Schneebrocken
            for k, v in ((-1, u % 6), (1, (u + 3) % 6)):
                bild.setze(LOCH_X + k * (4 + v), SY - 2 - BOGEN[v + 1] // 2, WEISS)

        tanne(bild)

        # Windstoß: Schneefahnen fegen über die Lichtung
        if f >= WIND_AB:
            for dx, dy, lang, farbe in FAHNEN:
                bild.rechteck(wind_x + dx - lang + 1, SY - dy, lang, 1, farbe)
        liste.append(bild)
    return liste
