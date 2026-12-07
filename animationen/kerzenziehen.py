"""Kerzenziehen am Weihnachtsmarkt: In einer Bude mit Lichterkette stehen drei große Wachsbäder, rot,
gelb und blau. Ein Kind mit grüner Bommelmütze kommt mit einem dünnen weißen Docht, hält ihn hoch
über das erste Bad und senkt ihn langsam ganz hinein. Heraus kommt eine dünne rote Kerze, frisch
glänzend, und es tropft zurück ins Bad. Am gelben Bad taucht das Kind weniger tief, am blauen noch
weniger: Die Kerze wird Schicht für Schicht dicker und bekommt drei bunte Bänder. Dann nimmt das
Kind sie unten in die Hand, die Flamme springt an, es hüpft vor Freude und läuft mit der brennenden
Kerze davon – 255 Bilder, die Runde schließt ohne Sprung.

Neu gezeichnet (07.12.2026): ein Kind, eine Kerze, beide groß, damit man das Eintauchen und das
Wachsen verfolgen kann. Sparsam: schwarzer Grund, drei gleich gebaute Bäder aus gleichen Spalten,
das Kind sieben Spalten breit mit langen senkrechten Läufen, die Bewegung sitzt in Arm und Kerze.
Das Holz der Bude in dem dunklen Braun, das auf der Matrix braun bleibt.
"""
from basis import B, H, HAUT, HELLBRAUN, SCHWARZ, WEISS, Bild

NAME = "kerzenziehen"
TITEL = "Kerzenziehen am Markt"
MODELL = "Fable xhigh"

RUNDE = 255

# ── Farben ─────────────────────────────────────────────────────────
WACHS = [(255, 0, 0), (255, 190, 0), (0, 70, 255)]                   # rot, gelb, blau
TOPF = [(90, 0, 0), (100, 70, 0), (0, 20, 110)]                      # Wand des Bads, gedämpft
GLANZ = [(255, 120, 100), (255, 240, 160), (130, 180, 255)]          # Wellen, Tropfen, frisches Wachs
DOCHT = (230, 230, 210)
MUETZE = (0, 170, 30)
JACKE = (120, 0, 190)
SCHAL = (255, 0, 160)
HOSE = (30, 36, 55)
AUGE = (50, 25, 10)
MUND = (190, 40, 40)
FLAMME = (255, 200, 0)
FLAMME_SPITZE = (255, 80, 0)
HOLZ = HELLBRAUN                               # Pfosten und Dachbalken der Bude
LICHT = ((60, 42, 14), (255, 200, 110))        # Lichterkette: matt und hell

# ── Aufbau ─────────────────────────────────────────────────────────
TOPF_X = (15, 35, 55)                          # Mitte der Bäder, je 13 Spalten breit
SPIEGEL = 11                                   # Wachsspiegel: Zeilen 11 und 12
ABSTAND = 13                                   # die Kerze hängt so weit rechts vom linken Rand des Kinds
OBEN = 1                                       # Zeile der Hand, wenn sie die Kerze hochhält
LICHTER = (8, 18, 28, 38, 48, 58)              # Lichterkette am Dachbalken (Zeile 0)

KOPF = ["...w...",
        "..ggg..",
        ".ggggg.",
        ".wwwww.",
        ".hhhhh.",
        ".hhhhh.",
        ".hhhhh.",
        ".sssss."]
RUMPF = ["jjjjjjj"] * 4
BEINE = ([".bb.bb."] * 4, ["..bbb.."] * 4)     # steht, im Schritt
KIND_FARBEN = {"w": WEISS, "g": MUETZE, "h": HAUT, "s": SCHAL, "j": JACKE, "b": HOSE}

# Die Kerze nach 0 bis 3 Bädern: je Zeile (Farbe, halbe Breite); Farbe -1 ist der blanke Docht
KERZE = [[(-1, 0)] * 7,
         [(0, 1)] * 6 + [(0, 0)],
         [(0, 1)] * 3 + [(1, 2)] * 3 + [(1, 1)],
         [(0, 1)] * 3 + [(1, 2)] * 2 + [(2, 3), (2, 2)]]

# ── Zeitplan (t läuft von 0 bis 254; bei t = 0 kommt das Kind von links) ──
TAUCH = (9, 6, 4)                              # so viele Zeilen sinkt die Hand am Bad
JE_ZEILE = 2                                   # Bilder je Zeile beim Senken und Heben
WARTEN, BAD, TROPFEN, GEHEN = 5, 7, 12, 20
T_DA = 15                                      # steht am ersten Bad
VERSATZ = T_DA + 4                             # Bild 0: das Kind steht mit dem Docht am ersten Bad


