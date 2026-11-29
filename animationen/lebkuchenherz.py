"""Lebkuchenherz: An der Marktbude mit rot-weißer Markise steht ein großes, noch nacktes
Lebkuchenherz auf der verschneiten Theke, dahinter die Bäckerin mit weißer Haube. Eine Kundin mit
Bommelmütze kommt von rechts und wartet vor der Theke. Die Bäckerin nimmt die Spritztüte und zieht
den Zuckerguss: erst den weißen Rand rundherum, dann einen rosa Herz-Kringel hinein, zuletzt grüne
Punkte. Dann fädelt sie ein rotes Band durch die beiden Löcher, fasst das Herz an den Seiten, hebt
es an, reicht es über die Theke, hängt es der Kundin um den Hals und winkt. Die Kundin hüpft vor Freude
und geht mit dem Herzen davon; die Bäckerin holt unter der Theke das nächste nackte Herz hervor –
die Runde geht ohne Sprung in sich über, 255 Bilder. Kein Text auf dem Herzen.

Sparsam gezeichnet (29.11.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum Markise, Wand, Theke und Boden als einfarbige Streifen,
die Markise spiegelgleich zum Herzen (gespiegelte Herzspalten sind dann gleich), die Bäckerin
steht genau hinter dem Herzen (ihre Spalten kosten kaum extra), draußen nur drei Sterne und eine
Tanne, kein Schneefall. Das Herz bleibt sehr dunkel (HELLBRAUN aus basis.py) und steht vor einer
helleren, graublauen Budenwand – Braun leuchtet auf den LEDs sonst orange.
"""
from basis import (B, HAUT, HELLBLAU, HELLBRAUN, LILA, NACHTBLAU, ROT, WEISS, Bild, dimmen)

NAME = "lebkuchenherz"
TITEL = "Lebkuchenherz verzieren"
MODELL = "Opus 5.5 hoch"

RUNDE = 255

# ── Farben ─────────────────────────────────────────────────────────
WAND = (52, 60, 98)                            # Budenwand: heller als das Herz, gedämpft
MARKISE_W = (200, 200, 215)
THEKE_SCHNEE = (160, 170, 210)
THEKE = HELLBRAUN
KANTE = (150, 160, 200)                        # Schnee am Boden
LEBKUCHEN = HELLBRAUN
GUSS = WEISS
ROSA = (255, 90, 170)
GRUEN_GUSS = (40, 230, 40)
BAND = ROT
TUETE = (210, 210, 225)
AUGE = (50, 25, 10)
STERN = (255, 240, 200)
TANNE = (0, 95, 35)
STERNE = [(46, 2, 0, 32), (53, 0, 13, 40), (61, 3, 23, 24)]          # x, y, Phase, Periode

BUDE = 42                                      # Bude reicht von Spalte 0 bis 41

# ── Herz (12 breit, 9 hoch) ────────────────────────────────────────
MASKE = [".####..####.", "############", "############", "############", ".##########.",
         "..########..", "...######...", "....####....", ".....##....."]
FELDER = [(x, y) for y, z in enumerate(MASKE) for x, c in enumerate(z) if c == "#"]
# weißer Rand, gegen den Uhrzeigersinn von der Spitze aus
RAND = [(5, 8), (4, 7), (3, 6), (2, 5), (1, 4), (0, 3), (0, 2), (0, 1), (1, 0), (2, 0), (3, 0),
        (4, 0), (5, 1), (6, 1), (7, 0), (8, 0), (9, 0), (10, 0), (11, 1), (11, 2), (11, 3),
        (10, 4), (9, 5), (8, 6), (7, 7), (6, 8)]
# rosa Herz-Kringel innen, von unten links herum
KRINGEL = [(5, 6), (4, 5), (3, 4), (2, 3), (3, 2), (4, 2), (5, 3), (6, 3), (7, 2), (8, 2), (9, 3),
           (8, 4), (7, 5), (6, 6)]
PUNKTE = [(2, 1), (5, 4), (6, 4), (9, 1)]
# Band durch die Löcher oben, über dem Herzen (dx, dy relativ zur Herzecke)
SCHLAUFE = [(2, -1), (3, -2), (4, -3), (5, -3), (6, -3), (7, -3), (8, -2), (9, -1)]

HX, HY = 17, 4                                 # Herz auf der Theke (Spitze in Zeile 12)
KX = 37                                        # Kundin vor der Theke (Spalten 37–40)
HX_UM, HY_UM = KX - 4, 5                       # umgehängt
RUHE = (14, 12)                                # Spritztüte liegt auf der Theke (Spitze)

# ── Ablauf ─────────────────────────────────────────────────────────
T_KOMMT, T_DA = 0, 40                          # Kundin läuft herein
T_GUSS = 44                                    # erste Spitze am Herzen
T_BAND = 154                                   # Band wird durchgezogen (3 Bilder je Pixel)
T_GREIFT, T_HEBT, T_TRAEGT, T_SENKT, T_LOS = 180, 186, 190, 214, 220
T_FREUT, T_GEHT = 220, 226
T_ZURUECK, T_NEU, T_NEU_OBEN = 226, 236, 246


