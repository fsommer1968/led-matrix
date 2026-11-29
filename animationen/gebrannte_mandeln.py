"""Gebrannte Mandeln: Ganz nah steht ein großer Kupferkessel auf der blauen Gasflamme, oben an der
Dachkante des Marktstands hängen zwei Lämpchen. Rechts daneben rührt der Händler (rote Zipfelmütze,
weißer Schnurrbart) mit dem Holzspatel, die Mandeln wirbeln im Kessel herum. Erst kocht der Zucker
(Blasen im dunklen Sirup), dann wird er sandig weiß, schmilzt und karamellisiert über Lachsrosa zu
glänzendem Rotkaramell. Der Duft steigt in Schwaden auf und zieht nach rechts – ein Kind läuft ihm
nach, bleibt stehen und reckt sich auf die Zehenspitzen, sobald ein Schwaden an seiner Nase ankommt.
Der Händler hält eine spitze Tüte an den Kesselrand, schaufelt zweimal Mandeln hinein, dreht sich um
und reicht sie hinüber; das Kind freut sich (Herzchen) und hüpft davon, der Händler winkt. Dann kippt
er aus der Schüssel frische Mandeln mit Zucker nach und rührt weiter – die Runde geht ohne Sprung in
sich über, 255 Bilder.

Sparsam gezeichnet (29.11.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum ist der Kessel aus waagerechten Streifen gebaut und nur
unten etwas gerundet; im Mandelgut wiederholt sich jede Spalte nach dreien (alle drei Zeilen haben
Periode 3 und wandern in 255 Bildern genau 34 Muster weiter). Lämpchen, Blasen und Glanzlichter sind
nur wenige, der Händler trägt keine Schürze, die Bommel hängt vorn (jede eigene Spalte kostet in
jedem Bild). Die Mandeln bleiben sehr dunkel bzw. rot-karamell (Braun leuchtet auf den LEDs sonst
orange), nur das Kupfer darf kräftig orange sein.
"""
import math

from basis import B, BLAU, GOLD, HAUT, HELLBLAU, NACHTBLAU, ROT, WEISS, Bild, dimmen

NAME = "gebrannte_mandeln"
TITEL = "Gebrannte Mandeln"
MODELL = "Opus 5.5 hoch"

RUNDE = 255

# ── Farben ─────────────────────────────────────────────────────────
KANTE = (150, 160, 200)                        # Schnee am Boden (eine Zeile)
KUPFER = (185, 55, 12)
KUPFER_HELL = (255, 115, 45)                   # vorderer Rand
KUPFER_DUNKEL = (125, 34, 8)                   # Boden und hinterer Rand
INNEN = (95, 26, 6)                            # Innenwand neben dem Mandelgut
FLAMME = [BLAU, HELLBLAU]
MESSING = (190, 140, 20)
GESTELL = (90, 90, 105)
STIEL = (150, 121, 100)                        # blasses Holz (Spatel)
SCHUESSEL = (120, 125, 145)
SCHUESSELRAND = (175, 180, 205)
TUETE = (230, 230, 240)
ZUCKER = (220, 220, 235)
DUFT = [(215, 170, 195), (150, 115, 140), (95, 72, 92)]              # frisch, mittel, verweht
HERZ = (255, 40, 120)
AUGE = (50, 25, 10)
LICHTER = [GOLD, ROT]
LAEMPCHEN = [44, 56]
DACH = (70, 12, 12)

# Mandelgut je Stufe: (Mandel, Lücke); roh im Sirup → sandig → schmelzend → Karamell
ROH = ((72, 28, 0), (22, 10, 28))
SANDIG1 = ((120, 108, 100), (50, 42, 46))
SANDIG = ((205, 198, 190), (88, 80, 84))
SCHMELZ = ((215, 120, 95), (90, 40, 32))
KARAMELL1 = ((200, 40, 15), (70, 10, 6))
KARAMELL = ((150, 15, 10), (45, 5, 5))
GLANZ = (255, 150, 120)
BLASE = (130, 130, 155)

GUT_X0, GUT_X1 = 6, 26                         # Mandelgut in den Zeilen 6–8
MUSTER = {6: "oo.", 7: "o.o", 8: ".oo"}                              # Periode 3
RICHTUNG = {6: 1, 7: -1, 8: 1}                                       # wandert abwechselnd