def _plan():
    """Zeiten je Bad: (kommt an, senkt ab, ist unten, hebt ab, ist oben, geht weiter)."""
    plan, t = [], T_DA
    for k in range(3):
        ab = t + WARTEN
        unten = ab + TAUCH[k] * JE_ZEILE
        auf = unten + BAD
        oben = auf + TAUCH[k] * JE_ZEILE
        weiter = oben + TROPFEN
        plan.append((t, ab, unten, auf, oben, weiter))
        t = weiter + GEHEN
    return plan


PLAN = _plan()
T_FEST = PLAN[2][5]                            # die Kerze ist fertig
T_GRIFF = T_FEST + 4                           # fasst sie unten
T_LOS = T_FEST + 7                             # lässt oben los
T_FUNKE = T_FEST + 9
T_BRENNT = T_FEST + 11
T_FREUT = T_FEST + 13                          # schaut heraus und lacht
HUEPFER = (T_FEST + 16, T_FEST + 22, T_FEST + 28)                    # drei Hüpfer, je drei Bilder
T_GEHT = RUNDE - 13                            # läuft mit der brennenden Kerze nach rechts davon
BLINZELT = (8, 9, PLAN[0][5] - 5, PLAN[0][5] - 4, PLAN[1][0] - 8, PLAN[1][0] - 7,
            PLAN[1][5] - 5, PLAN[1][5] - 4, T_FEST + 1, T_FEST + 2)


def stand(t):
    """→ (linke Spalte des Kinds, Zeilen unter OBEN, Bäder bisher, Bad in dem die Kerze steckt oder None,
    Bild im Abtropfen oder None, geht, Kerze pendelt um so viele Spalten)."""
    x_bad = [x - ABSTAND for x in TOPF_X]
    if t < T_DA:                                                     # kommt von links
        return x_bad[0] - T_DA + t, 0, 0, None, None, True, -1
    for k, (da, ab, unten, auf, oben, weiter) in enumerate(PLAN):
        if t < ab:                                                   # die Kerze pendelt aus
            return x_bad[k], 0, k, None, None, False, 1 if 1 <= t - da <= 2 else 0
        if t < unten:
            return x_bad[k], (t - ab) // JE_ZEILE + 1, k, k, None, False, 0
        if t < auf:
            return x_bad[k], TAUCH[k], k + 1, k, None, False, 0
        if t < oben:
            return x_bad[k], TAUCH[k] - (t - auf) // JE_ZEILE - 1, k + 1, k, None, False, 0
        if t < weiter:
            return x_bad[k], 0, k + 1, None, t - oben, False, 0
        if k < 2 and t < weiter + GEHEN:
            return x_bad[k] + t - weiter, 0, k + 1, None, None, True, -1 if t - weiter >= 2 else 0
    if t < T_GEHT:
        return x_bad[2], 0, 3, None, None, False, 0
    return x_bad[2] + round((t - T_GEHT) * 1.5), 0, 3, None, None, True, 0


def bad(bild, k, x):
    """Ein Wachsbad: heller Spiegel (zwei Zeilen), darunter die gedämpfte Wand, unten gerundet."""
    bild.rechteck(x - 5, SPIEGEL, 11, 1, WACHS[k])
    bild.rechteck(x - 6, SPIEGEL + 1, 13, 1, WACHS[k])
    bild.rechteck(x - 6, SPIEGEL + 2, 13, 2, TOPF[k])
    bild.rechteck(x - 5, SPIEGEL + 4, 11, 1, TOPF[k])


def kerze(bild, x, oben, stufe, bis, frisch=None, schief=0):
    """Docht und Kerze, Docht in Zeile `oben`; gezeichnet wird nur bis Zeile `bis` (darunter steckt
    sie im Bad). `frisch`: die Schicht aus diesem Bad glänzt noch nass. `schief`: sie pendelt."""
    if oben <= bis:
        bild.setze(x, oben, DOCHT)
    for i, (farbe, halb) in enumerate(KERZE[stufe]):
        y = oben + 1 + i
        mitte = x + (schief if stufe or i >= 3 else 0)
        if y <= bis:
            bild.rechteck(mitte - halb, y, 2 * halb + 1, 1, DOCHT if farbe < 0 else WACHS[farbe])
            if farbe == frisch and halb:
                bild.setze(mitte - halb + 1, y, GLANZ[farbe])


