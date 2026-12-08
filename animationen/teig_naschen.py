"""Teig naschen: Weihnachtsbäckerei in der Küche. Links hinten knetet die Mama an der Arbeitsplatte,
mit dem Rücken zum Tisch (blonder Dutt, blaues Kleid, weiße Schürzenbänder), im Ofen glüht es, auf
dem Fenstersims liegt Schnee. Vorn rechts steht das Kind (rote Zöpfe, grüner Pulli) am Tisch neben
der großen Teigschüssel, schielt zur Mama, streckt den Arm aus, holt einen Finger voll Teig und
schleckt ihn mit geschlossenen Augen ab. Da dreht sich die Mama um: Das Kind zuckt zusammen,
versteckt die Hände hinter dem Rücken, schaut zur Decke und pfeift unschuldig (Noten steigen auf),
nur am Mundwinkel klebt noch Teig. Die Mama knetet weiter, das Kind schleckt den Rest weg. Beim
zweiten Mal nimmt es eine ganze Handvoll und greift gleich noch einmal zu – die Mama dreht sich um,
stemmt die Arme in die Hüften und tippt mit dem Fuß, das Kind erstarrt mit der Hand in der Schüssel,
pfeift und zieht den Arm ganz langsam zurück. Die Runde geht ohne Sprung in sich über – 255 Bilder.

Sparsam gezeichnet (08.12.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum einfarbige Flächen (Wand, Schrank, Tischtuch), gleiche
Nachbarspalten und spiegelgleiche Figuren, kein Schneefall im Fenster; die Bewegung selbst kostet
nichts, auch hohe Figuren nicht – teuer sind nur Spalten, die sich von allen anderen unterscheiden.
"""
from basis import BLAU, GELB, HAUT, HELLBLAU, PINK, WEISS, Bild

NAME = "teig_naschen"
TITEL = "Heimlich Teig naschen"
MODELL = "Fable xhigh"

WAND = (6, 4, 22)                              # auf den LEDs schwarz
SCHRANK = (26, 30, 56)                         # Küchenschrank, große Fläche gedämpft
PLATTE = (120, 120, 140)                       # Arbeitsplatte
GLUT = (150, 38, 0)                            # Ofenfenster
RAHMEN = (90, 90, 110)                         # Fensterrahmen
NACHT = (0, 16, 70)
SIMS = (200, 210, 240)                         # Schnee auf dem Sims
TUCH = (110, 0, 14)                            # Tischtuch, große Fläche gedämpft
TUCH_KANTE = (190, 0, 24)
SCHALE = (0, 140, 200)
SCHALENRAND = (200, 225, 255)
TEIG = (255, 225, 130)
AUGE = (45, 20, 10)
MUND = (200, 50, 50)
MUND_OFFEN = (90, 0, 0)
BACKE = (255, 120, 110)
HAAR_KIND = (255, 80, 0)
PULLI = (0, 190, 40)
BEIN = (170, 135, 110)
SCHUH = (150, 0, 20)

MX = 10                                        # linke Spalte der Mama (7 breit)
KX = 43                                        # linke Spalte des Kindes (9 breit)

# ── Ablauf: zwei Durchgänge ────────────────────────────────────────
# Mama: (von, bis, Haltung) – "knetet" (Rücken), "seite", "vorn", "hueften"
MAMA = [(0, 59, "knetet"), (59, 62, "seite"), (62, 98, "vorn"), (98, 101, "seite"),
        (101, 154, "knetet"), (154, 157, "seite"), (157, 161, "vorn"), (161, 212, "hueften"),
        (212, 215, "seite"), (215, 255, "knetet")]
# Weg der linken Hand des Kindes: (Bild, x, y); dazwischen gleichmäßig, außerhalb ruht die Hand
HAND_A = [(18, 43, 11), (23, 41, 10), (28, 39, 8), (31, 37, 8), (34, 37, 8), (36, 38, 7),
          (43, 47, 8), (46, 47, 8), (51, 43, 11)]
HAND_B = [(126, 43, 11), (129, 41, 10), (132, 39, 8), (134, 37, 8), (136, 37, 8), (138, 38, 7),
          (144, 47, 8), (147, 47, 8), (150, 43, 9), (156, 37, 8), (166, 37, 8), (182, 43, 11)]
# Teig am Finger: (von, bis, Größe)
KLECKS = [(35, 46, 1), (137, 147, 2), (167, 182, 1)]
# Augen und Mund des Kindes: (von, bis, Wert); was nicht genannt ist: Augen "links", Mund "zu"
AUGEN = [(8, 10, "zu"), (43, 62, "zu"), (62, 65, "gross"), (65, 80, "hoch"), (84, 100, "hoch"),
         (116, 118, "zu"), (144, 150, "zu"), (157, 164, "gross"), (164, 188, "hoch"),
         (192, 215, "hoch"), (240, 242, "zu")]
