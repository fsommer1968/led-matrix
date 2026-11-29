"""Polarfuchs im Schneesturm: Hoher Norden, ein Schneesturm tobt, alles ist weiß. Schräge Flocken
jagen von links oben nach rechts unten durch das Weiß – und mitten darin öffnen sich zwei dunkle Augen
über einer schwarzen Nase und blinzeln: Der weiße Polarfuchs ist im Schneetreiben unsichtbar. Dann
legt sich der Sturm, von oben her klart der Himmel auf, Sterne und ein grünes Nordlicht erscheinen,
und im Schnee zeichnen sich die Umrisse des Fuchses als bläulicher Schatten ab. Er dreht den Kopf,
lauscht mit schief gelegtem Kopf in den Schnee, duckt sich und springt im hohen Bogen – vor dem
Nachthimmel leuchtet er weiß – kopfüber in den Schnee. Nur der buschige Schwanz schaut heraus und
wedelt. Er taucht mit einer Maus im Maul wieder auf, schluckt sie hinunter, schüttelt sich den Schnee
aus dem Fell und schaut zufrieden her. Der Sturm frischt wieder auf, der Himmel verschwindet im Weiß,
die Umrisse verblassen, noch ein Blinzeln, dann schließt er die Augen – nur das Schneetreiben bleibt.
255 Bilder, die Runde geht ohne Sprung in sich über.

Sparsam gezeichnet (29.11.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum ist der Sturm eine einzige weiße Fläche mit wenigen
kurzen schrägen Flockenstreifen statt vieler Punkte; Schnee, Nebel und Fell haben dieselbe Farbe,
der Fuchs ist nur Umriss. Der Himmel klart zeilenweise in vier deutlichen Stufen auf (waagerechte
Streifen kosten nichts), das Nordlicht ist ein ruhiges waagerechtes Band, das in der Helligkeit atmet
und an dem ein heller Schimmer entlangwandert (kostet nur zwei Spalten), dazu drei Sterne. Die
Flocken laufen auf Bahnen, deren Länge in 255 Bildern aufgeht.
"""
import math

from basis import B, H, NACHTBLAU, Bild, mischen

NAME = "polarfuchs"
TITEL = "Polarfuchs im Schneesturm"
MODELL = "Opus 5.5 hoch"

RUNDE = 255
WEISS_FLAECHE = (135, 145, 185)                # Sturm, Schnee und Fell: dieselbe Farbe (der Fuchs ist unsichtbar)
FLOCKE = (230, 236, 255)                       # Flockenstreifen, deutlich heller
SCHATTEN = (62, 78, 150)                       # Umriss des Fuchses: bläulicher Schatten
TIEF = (36, 46, 105)                           # dunklerer Schatten (Läufe, Loch)
AUGE = (0, 0, 0)
NASE = (0, 0, 0)
MAUS = (60, 30, 10)                            # Maus: dunkles Braun (auf den LEDs braun, nicht orange)
MAUS_SCHWANZ = (150, 70, 100)
# Himmel in deutlichen Stufen vom Sturm-Weiß zur Polarnacht
HIMMEL = [WEISS_FLAECHE, (82, 90, 135), (36, 42, 88), (12, 14, 52), NACHTBLAU]
HIMMEL_ZEILEN = 5                              # Zeilen 0–4 Himmel, ab Zeile 5 Schnee
NORDLICHT = (0, 150, 70)
NORDLICHT_HELL = (60, 255, 150)
NORDLICHT_BAND = [(1, 0, 38), (2, 26, 64)]       # Zeile, von x, bis x
STERN = (255, 240, 200)
STERNE = [(7, 0, 0, 51), (33, 4, 20, 85), (58, 1, 37, 51)]          # x, y, Phase, Periode (teilen 255)

# ── Fuchs (Blick nach rechts) ──────────────────────────────────────
# o Umriss (Schatten), d dunkler Schatten, f Fell (= Schnee), a Auge, k Nase, m Maus, s Mausschwanz,
# w aufstiebender Schnee
KOERPER = ["....ooooooooo..",              # Rumpf mit buschigem Schwanz, der links herabhängt
           "...offfffffffo.",
           ".oooffffffffffo",
           "offfofffffffffo",
           "offffoooooooooo",
           ".ooo..do...do..",
           "......do...do.."]
