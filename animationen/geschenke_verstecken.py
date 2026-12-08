"""Geschenke verstecken: Vor dem offenen Kleiderschrank liegt ein Haufen bunter Pakete. Mama kommt,
stopft eins nach dem anderen in den Schrank, bis er bis oben voll ist, drückt die Tür zu (die
zweimal wieder aufgeht), wischt sich die Stirn und geht. Die Tür wackelt, springt auf, alle Pakete
purzeln im Bogen heraus auf den Boden. Mama reißt die Arme hoch – da kommt das Kind im Schlafanzug,
hüpft vor Freude; Mama hält ihm die Augen zu und schiebt es hinaus. Der Haufen bleibt liegen, und
die Runde beginnt von vorn – 255 Bilder.

Sparsam gezeichnet: dunkle Wand in einer Farbe, Schrank mit gleichen Nachbarspalten (die linke Tür
bleibt immer zu), sechs Pakete mit schlichtem Band, keine Sterne, kein Flimmern. Holz sehr dunkel
(leuchtet sonst orange), Figuren und Pakete tragen die Farbe.
"""
from basis import (BLAU, GELB, GRAU, HAUT, LILA, ORANGE, PINK, ROT, SCHWARZ, TUERKIS, WEISS, B, Bild)

NAME = "geschenke_verstecken"
TITEL = "Geschenke verstecken"
MODELL = "Fable xhigh"

WAND = (12, 8, 34)
BODEN = (56, 22, 0)
RAHMEN = (84, 34, 0)                           # Schrank: Gesims, Seiten, Füße
TUER = (52, 20, 0)
FELD = (30, 10, 0)                             # vertieftes Feld in der Tür
TUER_INNEN = (70, 28, 0)                       # aufgeschwungene Tür von innen
KNOPF = GELB
KNOPF_MATT = (130, 105, 0)
KRANZ = (0, 120, 30)
HAAR = (140, 40, 0)
KLEID = (0, 170, 50)
AUGE = (50, 25, 10)
BLOND = (255, 200, 40)
ANZUG = (0, 200, 255)                          # Schlafanzug des Kindes

# Schrank: Korpus x 3..24, linke Tür 4..13 (immer zu), rechte Tür 14..23 (Scharnier rechts)
SX0, SX1 = 3, 24
TY0, TY1 = 2, 13                               # Türen und Innenraum, Zeilen
MITTE = 14                                     # erste Spalte der rechten Tür
BODEN_Y = 15
MAMA_Y, KIND_Y = 4, 8

# Zeitplan
T_DA = 28                                      # Mama steht am Haufen
JE_PAKET = 10
T_ZU = T_DA + 6 * JE_PAKET                     # 88: Tür zudrücken
T_STIRN = 116
T_WEG = 126
T_WACKELN = 138
T_KNALL = 150
T_FALL = 152                                   # erstes Paket fällt, dann alle vier Bilder eins
FLUG = 12
T_KIND = 178
T_FREUDE = 190
T_NEIN = 196
T_HIN = 208
T_RAUS = 214
T_LEER = 246
DRUECKT = (104, 105, 106, 111, 112, 113)       # Tür geht einen Spalt auf, Mama drückt nach
X_STOPFEN, X_TUER, X_SCHRECK, X_AUGEN = 27, 17, 49, 53
X_KIND = 59

# Pakete: Zeilen und Farben; Platz im Haufen und im Schrank (linke obere Ecke)
PAKETE = {
    "A": (["RRgRR", "ggggg", "RRgRR", "RRgRR"], {"R": ROT, "g": GELB}),
    "D": (["PwP", "www", "PwP", "PwP"], {"P": PINK, "w": WEISS}),
    "B": (["BBwBB", "wwwww", "BBwBB"], {"B": BLAU, "w": WEISS}),
    "E": (["LLtLL", "LLtLL"], {"L": LILA, "t": TUERKIS}),
    "C": (["GrG", "GrG", "GrG"], {"G": GELB, "r": ROT}),
    "F": (["OwO", "OwO"], {"O": ORANGE, "w": WEISS}),
}
HAUFEN = {"A": (31, 11), "D": (38, 11), "B": (42, 12), "E": (31, 9), "C": (38, 8), "F": (43, 10)}
FACH = {"F": (15, 12), "C": (20, 11), "E": (14, 10), "B": (19, 8), "D": (15, 6), "A": (15, 2)}
REIHE = "FCEBDA"                               # so wird gestopft; heraus fällt es umgekehrt

