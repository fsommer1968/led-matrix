"""Der Holzschnitzer: Der alte Schnitzer mit grünem Hut und weißem Bart sitzt an der Werkbank und
schnitzt aus einem Klotz den Vogel für die Kuckucksuhr an der Wand. Schnitt für Schnitt fliegen die
Späne auf einen Haufen, in der Mitte dreht er das Stück um. Dann funkelt es, der Vogel bekommt
Farbe, hüpft, zwitschert seinen Meister an und fliegt in die Uhr; die Späne wirbeln davon. Aus dem
Türchen ruft er dreimal, der Schnitzer zieht den Hut und holt den nächsten Klotz – 255 Bilder, die
Runde schließt ohne Sprung.

Neu gezeichnet (07.12.2026): Der Schnitzer ist als Brustbild groß im Bild (13 Zeilen), der Vogel
9×8 Pixel. KARTE legt fest, welches Stück Holz bei welchem Schnitt fällt; das Messer setzt dort an,
je Schnitt fliegen drei Späne. Sparsam: schwarze Wand, Werkbank als zwei Flächen, eine kleine Uhr
mit Giebel, rundem Zifferblatt und Pendel, der Arm nur zu sehen, wenn die Hand etwas tut. Holz in
den dunklen Brauntönen, die auf der Matrix braun bleiben (Stufe 4 bis 10); der lebendige Vogel
trägt die kräftigen Farben.
"""
import math

from basis import HAUT, SCHWARZ, WEISS, Bild

NAME = "holzschnitzer"
TITEL = "Der Holzschnitzer"
MODELL = "Fable xhigh"

# ── Farben ─────────────────────────────────────────────────────────
TISCH = (82, 40, 4)                            # Tischplatte
BANK = (33, 11, 0)                             # Front der Werkbank
HUT = (0, 120, 40)
HUTSCHNUR = (140, 95, 0)
BART = (200, 200, 215)
JACKE = (200, 15, 15)
AUGE = (50, 25, 10)
KLINGE = (190, 205, 235)
ROH = (49, 19, 0)                              # Klotz
FRISCH = (82, 40, 4)                           # der fertig geschliffene Vogel
KERBE = (33, 11, 0)
SPAN = (255, 215, 130)
HAUFEN = (150, 126, 76)
GEFIEDER = (0, 90, 255)
FLUEGEL = (0, 40, 190)
BRUST = (215, 230, 255)
SCHNABEL = (255, 170, 0)
FUNKE = (255, 230, 140)
NOTE = (255, 200, 0)
DACH = (82, 40, 4)
GEHAEUSE = (49, 19, 0)
TUER = (0, 80, 30)
ZIFFERBLATT = (165, 150, 110)
ZEIGER = (40, 12, 0)
PENDEL = (200, 125, 0)
STANGE = (50, 50, 60)

# ── Aufbau ─────────────────────────────────────────────────────────
SX = 1                                         # Schnitzer: linke Spalte
SCHULTER = (8, 8)
HUT_AUF = (SX + 1, 0)                          # Hut auf dem Kopf
KX, KY = 17, 5                                 # Klotz, 9 breit und 8 hoch, steht auf der Bank
HAUFEN_X = 34                                  # Mitte des Spänehaufens
TISCH_Y, TISCH_BIS = 13, 45
UX, UY = 50, 1                                 # Uhr, 11 breit
TUER_X, TUER_Y = UX + 4, UY + 1                # Türchen, 3 breit und 3 hoch

KOPF_M = ["..........",
          "..........",
          "..wwwww...",
          "..wwhhhh..",
          "..wwhhah..",
          "..wwhhhhh.",
          "..wwbbbb.."]                         # Kopf ohne Hut
RUMPF = [".jjjbbbb..",
         ".jjjjbbj..",
         ".jjjjjjj..",
         ".jjjjjjj..",
         ".jjjjjjj..",
         ".jjjjjjj.."]
HUT_FORM = ["..ggggg..",
            "..sssss..",
            "ggggggggg"]                       # mit Hutschnur
MENSCH = {"g": HUT, "s": HUTSCHNUR, "w": BART, "b": BART, "h": HAUT, "a": AUGE, "j": JACKE}