KOERPER_Y = 8                                  # Oberkante des Rumpfs; die Läufe stehen auf Zeile 14
# Köpfe, an den Rumpf gesetzt: (Zeilen, dx, dy) relativ zur Rumpfecke
KOPF_VORN = ["oo.oo",                          # schaut her: im Sturm sieht man nur Augen und Nase
             "offfo",
             "oafao",
             ".ofo.",
             "..k.."]
KOPF_SEITE = ["..o.o...",                      # Profil: horcht nach rechts
              ".offfo..",
              "offafoo.",
              "offffffk",
              "....ooo."]
KOPF_OHR = [".o...o..",                        # … ein Lauscher dreht sich
            ".offfo..",
            "offafoo.",
            "offffffk",
            "....ooo."]
KOPF_LAUSCHT = [".o.o....",                    # schief gelegt, die Nase zum Schnee
                "offfo...",
                "offafo..",
                ".offffo.",
                "..oofk.."]
KOPF_MAUS = ["..o.o....",                      # mit der Maus quer im Maul
             ".offfo...",
             "offafoo..",
             "offffffk.",
             "...ooommm",
             "........s"]
KOPF_MAUS_2 = ["..o.o....",                    # … die Maus zappelt
               ".offfo...",
               "offafoo..",
               "offffffk.",
               "..smmmoo.",
               "........."]
KOPF_KAUT = ["..o.o...",                       # schluckt
             ".offfo..",
             "offzfoo.",
             "offffffk",
             "....ooo."]
KOEPFE = {"vorn": (KOPF_VORN, 11, -3), "seite": (KOPF_SEITE, 10, -3), "ohr": (KOPF_OHR, 10, -3),
          "lauscht": (KOPF_LAUSCHT, 11, -1), "maus": (KOPF_MAUS, 10, -3), "maus2": (KOPF_MAUS_2, 10, -3),
          "kaut": (KOPF_KAUT, 10, -3)}
# Sprung (Bezug: Mitte des Sprites): stößt sich ab, oben gestreckt, stürzt, kopfüber
STEIGT = ["..........o.o",
          ".........offo",
          "........offafo",
          ".......offffffk",
          "......offffo...",
          "..oo.offffo....",
          ".offoffffo.....",
          "offfffood......",
          ".ooo.d.........",
          ]
GIPFEL = ["......ooooooo...",
          "..ooooffffffffo.o",
          ".offfffffffffffoo",
          "offfooodooodfoffo",
          ".ooo........oafo.",
          "............ofk..",
          ]
STUERZT = ["oo..........",
           "ofo.........",
           "offoo.......",
           ".ofoffo.....",
           "..offffo....",
           "...offffo...",
           "....dofffo..",
           ".....d.offo.",
           "......ofafo.",
           ".......ofo..",
           "........k...",
           ]
KOPFUEBER = [".oo..",
             "offo.",
             "offo.",
             ".ofoo",
             ".offo",
             ".offo",
             ".ofdo",
             "offo.",
             "ofao.",
             ".ok..",
             ]
SCHWANZ = [[".oo..", "offo.", "offo.", ".ofo."],   # buschig, schaut aus dem Schnee und wedelt
           ["oo...", "offo.", ".offo", "..ofo"],
           ["...oo", "..ofo", ".offo", ".ofo."]]
LOCH = ["dddddd"]

FARBEN_FIX = {"a": AUGE, "k": NASE, "m": MAUS, "s": MAUS_SCHWANZ, "w": FLOCKE}

# ── Ablauf ─────────────────────────────────────────────────────────
A_X = 6                                        # hier steht der Fuchs am Anfang (Rumpfecke)
LANDE_X = 46                                   # Mitte der Stelle, an der er in den Schnee taucht
B_X = LANDE_X - 13                             # dort steht er nach dem Auftauchen (Kopf über dem Loch)
AUGEN_AUF, STURM_LEGT, KLAR = 6, 56, 94        # Augen öffnen sich, Sturm lässt nach, Himmel klar
DREHT, OHR, LAUSCHT, DUCKT_AB = 100, 110, 116, 132
SPRUNG, LANDUNG = 138, 156
SCHWANZ_BIS, AUF, RAUS, SCHLUCKT, SCHUETTELT, SCHAUT = 182, 186, 192, 206, 214, 226
STURM_KOMMT, AUGEN_ZU = 222, 248
BLINZELN = (24, 25, 42, 43, 78, 79, 102, 103, 230, 231, 240, 241)