def arm(bild, x0, y0, x1, y1):
    """Ärmel von der Schulter zur Hand, zwei Pixel dick."""
    n = max(abs(x1 - x0), abs(y1 - y0), 1)
    for i in range(n + 1):
        x, y = round(x0 + (x1 - x0) * i / n), round(y0 + (y1 - y0) * i / n)
        bild.setze(x, y, JACKE)
        if i:
            bild.setze(x, y + 1, JACKE)


def bilder():
    liste = []
    for f in range(RUNDE):
        t = (f + VERSATZ) % RUNDE
        bild = Bild(SCHWARZ)
        kx, tief, stufe, im_bad, tropft, geht, schief = stand(t)
        x = kx + ABSTAND                                             # Spalte des Dochts
        hupf = any(h <= t < h + 3 for h in HUEPFER)
        schritt = geht and (t // 3) % 2 == 1
        ky = 1 - hupf + schritt                                      # oberste Zeile des Kinds (Bommel)
        hand = OBEN + tief - hupf

        # ── Dachbalken mit Lichterkette ──
        bild.rechteck(0, 0, B, 1, HOLZ)
        for i, lx in enumerate(LICHTER):
            bild.setze(lx, 0, LICHT[(t + i * 22) % 51 < 17])

        # ── Kind ──
        bild.figur(kx, ky, KOPF, KIND_FARBEN)
        bild.figur(kx, ky + 8, RUMPF, KIND_FARBEN)
        bild.figur(kx, ky + 12, BEINE[schritt], KIND_FARBEN)
        freut = T_FREUT <= t < T_GEHT
        if t not in BLINZELT:
            for ax in ((2, 4) if freut else (3, 5)):
                bild.setze(kx + ax, ky + (6 if tief >= 4 else 5), AUGE)
        if t >= T_FREUT:                                             # lacht
            bild.setze(kx + (3 if freut else 4), ky + 6, MUND)
        if hupf:                                                     # reißt den freien Arm hoch
            bild.linie(kx, ky + 8, kx - 2, ky + 6, JACKE)
            bild.setze(kx - 2, ky + 5, MUETZE)

        # ── Bäder ──
        for k, tx in enumerate(TOPF_X):
            bad(bild, k, tx)

        # ── Kerze ──
        frisch = None
        if stufe and t < PLAN[stufe - 1][5] + 6:                     # glänzt, bis sie abgetropft ist
            frisch = stufe - 1
        kerze(bild, x, hand + 1, stufe, SPIEGEL if im_bad is not None else H, frisch, schief)
        if im_bad is not None and hand + 8 > SPIEGEL:                # Welle um die Kerze
            halb = KERZE[stufe][-2][1] + 1 + (t // 3) % 2
            bild.rechteck(x - halb, SPIEGEL + 1, 2 * halb + 1, 1, GLANZ[im_bad])
        if tropft is not None:                                       # zwei Tropfen fallen zurück ins Bad
            u = tropft % 6
            if u < 3:
                bild.setze(x, hand + 9, WACHS[stufe - 1])
            elif u < 5:
                bild.rechteck(x - (u - 3), SPIEGEL, 2 * (u - 3) + 1, 1, GLANZ[stufe - 1])

        # ── Arme ──
        if t < T_LOS:                                                # hält den Docht oben
            arm(bild, kx + 6, ky + 8, x - 2, hand)
            bild.rechteck(x - 1, hand, 2, 1, MUETZE)
        if t >= T_GRIFF:                                             # fasst die Kerze unten
            bild.rechteck(kx + 7, hand + 8, 2, 1, JACKE)
            bild.rechteck(x - 4, hand + 8, 2, 1, MUETZE)

        # ── Flamme ──
        if T_FUNKE <= t < T_BRENNT:
            for dx, dy in ((0, 0), (-1, 0), (1, 0), (0, -1)):
                bild.setze(x + dx, hand + dy, WEISS)
        elif t >= T_BRENNT:
            bild.setze(x, hand, FLAMME)
            if t % 3:
                bild.setze(x - (1 if geht else 0), hand - 1, FLAMME_SPITZE)

        # ── Pfosten der Bude (davor) ──
        bild.rechteck(0, 0, 2, H, HOLZ)
        bild.rechteck(B - 2, 0, 2, H, HOLZ)
        liste.append(bild)
    return liste
