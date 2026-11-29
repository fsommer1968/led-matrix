"""Spielzeugband (beim Weihnachtsmann): Ein Fließband läuft von links nach rechts. Bunte
Holzklötze rollen herein und halten unter der Spielzeugmaschine; der Wichtel links zieht den Hebel,
die Haube senkt sich, es rumpelt und Funken sprühen – hebt sie sich, steht ein rotes Auto, ein
Teddy oder eine kleine Lok da. Rechts prüft der zweite Wichtel: das Auto flitzt hin und her, der
Teddy brummt (Herzchen steigen auf), die Lok tutet (Dampfwölkchen). Dann fährt es hinaus. Beide
Wichtel tragen grüne Mützen. Die Runde geht ohne Sprung in sich über – 255 Bilder.

Takt 85 Bilder (3 Takte = 255): 24 Bilder fährt das Band einen Platz weiter (ein Bildpunkt je
Bild), 61 Bilder steht es; dann arbeiten Maschine und Prüf-Wichtel gleichzeitig.

Sparsam gezeichnet (29.11.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum dunkle einfarbige Wand ohne Deko (Girlande oder Kranz
kosteten 12000–15000 Bytes), Bandmarken alle vier Bildpunkte nur während der Fahrt (vier Muster;
auch im Stand hätten sie rund 8000 Bytes gekostet), beide Wichtel gleich und spiegelgleich (drei
verschiedene Spalten), Maschine, Haube und Klötze aus gleichen Nachbarspalten. Holz und Teddyfell
sehr dunkles Braun (leuchtet sonst orange), Gesichter blass wie HAUT, Jacken blau, damit sie sich
vom roten Auto abheben.
"""
from basis import (B, DUNKELROT, GELB, GOLD, GRAU, GRUEN, HAUT, HELLBLAU, HELLBRAUN, PINK, ROT,
                   WEISS, Bild, dimmen)

NAME = "spielzeugband"
TITEL = "Spielzeug vom Fließband"
MODELL = "Opus 5.5 hoch"

WAND = (0, 0, 26)
BAND_OBEN = (150, 150, 170)
BAND = (70, 70, 85)
MARKE = (30, 30, 40)
MASCHINE = (60, 62, 85)
MASCHINE_KANTE = (120, 120, 145)
HAUBE = (95, 95, 120)
STREIFEN = (170, 0, 20)
HOLZ = HELLBRAUN                               # Naturholzklotz (sehr dunkles Braun)
FELL = (60, 26, 2)                             # Teddy, Helligkeitsstufe 7
FELL_DUNKEL = (33, 11, 0)
AUGE = (0, 0, 0)
RAD = (75, 75, 90)
MUETZE = GRUEN
JACKE = (0, 80, 255)                           # blau: hebt sich von rotem Auto und Klötzen ab

TAKT, FAHRT = 85, 24                           # 3 Takte = 255
M, T = 20, 44                                  # Mitte unter der Maschine, Mitte am Prüfplatz
W1_X, W2_X = 2, 53                             # Wichtel: Hebel links, Prüfer rechts
HEBEL_X = M - 11

# Wichtel 5 breit, steht hinter dem Band (Füße verdeckt): m Mütze, w Bommel, h Haut, k Auge, j Jacke
WICHTEL = ["..w..",
           "..m..",
           ".mmm.",
           "mmmmm",
           ".hhh.",
           ".khk.",
           "jjjjj",
           "jjjjj",
           "jjjjj",
           "jjjjj"]
W1 = {"w": WEISS, "m": MUETZE, "h": HAUT, "k": AUGE, "j": JACKE}
W2 = W1

# Klötze je Spielzeug (unten links, unten rechts, oben)
KLOETZE = [(ROT, HOLZ, GELB), (HOLZ, PINK, HOLZ), (GRUEN, HOLZ, ROT)]

# Spielzeug (Blick nach rechts), steht auf y 12
AUTO = [["..rrrr...",
         ".rhhrhr..",
         "rrrrrrrrr",
         "rrrrrrrry",
         ".kw...kw."],
        ["..rrrr...",
         ".rhhrhr..",
         "rrrrrrrrr",
         "rrrrrrrry",
         ".wk...wk."]]
AUTO_F = {"r": ROT, "h": HELLBLAU, "y": GELB, "k": RAD, "w": WEISS}
TEDDY = [".d...d.",
         ".fffff.",
         ".fafaf.",
         "ffhnhff",
         ".fffff.",
         ".fffff.",
         ".dd.dd."]