def sturm(f):
    """Stärke des Sturms 0…1 (am Rand der Runde voll)."""
    if f < STURM_LEGT:
        return 1.0
    if f < KLAR:
        return 1 - (f - STURM_LEGT) / (KLAR - STURM_LEGT)
    if f < STURM_KOMMT:
        return 0.0
    return min(1.0, (f - STURM_KOMMT) / (AUGEN_ZU - 6 - STURM_KOMMT))


def farben(f):
    """Der Umriss tritt in drei deutlichen Stufen aus dem Weiß hervor."""
    t = round((1 - sturm(f)) * 3) / 3
    return {"o": mischen(WEISS_FLAECHE, SCHATTEN, t), "d": mischen(WEISS_FLAECHE, TIEF, t),
            "f": WEISS_FLAECHE, "z": mischen(WEISS_FLAECHE, SCHATTEN, t), **FARBEN_FIX}


def zeichne(bild, x0, y0, zeilen, fb, unter=H):
    """Sprite zeichnen; Pixel ab Zeile `unter` (im Schnee) bleiben verborgen."""
    for dy, zeile in enumerate(zeilen):
        for dx, c in enumerate(zeile):
            y = y0 + dy
            if c != "." and y < unter:
                bild.setze(x0 + dx, y, fb[c])


def himmel(bild, f):
    """Der Himmel klart von oben her in Stufen auf (jede Zeile eine Farbe)."""
    n = int((1 - sturm(f)) * 8)
    for y in range(HIMMEL_ZEILEN):
        bild.rechteck(0, y, B, 1, HIMMEL[max(0, min(4, n - y))])
    if n >= 8:                                  # klare Nacht: Nordlicht atmet, Sterne funkeln
        atmen = 0.5 + 0.5 * math.sin(2 * math.pi * f / 51)
        nl = mischen(HIMMEL[4], NORDLICHT, (2 + round(atmen * 2)) / 4)
        x = f // 2 % 80 - 12                    # ein hellerer Schimmer wandert das Band entlang
        for y, von, bis in NORDLICHT_BAND:
            bild.rechteck(von, y, bis - von, 1, nl)
            s0, s1 = max(von, x - (y - 1) * 16), min(bis, x - (y - 1) * 16 + 10)
            bild.rechteck(s0, y, s1 - s0, 1, NORDLICHT_HELL)
        for x, y, phase, periode in STERNE:
            hell = (f + phase) % periode < periode * 0.7
            bild.setze(x, y, STERN if hell else mischen(STERN, NACHTBLAU, 0.5))


FLOCKEN = [(3, 0), (40, 5), (70, 11), (22, 8), (55, 2), (12, 13), (80, 6), (31, 15)]   # Start: x (Bahn 85), y (Bahn 17)
STILLE = [(9, 3), (27, 11), (50, 7), (61, 14)]                                         # leise fallende Flocken