def guss_plan():
    """Spitzenweg der Tüte: Liste (Bild, x, y, Farbe oder None); Farbe = hier wird Guss gesetzt."""
    plan, t = [], T_GUSS - 8
    x, y = RUHE
    def reise(nx, ny, dauer):
        nonlocal t, x, y
        for i in range(1, dauer + 1):
            plan.append((t, round(x + (nx - x) * i / dauer), round(y + (ny - y) * i / dauer), None))
            t += 1
        x, y = nx, ny
    def strich(punkte, farbe, je):
        nonlocal t, x, y
        for dx, dy in punkte:
            x, y = HX + dx, HY + dy
            for k in range(je):
                plan.append((t, x, y, farbe if k == 0 else None))
                t += 1
    reise(HX + 5, HY + 8, 8)
    strich(RAND, GUSS, 2)
    reise(HX + 5, HY + 6, 4)
    strich(KRINGEL, ROSA, 2)
    for dx, dy in PUNKTE:
        reise(HX + dx, HY + dy, 2)
        strich([(dx, dy)], GRUEN_GUSS, 2)
    reise(*RUHE, 6)
    return plan


PLAN = guss_plan()
GUSS_ZEIT = {(x - HX, y - HY): (t, farbe) for t, x, y, farbe in PLAN if farbe}
GUSS_ENDE = PLAN[-1][0] + 1
assert GUSS_ENDE <= T_BAND, GUSS_ENDE

# Bäckerin (von vorn), 4 breit, Zeilen 0–12; steht hinter dem Herzen, die Theke verdeckt die Beine
# w Haube, h Gesicht, a Auge, k Kleid, s Schürze
BAECKERIN = [".ww.", "wwww", "haah", "hhhh"] + ["kkkk"] + ["kssk"] * 8
B_FARBEN = {"w": WEISS, "h": HAUT, "a": AUGE, "k": (0, 130, 50), "s": (170, 175, 200)}
KLEID = B_FARBEN["k"]
SX = HX + 4                                    # mittig hinter dem Herzen (Spalten 21–24)
SX_WEIT = 27                                   # so weit geht sie beim Hinüberreichen

# Kundin (Blick nach links), 4 breit, Zeilen 0–14: w Bommel, m Mütze, h Gesicht, a Auge,
# s Schal, j Jacke, b Hose
KUNDIN = [".ww.", "mmmm", "mmmm", "ahhh", "hhhh", "ssss", "jjjj", "jjjj", "jjjj", "jjjj",
          "jjjj", "jjjj", "bbbb", "b..b", "b..b"]
KUNDIN_SCHRITT = [KUNDIN[:13] + [".bb.", ".bb."], KUNDIN[:13] + ["b..b", "b..b"]]
K_FARBEN = {"w": WEISS, "m": HELLBLAU, "h": HAUT, "a": AUGE, "s": ROT, "j": LILA,
            "b": (0, 40, 170)}
KOPF = 5                                       # Zeilen 0–4 liegen vor dem Band


def bude(bild):
    bild.rechteck(0, 0, BUDE, 13, WAND)
    for i, x in enumerate(range(-3, BUDE, 4)):                    # Markise, spiegelgleich zum Herzen
        bild.rechteck(x, 0, 4, 1, ROT if i % 2 == 0 else MARKISE_W)
    theke(bild)


def theke(bild):
    bild.rechteck(0, 13, BUDE, 1, THEKE_SCHNEE)
    bild.rechteck(0, 14, BUDE, 1, THEKE)