# Mama, Blick nach links: k Haar, h Haut, a Auge, d Kleid, b Bein
MAMA = [".kkk.", "kkkkk", "hahkk", "hhhkk", ".ddd.", ".ddd.", ".ddd.", "ddddd", "ddddd"]
BEINE = [[".b.b.", ".b.b."], ["..b..", "..b.."]]
ARME = {                                       # (dx, Zeile, Zeichen), Blick nach links
    "haengen": [(0, 5, "d"), (0, 6, "h")],
    "vor": [(0, 5, "d"), (-1, 5, "d"), (-2, 5, "h")],
    "hoch_a": [(0, 4, "d"), (-1, 3, "h"), (4, 4, "d"), (5, 3, "h")],
    "hoch_b": [(0, 4, "d"), (-1, 3, "d"), (-1, 2, "h"), (4, 4, "d"), (5, 3, "d"), (5, 2, "h")],
    "stirn_a": [(0, 5, "d"), (-1, 4, "d"), (-1, 3, "h")],
    "stirn_b": [(0, 5, "d"), (-1, 4, "d"), (-1, 2, "h")],
}
MAMA_FARBEN = {"k": HAAR, "h": HAUT, "a": AUGE, "d": KLEID, "b": GRAU}

# Kind, Blick nach links: y Haar, p Schlafanzug
KIND = ["yyy", "ahy", "hhh", "ppp", "ppp", "ppp"]
KIND_BEINE = ["p.p", ".p."]
KIND_FARBEN = {"y": BLOND, "h": HAUT, "a": AUGE, "p": ANZUG}


def tuer_weite(f):
    """10 = zu, 9 = ein Spalt, 1..8 = halb, 0 = nur die Kante, -1..-3 = aufgeschwungen."""
    if f < T_ZU:
        return -3
    if f < T_ZU + 3:
        return f - T_ZU - 2
    if f < T_ZU + 11:
        return f - T_ZU - 1
    if f < T_KNALL:
        wackelt = f >= T_WACKELN and (f - T_WACKELN) // 2 % 2 == 0
        return 9 if f in DRUECKT or wackelt else 10
    return (5, 1, -2, -3)[min(3, f - T_KNALL)]


def raum(bild):
    bild.rechteck(0, BODEN_Y, B, 1, BODEN)
    bild.figur(36, 1, [".ggg.", "g...g", "g...g", "g...g", ".grg."], {"g": KRANZ, "r": ROT})
    bild.rechteck(SX0 - 1, 1, SX1 - SX0 + 3, 1, RAHMEN)              # Gesims
    bild.rechteck(SX0, TY0, 1, 12, RAHMEN)
    bild.rechteck(SX1, TY0, 1, 12, RAHMEN)
    bild.rechteck(SX0, 14, 2, 1, RAHMEN)                             # Füße
    bild.rechteck(SX1 - 1, 14, 2, 1, RAHMEN)
    bild.rechteck(SX0 + 1, 14, SX1 - SX0 - 3, 1, SCHWARZ)
    bild.rechteck(SX0 + 1, TY0, 10, 12, TUER)                        # linke Tür, immer zu
    bild.rechteck(SX0 + 3, TY0 + 2, 6, 8, FELD)
    bild.rechteck(MITTE - 2, 7, 1, 2, KNOPF)
    bild.rechteck(MITTE, TY0, 10, 12, SCHWARZ)                       # Innenraum rechts


def tuer(bild, weite):
    if weite < 0:                                                    # aufgeschwungen, rechts daneben
        bild.rechteck(SX1 + 1, TY0, -weite, 12, TUER_INNEN)
    elif weite > 0:
        bild.rechteck(SX1 - weite, TY0, weite, 12, TUER)
        if weite == 10:
            bild.rechteck(MITTE + 2, TY0 + 2, 6, 8, FELD)
        if weite >= 3:
            bild.rechteck(SX1 - weite + 1, 7, 1, 2, KNOPF)


def paket(bild, k, x, y, kopf=False):
    """kopf=True zeichnet das Paket auf dem Kopf (es überschlägt sich im Fallen)."""
    zeilen, farben = PAKETE[k]
    bild.figur(int(round(x)), int(round(y)), zeilen[::-1] if kopf else zeilen, farben)


def knall(bild, f):
    """Die Tür fliegt auf: drei kurze helle Striche rechts neben dem Schrank, drei Bilder lang."""
    t = f - T_KNALL
    if 0 <= t < 3:
        for y in (3, 8, 12):
            bild.rechteck(SX1 + 4 + t, y, 2, 1, GELB if t < 2 else KNOPF_MATT)


def paket_ort(k, f):
    """→ (x, y, wo) mit wo = 'fach', 'haufen' oder 'luft'."""
    zeilen, _ = PAKETE[k]
    w, h = len(zeilen[0]), len(zeilen)
    hx, hy = HAUFEN[k]
    sx, sy = FACH[k]
    i = REIHE.index(k)
    t = f - (T_DA + i * JE_PAKET)
    if t < 2:
        return hx, hy, "haufen"
    rx, ry = X_STOPFEN + 6, MAMA_Y + 7 - h                           # in Mamas Hand, rechts
    lx = X_STOPFEN - 1 - w                                           # und links
    if t == 2:
        return (hx + rx) / 2, (hy + ry) / 2, "luft"
    if t == 3:
        return rx, ry, "luft"
    if t < 9:
        u = (t - 4) / 5
        return lx + (sx - lx) * u, ry + (sy - ry) * u, "luft"
    t = f - (T_FALL + (5 - i) * 4)                                   # heraus: oben zuerst
    if t < 0:
        return sx, sy, "fach"
    if t < FLUG:
        u = t / FLUG
        return sx + (hx - sx) * u, max(0, sy + (hy - sy) * u * u - 6 * u * (1 - u)), "luft"
    return hx, hy - (1 if t < FLUG + 2 else 0), "haufen"