TEDDY_F = {"f": FELL, "d": FELL_DUNKEL, "a": AUGE, "h": HAUT, "n": AUGE}
LOK = [["rrr...gg..",
        "rhr...gg..",
        "rrrbbbbbb.",
        "rrrbbbbbby",
        "rrrrrrrrrr",
        ".oo.oo.oo."],
       ["rrr...gg..",
        "rhr...gg..",
        "rrrbbbbbb.",
        "rrrbbbbbby",
        "rrrrrrrrrr",
        ".o..o..o.."]]
LOK_F = {"r": ROT, "h": GELB, "g": GRAU, "b": (0, 150, 40), "y": GELB, "o": GOLD}
HERZ = ["p.p", "ppp", ".p."]
FUNKEN = [(0, -1), (1, -2), (2, -3), (3, -3), (4, -2), (5, -1)]
DAMPF = [".ww.", "wwww", ".ww."]
AUTO_WEG = [(6, 0), (11, 3), (27, -7), (36, 0)]      # (bis Bild, Versatz): vor, zurück, heim


def raum(bild, weg, faehrt):
    """Band; Marken nur während der Fahrt (vier Muster)."""
    bild.rechteck(0, 13, B, 1, BAND_OBEN)
    bild.rechteck(0, 14, B, 1, BAND)
    for x in range(B):
        if faehrt and (x - weg) % 4 == 0:   # Marken nur während der Fahrt
            bild.setze(x, 14, MARKE)


def kloetze(bild, cx, farben):
    unten_l, unten_r, oben = farben
    bild.rechteck(cx - 3, 10, 3, 3, unten_l)
    bild.rechteck(cx + 1, 10, 3, 3, unten_r)
    bild.rechteck(cx - 1, 7, 3, 3, oben)