def flocken(bild, f):
    """Im Sturm kurze schräge Streifen (je Bild 3 nach rechts, 1 nach unten), bei Ruhe wenige
    senkrecht sinkende Flocken; alle Bahnen gehen in 255 Bildern auf."""
    s = sturm(f)
    for x0, y0 in FLOCKEN[:round(s * len(FLOCKEN))]:
        x = (x0 + 3 * f) % 85 - 10
        y = (y0 + f) % 17 - 1
        for k, (dx, dy) in enumerate([(0, 0), (-1, 0), (-2, -1), (-3, -1)]):
            bild.setze(x + dx, y + dy, FLOCKE)
    if s < 0.5:
        for x0, y0 in STILLE:
            bild.setze(x0, (y0 + f // 5) % 17 - 1, FLOCKE)


def stehen(bild, f, x, kopf, fb, kopf_dx=0, wackeln=0):
    sprite, dx, dy = KOEPFE[kopf]
    zeichne(bild, x + wackeln, KOERPER_Y, KOERPER, fb)
    kfb = dict(fb)
    if f in BLINZELN:
        kfb["a"] = WEISS_FLAECHE
    zeichne(bild, x + dx + kopf_dx - wackeln, KOERPER_Y + dy, sprite, kfb)


def fuchs(bild, f):
    fb = farben(f)
    if f < AUGEN_AUF or f >= AUGEN_ZU:          # Augen zu: nur Weiß
        return
    if f < DUCKT_AB:                             # steht am Anfangsort
        if f < DREHT:
            blick = -1 if 30 <= f < 38 else (1 if 52 <= f < 62 else 0)
            stehen(bild, f, A_X, "vorn", fb, blick)
        else:
            kopf = "seite" if f < OHR else ("ohr" if f < LAUSCHT else "lauscht")
            if f in (LAUSCHT + 6, LAUSCHT + 7):
                kopf = "ohr"
            stehen(bild, f, A_X, kopf, fb)
        return
    if f < SPRUNG:                               # duckt sich, das Hinterteil wackelt
        zeichne(bild, A_X + (f % 2 if f >= DUCKT_AB + 2 else 0), KOERPER_Y + 1, KOERPER[:6], fb)
        zeichne(bild, A_X + 12, KOERPER_Y + 1, KOPF_LAUSCHT, fb)
        return
    if f < LANDUNG:                              # hoher Bogen vor dem Nachthimmel
        t = (f - SPRUNG) / (LANDUNG - 1 - SPRUNG)
        cx = A_X + 9 + (LANDE_X - A_X - 9) * t
        cy = 10 - 8 * math.sin(math.pi * min(1, t * 1.12))
        sprite = STEIGT if t < 0.3 else (GIPFEL if t < 0.6 else (STUERZT if t < 0.85 else KOPFUEBER))
        zeichne(bild, round(cx - len(sprite[0]) / 2), round(cy - len(sprite) / 2), sprite, fb,
                unter=13 if t > 0.8 else H)
        return
    zeichne(bild, LANDE_X - 3, 13, LOCH, fb)
    if f < SCHWANZ_BIS:                          # nur der Schwanz schaut heraus
        t = f - LANDUNG
        if t < 4:                                # Schnee stiebt auf
            for dx, dy in [(-4, -2), (4, -3), (-2, -4), (2, -2), (0, -5)]:
                bild.setze(LANDE_X + dx * (2 + t) // 2, 12 + dy - t // 2, FLOCKE)
        zeichne(bild, LANDE_X - 3, 9, SCHWANZ[(t // 3) % 3 if t > 3 else 0], fb, unter=14)
        return
    if f < AUF:
        return
    if f < RAUS:                                 # der Kopf kommt mit der Maus heraus
        h = min(5, (f - AUF) + 1)
        zeichne(bild, LANDE_X - 3, 13 - h, KOPF_MAUS, fb, unter=13)
        return
    if f < SCHLUCKT:
        stehen(bild, f, B_X, "maus" if (f // 2) % 2 else "maus2", fb)
    elif f < SCHUETTELT:
        stehen(bild, f, B_X, "kaut" if (f // 2) % 2 else "seite", fb)
    elif f < SCHAUT:                             # schüttelt sich den Schnee aus dem Fell
        w = 1 if f % 2 else -1
        stehen(bild, f, B_X, "seite", fb, wackeln=w)
        for dx, dy in [(-2, 9), (16, 7), (3, 6), (12, 5), (-1, 12), (17, 11)]:
            if (dx + f) % 2:
                bild.setze(B_X + dx + w * 2, dy - (f % 3 == 0), FLOCKE)
    else:
        stehen(bild, f, B_X, "vorn", fb)


def bilder():
    liste = []
    for f in range(RUNDE):
        bild = Bild(WEISS_FLAECHE)
        himmel(bild, f)
        fuchs(bild, f)
        flocken(bild, f)
        liste.append(bild)
    return liste
