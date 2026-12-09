"""Luchs und Schneehase: verschneite Lichtung vor dem dunklen Waldsaum, Mond und drei Sterne. Ein
Schneehase hoppelt von links herein und mümmelt. Hinter ihm schiebt sich ein Luchs ins Bild –
Pinselohren, Backenbart, Stummelschwanz, getupftes Fell –, tief geduckt, eine Pfote nach der anderen.
Der Hase macht Männchen und äugt zurück: Der Luchs erstarrt flach im Schnee. Dann schleicht er
weiter, duckt sich, wackelt mit dem Hinterteil und springt. Der Hase flitzt nach rechts, der Luchs
landet im leeren Schnee. Der Hase wartet geduckt am Rand, bis der Luchs wieder springt – dann schlägt
er seinen Haken und saust unter dem springenden Luchs hindurch nach links davon. Der Luchs bremst, dreht sich
um, schaut dem Hasen nach, setzt sich verdutzt hin und trottet mit hängendem Kopf hinterher. Ein
Windstoß verweht die Spuren – Anfang und Ende zeigen dieselbe leere Lichtung, 255 Bilder.

Sparsam gezeichnet: Die Matrix speichert nur 80 KB je Animation, jedes Bild wird einzeln und
spaltenweise komprimiert. Darum einfarbiger Himmel und Schnee, ein durchgehender Waldsaum mit zwei
gleichen Fichten, drei Sterne, kein Schneefall; die Spuren liegen im festen Vierertakt (gleiche
Spalten wiederholen sich), der Luchs hat einen geraden Rücken. Das Fell ist sandgelb statt braun
(Braun leuchtet auf den LEDs orange), die Ohrpinsel sind grau statt schwarz, damit man sie vor dem
Nachthimmel sieht.
"""
from basis import B, NACHTBLAU, SCHWARZ, WEISS, Bild, dimmen

NAME = "luchs"
TITEL = "Luchs und Schneehase"
MODELL = "Fable xhigh"

SY = 12                                        # Oberkante des Schnees; darunter drei Zeilen Schnee
KANTE = (215, 225, 250)
BODEN = (78, 90, 140)                          # große Fläche gedämpft
SCHATTEN = (36, 44, 84)                        # Schatten der Tiere auf der Schneekante
SPUR = (105, 118, 175)                         # Trittsiegel in der Kante
SAUM_OBEN = 9                                  # Waldsaum hinten: Zeilen 9 bis 11, durchgehend
WALD = (0, 52, 26)
FICHTEN = [(23, 4), (50, 4)]                   # Mitte x, Höhe über dem Saum (gleich geformt)
MOND = (240, 230, 170)
STERN = (255, 240, 200)
STERNE = [(8, 1, 0, 51), (34, 2, 30, 85), (45, 0, 20, 51)]           # x, y, Phase, Periode (teilen 255)

FELL = (205, 150, 65)                          # sandgelb
TUPFEN = (110, 65, 15)
LAUF = (125, 90, 35)                           # abgewandte Läufe
HELL = (235, 235, 225)                         # Kinn, Brust, Backenbart
PINSEL = (150, 150, 175)                       # Ohrpinsel und Schwanzspitze (in echt schwarz)
NASE = (220, 90, 100)
LUCHS = {"f": FELL, "p": TUPFEN, "d": LAUF, "w": HELL, "b": HELL, "e": FELL, "t": PINSEL,
         "s": PINSEL, "a": SCHWARZ, "k": NASE}
HASE = {"w": WEISS, "e": (50, 50, 60), "a": SCHWARZ}

# Luchs (Blick nach rechts): f Fell, p Tupfen, d abgewandte Läufe, w hell, b Backenbart, e Ohr,
# t Ohrpinsel, s Schwanzspitze, a Auge, k Nase
SCHLEICHT_A = [".............t....t.",           # geduckt: Kopf tiefer als die Schultern, eine
               ".........fff..e..e..",           # Vorderpfote tastet vor
               "..fffffffffff.fffff.",
               "fffpfffpffffffffafwk",
               "sffffpffffffffbbfww.",
               ".ffd.......dfff.....",
               ".ff.d......d........"]
SCHLEICHT_B = [".............t....t.",
               ".........fff..e..e..",
               "..fffffffffff.fffff.",
               "fffpfffpffffffffafwk",
               "sffffpffffffffbbfww.",
               ".ffd.......ffd......",
               "..ffd......ff.d....."]
DUCKT = [".............t....t.",                 # flach an den Schnee gedrückt
         "..............e..e..",
         ".fffff........fffff.",
         "ffpfffffffffffffafwk",
         "sfffpffpffffffbbfww.",
         ".fffffffffffffff...."]