# Händler (Blick nach links), Spalten 30–33, Zeilen 2–14: r Mütze, w Bommel (Zipfel fällt nach vorn)
# und Rand, a Auge,
# h Gesicht, u Schnurrbart, j Jacke, b Hose
HAENDLER = ["wrrr", "wwww", "ahhh", "uuhh", "jjjj", "jjjj", "jjjj", "jjjj", "jjjj", "jjjj",
            "bbbb", "bbbb", "bbbb"]
H_X, H_Y = 30, 2
JACKE = (0, 130, 50)
H_FARBEN = {"r": ROT, "w": WEISS, "a": AUGE, "h": HAUT, "u": WEISS, "j": JACKE,
            "b": (60, 60, 78)}
SCHULTER, SCHULTER2 = (31, 6), (31, 7)

# Kind (Blick nach links), 3 breit, Zeilen 7–14: w Bommel, m Mütze, h Haut, a Auge, j Jacke, b Hose
KIND = ["..w", "mmm", "ahh", "jjj", "jjj", "jjj", "bbb", "b.b"]
KIND_GEHT = ["..w", "mmm", "ahh", "jjj", "jjj", "jjj", "bbb", ".b."]
K_FARBEN = {"w": WEISS, "m": HELLBLAU, "h": HAUT, "a": AUGE, "j": GOLD, "b": (0, 40, 170)}
K_Y = 7

# ── Ablauf ─────────────────────────────────────────────────────────
T_KIND_KOMMT, T_KIND_DA = 6, 34                # von rechts, halbe Spalte je Bild bis Spalte 50
T_SANDIG1, T_SANDIG, T_SCHMELZ, T_KARAMELL1, T_KARAMELL = 50, 57, 100, 108, 118
T_TUETE = 150                                  # Händler nimmt die Tüte
T_SCHAUFEL = 153                               # zwei Schaufeln zu je 16 Bildern
T_RUHE = 185                                   # Spatel lehnt im Kessel
T_KIND_VOR, T_KIND_NAH = 180, 200              # Kind kommt näher (Spalte 50 → 40)
T_DREHT, T_NIMMT, T_ZURUECK = 196, 204, 212    # Übergabe, danach winkt er
T_HUEPFT = 214                                 # Kind hüpft nach rechts davon
T_SCHUESSEL, T_KIPPT, T_GIESST, T_SCHUESSEL_AB, T_WEG = 216, 221, 223, 231, 235
T_RUEHRT = 238                                 # rührt wieder (Spatel wie bei T_SCHAUFEL)

P_RUEHR = 17                                   # ein Rührzug, teilt 255
P_DUFT, L_DUFT = 17, 64                        # alle 17 Bilder ein Duftpuff, 64 Bilder unterwegs
WOELKCHEN = [[(0, 0), (1, -1), (2, 0)], [(0, -1), (1, 0), (2, -1)]]


def stufe(t):
    if t < T_SANDIG1 or t >= T_GIESST + 12:
        return ROH
    if t < T_SANDIG:
        return SANDIG1
    if t < T_SCHMELZ:
        return SANDIG
    if t < T_KARAMELL1:
        return SCHMELZ
    if t < T_KARAMELL:
        return KARAMELL1
    return KARAMELL


def gut_farben(t, x):
    """Farbstufe des Mandelguts in Spalte x; nach dem Nachgießen breitet sich das frische Gut aus."""
    if T_GIESST <= t < T_GIESST + 12 and abs(x - 19) <= (t - T_GIESST) * 1.5 + 1:
        return ROH
    return stufe(t)