def spielzeug(bild, nr, cx, f, laeuft=False, hoch=0):
    """Spielzeug nr (0 Auto, 1 Teddy, 2 Lok) mit Mitte cx auf dem Band."""
    if nr == 0:
        bild.figur(cx - 4, 8 - hoch, AUTO[(f // 2) % 2 if laeuft else 0], AUTO_F)
    elif nr == 1:
        bild.figur(cx - 3, 6 - hoch, TEDDY, TEDDY_F)
    else:
        bild.figur(cx - 5, 7 - hoch, LOK[(f // 3) % 2 if laeuft else 0], LOK_F)


def maschine(bild, q):
    """Maschine über M; q = Bilder seit dem Halt (None, solange das Band fährt)."""
    if q is None or q < 6:
        unten = 5
    elif q < 12:
        unten = 5 + (q - 6) * 7 // 6
    elif q < 28:
        unten = 12
    elif q < 34:
        unten = 12 - (q - 28) * 7 // 6
    else:
        unten = 5
    if unten > 5:                              # Haube über dem Band
        bild.rechteck(M - 6, 5, 13, unten - 5 + 1, HAUBE)
        bild.rechteck(M - 6, unten, 13, 1, MASCHINE_KANTE)
    bild.rechteck(M - 9, 0, 19, 5, MASCHINE)
    bild.rechteck(M - 9, 4, 19, 1, MASCHINE_KANTE)
    bild.rechteck(M - 9, 1, 19, 1, STREIFEN)          # rotes Zierband (alle Spalten gleich)
    an = q is not None and 6 <= q < 34
    bild.setze(M + 7, 3, (ROT if q % 4 < 2 else DUNKELROT) if an else (0, 220, 60))   # Lampe: rot bei der Arbeit, sonst grün
    # Hebel links an der Maschine: senkrecht, wird heruntergezogen
    zieht = q is not None and q < 8
    bild.rechteck(HEBEL_X, 4 if zieht else 2, 1, 3, GRAU)
    bild.setze(HEBEL_X, 7 if zieht else 1, ROT)
    bild.setze(HEBEL_X + 1, 4, GRAU)                    # Lager an der Maschine
    if q is not None and 13 <= q < 28:         # Funken fliegen in Bögen seitlich heraus
        for k in range(3):
            t = (q - 13 + k * 2) % 6
            sx, sy = FUNKEN[t]
            farbe = (GELB, WEISS, GOLD)[(q + k) % 3]
            bild.setze(M - 7 - sx, 12 + sy, farbe)
            bild.setze(M + 7 + sx, 12 + sy, farbe)


def pruefen(bild, nr, q, f):
    """Der Prüf-Wichtel testet Spielzeug nr am Platz T; q = Bilder seit dem Halt."""
    jubelt = 46 <= q < 56                      # zum Schluss: hüpft und reckt den Arm
    oben = 3 - (1 if jubelt and (q // 3) % 2 else 0)
    bild.figur(W2_X, oben, WICHTEL, W2)
    if jubelt:
        bild.setze(W2_X - 1, oben + 5, JACKE)
        bild.setze(W2_X - 1, oben + 4, HAUT)
    if nr == 0:                                # Auto flitzt hin und her (Fernsteuerung)
        dx, alt = 0, (0, 0)
        for bis, ziel in AUTO_WEG:
            if q < bis:
                von_q, von = alt
                dx = round(von + (ziel - von) * (q - von_q) / (bis - von_q))
                break
            alt = (bis, ziel)
        spielzeug(bild, 0, T + dx, f, laeuft=6 <= q < AUTO_WEG[-1][0])
        if q < 40:
            bild.setze(W2_X - 1, 9, JACKE)
            bild.setze(W2_X - 2, 9, GRAU)      # Steuerkasten mit Antenne
            bild.setze(W2_X - 2, 8, WEISS if 6 <= q < 36 and q % 4 < 2 else GRAU)
    elif nr == 1:                              # Teddy brummt, Herzchen steigen
        brummt = 8 <= q < 40
        spielzeug(bild, 1, T, f, hoch=1 if brummt and q % 4 < 2 else 0)
        if 4 <= q < 12:                        # drückt ihm auf den Bauch
            bild.linie(W2_X - 1, 10, T + 4, 10, JACKE)
            bild.setze(T + 3, 10, HAUT)
        for k, start in enumerate((10, 18, 26, 34)):
            t = q - start
            if 0 <= t < 14:
                bild.figur(T - 4 + 4 * (k % 2) + (t // 4) % 2, 4 - t // 2, HERZ,
                           {"p": (PINK if k % 2 else ROT) if t < 9 else dimmen(PINK, 0.5)})
    else:                                      # Lok tutet, Dampfwölkchen; der Wichtel hält sich die Ohren zu
        dx = min(3, max(0, (q - 2) // 2)) if q < 40 else max(0, 3 - (q - 40) // 2)
        spielzeug(bild, 2, T + dx, f, laeuft=q < 10 or 40 <= q < 48)
        for start in (10, 17, 24, 31):
            t = q - start
            if 0 <= t < 13:
                x = T + dx + 1 - t // 3
                farbe = WEISS if t < 8 else dimmen(WEISS, 0.5)
                if t < 3:
                    bild.rechteck(x, 5, 2, 2, farbe)
                else:
                    bild.figur(x - 1, 5 - t // 2, DAMPF, {"w": farbe})
        if 12 <= q < 38:
            bild.setze(W2_X - 1, 7, HAUT)
            bild.setze(W2_X + 5, 7, HAUT)


def bilder():
    liste = []
    for f in range(255):
        takt, p = divmod(f, TAKT)
        faehrt = p < FAHRT
        q = None if faehrt else p - FAHRT
        versatz = max(0, FAHRT - 1 - p)
        weg = takt * FAHRT + min(p + 1, FAHRT)
        bild = Bild(WAND)
        neu, geprueft, raus = takt % 3, (takt - 1) % 3, (takt - 2) % 3
        # Wichtel am Hebel (hinter dem Band)
        bild.figur(W1_X, 3, WICHTEL, W1)
        if q is not None and q < 8:            # zieht den Hebel
            bild.setze(W1_X + 5, 9, W1["j"])
            bild.setze(W1_X + 6, 8, W1["j"])
            bild.setze(W1_X + 6, 7, HAUT)
        elif q is not None and 34 <= q < 44:   # freut sich über das neue Spielzeug
            bild.setze(W1_X + 5, 8, W1["j"])
            bild.setze(W1_X + 5, 7, HAUT)
        else:
            bild.setze(W1_X + 5, 10, W1["j"])
        if faehrt:
            bild.figur(W2_X, 3, WICHTEL, W2)
            kloetze(bild, M - versatz, KLOETZE[neu])
            spielzeug(bild, geprueft, T - versatz, f)
            spielzeug(bild, raus, T + FAHRT - versatz, f)
        else:
            if q < 20:
                kloetze(bild, M, KLOETZE[neu])
            else:
                spielzeug(bild, neu, M, f)
            pruefen(bild, geprueft, q, f)
        maschine(bild, q)
        if q is not None and 34 <= q < 42:     # neues Spielzeug glänzt
            for dx, dy in ((-6, 6), (6, 6)):
                bild.setze(M + dx, dy, WEISS if q % 2 else GELB)
        raum(bild, weg, faehrt)
        liste.append(bild)
    return liste