# Der Vogel im Klotz (Blick nach links): # bleibt stehen, die Buchstaben fallen Schnitt für Schnitt
KARTE = ["m###ccbaa",
         "#####cdba",
         "n####ddd#",
         "n########",
         "o#######e",
         "oo#####ee",
         "ppp###gff",
         "qqq#g#gff"]
LEBT = [".hhh.....",
        "khehh....",
        ".whhh...t",
        ".wwhhhhtt",
        ".wwfffht.",
        "..wwffh..",
        "...whh...",
        "...u.u..."]
HUEPFT = [".hhh..f..",
          "khehhff..",
          ".whhhf..t",
          ".wwhhhhtt",
          ".wwhhhht.",
          "..wwhhh..",
          "...whh...",
          "...u.u..."]                         # im Hüpfer hebt er die Flügel
FLUG_AUF = ["....ff...",
            "....fff..",
            ".hhhffh.t",
            "khehhhhtt",
            ".wwwwhh..",
            "..www...."]
FLUG_MITTE = [".........",
              ".hhh....t",
              "khehhhhtt",
              ".wwffffh.",
              "..www....",
              "........."]
FLUG_AB = [".........",
           ".hhh....t",
           "khehhhhtt",
           ".wwfffhh.",
           "..wfff...",
           "...ff...."]
KOPF = [".hhh.",
        "khehh",
        ".whhh"]
VOGEL = {"h": GEFIEDER, "t": FLUEGEL, "f": FLUEGEL, "w": BRUST, "k": SCHNABEL, "e": SCHWARZ,
         "u": SCHNABEL}
HOLZVOGEL = {"h": FRISCH, "t": FRISCH, "f": ROH, "w": FRISCH, "k": FRISCH, "e": KERBE, "u": FRISCH}

UHR = ["....ddd....",
       "..ddtttdd..",
       "ddddtttdddd",
       "..kktttkk..",
       "..kkzzzkk..",
       "..kzzczzk..",
       "..kzzcczk..",
       "..kzzzzzk..",
       "..kkzzzkk..",
       "..kkkkkkk.."]
UHR_FARBEN = {"d": DACH, "k": GEHAEUSE, "t": TUER, "z": ZIFFERBLATT, "c": ZEIGER}
PENDEL_FORM = [".p.",
               "ppp",
               ".p."]
NOTE_FORM = [".nn",
             ".n.",
             "nn."]

# ── Zeitplan ───────────────────────────────────────────────────────
TAKT = 7                                       # Bilder je Schnitt
REIHE = "abcdefg" + "mnopq" + "r"              # erst die Schwanzseite, dann wenden, dann der Kopf; r = das Auge
VOR_WENDEN = 7                                 # so viele Schnitte vor dem Wenden
WENDE_BREITE = (9, 7, 5, 1, 1, 5, 7, 9)        # so breit ist das Stück beim Umdrehen zu sehen
T_WENDEN = VOR_WENDEN * TAKT                   # 49
T_WEITER = T_WENDEN + len(WENDE_BREITE)        # 57
T_FERTIG = T_WEITER + (len(REIHE) - VOR_WENDEN) * TAKT      # 99
T_FUNKELN = 106
T_FARBE = 118                                  # Farbe läuft vom Kopf zum Schwanz (18 Bilder)
T_LEBT = 136
T_DREHT = 160                                  # dreht sich zur Uhr
T_ABHEBEN = 162                                # flattert auf der Stelle, dann los
T_WIRBEL = 164                                 # die Späne wirbeln davon
T_TUER_AUF = 182
T_DRIN = 196
RUFE = (201, 210, 219)                         # drei Rufe, die Uhr zeigt drei
T_WEG = 229
T_TUER_ZU = 231
T_HOLEN = 233
T_MESSER = 250                                 # nimmt das Messer wieder auf
RUNDE = 255
BLINZELT = (33, 34, 75, 76, 109, 110, 152, 153, 221, 222, 245, 246)     # der Schnitzer blinzelt

