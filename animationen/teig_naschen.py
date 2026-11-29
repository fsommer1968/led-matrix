"""Teig naschen: Weihnachtsbäckerei in der Küche. Links schiebt die Mama (rote Haare mit Dutt, grünes
Kleid, weiße Schürze) mit dem Rücken zum Tisch ein Blech Plätzchen in den Ofen und klappt die Tür
zu. Rechts am Tisch sitzt das Kind (blonde Haare, blauer Pulli) vor der Teigschüssel, schielt zur
Mama, steckt heimlich den Finger in den hellen Teig und schleckt ihn genüsslich ab – die Augen zu,
Herzchen steigen auf. Da dreht sich die Mama um: Blitzschnell ist die Hand weg, das Kind schaut zur
Decke und pfeift unschuldig (Noten steigen auf), nur am Mundwinkel klebt noch Teig. Die Mama
schmunzelt, schüttelt den Kopf und dreht sich wieder zum Ofen; das Kind schleckt den Teig vom Mund.
Dann holt die Mama das Blech wieder heraus und prüft die Plätzchen – und das Spiel beginnt von vorn,
diesmal langt das Kind gleich zweimal hinein, bis sie sich mit dem Blech in der Hand umdreht. Noch nicht
fertig: Das Blech kommt wieder in den Ofen, die Runde geht ohne Sprung in sich über – 255 Bilder.

Sparsam gezeichnet (29.11.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum eine einfarbige dunkle Wand, Ofen, Tisch und Schüssel
aus waagerechten Streifen, Figuren fünf Spalten breit, nur ein Knopf am Ofen (drei kosteten 6 KB),
keine Lampe und keine Girlande (je rund 5 KB), kein Fenster; es bewegt sich meist nur die
Mama oder das Kind. Holz sehr dunkel (Braun leuchtet auf den LEDs sonst orange), der Teig hell.
"""
from basis import B, GELB, HAUT, HELLBLAU, PINK, Bild

NAME = "teig_naschen"
TITEL = "Heimlich Teig naschen"
MODELL = "Opus 5.5 hoch"

RUNDE = 255
ZWEITE = 128                                   # ab hier die zweite Runde des Spiels

# ── Farben ─────────────────────────────────────────────────────────
WAND = (8, 6, 26)                              # Küchenwand: dunkel, kühl
TISCHKANTE = (49, 19, 0)                       # HELLBRAUN
TISCH = (33, 11, 0)                            # BRAUN
OFEN = (40, 40, 56)                            # große Fläche gedämpft
OFEN_OBEN = (110, 110, 130)
KNOPF = (190, 190, 205)
TUER = (75, 75, 95)
GRIFF = (160, 160, 180)
GLUT = (120, 40, 0)                            # Sichtfenster: es glüht drinnen
INNEN = (26, 6, 0)                             # offener Ofen
HEIZUNG = (190, 25, 0)
BLECH = (140, 140, 160)
KEKS = (245, 220, 150)                         # rohe Plätzchen: hell
KEKS_GLUT = (230, 160, 50)                     # hinter der Scheibe
TEIG = (250, 240, 205)                         # heller Teig
TEIG_SCHATTEN = (200, 185, 140)
SCHUESSEL = (0, 70, 150)
SCHUESSEL_RAND = (90, 150, 235)
SCHUESSEL_FUSS = (0, 40, 95)

HAAR = (235, 170, 0)                           # Kind: blond
PULLI = (0, 80, 255)
AUGE = (50, 25, 10)
ZU = (150, 100, 80)                            # Auge genüsslich zu
MUND = (200, 60, 70)
SPITZMUND = (150, 0, 25)
ZUNGE = (255, 80, 120)
M_HAAR = (170, 0, 20)                          # Mama: rot mit Dutt
KLEID = (0, 140, 50)
SCHUERZE = (200, 200, 220)
STRUMPF = (60, 0, 20)
SCHUH = (120, 0, 20)
LACHEN = (230, 30, 60)
WANGE = (255, 110, 130)

# ── Figuren ────────────────────────────────────────────────────────
# Kind (Blick nach links), Spalten 50–54, Kopf ab Zeile 3; r Haar, h Haut, a Auge, m Mund, j Pulli
K_X, K_Y = 50, 3
KOPF = [".rrrr", "rrrrr", "harrr", "hhhrr", "mhhh."]
KOPF_OBEN = [".rrrr", "harrr", "hhhrr", "hhhrr", "mhhh."]           # schaut zur Decke
RUMPF = [".jjjj", "jjjjj", "jjjjj"]
MUND_XY = (K_X, K_Y + 4)
SCHULTER = (K_X + 1, K_Y + 6)
KINN = (K_X, K_Y + 5)                          # hier klebt der Teig

