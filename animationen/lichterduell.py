"""Lichterduell im verschneiten Dorf: Zwei gleiche Giebelhäuser stehen sich gegenüber, davor ihre
Nachbarn – links in Rot mit gelber Mütze, rechts in Blau mit türkiser. Beide Häuser hängen über
Dachständer und Leitung am selben Mast mit dem Sicherungskasten in der Mitte. Abwechselnd stecken
die zwei am eigenen Haus etwas ein und reißen dann die Arme hoch, jeder mehr als der andere
(links warme Farben, rechts kalte):

  links   goldene Kette am Dachrand
  rechts  bunte Kette am Dachrand, dazu ein Stern auf dem First
  links   auch ein Stern, dazu ein Lichternetz über die ganze Wand
  rechts  auch ein Netz, dazu Lichter an der Leitung bis zum Mast
  links   auch die Leitung, und das ganze Haus blinkt
  rechts  blinkt dagegen

Die Häuser blinken im Wechsel, immer schneller, die Lampe am Kasten geht von Grün über Gelb auf
Rot, das Licht flackert – Funke am Kasten, alles ist schlagartig dunkel, auch die Fenster. Nur Mond
und Sterne bleiben, vom Schnee am Boden ein Schimmer, am Kasten blinkt es rot, von den Nachbarn
sieht man bloß die Augen. Der linke knipst eine Taschenlampe an, geht zum Kasten und legt die
Sicherung wieder ein: Die Fenster leuchten, sonst nichts. Anfang und Ende zeigen dasselbe Bild –
255 Bilder.

0–5      Ruhe: Fensterlicht, beide Nachbarn schauen sich an
6–101    sechs Schritte zu 16 Bildern: 4 Bilder einstecken, dann jubeln; das Neue blitzt weiß auf
78–137   Blinken im Wechsel (rechts ab 90), halbe Periode 3, 2, 1 Bilder
138–141  Flackern, 142–145 Funke, ab 144 dunkel; Augen ab 150
196–221  Taschenlampe, Weg zum Kasten; 222 Sicherung drin, Fenster an
226–231  zurück, ab 232 Ruhe wie am Anfang

Sparsam gezeichnet: Die Matrix speichert nur 80 KB je Animation, jedes Bild wird einzeln und
spaltenweise komprimiert. Gemessen hat geholfen: beide Häuser mit derselben Wandfarbe (das rechte
ist dann eine Kopie des linken), Treppengiebel aus Spaltenpaaren, Lichter nur in jeder zweiten
Spalte und im Netz je Zeile eine Farbe, die Leitung nur in der Lücke zwischen den Häusern, der Mond
aus drei gleichen Spalten über der Lücke statt über einem Dach, wenige Sterne, kein Schneefall. Im
Dunkeln sind die Häuser ganz weg; dieses Drittel der Runde kostet fast nichts. Die Wände sind
gedämpft, damit die Lichter die Farbe tragen.
"""
from basis import (B, GELB, GOLD, HAUT, HELLBLAU, LILA, NACHTBLAU, ORANGE, PINK, ROT, TUERKIS,
                   WEISS, Bild, dimmen)

NAME = "lichterduell"
TITEL = "Lichterduell der Nachbarn"
MODELL = "Fable xhigh"

# ── Farben ─────────────────────────────────────────────────────────
DACH = (190, 200, 235)                         # Schnee auf Dach und Boden
BODEN = (78, 90, 140)
DACH_NACHT = (56, 60, 80)                      # ohne Strom: nur ein Schimmer
BODEN_NACHT = (26, 30, 48)
WAND = (58, 18, 12)                            # beide Häuser gleich und gedämpft
FENSTER = (255, 170, 40)
MAST = (50, 50, 62)
DRAHT = (40, 40, 52)
KASTEN = (74, 74, 92)
MOND = (240, 230, 170)
STERN = (255, 240, 200)
AUGE = (50, 25, 10)
AUGEN_NACHT = (220, 220, 255)
HOSE = (60, 60, 85)
STRAHL = (140, 130, 50)
LAMPE = (255, 240, 160)
ANZEIGE_GRUEN = (0, 220, 60)
STERNE = [(5, 1, 17, 85), (26, 1, 0, 51), (60, 1, 30, 85)]      # x, y, Phase, Periode (teilt 255)