# Späne bleiben liegen: erst auf dem Haufen (x zur Mitte, Zeile über der Bank), einzelne daneben
HAUFEN_PLATZ = [(0, 0), (-1, 0), (1, 0), (-2, 0), (0, 1), (2, 0), (-1, 1), (-3, 0), (1, 1), (3, 0),
                (0, 2), (-2, 1), (2, 1)]
STREU = [28, 40, 27, 41, 29, 39, 30, 42, 28, 43, 38, 40, 30]         # dorthin fliegt der zweite Span …
STREU_BLEIBT = (0, 5, 7)                                             # … und bleibt bei diesen Schnitten liegen
HUT_WEG = [(3, -1), (7, 1), (10, 4)]           # der Hut auf dem Weg vom Kopf in die Hand
HUT_UNTEN = (10, 6)


def schnitt_stand(f):
    """→ (fertige Schnitte, laufender Schnitt oder None, Bild im Takt)."""
    if f < T_WENDEN:
        k, u = divmod(f, TAKT)
    elif f < T_WEITER:
        return VOR_WENDEN, None, 0
    elif f < T_FERTIG:
        k, u = divmod(f - T_WEITER, TAKT)
        k += VOR_WENDEN
    else:
        return len(REIHE), None, 0
    return k + (1 if u >= 3 else 0), k, u


def klotz_pixel(n, gespiegelt):
    """Pixel des Klotzes nach n Schnitten: {(Spalte, Zeile): Farbe}."""
    px = {}
    for r, zeile in enumerate(KARTE):
        for c, z in enumerate(zeile):
            if z == "#":
                farbe = HOLZVOGEL[LEBT[r][c]] if n >= len(REIHE) else ROH
            elif REIHE.index(z) >= n:
                farbe = ROH
            else:
                continue
            px[(8 - c if gespiegelt else c, r)] = farbe
    return px


def schnitt_ziel(k):
    """Wo das Messer beim Schnitt k ankommt (Spalte, Zeile im Bild)."""
    if REIHE[k] == "r":                                             # zuletzt sticht er das Auge
        return KX + 1, KY + 1
    stellen = [(8 - c if k < VOR_WENDEN else c, r) for r, zeile in enumerate(KARTE)
               for c, z in enumerate(zeile) if z == REIHE[k]]
    return (KX + round(sum(c for c, _ in stellen) / len(stellen)),
            KY + round(sum(r for _, r in stellen) / len(stellen)))


def messer_spitze(k, u):
    """Messerspitze im Takt: ansetzen (links oben), schräg hinunterschneiden, abheben, zum nächsten Schnitt."""
    x, y = schnitt_ziel(k)
    if u <= 4:
        dx, dy = ((-1, -2), (-1, -2), (-1, -1), (0, 0), (0, 0))[u]
        return x + dx, y + dy
    if k + 1 < len(REIHE) and k + 1 != VOR_WENDEN:
        nx, ny = schnitt_ziel(k + 1)
        nx, ny = nx - 1, ny - 2
    else:
        nx, ny = x - 1, y - 2
    a = 0.4 if u == 5 else 0.8
    return round(x + (nx - x) * a), round(y - 1 + (ny - y + 1) * a)


# Späne je Schnitt: einer auf den Haufen, einer im hohen Bogen daneben, einer fällt gleich herunter
# (Startbild, Start x, y, Ziel x, y, Dauer, Bogenhöhe, bleibt liegen)
SPAENE = []
for _k in range(len(REIHE)):
    _start = (_k * TAKT if _k < VOR_WENDEN else T_WEITER + (_k - VOR_WENDEN) * TAKT) + 3
    _x, _y = schnitt_ziel(_k)
    _dx, _dy = HAUFEN_PLATZ[_k]
    SPAENE.append((_start, _x, _y, HAUFEN_X + _dx, TISCH_Y - 1 - _dy, 9, 3, True))
    SPAENE.append((_start + 1, _x, _y, STREU[_k], TISCH_Y - 1, 8, 4, _k in STREU_BLEIBT))
    SPAENE.append((_start + 2, _x, _y, _x - 2 + _k % 3, TISCH_Y - 1, 4, 1, False))