def mama(f):
    """→ (x, dy, nach_rechts, arme, schritt) oder None, wenn sie nicht im Bild ist."""
    if f < T_DA:
        return 64 - round(f * (64 - X_STOPFEN) / T_DA), 0, False, "haengen", f // 3 % 2
    if f < T_ZU:
        t = (f - T_DA) % JE_PAKET
        return X_STOPFEN, 0, t < 4, "haengen" if t == 9 else "vor", 0
    if f < T_ZU + 11:
        return X_STOPFEN - round((f - T_ZU) * (X_STOPFEN - X_TUER) / 11), 0, False, "vor", f // 3 % 2
    if f < T_STIRN:
        return X_TUER + (1 if f in DRUECKT else 0), 0, False, "vor", 0
    if f < T_WEG:
        arme = "haengen" if f < T_STIRN + 2 else ("stirn_a", "stirn_b")[(f - T_STIRN) // 2 % 2]
        return X_TUER + 1, 0, False, arme, 0
    if f < T_FALL:
        x = X_TUER + 1 + round((f - T_WEG) * (X_SCHRECK - X_TUER - 1) / (T_FALL - T_WEG))
        if f >= T_KNALL:
            return x, -1, True, "hoch_b", 0
        return x, 0, True, "haengen", f // 3 % 2
    if f < T_NEIN:
        return X_SCHRECK, -1 if f < T_FALL + 2 else 0, False, ("hoch_b", "hoch_a")[(f - T_FALL) // 3 % 2], 0
    if f < T_HIN:
        return X_SCHRECK, 0, True, ("hoch_a", "vor")[(f - T_NEIN) // 3 % 2], 0
    if f < T_RAUS:
        return X_SCHRECK + round((f - T_HIN) * (X_AUGEN - X_SCHRECK) / (T_RAUS - T_HIN)), 0, True, "vor", f // 3 % 2
    if f < T_LEER:
        return X_AUGEN + round((f - T_RAUS) * (64 - X_AUGEN) / (T_LEER - T_RAUS)), 0, True, "vor", f // 3 % 2
    return None


def mama_zeichnen(bild, x, dy, rechts, arme, schritt):
    y = MAMA_Y + dy
    bild.figur(x, y, MAMA + BEINE[schritt], MAMA_FARBEN, spiegeln=rechts)
    for dx, zeile, c in ARME[arme]:
        bild.setze(x + (4 - dx if rechts else dx), y + zeile, MAMA_FARBEN[c])


def kind(f, mama_x):
    """→ (x, dy, nach_rechts, arme_hoch, schritt) oder None."""
    if f < T_KIND:
        return None
    if f < T_FREUDE:
        return 64 - round((f - T_KIND) * (64 - X_KIND) / (T_FREUDE - T_KIND)), 0, False, False, f // 3 % 2
    if f < T_HIN:
        return X_KIND, (0, -1, -2, -2, -1, 0)[(f - T_FREUDE) % 6], False, True, 0
    if f < T_RAUS:
        return X_KIND, 0, False, False, 0
    zurueck = 10 <= f - T_RAUS < 16                                  # schaut noch einmal zurück
    return mama_x + 6, 0, not zurueck, False, f // 3 % 2


def kind_zeichnen(bild, x, dy, rechts, arme_hoch, schritt):
    y = KIND_Y + dy
    bild.figur(x, y, KIND + [KIND_BEINE[schritt]], KIND_FARBEN, spiegeln=rechts)
    if arme_hoch:
        for dx in (-1, 3):
            bild.setze(x + dx, y + 3, ANZUG)
            bild.setze(x + dx, y + 2, HAUT)


def bilder():
    liste = []
    for f in range(255):
        bild = Bild(WAND)
        raum(bild)
        orte = {k: paket_ort(k, f) for k in REIHE}
        for k in REIHE:                                              # im Schrank: unten zuerst
            if orte[k][2] == "fach":
                paket(bild, k, *orte[k][:2])
        tuer(bild, tuer_weite(f))
        knall(bild, f)
        m = mama(f)
        if m:
            mama_zeichnen(bild, *m)
        for k in "ADBECF":                                           # Haufen: unten zuerst
            if orte[k][2] == "haufen":
                paket(bild, k, *orte[k][:2])
        for k in REIHE:
            if orte[k][2] == "luft":
                paket(bild, k, *orte[k][:2], kopf=f >= T_FALL and f // 3 % 2 == 1)
        kd = kind(f, m[0] if m else 64)
        if kd:
            kind_zeichnen(bild, *kd)
        liste.append(bild)
    return liste