# Mama (Blick nach links, also mit dem Rücken zum Kind), 5 breit, Spalten 19–23
M_X = 19
MAMA = [".rrrr", "rrrrr", "harrr", "hhhr.", "mhh..", "kkkkk", "sskkk", "sskkk", "sskkk", "sskkk",
        "sskkk", "sskkk", "sskkk", "kkkkk", ".b.b.", ".c.c."]
# von vorn (nur beim Umdrehen)
MAMA_VORN = [".rrr.", "rrrrr", "rahar", "rhhhr", ".hmh.", "kkkkk", "ksssk", "ksssk", "ksssk", "ksssk",
             "ksssk", "ksssk", "ksssk", "kkkkk", ".b.b.", ".c.c."]

# Ofen links, Spalten 0–14; Blech 10 breit
BLECH_B = 10
DRIN, DRAUSSEN = 2, 8                          # linke Blechkante im Ofen bzw. in Mamas Händen
BLECH_Y = 11

# ── Ablauf ─────────────────────────────────────────────────────────
# Mama
T_SCHIEBEN, T_DRIN = 2, 20                     # Blech hinein
T_ZU, T_ZU_ENDE = 24, 30                       # Tür zuklappen
T_KNOPF, T_KNOPF_ENDE = 34, 44                 # Zeit einstellen
T_AUF, T_AUF_ENDE = 140, 146                   # Tür aufklappen
T_RAUS, T_RAUS_ENDE = 146, 158                 # Blech heraus, prüfen
# Kind und Umdrehen, je Runde gleich (t zählt ab Rundenbeginn)
T_DREHT, T_ZURUECK = 76, 106                   # Mama dreht sich um und wieder zurück
T_SCHMUNZELT, T_SCHMUNZELT_ENDE = 82, 104
T_PFEIFT_ENDE = 108
T_ABSCHLECKEN, T_SAUBER = 114, 122


def runde(f):
    """(t, zweite Runde?)"""
    return (f - ZWEITE, True) if f >= ZWEITE else (f, False)


def gehe(t, a, b, xa, xb):
    """Gleichmäßig von xa (bei t=a) nach xb (bei t=b)."""
    if t <= a:
        return xa
    if t >= b:
        return xb
    return round(xa + (xb - xa) * (t - a) / (b - a))


# ── Küche ──────────────────────────────────────────────────────────
def tuer_zustand(f):
    """0 zu, 1 halb, 2 offen."""
    if f < T_ZU or f >= T_AUF_ENDE:
        return 2
    if f < T_ZU_ENDE:
        return 2 - (f - T_ZU) * 3 // (T_ZU_ENDE - T_ZU)
    if f < T_AUF:
        return 0
    return (f - T_AUF) * 3 // (T_AUF_ENDE - T_AUF)


def blech_x(f):
    """Linke Blechkante, solange es im Ofen oder bei der Mama am Ofen ist (sonst None)."""
    if f < T_RAUS:
        return gehe(f, T_SCHIEBEN, T_DRIN, DRAUSSEN, DRIN)
    return gehe(f, T_RAUS, T_RAUS_ENDE, DRIN, DRAUSSEN)


def blech(bild, x0, keks=KEKS):
    bild.rechteck(x0, BLECH_Y, BLECH_B, 1, BLECH)
    for dx in (1, 4, 7):
        bild.rechteck(x0 + dx, BLECH_Y - 1, 2, 1, keks)


def ofen(bild, f, im_ofen):
    bild.rechteck(0, 5, 15, 1, OFEN_OBEN)
    bild.rechteck(0, 6, 15, 10, OFEN)
    bild.setze(12, 6, KNOPF)                                         # Zeitschalter
    zustand = tuer_zustand(f)
    if zustand == 0:                                                 # zu: es glüht durch die Scheibe
        bild.rechteck(1, 8, 13, 6, TUER)
        bild.rechteck(2, 8, 11, 1, GRIFF)
        bild.rechteck(2, 9, 11, 4, GLUT)
        if im_ofen:
            blech(bild, DRIN, KEKS_GLUT)
            bild.rechteck(DRIN, BLECH_Y, BLECH_B, 1, TUER)
        return
    bild.rechteck(1, 8, 13, 6, INNEN)
    bild.rechteck(2, 8, 11, 1, HEIZUNG)
    if zustand == 1:                                                 # halb: die Tür steht schräg
        bild.rechteck(1, 11, 13, 3, TUER)
        bild.rechteck(2, 11, 11, 1, GRIFF)
    else:                                                            # offen: Tür unten heruntergeklappt
        bild.rechteck(0, 14, 15, 1, TUER)
        bild.rechteck(1, 15, 13, 1, GRIFF)