def kessel(bild, t):
    """Kessel aus waagerechten Streifen, darin das wirbelnde Mandelgut."""
    bild.rechteck(6, 5, 21, 1, KUPFER_DUNKEL)                        # hinterer Rand
    bild.rechteck(4, 6, 25, 3, INNEN)                                # Innenwand links und rechts
    s = (2 * t) // 5                                                 # 102 Spalten je Runde = 34 Muster
    for y in (6, 7, 8):
        for x in range(GUT_X0, GUT_X1 + 1):
            mandel, luecke = gut_farben(t, x)
            ist = MUSTER[y][(x - RICHTUNG[y] * s) % 3] == "o"
            bild.setze(x, y, mandel if ist else luecke)
    k = t // 4                                                       # ein Glanzlicht oder eine Blase
    gx, gy = GUT_X0 + (k * 7) % 21, 6 + k % 3
    mandel, _ = stufe(t)
    if mandel == KARAMELL[0] and bild.hole(gx, gy) == mandel:
        bild.setze(gx, gy, GLANZ)
    if mandel == ROH[0]:
        for j in range(2):
            bx = GUT_X0 + (k * 5 + j * 11) % 21
            by = 6 + (k + j) % 3
            if bild.hole(bx, by) == ROH[1]:
                bild.setze(bx, by, BLASE)                            # Sirup kocht
    bild.rechteck(3, 9, 27, 1, KUPFER_HELL)                          # vorderer Rand
    bild.rechteck(4, 10, 25, 2, KUPFER)                              # bauchig, unten rund
    bild.rechteck(5, 12, 23, 1, KUPFER)
    bild.rechteck(6, 13, 21, 1, KUPFER_DUNKEL)
    bild.rechteck(6, 14, 21, 1, FLAMME[(t // 3) % 2])                # Gasflamme


def ruehr_x(t):
    return 22 + round(3 * math.sin(2 * math.pi * t / P_RUEHR))


def spatel(bild, bx, by, hand, beladen=False):
    """Spatelblatt (2 breit) bei (bx, by), Stiel bis zur Hand."""
    bild.linie(bx + 1, by, hand[0], hand[1], STIEL)
    bild.rechteck(bx, by, 2, 1, STIEL)
    if beladen:
        bild.rechteck(bx, by - 1, 2, 1, KARAMELL[0])
        bild.setze(bx + 1, by - 1, GLANZ)


def arm(bild, schulter, hand):
    bild.linie(schulter[0], schulter[1], hand[0], hand[1], JACKE)
    bild.setze(hand[0], hand[1], HAUT)


def tuete(bild, x, y, voll):
    """Spitze Tüte, 3 breit und 4 hoch, ab (x, y); oben schauen die Mandeln heraus."""
    bild.rechteck(x, y, 3, 1, TUETE)
    bild.rechteck(x, y + 1, 3, 1, ROT)                               # roter Streifen
    bild.rechteck(x + 1, y + 2, 1, 2, TUETE)
    if voll >= 1:
        bild.setze(x + 1, y - 1, KARAMELL[0])
    if voll >= 2:
        bild.setze(x, y - 1, KARAMELL[0])
        bild.setze(x + 2, y - 1, GLANZ)


def schaufel_lage(u):
    """Schaufelzug (u = 0 bis 15) → Spatelblatt (x, y), beladen?"""
    if u < 4:
        return 22 - u, 8, False                                      # schiebt unter die Mandeln
    if u < 9:
        return 19 + (u - 4), round(7 - (u - 4) * 0.5), True          # hebt an
    if u < 12:
        return 25, 5, u < 10                                         # kippt in die Tüte
    return 25 - (u - 12), 6 + (u - 12) // 2, False                   # zurück


def haendler(bild, t):
    """Händler mit Spatel, Tüte und Schüssel."""
    gedreht = T_DREHT <= t < T_ZURUECK
    bild.figur(H_X, H_Y, HAENDLER, H_FARBEN, spiegeln=gedreht)
    ruhe_hand = (28, 4)

    # Spatel
    if t < T_SCHAUFEL or t >= T_RUEHRT:
        bx = ruehr_x(t)
        hand = (28 + (bx - 22) // 2, 4)
        spatel(bild, bx, 8, hand)
        arm(bild, SCHULTER, hand)
    elif t < T_RUHE:
        bx, by, beladen = schaufel_lage((t - T_SCHAUFEL) % 16)
        hand = (bx + 3, by - 1)
        spatel(bild, bx, by, hand, beladen)
        arm(bild, SCHULTER, hand)
    else:
        spatel(bild, 22, 8, ruhe_hand)                               # lehnt im Kessel
        if t >= T_WEG:
            arm(bild, SCHULTER, ruhe_hand)                           # greift wieder zu

    # Tüte
    voll = (t >= T_SCHAUFEL + 10) + (t >= T_SCHAUFEL + 26)
    if T_TUETE <= t < T_DREHT:
        tuete(bild, 26, 6, voll)
        arm(bild, SCHULTER2, (29, 7))
    elif gedreht and t < T_NIMMT:
        tuete(bild, 36, 7, voll)
        arm(bild, (32, 8), (35, 8))
    elif gedreht:                                                    # winkt
        arm(bild, (33, 6), (35, 3 + (t // 3) % 2))

    # Schüssel mit frischen Mandeln und Zucker
    if T_SCHUESSEL <= t < T_WEG:
        if t < T_KIPPT:                                              # hebt sie hoch
            x, y = 20, 7 - (t - T_SCHUESSEL)
            form = [".oxox.", "rrrrrr", ".ssss."]
        elif t < T_SCHUESSEL_AB:                                     # kippt nach links
            x, y = 19, 1
            form = ["....rr", "..rrss", "rrsss.", ".sss.."]
            for k in range(2):                                       # Strahl aus Mandeln und Zucker
                yy = 4 + k + (t % 2)
                if yy <= 5:
                    bild.setze(18, yy, ZUCKER if (t + k) % 2 else ROH[0])
        else:                                                        # nimmt sie weg
            x, y = 20, 3 + (t - T_SCHUESSEL_AB) * 2
            form = ["rrrrrr", ".ssss."]
        bild.figur(x, y, form, {"r": SCHUESSELRAND, "s": SCHUESSEL, "o": ROH[0], "x": ZUCKER})
        arm(bild, SCHULTER, (x + 6, y + 1))
        arm(bild, SCHULTER2, (x + 6, y + 2))


def kind_lage(t):
    """→ (Spalte, Blick nach links?, geht?) oder None."""
    if t < T_KIND_KOMMT:
        return None
    if t < T_KIND_DA:
        return 64 - (t - T_KIND_KOMMT) // 2, True, True
    if t < T_KIND_VOR:
        return 50, True, False
    if t < T_KIND_NAH:
        return 50 - (t - T_KIND_VOR) // 2, True, True
    if t < T_HUEPFT:
        return 40, True, False
    x = 40 + (t - T_HUEPFT)
    return (x, False, True) if x < 66 else None


def duft_puffs(t, ziel):
    """Duftpuffs: steigen aus dem Kessel auf und ziehen als Schwaden zum Ziel (Nase oder rechter Rand).
    → Liste (x, y, Farbe, angekommen?)."""
    puffs = []
    for k in range(RUNDE // P_DUFT):
        alter = (t - k * P_DUFT) % RUNDE
        if alter >= L_DUFT:
            continue
        p = alter / L_DUFT
        x0 = 8 + (k * 7) % 15
        if p < 0.25:
            q = p / 0.25
            x, y = x0 + 3 * q, 4 - 2 * q
        else:
            q = (p - 0.25) / 0.75
            sx, sy = x0 + 3, 2
            x = sx + (ziel[0] - sx) * q
            y = sy + (ziel[1] - sy) * q * q + math.sin(alter / 4 + k) * 0.8
        farbe = DUFT[0] if p < 0.35 else DUFT[1] if p < 0.75 else DUFT[2]
        puffs.append((x, y, farbe, p > 0.92))
    return puffs


def bilder():
    liste = []
    for t in range(RUNDE):
        bild = Bild(NACHTBLAU)
        bild.rechteck(0, 0, B, 1, DACH)                              # Dachkante des Stands
        for i, x in enumerate(LAEMPCHEN):                            # zwei Lämpchen, flackern kurz
            bild.setze(x, 1, dimmen(LICHTER[i], 0.4) if (t + 25 * i) % 51 < 4 else LICHTER[i])
        bild.rechteck(0, 15, B, 1, KANTE)

        kessel(bild, t)
        haendler(bild, t)

        kind = kind_lage(t)
        ziel = ((kind[0] - 1, 9) if kind[1] else (kind[0] + 3, 9)) if kind else (67, 4)
        schnuppert = False
        for x, y, farbe, angekommen in duft_puffs(t, ziel):
            schnuppert |= angekommen and kind is not None
            for dx, dy in WOELKCHEN[(t // 4) % 2]:                   # kleines Kräuseln
                if bild.hole(x + dx, y + dy) == NACHTBLAU:
                    bild.setze(x + dx, y + dy, farbe)

        if kind:
            kx, links, geht = kind
            hoch = 1 if (schnuppert and not geht) or (not links and (t // 3) % 2) else 0
            form = KIND_GEHT if geht and (t // 3) % 2 else KIND
            bild.figur(kx, K_Y - hoch, form, K_FARBEN, spiegeln=not links)
            if hoch and not geht:                                    # auf Zehenspitzen
                bild.setze(kx, 14, K_FARBEN["b"])
                bild.setze(kx + 2, 14, K_FARBEN["b"])
            if t >= T_NIMMT:                                         # hält die Tüte
                tuete(bild, kx - 3 if links else kx + 3, 10 - hoch, 2)
            if T_NIMMT + 2 <= t < T_NIMMT + 18:                      # Herzchen
                hy = 4 - (t - T_NIMMT - 2) // 6
                bild.figur(kx, hy, ["h.h", ".h."], {"h": HERZ})
        liste.append(bild)
    return liste