# Nachbarn: Mütze, Jacke
NACHBARN = [(GELB, ROT), (TUERKIS, (0, 90, 255))]
# Lichter je Haus: Dachkette, Stern, Netz (zwei Farben), Leitung (zwei Farben)
KETTE = [[GOLD, dimmen(GOLD, 0.4)], [HELLBLAU, PINK, (60, 255, 60)]]
FIRSTSTERN = [GELB, (200, 230, 255)]
NETZ = [(ROT, GELB), (LILA, HELLBLAU)]
LEITUNG = [(ORANGE, GELB), (PINK, TUERKIS)]

# ── Ablauf ─────────────────────────────────────────────────────────
SCHRITTE = [6, 22, 38, 54, 70, 86]             # Beginn der sechs Schritte, links fängt an
SCHRITT, STECKEN = 16, 4
# ab wann ein Teil leuchtet: Kette, Stern, Netz, Leitung
EIN = [{"kette": 10, "stern": 42, "netz": 46, "leitung": 74},
       {"kette": 26, "stern": 30, "netz": 58, "leitung": 62}]
BLINK = [78, 90]                               # ab hier blinkt das ganze Haus
FLACKERN, FUNKE, DUNKEL = 138, 142, 144
AUGEN_AUF, LAMPE_AN, KLICK, ZURUECK, RUHE = 150, 196, 222, 226, 232

XH = [1, 44]                                   # linke Kante der Häuser (19 Spalten, First in der Mitte)
XN = [20, 37]                                  # linke Kante der Nachbarn (7 Spalten, Körper in der Mitte)


def _seiten():
    """Welches Haus beim Blinken gerade leuchtet (0 links, 1 rechts); der Wechsel wird schneller."""
    folge, f, seite = {}, BLINK[0], 0
    for dauer in [3] * 12 + [2] * 8 + [1] * 8:
        for _ in range(dauer):
            folge[f] = seite
            f += 1
        seite ^= 1
    return folge


SEITE = _seiten()

# ── Figuren (Blick nach rechts), 7 breit ───────────────────────────
STEH = ["..mmm..", "..mmm..", "..hha..", "..hhh..", "..jjj..", "..jjj..", "..bbb..", "..b.b.."]
GEH = [STEH, STEH[:7] + ["..bb..."]]
STECK = ["..mmm..", "..mmm..", "..hha..", "..hhh..", "..jjjjg", "..jjj..", "..bbb..", "..b.b.."]
STECK_GEH = [STECK, STECK[:7] + ["..bb..."]]
JUBEL_HOCH = ["g.mmm.g", ".jmmmj.", "..hha..", "..hhh..", "..jjj..", "..jjj..", "..bbb..", "..b.b.."]
JUBEL_TIEF = ["..mmm..", "..mmm..", "g.hha.g", ".jhhhj.", "..jjj..", "..jjj..", "..bbb..", "..b.b.."]


def first(c):
    """Dachlinie des Hauses: First in Spalte 9, nach außen alle zwei Spalten eine Stufe tiefer."""
    return 3 + (abs(c - 9) + 1) // 2


def im_fenster(c, y):
    return ((3 <= c <= 6 or 12 <= c <= 15) and 10 <= y <= 12) or (8 <= c <= 10 and 6 <= y <= 7)


def leuchtet(s, f):
    """Ob die Lichter von Haus s im Bild f an sind (im Blinken nur die halbe Zeit)."""
    if f >= DUNKEL:
        return False
    if BLINK[s] <= f < FLACKERN:
        return SEITE[f] == s
    return True


def himmel(bild, f):
    bild.rechteck(35, 0, 3, 3, MOND)                                 # drei gleiche Spalten: billig
    for x, y, phase, periode in STERNE:
        bild.setze(x, y, dimmen(STERN, 1.0 if (f + phase) % periode < periode * 0.6 else 0.5))