MUENDER = [(43, 46, "offen"), (46, 62, "kaut"), (62, 65, "offen"), (65, 100, "pfeift"),
           (105, 109, "zunge"), (144, 147, "offen"), (147, 157, "kaut"), (164, 215, "pfeift"),
           (220, 224, "zunge")]
BACKEN = [(46, 62), (147, 164)]                # volle Backen
REST = [(46, 105), (147, 220)]                 # Teig am Mundwinkel
PFEIFEN = [(65, 100), (164, 215)]

# ── Mama, 7 breit: g Haar, h Haut, a Auge, m Mund, b Kleid, w Schürze, s Bein, k Schuh ──
M_UNTEN_RUECKEN = [".wwwww.", ".bbbbb.", ".bbbbb.", ".bbbbb.", "..s.s..", "..k.k.."]      # ab Zeile 10
M_HOCH = ["..ggg..", ".ggggg.", ".ggggg.", ".ggggg.", ".ggggg.", "...h...", ".bbbbb.", "bbwbwbb",
          "bbbwbbb", "bbwbwbb"]
M_DRUECKT = [".......", "..ggg..", ".ggggg.", ".ggggg.", ".ggggg.", ".ggggg.", "bbbbbbb", "bbwbwbb",
             "bbbwbbb", "bbwbwbb"]
M_SEITE = ["..ggg..", ".ggggg.", ".ggghh.", ".gghha.", ".gghhh.", "...hh..", "..bbbb.", "..bbww.",
           "..bbww.", "..bbhw.", "..bwww.", "..bwww.", "..bwww.", "..bbbb.", "...ss..", "...kk.."]
M_VORN = ["..ggg..", ".ggggg.", ".ghhhg.", ".hhaha.", ".hhhhh.", "..hmh..", ".bbbbb.", "bwwwwwb",
          "bwwwwwb", "hwwwwwh", ".wwwww.", ".wwwww.", ".wwwww.", ".bbbbb.", "..s.s..", "..k.k.."]
# Arme in die Hüften gestemmt, 9 breit (eine Spalte weiter links)
M_HUEFTEN = ["...ggg...", "..ggggg..", "..ghhhg..", "..hhaha..", "..hhhhh..", "...hmh...",
             "..bbbbb..", ".bwwwwwb.", "b.wwwww.b", ".hwwwwwh.", "..wwwww..", "..wwwww..",
             "..wwwww..", "..bbbbb..", "...s.s...", "...k.k..."]
M_FARBEN = {"g": GELB, "h": HAUT, "a": AUGE, "m": MUND, "b": BLAU, "w": WEISS, "s": BEIN, "k": SCHUH}

# ── Kind, 9 breit: o Haar, h Haut; Kopf in den Zeilen 2–7, Pulli 8–11 ──
K_KOPF = ["..ooooo..", ".ooooooo.", ".ohhhhho.", "ohhhhhhho", "ohhhhhhho", "o.hhhhh.o"]
K_FARBEN = {"o": HAAR_KIND, "h": HAUT}
NOTE = [".nn", ".n.", "nn."]
NOTENFARBEN = [HELLBLAU, GELB, PINK]


def wert(f, liste, sonst):
    for von, bis, was in liste:
        if von <= f < bis:
            return was
    return sonst


def drin(f, liste):
    return any(von <= f < bis for von, bis in liste)


def hand(f):
    """Ort der linken Hand, solange sie unterwegs ist; sonst None (ruht am Tischrand)."""
    for weg in (HAND_A, HAND_B):
        for (f0, x0, y0), (f1, x1, y1) in zip(weg, weg[1:]):
            if f0 <= f < f1:
                t = (f - f0) / (f1 - f0)
                return round(x0 + (x1 - x0) * t), round(y0 + (y1 - y0) * t)
    return None


def kueche(bild):
    """Schrank mit Ofen, Fenster mit Schnee auf dem Sims, Tisch mit Teigschüssel."""
    bild.rechteck(0, 10, 21, 6, SCHRANK)
    bild.rechteck(0, 9, 21, 1, PLATTE)
    bild.rechteck(1, 11, 7, 4, GLUT)                                 # Ofenfenster
    bild.rechteck(1, 1, 7, 6, RAHMEN)                                # Fenster über dem Ofen
    bild.rechteck(2, 2, 2, 4, NACHT)
    bild.rechteck(5, 2, 2, 4, NACHT)
    bild.rechteck(1, 6, 7, 1, SIMS)
    bild.rechteck(24, 12, 40, 1, TUCH_KANTE)                         # Tisch mit rotem Tuch
    bild.rechteck(24, 13, 40, 3, TUCH)
    bild.rechteck(32, 6, 3, 1, TEIG)                                 # Teigberg
    bild.rechteck(31, 7, 5, 1, TEIG)
    bild.rechteck(29, 8, 9, 1, TEIG)
    bild.rechteck(27, 9, 13, 1, SCHALENRAND)                         # Schüssel
    bild.rechteck(28, 10, 11, 1, SCHALE)
    bild.rechteck(29, 11, 9, 1, SCHALE)