LIEGEN = [(s[0] + s[5], s[3], s[4]) for s in SPAENE if s[7]]         # ab Bild, x, y


def arm(bild, hand, dy=0):
    """Ärmel von der Schulter gerade zur Hand (am Oberarm zwei Pixel dick), Hand in Hautfarbe;
    was hinter der Bank läge, bleibt verdeckt."""
    (x0, y0), (x1, y1) = (SCHULTER[0], SCHULTER[1] + dy), hand
    n = max(abs(x1 - x0), abs(y1 - y0), 1)
    for i in range(n + 1):
        x, y = round(x0 + (x1 - x0) * i / n), round(y0 + (y1 - y0) * i / n)
        if y < TISCH_Y:
            bild.setze(x, y, HAUT if i == n else JACKE)
        if i < n * 0.6 and y + 1 < TISCH_Y:
            bild.setze(x, y + 1, JACKE)


def schnitzer(bild, dy=0, hut=HUT_AUF, mund=False, vor=0, zu=False):
    """Kopf (beugt sich um `vor` Spalten vor, Auge `zu`), Rumpf und Hut (auf dem Kopf oder an der Stelle `hut`)."""
    bild.figur(SX + vor, dy, KOPF_M, {**MENSCH, "a": HAUT} if zu else MENSCH)
    bild.figur(SX, dy + len(KOPF_M), RUMPF, MENSCH)
    if mund:
        bild.setze(SX + vor + 6, dy + 6, AUGE)
    if hut == HUT_AUF:
        hut = (hut[0] + vor, hut[1] + dy)
    bild.figur(hut[0], hut[1], HUT_FORM, MENSCH)


def uhr(bild, f, tuer_offen):
    bild.figur(UX, UY, UHR, UHR_FARBEN)
    if tuer_offen:
        bild.rechteck(TUER_X, TUER_Y, 3, 3, SCHWARZ)
    mitte, y = UX + 5, UY + len(UHR)
    d = round(2 * math.sin(2 * math.pi * f / 17))                   # Pendel
    bild.setze(mitte, y, STANGE)
    bild.setze(mitte + round(d / 2), y + 1, STANGE)
    bild.figur(mitte + d - 1, y + 2, PENDEL_FORM, {"p": PENDEL})


def vogel_klipp(bild, x0, y0, zeilen, farben, spiegeln):
    """Vogel zeichnen; was rechts vom Türrahmen nicht im Türchen läge, verschwindet in der Uhr."""
    breite = len(zeilen[0])
    for dy, zeile in enumerate(zeilen):
        for dx, z in enumerate(zeile):
            if z == ".":
                continue
            x, y = x0 + (breite - 1 - dx if spiegeln else dx), y0 + dy
            if x >= TUER_X and not (x <= TUER_X + 2 and TUER_Y <= y <= TUER_Y + 2):
                continue
            bild.setze(x, y, farben[z])


def note(bild, x, y):
    bild.figur(x, y, NOTE_FORM, {"n": NOTE})