DUCKT_2 = [".............t....t.",               # … und wackelt mit dem Hinterteil
           "..............e..e..",
           "sffff.........fffff.",
           "ffpfffffffffffffafwk",
           ".fffpffpffffffbbfww.",
           ".fffffffffffffff...."]
ABSPRUNG = ["..........t....t.",                 # stößt sich ab, schräg nach oben
            "...........e..e..",
            "...........fffff.",
            "...........ffafwk",
            ".........ffbbfww.",
            ".......fffffb.ff.",
            ".....ffpfff...f..",
            "...ffffff........",
            ".fffpff..........",
            "sff.dd...........",
            ".ff..d..........."]
FLUG = ["..............t....t.",                 # gestreckt im Sprung
        "...............e..e..",
        "...ffffffffff..fffff.",
        "sffpfffpfffffffffafwk",
        "ffff.....ffffffbbfww.",
        "ff............fffff.."]
LANDET = [".fff................",                 # taucht ab, die Vorderpfoten voran
          "sfffff.......t....t.",
          "ffffffff......e..e..",
          "ff.fpfffff....fffff.",
          ".....ffffpffffffafwk",
          "........ffffffbbfww.",
          "...........fffff....",
          ".............fff...."]
BREMST = ["............t....t.",                 # stemmt die Vorderläufe in den Schnee
          ".............e..e..",
          ".............fffff.",
          "..fffffffff..ffafwk",
          ".fffpfffpffffbbfww.",
          "sfffffffffffff.....",
          ".fff.......dfff....",
          ".ffff........dfff.."]
STEHT = ["..........t....t.",                    # hochbeinig, die Kruppe höher als die Schultern
         "...........e..e..",
         "...........fffff.",
         ".ffff......ffafwk",
         "fffffffffffbbfww.",
         "sfpffpfffffb.....",
         ".fffffpffffw.....",
         ".ff.d...d.ff.....",
         ".ff.d...d.ff.....",
         ".ff.d...d.fff...."]
TROTTET_A = ["..........t....t.",                # mit hängendem Kopf
             "...........e..e..",
             ".ffff......fffff.",
             "fffffffffffffafwk",
             "sfpffpfffffbbfww.",
             ".fffffpffffb.....",
             ".ff.d...d.ff.....",
             ".ff.d...d.ff.....",
             ".ff.d...d.fff...."]
TROTTET_B = ["..........t....t.",
             "...........e..e..",
             ".ffff......fffff.",
             "fffffffffffffafwk",
             "sfpffpfffffbbfww.",
             ".fffffpffffb.....",
             ".ff.d...d.ff.....",
             "ff...d.d...ff....",
             "ff...d.d...fff..."]
SITZT = ["..t....t..",
         "...e..e...",
         "...fffff..",
         "...ffafwk.",
         "...bbfww..",
         "..fffbw...",
         ".fpfffw...",
         ".ffffff...",
         "fffpfff...",
         "sfff.ff..."]
SITZT_2 = ["..t...t...",                        # ein Ohr zuckt
           "...e..e...",
           "...fffff..",
           "...ffafwk.",
           "...bbfww..",
           "..fffbw...",
           ".fpfffw...",
           ".ffffff...",
           "fffpfff...",
           "sfff.ff..."]

# Schneehase (Blick nach rechts): w Fell, e Ohrspitze, a Auge
HOCKT = ["....e.e.",
         "....w.w.",
         "....www.",
         "....waww",
         ".wwwwww.",
         "wwwwwww.",
         "wwwwwww."]
MUEMMELT = ["........",                         # Kopf am Schnee
            "....e.e.",
            "....w.w.",
            "....www.",
            ".wwwwaww",
            "wwwwwww.",
            "wwwwwww."]
MAENNCHEN = ["..e.e.",
             "..w.w.",
             "..w.w.",
             "..www.",
             "..waww",
             "..www.",
             ".wwww.",
             ".www..",
             ".www..",
             "wwww.."]
MAENNCHEN_2 = ["..e..e",                        # ein Löffel dreht sich
               "..w.w.",
               "..w.w.",
               "..www.",
               "..waww",
               "..www.",
               ".wwww.",
               ".www..",
               ".www..",
               "wwww.."]
HOPPELT = ["......e.e.",                        # gemächlich, Ohren hoch
           "......w.w.",
           "......www.",
           ".wwwwwwaww",
           "wwwwwwwww.",
           "ww.....ww."]
SATZ = ["...eww.....",                          # in voller Flucht: Ohren angelegt, Läufe gestreckt
        "......www..",
        ".wwwwwwwaww",
        "wwwwwwwww..",
        "w.w.....w.w"]
SATZ_2 = ["...eww.....",                        # … und die Läufe unter dem Bauch
          "......www..",
          "..wwwwwwaww",
          ".wwwwwwww..",
          "...ww.ww..."]