def draussen(bild, f):
    for x, y, phase, periode in STERNE:
        bild.setze(x, y, dimmen(STERN, 1.0 if (f + phase) % periode < periode * 0.6 else 0.5))
    for k in range(7):                                            # schlanke Tanne
        halb = min(2, (k + 1) // 3)
        bild.rechteck(58 - halb, 7 + k, 2 * halb + 1, 1, TANNE)
    bild.setze(58, 6, THEKE_SCHNEE)
    bild.rechteck(0, 15, B, 1, KANTE)


def herz(bild, hx, hy, f, verziert):
    """Herz bei (hx, hy); verziert: Guss, soweit bis Bild f gespritzt."""
    for dx, dy in FELDER:
        farbe = LEBKUCHEN
        if verziert and (dx, dy) in GUSS_ZEIT:
            t, g = GUSS_ZEIT[(dx, dy)]
            if f >= t:
                farbe = g
        bild.setze(hx + dx, hy + dy, farbe)


def band(bild, hx, hy, n):
    for dx, dy in SCHLAUFE[:n]:
        bild.setze(hx + dx, hy + dy, BAND)


def arm(bild, sx, hand):
    """Arm von der näheren Schulter der Bäckerin zur Hand."""
    schulter = (sx, 4) if hand[0] < sx + 2 else (sx + 3, 4)
    bild.linie(schulter[0], schulter[1], hand[0], hand[1], KLEID)
    bild.setze(*hand, HAUT)


def tuete(bild, tx, ty, farbe, sx):
    """Spritztüte schräg, Spitze unten rechts bei (tx, ty), Hand oben links."""
    arm(bild, sx, (tx - 3, ty - 2))
    bild.setze(tx - 2, ty - 2, TUETE)
    bild.setze(tx - 1, ty - 2, TUETE)
    bild.setze(tx - 1, ty - 1, TUETE)
    bild.setze(tx, ty, farbe)


def kundin_lage(f):
    """(x, y, Schritt?) der Kundin."""
    if f < T_DA:
        return B - round((B - KX) * f / T_DA), 0, True
    if f < T_GEHT:
        hops = T_FREUT <= f and (f - T_FREUT) // 2 % 2 == 1
        return KX, -1 if hops else 0, False
    return KX + round((f - T_GEHT) * 32 / (RUNDE - 1 - T_GEHT)), 0, True  # mit Herz ganz hinaus


def kundin(bild, f, x, y, schritt, teil):
    """teil 'koerper' (ab Zeile KOPF) oder 'kopf' (darüber)."""
    sprite = KUNDIN_SCHRITT[(f // 3) % 2] if schritt else KUNDIN
    zeilen = sprite[KOPF:] if teil == "koerper" else sprite[:KOPF]
    bild.figur(x, y + (KOPF if teil == "koerper" else 0), zeilen, K_FARBEN)


def herz_lage(f):
    """(hx, hy) des verzierten Herzens, solange die Bäckerin es hat."""
    if f < T_HEBT:
        return HX, HY
    if f < T_TRAEGT:
        return HX, HY - (1 if f >= T_HEBT + 2 else 0)
    if f < T_SENKT:
        return HX + round((HX_UM - HX) * (f - T_TRAEGT) / (T_SENKT - T_TRAEGT)), HY - 1
    return HX_UM, min(HY_UM, HY - 1 + (f - T_SENKT))


def bilder():
    liste = []
    for f in range(RUNDE):
        bild = Bild(NACHTBLAU)
        draussen(bild, f)
        bude(bild)
        kx, ky, schritt = kundin_lage(f)
        umgehaengt = f >= T_LOS
        hx, hy = (kx - 4, HY_UM + ky) if umgehaengt else herz_lage(f)
        zu_sehen = f < T_NEU or hx < B                            # bis es mit der Kundin hinausgeht

        # Bäckerin: hinter dem Herzen, beim Hinüberreichen ein Stück nach rechts
        sx, haende = SX, []
        if T_GREIFT <= f < T_LOS:
            sx = min(SX_WEIT, hx + 4)
            haende = [(hx - 1, hy + 3)] + ([(hx + 12, hy + 3)] if hx + 12 <= sx + 5 else [])
        elif T_LOS <= f < T_NEU:                                  # winkt kurz, geht zurück zur Mitte
            sx = SX_WEIT - round((SX_WEIT - SX) * min(1, max(0, f - T_ZURUECK) / 8))
            if f < T_ZURUECK:
                haende = [(sx + 5, 1 + (f // 2) % 2)]
        neu_y = None
        if f >= T_NEU:                                            # nächstes Herz unter der Theke hervor
            neu_y = 13 - round((13 - HY) * min(1, (f - T_NEU) / (T_NEU_OBEN - T_NEU)))
            if f < T_NEU_OBEN + 2:
                haende = [(HX - 1, neu_y + 3), (HX + 12, neu_y + 3)]

        if zu_sehen:
            nb = min(len(SCHLAUFE), (f - T_BAND) // 3 + 1) if f >= T_BAND else 0
            band(bild, hx, hy, nb)                                # Band hinter den Köpfen
        bild.figur(sx, 0, BAECKERIN, B_FARBEN)
        for hand in haende:                                       # Arme hinter dem Herzen
            arm(bild, sx, hand)
        if neu_y is not None:
            herz(bild, HX, neu_y, f, False)
            theke(bild)
        kundin(bild, f, kx, ky, schritt, "koerper")
        if zu_sehen:
            herz(bild, hx, hy, f, True)
        kundin(bild, f, kx, ky, schritt, "kopf")

        # Spritztüte und Band in der Hand (vor dem Herzen)
        if PLAN[0][0] <= f < GUSS_ENDE:
            _, tx, ty, _ = PLAN[f - PLAN[0][0]]
            t, g = GUSS_ZEIT.get((tx - HX, ty - HY), (RUNDE, TUETE))
            tuete(bild, tx, ty, g if t <= f else TUETE, sx)       # Spitze in der Gussfarbe
        else:
            bild.rechteck(RUHE[0] - 2, RUHE[1], 3, 1, TUETE)       # Tüte liegt auf der Theke
        if T_BAND <= f < T_BAND + 3 * len(SCHLAUFE):              # Hand zieht das Band
            dx, dy = SCHLAUFE[nb - 1]
            arm(bild, sx, (HX + dx, HY + dy - 1))
        liste.append(bild)
    return liste