def bilder():
    liste = []
    for f in range(RUNDE):
        bild = Bild(SCHWARZ)
        n, k, u = schnitt_stand(f)

        # ── Uhr an der Wand ──
        uhr(bild, f, T_TUER_AUF <= f < T_TUER_ZU)

        # ── Schnitzer ──
        dy, vor, hut, mund = 0, 0, HUT_AUF, False
        hand, messer = None, None
        if k is not None:                                           # schnitzt
            messer = messer_spitze(k, u)
            hand = (messer[0] - 2, messer[1] - 2)
            vor = 1 if 2 <= u <= 4 else 0
        elif f < T_WEITER:                                          # wendet das Stück, Messer in der Faust
            hand = (KX - 1 + (9 - WENDE_BREITE[f - T_WENDEN]) // 2, KY + 3)
            messer = (hand[0] - 2, hand[1] - 2)
            if f == T_WEITER - 1:                                   # setzt wieder an
                hand, messer = (15, 4), (17, 6)
        elif f < T_FERTIG + 4:                                      # steckt das Messer weg
            hand = ((16, 6), (15, 8), (14, 10), (13, 12))[f - T_FERTIG]
            messer = (hand[0] + 2, hand[1] + 2)
        elif f < T_FARBE:                                           # beugt sich vor und besieht sein Werk
            vor = 1 if T_FERTIG + 6 <= f < T_FARBE else 0
        elif f < T_LEBT:                                            # fährt zurück, als die Farbe kommt
            mund = True
            vor = -1 if f < T_FARBE + 8 else 0
        elif f < T_ABHEBEN + 4:                                     # staunt, die Hand erhoben
            mund = True
            hand = (12, 6)
        elif f < T_DRIN - 4:                                        # winkt dem Vogel nach
            mund = True
            hand = (12, 4) if (f // 3) % 2 else (13, 5)
        elif f < RUFE[0] - 3:
            hand = (12, 8) if f < T_DRIN - 2 else None
        elif RUFE[0] - 3 <= f < T_WEG + 3:                          # zieht den Hut
            t = min(f - (RUFE[0] - 3), T_WEG + 2 - f)
            hut = HUT_WEG[t] if t < 3 else HUT_UNTEN
            hand = (max(11, hut[0] + 2), hut[1] + 3)
            mund = t >= 3 and (f // 3) % 2 == 0                     # lacht
        elif T_HOLEN <= f < T_MESSER:                               # holt den nächsten Klotz
            t = f - T_HOLEN
            dy = min(3, t, max(0, 11 - t))
            if 4 <= t < 14:
                hand = (KX - 1, KY + 4 + max(0, 11 - t))
            elif t == 14:
                hand = (14, 11)
        elif f >= T_MESSER:                                         # nimmt das Messer wieder auf
            hand = ((12, 11), (12, 9), (13, 7), (13, 5), (14, 3))[f - T_MESSER]
            messer = (hand[0] + 2, hand[1] + 2)
        schnitzer(bild, dy, hut, mund, vor, f in BLINZELT)
        if hand:
            arm(bild, hand, dy)

        # ── Werkbank ──
        bild.rechteck(0, TISCH_Y, TISCH_BIS, 1, TISCH)
        bild.rechteck(0, TISCH_Y + 1, TISCH_BIS, 2, BANK)

        # ── Spänehaufen ──
        for i, (ab, x, y) in enumerate(LIEGEN):
            if f < ab:
                continue
            t = f - T_WIRBEL - i % 4                                # vom Flügelschlag davongewirbelt
            if t > 0:
                x += t * (0.8 + 0.25 * (i % 3))
                y += -1.3 * t + 0.13 * t * t
            if y < 16 and (y < TISCH_Y or x >= TISCH_BIS):
                bild.setze(x, y, HAUFEN)

        # ── Klotz und Holzvogel ──
        if f < T_LEBT:
            if T_WENDEN <= f < T_WEITER:                            # wenden: schmal werden, gespiegelt wieder breit
                j = f - T_WENDEN
                breite = WENDE_BREITE[j]
                px = klotz_pixel(n, j < 4)
                for i in range(breite):
                    quelle = round(i * 8 / (breite - 1)) if breite > 1 else 4
                    for r in range(8):
                        if (quelle, r) in px:
                            bild.setze(KX + (9 - breite) // 2 + i, KY + r, px[(quelle, r)])
            else:
                px = klotz_pixel(n, f < T_WENDEN)
                front = (f - T_FARBE) // 2                          # Farbe läuft über den Vogel
                for (c, r), farbe in px.items():
                    if f >= T_FARBE and c < front:
                        farbe = VOGEL[LEBT[r][c]]
                    elif f >= T_FARBE and c == front:
                        farbe = WEISS
                    bild.setze(KX + c, KY + r, farbe)
        if T_FUNKELN <= f < T_LEBT:                                 # es funkelt um den Vogel
            for i, (x, y) in enumerate(((KX - 2, KY + 2), (KX + 6, KY - 2), (KX + 10, KY + 4), (KX + 2, KY - 2))):
                if (f + i * 3) % 8 < 3:
                    bild.setze(x, y, FUNKE)

        # ── der lebendige Vogel ──
        if T_LEBT <= f < T_DREHT:                                   # schaut den Schnitzer an, hüpft, zwitschert
            t = f - T_LEBT
            hupf = 1 if t in (6, 7, 8, 12, 13, 14) else 0
            bild.figur(KX, KY - hupf, HUEPFT if hupf else LEBT, VOGEL)
            if t in (9, 10, 19, 20):                                # wippt mit dem Schwanz
                bild.setze(KX + 8, KY + 2, SCHWARZ)
                bild.setze(KX + 8, KY + 4, FLUEGEL)
            if t < 4:                                               # Funken stieben auseinander
                for i in range(6):
                    w = math.radians(30 + 60 * i)
                    bild.setze(KX + 4 + (5 + 1.5 * t) * math.cos(w), KY + 3 - (4 + 1.2 * t) * math.sin(w), FUNKE)
            if t in (1, 2):
                bild.setze(KX + 2, KY + 1, GEFIEDER)                # blinzelt
            if 16 <= t < 23:
                bild.setze(KX, KY + 2, SCHNABEL)                    # Schnabel auf
                note(bild, KX - 1, KY - 4 - (t - 16) // 3)
        elif T_DREHT <= f < T_ABHEBEN:
            bild.figur(KX, KY, LEBT, VOGEL, spiegeln=True)
        elif T_ABHEBEN <= f < T_DRIN:                               # flattert auf, fliegt in die Uhr
            s = f - T_ABHEBEN
            a = max(0.0, (s - 6) / (T_DRIN - T_ABHEBEN - 6))
            x0 = KX + (TUER_X + 3 - KX) * a ** 1.15
            auge_y = 7 - s / 6 if s < 6 else 6 - 3 * math.sin(min(1.0, a / 0.45) * math.pi / 2)
            if a > 0.45:                                            # kleiner Bogen nach unten, wie Singvögel fliegen
                auge_y += 1.4 * math.sin(math.pi * (a - 0.45) / 0.55)
            form = (FLUG_AUF, FLUG_AUF, FLUG_MITTE, FLUG_AB, FLUG_AB, FLUG_MITTE)[s % 6]
            vogel_klipp(bild, round(x0), round(auge_y) - (3 if form is FLUG_AUF else 2), form, VOGEL, True)
        elif T_DRIN + 2 <= f < T_WEG:                               # ruft aus dem Türchen
            raus, offen = 0, False
            for ruf in RUFE:
                t = f - ruf
                if 0 <= t < 9:                                      # „Kuck“ hoch, „uck“ tiefer
                    raus = (1, 2, 3, 3, 3, 3, 3, 2, 1)[t]
                    offen = 2 <= t < 7
                    if 2 <= t < 7:
                        note(bild, UX - 5, UY + 1)
                    if 4 <= t < 9:
                        note(bild, UX - 9, UY + 4)
            for dy_, zeile in enumerate(KOPF):                      # was hinter dem Türrahmen läge, bleibt verdeckt
                for dx_, z in enumerate(zeile):
                    if z != "." and TUER_X - raus + dx_ <= TUER_X + 2:
                        bild.setze(TUER_X - raus + dx_, TUER_Y + dy_, VOGEL[z])
            if offen:
                bild.setze(TUER_X - raus, TUER_Y + 2, SCHNABEL)

        # ── neuer Klotz ──
        if f >= T_HOLEN + 4:
            hoch = max(0, 11 - (f - T_HOLEN))
            bild.rechteck(KX, KY + hoch, 9, 8 - hoch, ROH)

        # ── Messer ──
        if messer:
            for x, y in (((messer[0] + hand[0]) // 2, (messer[1] + hand[1]) // 2), messer):
                if y < TISCH_Y:
                    bild.setze(x, y, KLINGE)

        # ── Späne in der Luft ──
        for start, x0, y0, x1, y1, dauer, bogen, _ in SPAENE:
            t = f - start
            if 0 <= t < dauer:
                a = t / dauer
                bild.setze(x0 + (x1 - x0) * a, y0 + (y1 - y0) * a - 4 * bogen * a * (1 - a), SPAN)
        liste.append(bild)
    return liste