HASE_KOMMT, HASE_DA, HASE_X = 3, 45, 40        # hoppelt herein bis HASE_X (sechs Hopser zu acht Spalten)
HORCHT, HORCHT_ENDE = 76, 94                   # Hase macht Männchen, der Luchs erstarrt
LUCHS_KOMMT = 42
WACKELT, SPRUNG_1, LANDUNG_1, SPRUNG_2, LANDUNG_2 = 131, 141, 155, 161, 175
SCHRECK, FLUCHT, HAKEN, DAVON = 143, 146, 154, 162
DREHT, SETZT_SICH, GEHT = 180, 190, 204
WIND = 238                                     # Windstoß von rechts verweht die Spuren


def tier(bild, x, hoch, zeilen, farben, spiegeln=False):
    """Zeichnet ein Tier mit den Füßen `hoch` Pixel über dem Schnee, darunter sein Schatten."""
    x = round(x)
    for dx in range(1, len(zeilen[0]) - 1):
        if bild.hole(x + dx, SY) in (KANTE, SPUR):
            bild.setze(x + dx, SY, SCHATTEN)
    bild.figur(x, SY - len(zeilen) - round(hoch), zeilen, farben, spiegeln)


def stiebt(bild, x, t, richtung=1):
    """Schnee stiebt auf: drei Pixel, die in fünf Bildern aufsteigen und verlöschen."""
    if 0 <= t < 5:
        for k in range(3):
            bild.setze(x + richtung * (k * 2 + t // 2), SY - 1 - (k + t) % 3 - t // 3,
                       KANTE if t < 3 else dimmen(KANTE, 0.6))


def bogen(u):
    """Flugbahn: 0 … 1 … 0 für u von 0 bis 1."""
    return 4 * u * (1 - u)


def hase_x(f):
    """Linke Kante des Hasen beim Hereinhoppeln."""
    u = min(f, HASE_DA) - HASE_KOMMT
    return HASE_X - 48 + 8 * (u // 7) + round(8 * min(u % 7, 6) / 6)


def schleich_x(f):
    """Linke Kante des schleichenden Luchses (steht still, solange der Hase horcht)."""
    if f < HORCHT:
        return round(-20 + (f - LUCHS_KOMMT) * 15 / 34)
    return round(-5 + (min(max(f, HORCHT_ENDE), WACKELT) - HORCHT_ENDE) * 14 / (WACKELT - HORCHT_ENDE))


def trott_x(f):
    return round(44 - (f - GEHT) * 1.35)


def spuren(bild, f):
    """Trittsiegel im Vierertakt: Hase jede zweite Stelle, der Luchs jede; der Wind nimmt sie mit."""
    wind = B - (f - WIND) * 4.4 if f >= WIND else B
    for x in range(0, B, 4):
        da = (x % 8 == 0 and HASE_KOMMT <= f and x < hase_x(f)
              or f >= LUCHS_KOMMT and x < schleich_x(f)
              or f >= LANDUNG_1 and 28 <= x <= 44
              or f >= LANDUNG_2 and x <= 56 and (x >= 44 or f >= GEHT and x >= trott_x(f) + 17))
        if da and x < wind:
            bild.setze(x, SY, SPUR)
    if WIND <= f and wind > -6:                                      # Schneefahne des Windstoßes
        for k, (dx, dy) in enumerate([(0, 1), (2, 2), (5, 1)]):
            bild.setze(wind + dx, SY - dy - (f + k) % 2, dimmen(KANTE, 0.6))


def hase(bild, f):
    if f < HASE_KOMMT:
        return
    if f < HASE_DA:                                                  # sechs Hopser von links
        a = min((f - HASE_KOMMT) % 7, 6) / 6
        tier(bild, hase_x(f) - (1 if 0 < a < 1 else 0), 2.2 * bogen(a), HOPPELT if 0 < a < 1 else HOCKT, HASE)
    elif f < HORCHT or HORCHT_ENDE <= f < SCHRECK:                   # mümmelt
        tier(bild, HASE_X, 0, MUEMMELT if (f // 5) % 3 else HOCKT, HASE)
    elif f < HORCHT_ENDE:                                            # macht Männchen und äugt zurück
        tier(bild, HASE_X + 1, 0, MAENNCHEN_2 if f - HORCHT in (8, 9, 12, 13) else MAENNCHEN, HASE,
             spiegeln=HORCHT + 3 <= f < HORCHT_ENDE - 3)
    elif f < FLUCHT:                                                 # erschrickt
        tier(bild, HASE_X + 1, 0, MAENNCHEN, HASE)
    elif f < HAKEN:                                                  # flitzt nach rechts
        x = HASE_X + (f - FLUCHT) * 11 / 8
        tier(bild, x, (f // 2) % 2, SATZ if (f // 2) % 2 else SATZ_2, HASE)
    elif f < DAVON:                                                  # bremst, wirft sich herum und wartet
        tier(bild, HASE_X + 13, 0, HOCKT, HASE, spiegeln=f > HAKEN)  # geduckt, bis der Luchs wieder springt
        stiebt(bild, HASE_X + 21, f - HAKEN)
    else:                                                            # Haken: saust unter ihm durch davon
        x = HASE_X + 11 - (f - DAVON) * 2
        if x > -12:
            tier(bild, x, (f // 2) % 2, SATZ if (f // 2) % 2 else SATZ_2, HASE, spiegeln=True)
        stiebt(bild, HASE_X + 21, f - DAVON)


def sprung(bild, u, x0, weite, hoehe, absprung):
    """Ein Satz des Luchses: stößt sich ab, fliegt gestreckt im Bogen und taucht mit den Pfoten voran ab."""
    x, hoch = x0 + weite * u, hoehe * bogen(u)
    if absprung:
        tier(bild, x, 0, ABSPRUNG, LUCHS)
    elif u < 0.7:
        tier(bild, x, hoch, FLUG, LUCHS)
    else:
        tier(bild, x + 1, max(0, hoch - 1), LANDET, LUCHS)


def luchs(bild, f):
    if f < LUCHS_KOMMT:
        return
    if HORCHT <= f <= HORCHT_ENDE:                                   # erstarrt, flach im Schnee
        tier(bild, schleich_x(f), 0, DUCKT, LUCHS)
    elif f < WACKELT:                                                # schleicht heran
        tier(bild, schleich_x(f), 0, SCHLEICHT_A if (f // 5) % 2 else SCHLEICHT_B, LUCHS)
    elif f < SPRUNG_1:                                               # duckt sich, das Hinterteil wackelt
        tier(bild, 9, 0, DUCKT_2 if (f // 2) % 2 else DUCKT, LUCHS)
    elif f < LANDUNG_1:                                              # erster Sprung
        sprung(bild, (f - SPRUNG_1) / (LANDUNG_1 - SPRUNG_1), 9, 17, 5, f < SPRUNG_1 + 2)
    elif f < SPRUNG_2:                                               # landet im leeren Schnee, duckt sich neu
        tier(bild, 26, 0, DUCKT_2 if SPRUNG_2 - 3 <= f < SPRUNG_2 - 1 else DUCKT, LUCHS)
        stiebt(bild, 46, f - LANDUNG_1)
    elif f < LANDUNG_2:                                              # setzt nach, der Hase saust unten durch
        sprung(bild, (f - SPRUNG_2) / (LANDUNG_2 - SPRUNG_2), 26, 15, 6, f < SPRUNG_2 + 2)
    elif f < DREHT:                                                  # bremst
        tier(bild, 41 + min(2, f - LANDUNG_2), 0, BREMST, LUCHS)
        stiebt(bild, 61, f - LANDUNG_2)
    elif f < SETZT_SICH:                                             # dreht sich um und schaut nach
        tier(bild, 44, 0, STEHT, LUCHS, spiegeln=True)
    elif f < GEHT:                                                   # setzt sich verdutzt hin
        tier(bild, 46, 0, SITZT_2 if (f - SETZT_SICH) in (6, 7, 11, 12) else SITZT, LUCHS, spiegeln=True)
    elif trott_x(f) > -18:                                           # trottet hinterher
        tier(bild, trott_x(f), 0, TROTTET_B if (f // 3) % 2 else TROTTET_A, LUCHS, spiegeln=True)


def bilder():
    liste = []
    for f in range(255):
        bild = Bild(NACHTBLAU)
        for x, y, phase, periode in STERNE:                          # wenige Sterne, funkeln langsam
            bild.setze(x, y, dimmen(STERN, 1.0 if (f + phase) % periode < periode * 0.6 else 0.5))
        bild.kreis(60, 2, 2.2, MOND)                                 # in der Ecke, wo kein Tier hinkommt
        bild.rechteck(0, SAUM_OBEN, B, SY - SAUM_OBEN, WALD)         # hinten: dunkler Waldsaum
        for x, h in FICHTEN:                                         # … aus dem zwei Fichten ragen
            for k in range(h):
                bild.rechteck(x - k, SAUM_OBEN - h + k, 2 * k + 1, 1, WALD)
        bild.rechteck(0, SY, B, 1, KANTE)
        bild.rechteck(0, SY + 1, B, 3, BODEN)
        spuren(bild, f)
        luchs(bild, f)
        hase(bild, f)                                                # der Hase läuft vor dem Luchs vorbei
        liste.append(bild)
    return liste