def mama(bild, f):
    haltung = wert(f, MAMA, "knetet")
    if haltung == "knetet":
        zeit = (f - 215) % 255 if (f >= 215 or f < 59) else f - 101
        bild.figur(MX, 10, M_UNTEN_RUECKEN, M_FARBEN)
        bild.figur(MX, 0, M_DRUECKT if zeit % 12 >= 7 else M_HOCH, M_FARBEN)
    elif haltung == "seite":
        bild.figur(MX, 0, M_SEITE, M_FARBEN)
    elif haltung == "vorn":
        bild.figur(MX, 0, M_VORN, M_FARBEN)
    else:
        bild.figur(MX - 1, 0, M_HUEFTEN, M_FARBEN)
        if (f - 161) % 10 >= 6:                                      # tippt mit dem Fuß
            bild.setze(MX + 4, 15, SCHRANK)
            bild.setze(MX + 5, 15, SCHUH)


def kind(bild, f):
    h = hand(f)
    pfeift = drin(f, PFEIFEN)
    dx = 0
    if h and h[0] <= 39:                                             # beugt sich zur Schüssel
        dx = -1
    elif pfeift and ((f - 65) // 8) % 2:                             # wippt beim Pfeifen
        dx = 1
    dy = -1 if 62 <= f < 64 else 0                                   # zuckt zusammen
    x0 = KX + dx
    bild.figur(x0, 2 + dy, K_KOPF, K_FARBEN)
    bild.rechteck(x0 + 1, 8 + dy, 7, 4 - dy, PULLI)
    if not pfeift:                                                   # rechter Arm (beim Pfeifen hinterm Rücken)
        bild.rechteck(x0 + 8, 9, 1, 2, PULLI)
        bild.setze(x0 + 8, 11, HAUT)
        if h is None:                                                # linker Arm ruht
            bild.rechteck(x0, 9, 1, 2, PULLI)
            bild.setze(x0, 11, HAUT)
    # Augen: zwei Pixel breit, Weiß und Pupille – die Pupille zeigt, wohin es schaut
    augen = wert(f, AUGEN, "links")
    ay = 5 + dy
    for ex in (x0 + 2, x0 + 5):
        if augen == "zu":
            bild.rechteck(ex, ay, 2, 1, AUGE)
        elif augen == "hoch":                                        # zur Decke, weg von der Mama
            bild.setze(ex, ay - 1, WEISS)
            bild.setze(ex + 1, ay - 1, AUGE)
        else:
            if augen == "gross":
                bild.rechteck(ex, ay - 1, 2, 1, WEISS)
            bild.setze(ex, ay, AUGE)                                 # schielt nach links zur Mama
            bild.setze(ex + 1, ay, WEISS)
    if drin(f, BACKEN):
        bild.setze(x0 + 1, 6 + dy, BACKE)
        bild.setze(x0 + 7, 6 + dy, BACKE)
    mund = wert(f, MUENDER, "zu")
    my = 7 + dy
    if mund == "kaut" and (f // 3) % 2 == 0:
        bild.rechteck(x0 + 3, my, 3, 1, MUND)
    elif mund in ("offen", "pfeift"):
        bild.setze(x0 + 4, my, MUND_OFFEN)
    else:
        bild.setze(x0 + 4, my, MUND)
    if drin(f, REST):
        bild.setze(x0 + 3, my, TEIG)
    if mund == "zunge":
        bild.setze(x0 + 3, my, PINK)
    # Arm zur Schüssel und zurück zum Mund
    if h:
        hx, hy = h
        bild.linie(x0, 9, hx, hy, PULLI)
        bild.setze(hx, hy, HAUT)
        klecks = wert(f, KLECKS, 0)
        if klecks:
            bild.setze(hx, hy - 1, TEIG)
        if klecks == 2:
            bild.rechteck(hx - 1, hy - 2, 2, 2, TEIG)
    # Noten steigen auf
    for von, bis in PFEIFEN:
        for k, start in enumerate(range(von + 2, bis - 6, 10)):
            alter = f - start
            if 0 <= alter < 24:
                nx = KX + 10 + alter // 3 + (1 if (alter // 5) % 2 else 0)
                bild.figur(nx, 5 - alter // 3, NOTE, {"n": NOTENFARBEN[k % 3]})


def bilder():
    liste = []
    for f in range(255):
        bild = Bild(WAND)
        kueche(bild)
        mama(bild, f)
        kind(bild, f)
        liste.append(bild)
    return liste