def haus(bild, s, hell, flacker):
    if not hell:                                                     # ohne Strom ist es weg
        return
    x0 = XH[s]
    for c in range(19):
        y0 = first(c)
        bild.setze(x0 + c, y0, DACH)
        if 1 <= c <= 17:
            bild.rechteck(x0 + c, y0 + 1, 1, 13 - y0, WAND)
    licht = dimmen(FENSTER, flacker)
    bild.rechteck(x0 + 3, 10, 4, 3, licht)
    bild.rechteck(x0 + 12, 10, 4, 3, licht)
    bild.rechteck(x0 + 8, 6, 3, 2, licht)


def lichter(bild, s, f, flacker):
    """Alles, was der Nachbar s bis zum Bild f eingesteckt hat."""
    x0 = XH[s]
    takt = f // 5

    def farbe(teil, f_normal):
        """Farbe eines Teils: noch aus (None), frisch eingesteckt (weiß) oder seine Farbe."""
        if f < EIN[s][teil]:
            return None
        if f < EIN[s][teil] + 2:
            return WEISS
        return dimmen(f_normal, flacker)

    for i, c in enumerate(range(1, 18, 2)):                          # Kette unter der Dachkante
        bild.setze(x0 + c, first(c) + 1, farbe("kette", KETTE[s][(i + takt) % len(KETTE[s])]))
    stern = farbe("stern", FIRSTSTERN[s])
    if stern:
        bild.setze(x0 + 9, 1, stern)
        for dx, dy in (((0, -1), (0, 1), (-1, 0), (1, 0)) if takt % 2 else
                       ((-1, -1), (1, -1), (-1, 1), (1, 1))):
            bild.setze(x0 + 9 + dx, 1 + dy, stern)
    for c in range(1, 18, 2):                                        # Netz: jede zweite Spalte und Zeile
        for y in range(first(c) + 3, 14):
            if y % 2 and not im_fenster(c, y):
                bild.setze(x0 + c, y, farbe("netz", NETZ[s][(y // 2 + takt) % 2]))
    for i, x in enumerate(range(21, 30, 2)):                         # Lichter an der Leitung
        bild.setze(x if s == 0 else 63 - x, 4, farbe("leitung", LEITUNG[s][(i + takt) % 2]))


def mast(bild, f, hell):
    if hell:
        bild.rechteck(31, 3, 2, 11, MAST)
        bild.rechteck(19, 4, 12, 1, DRAHT)                           # Leitung vom Dachständer zum Mast
        bild.rechteck(33, 4, 12, 1, DRAHT)
        bild.rechteck(19, 5, 1, 3, DRAHT)                            # Dachständer an den Hausecken
        bild.rechteck(44, 5, 1, 3, DRAHT)
    if hell or f >= LAMPE_AN:                                        # im Dunkeln erst im Lampenlicht
        bild.rechteck(30, 8, 4, 4, KASTEN if hell else dimmen(KASTEN, 0.7))
    if f < BLINK[0] or f >= KLICK:
        anzeige = ANZEIGE_GRUEN
    elif f < SCHRITTE[5] + SCHRITT:
        anzeige = GELB
    elif f < DUNKEL:
        anzeige = ROT if (f // 2) % 2 == 0 else ORANGE
    else:                                                            # Störung: rot, blinkt langsam
        anzeige = (150, 0, 0) if (f // 6) % 2 == 0 else None
    bild.rechteck(31, 9, 2, 2, anzeige)


def funke(bild, k):
    """Vier Bilder: Kasten weiß, Strahlen in acht Richtungen laufen nach außen und verglühen."""
    bild.rechteck(30, 8, 4, 4, [WEISS, WEISS, GELB, (150, 70, 0)][k])
    weiten = [[], [0, 1], [1, 2, 3], [3, 4]][k]
    farbe = [None, WEISS, GELB, (160, 80, 0)][k]
    for dx in (-1, 0, 1):
        for dy in (-1, 0, 1):
            if dx or dy:
                bx = 29 if dx < 0 else 34 if dx > 0 else (31 if dy < 0 else 32)
                by = 7 if dy < 0 else 12 if dy > 0 else (9 if dx < 0 else 10)
                for i in weiten:
                    if by + dy * i < 14:
                        bild.setze(bx + dx * i, by + dy * i, farbe)


def nachbar(bild, s, f):
    muetze, jacke = NACHBARN[s]
    farben = {"m": muetze, "j": jacke, "h": HAUT, "a": AUGE, "g": HAUT, "b": HOSE}
    zeilen, zur_mitte, dx, dy = STEH, True, 0, 0
    schritt = next((i for i, start in enumerate(SCHRITTE) if start <= f < start + SCHRITT), None)
    k = f - SCHRITTE[schritt] if schritt is not None else 0
    if AUGEN_AUF <= f < KLICK and not (s == 0 and f >= LAMPE_AN):    # im Dunkeln nur die Augen
        zu = [(160, 161, 178, 179), (150, 151, 152, 168, 169, 186, 187)][s]
        if f not in zu:
            blick = (1 if s == 0 else -1) if (f >= LAMPE_AN or 170 <= f < 184) else 0
            for ax in (2, 4):
                bild.setze(XN[s] + ax + blick, 8, AUGEN_NACHT)
        return
    if DUNKEL <= f < KLICK and not (s == 0 and f >= LAMPE_AN):
        return
    if s == 0 and LAMPE_AN <= f < ZURUECK:                           # mit der Taschenlampe zum Kasten
        dx = max(0, min(3, (f - LAMPE_AN - 2) // 4))
        zeilen = STECK_GEH[(f // 2) % 2] if LAMPE_AN + 2 <= f < LAMPE_AN + 14 else STECK
        if f < KLICK:
            farben = {z: dimmen(c, 0.55) for z, c in farben.items()}
            farben["g"] = LAMPE
            for x in range(XN[0] + dx + 7, 30):
                bild.setze(x, 10, STRAHL)
    elif s == 0 and ZURUECK <= f < RUHE:                             # zurück an den Platz
        dx = 3 - (f - ZURUECK) // 2
        zeilen, zur_mitte = GEH[f % 2], False
    elif schritt is not None and schritt % 2 == s and k < STECKEN:   # steckt am eigenen Haus ein
        zeilen, zur_mitte = STECK, False
        if k == STECKEN - 1:
            bild.setze(19 if s == 0 else 44, 10, GELB)
    elif BLINK[s] <= f < FLACKERN:                                   # springt im Takt des eigenen Hauses
        zeilen, dy = (JUBEL_HOCH, -1) if SEITE[f] == s else (JUBEL_TIEF, 0)
    elif schritt is not None and schritt % 2 == s:                   # jubelt über das Neue
        zeilen, dy = (JUBEL_HOCH, -1) if (k // 2) % 2 == 0 else (JUBEL_TIEF, 0)
    elif schritt is not None and k >= 12:                            # der andere dreht sich schon zum Haus
        zur_mitte = False
    elif FUNKE <= f < DUNKEL:                                        # Schreck
        dy = -1
    spiegeln = zur_mitte == (s == 1)                                 # Figuren sind nach rechts gezeichnet
    bild.figur(XN[s] + (dx if s == 0 else -dx), 6 + dy, zeilen, farben, spiegeln)


def bilder():
    liste = []
    for f in range(255):
        hell = f < DUNKEL or f >= KLICK
        flacker = 0.4 if FLACKERN <= f < FUNKE and f % 2 == 0 else 1.0
        bild = Bild(NACHTBLAU)
        himmel(bild, f)
        bild.rechteck(0, 14, B, 1, DACH if hell else DACH_NACHT)
        bild.rechteck(0, 15, B, 1, BODEN if hell else BODEN_NACHT)
        mast(bild, f, hell)
        for s in (0, 1):
            haus(bild, s, hell, flacker)
            if leuchtet(s, f):
                lichter(bild, s, f, flacker)
        for s in (0, 1):
            nachbar(bild, s, f)
        if FUNKE <= f < FUNKE + 4:
            funke(bild, f - FUNKE)
        liste.append(bild)
    return liste