def tisch_und_schuessel(bild, delle):
    bild.rechteck(41, 6, 5, 1, TEIG)                                 # Teigberg
    bild.rechteck(39, 7, 9, 1, TEIG)
    if delle:
        bild.setze(*FINGER, TEIG_SCHATTEN)                             # Fingerspur
    bild.rechteck(38, 8, 11, 1, SCHUESSEL_RAND)
    bild.rechteck(39, 9, 9, 2, SCHUESSEL)
    bild.rechteck(36, 11, B - 36, 1, TISCHKANTE)
    bild.rechteck(36, 12, B - 36, 4, TISCH)
    bild.rechteck(40, 10, 7, 1, SCHUESSEL_FUSS)


# ── Mama ───────────────────────────────────────────────────────────
def mama(bild, f):
    t, zweite = runde(f)
    farben = {"r": M_HAAR, "h": HAUT, "a": AUGE, "m": HAUT, "k": KLEID, "s": SCHUERZE,
              "b": STRUMPF, "c": SCHUH}
    vorn = t in (T_DREHT, T_DREHT + 1, T_ZURUECK, T_ZURUECK + 1)
    gedreht = T_DREHT + 2 <= t < T_ZURUECK
    halt_blech = zweite and (f >= T_RAUS) or f < T_DRIN
    if vorn:
        bild.figur(M_X, 0, MAMA_VORN, farben)
        if halt_blech:                                               # Blech vor dem Bauch
            blech(bild, M_X - 3)
            bild.setze(M_X, BLECH_Y - 1, HAUT)
            bild.setze(M_X + 4, BLECH_Y - 1, HAUT)
        return
    kopf_dx = 0
    if gedreht:
        if T_SCHMUNZELT <= t < T_SCHMUNZELT_ENDE:
            farben["m"] = LACHEN
            if (t - T_SCHMUNZELT) % 8 >= 6:
                farben["a"] = ZU                                     # schmunzelt mit zugekniffenen Augen
        if 90 <= t < 100:
            kopf_dx = (1, 0, -1, 0)[(t - 90) // 3 % 4]               # schüttelt den Kopf
    if gedreht:
        bild.figur(M_X, 5, MAMA[5:], farben, spiegeln=True)
        bild.figur(M_X + kopf_dx, 0, MAMA[:5], farben, spiegeln=True)
        if farben["m"] == LACHEN:
            bild.setze(M_X + 2 + kopf_dx, 3, WANGE)
    else:
        bild.figur(M_X, 0, MAMA, farben)
    schulter = (M_X + 2, 6)
    hand = None
    if gedreht and halt_blech:                                       # mit dem Blech zum Kind gedreht
        blech(bild, M_X + 6)
        hand = (M_X + 5, BLECH_Y - 1)
    elif halt_blech or (T_RAUS <= f and not gedreht):
        hand = (blech_x(f) + BLECH_B, BLECH_Y - 1)
        if f < T_DRIN and f >= T_DRIN - 2:
            hand = (hand[0] + 1, hand[1] - 1)
    elif T_DRIN <= f < T_ZU + 4:                                     # Hand zurück, klappt die Tür zu
        hand = (14, 11 if f < T_ZU else 9)
    elif T_KNOPF <= f < T_KNOPF_ENDE:                                # stellt die Zeit ein
        hand = (13, 6)
        if (f - T_KNOPF) // 3 % 2:
            bild.setze(12, 6, OFEN)                                  # der Knopf dreht sich
    elif T_AUF - 4 <= f < T_RAUS:                                    # greift zum Türgriff
        hand = (14, 9 if f < T_AUF + 2 else 12)
    if hand:
        bild.linie(schulter[0], schulter[1], hand[0], hand[1], KLEID)
        bild.setze(hand[0], hand[1], HAUT)


# ── Kind ───────────────────────────────────────────────────────────
# Wie oft das Kind in den Teig langt: (Hand an der Schüssel, Finger im Teig) je Runde
TAUCHEN = {False: [(34, 42)], True: [(28, 35), (46, 52)]}
FINGER = (45, 6)                               # hier steckt der Finger im Teig


def genuss_ab(zweite):
    """Ab hier genießt das Kind (nach dem letzten Abschlecken)."""
    return TAUCHEN[zweite][-1][1] + 12


def kind_ablauf(t, zweite):
    """Liefert (Hand oder None, Augen zu?, schaut hoch?, Mund, wippt?)."""
    for start, drin in TAUCHEN[zweite]:
        if start <= t < start + 5:                                   # schleicht zur Schüssel
            x = gehe(t, start, start + 4, SCHULTER[0] - 1, FINGER[0])
            return (x, gehe(t, start, start + 4, 8, FINGER[1])), False, False, MUND, False
        if start + 5 <= t < drin + 2:                                # Finger im Teig
            return FINGER, False, False, MUND, False
        if drin + 2 <= t < drin + 6:                                 # zum Mund
            return (gehe(t, drin + 2, drin + 5, FINGER[0], MUND_XY[0] - 1),
                    gehe(t, drin + 2, drin + 5, FINGER[1], MUND_XY[1])), False, False, MUND, False
        if drin + 6 <= t < drin + 12:                                # Finger abschlecken, Augen zu
            return (MUND_XY[0] - 1, MUND_XY[1]), True, False, ZUNGE if t % 4 < 2 else MUND, False
    if genuss_ab(zweite) <= t <= T_DREHT:                            # genießt: Augen zu, wippt
        return None, True, False, MUND, True
    if T_DREHT < t < T_PFEIFT_ENDE:                                  # erwischt? Nein: pfeift
        return None, False, True, SPITZMUND, False
    if T_ABSCHLECKEN <= t < T_SAUBER:                                # Teig vom Kinn schlecken
        return None, False, False, ZUNGE if t % 4 < 2 else MUND, False
    return None, False, False, MUND, False


def kind(bild, f):
    t, zweite = runde(f)
    hand, zu, hoch, mund, wippt = kind_ablauf(t, zweite)
    dy = 1 if wippt and (t // 4) % 2 else 0
    farben = {"r": HAAR, "h": HAUT, "a": ZU if zu else AUGE, "m": mund, "j": PULLI}
    bild.figur(K_X, K_Y + 5, RUMPF, farben)
    bild.figur(K_X, K_Y + dy, KOPF_OBEN if hoch else KOPF, farben)
    if hoch:
        bild.setze(MUND_XY[0] - 1, MUND_XY[1], SPITZMUND)          # gespitzte Lippen
    if TAUCHEN[zweite][0][1] + 6 <= t < T_SAUBER - 2:                # Teig am Kinn
        bild.setze(KINN[0], KINN[1] + dy, TEIG)
    if hand:
        bild.linie(SCHULTER[0], SCHULTER[1], hand[0], hand[1], PULLI)
        bild.setze(hand[0], hand[1], HAUT)
    if t == T_DREHT + 1:                                             # zack, die Hand ist weg: Wischspur
        bild.rechteck(FINGER[0] + 2, 8, 2, 1, ZU)
    # Herzchen beim Genießen (verschwinden, sobald die Mama sich umdreht)
    for k in range(4):
        s = genuss_ab(zweite) - 4 + k * 7
        if s <= t <= T_DREHT:
            u = t - s
            bild.figur(K_X + 5 + 2 * (k % 2), K_Y - u // 2, HERZ, {"x": PINK})
    # Noten beim Pfeifen
    for k in range(4):
        s = T_DREHT + 3 + k * 7
        if s <= t < s + 12:
            u = t - s
            bild.figur(MUND_XY[0] - 3 - u // 3 - k % 2, MUND_XY[1] - 4 - u // 3, NOTE,
                       {"x": GELB if k % 2 else HELLBLAU})


HERZ = ["x.x", "xxx", ".x."]
NOTE = [".x", ".x", "xx"]


# ── Bilder ─────────────────────────────────────────────────────────
def bilder():
    liste = []
    for f in range(RUNDE):
        bild = Bild(WAND)
        t, zweite = runde(f)
        im_ofen = T_DRIN <= f < T_RAUS
        ofen(bild, f, im_ofen)
        if not im_ofen and not (zweite and T_DREHT <= t < T_ZURUECK + 2):
            blech(bild, blech_x(f))                                  # Blech am Ofen in Mamas Händen
        elif tuer_zustand(f) and im_ofen:
            blech(bild, DRIN)                                        # im offenen Ofen
        tisch_und_schuessel(bild, TAUCHEN[zweite][0][1] <= t < 120)
        mama(bild, f)
        kind(bild, f)
        liste.append(bild)
    return liste
