"""Linzer Augen, ganz nah auf dem Backbrett: Vier hell goldgelbe, runde Plätzchenböden liegen in
einer Reihe. Ein Löffel kommt von oben und tupft auf jeden Boden einen Klecks rote Marmelade, dann
setzt eine Hand nacheinander die Deckel mit drei Löchern darauf – zwei Augen und ein Mund. Ein Sieb
wandert über die Reihe und stäubt Puderzucker, die Deckel werden weiß, nur der goldene Rand bleibt.
Nun leuchten die roten Augen durch die weißen Deckel auf, die Plätzchen schauen wie Gesichter: eins
zwinkert und grinst, eins blinzelt mit beiden Augen, eins zwinkert zurück. Zum Schluss rutscht die
fertige Reihe nach rechts hinaus und neue, leere Böden rücken von links nach – die Runde geht ohne
Sprung in sich über, 255 Bilder.

Sparsam gezeichnet (29.11.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum ein einfarbiges, sehr dunkles Holzbrett (Braun leuchtet
auf den LEDs sonst orange), vier gleiche Plätzchen in festem Raster, Deckel in wenigen deutlichen
Stufen von Teig nach Weiß und nur ein paar rieselnde Zuckerpunkte. Kein Text.
"""
from basis import B, BRAUN, HAUT, HELLBRAUN, WEISS, Bild

NAME = "linzer_augen"
TITEL = "Linzer Augen leuchten"
MODELL = "Opus 5.5 hoch"

RUNDE = 255

# ── Farben ─────────────────────────────────────────────────────────
BRETT = BRAUN                                  # Backbrett: sehr dunkel
MASER = HELLBRAUN
TEIG = (255, 205, 70)                          # hell goldgelb, nicht braun
RAND = (205, 140, 20)                          # Rand der Böden und Deckel
PUDER = [TEIG, (250, 232, 170), (236, 236, 246)]                    # Deckel: Teig → bezuckert
KORN = WEISS                                   # rieselnder Puderzucker
MARMELADE = (190, 0, 20)
GLANZ = (255, 150, 150)                        # Glanzpunkt auf frischer Marmelade
# Augen: hinter dem Deckel dunkel, dann leuchten sie auf; LID = Augenlid beim Zwinkern
AUGE = [(100, 0, 12), (150, 0, 10), (210, 0, 5), (255, 0, 0)]
SCHEIN = (250, 200, 210)                       # rosa Schein um die leuchtenden Löcher (Puls)
LID = (150, 0, 10)                             # Strich des geschlossenen Auges
STAHL = (190, 195, 215)                        # Löffel und Sieb
GITTER = (70, 72, 90)                          # Siebgeflecht
GRIFF = (60, 60, 75)
AERMEL = (170, 20, 30)                         # rote Bäckerjacke

# ── Plätzchen ──────────────────────────────────────────────────────
KREIS = ["....xxxx....",
         "..xxxxxxxx..",
         ".xxxxxxxxxx.",
         ".xxxxxxxxxx.",
         "xxxxxxxxxxxx",
         "xxxxxxxxxxxx",
         "xxxxxxxxxxxx",
         "xxxxxxxxxxxx",
         ".xxxxxxxxxx.",
         ".xxxxxxxxxx.",
         "..xxxxxxxx..",
         "....xxxx...."]
KREIS_PX = [(x, y) for y, z in enumerate(KREIS) for x, c in enumerate(z) if c == "x"]
_MENGE = set(KREIS_PX)
RAND_PX = {(x, y) for x, y in KREIS_PX
           if any((x + dx, y + dy) not in _MENGE for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)))}
AUGE_L = [(3, 3), (4, 3), (3, 4), (4, 4)]
AUGE_R = [(7, 3), (8, 3), (7, 4), (8, 4)]
MUND = [(5, 7), (6, 7), (5, 8), (6, 8)]
GRINS = [(4, 7), (5, 8), (6, 8), (7, 7)]       # breites Lächeln beim Zwinkern
KLECKS_KLEIN = [(5, 5), (6, 5), (5, 6), (6, 6)]
KLECKS = [(x, y) for y, (a, b) in ((3, (5, 6)), (4, (4, 7)), (5, (3, 8)), (6, (3, 8)), (7, (4, 7)),
                                   (8, (5, 6))) for x in range(a, b + 1)]
Y0 = 2                                         # obere Zeile der Plätzchen
ABSTAND = 16
X0 = 2                                         # linke Spalte des ersten Plätzchens

# ── Ablauf ─────────────────────────────────────────────────────────
T_MARMELADE, JE_M = 6, 14                      # Löffel: 6 … 61
T_DECKEL, JE_D = 62, 12                        # Deckel: 62 … 109
T_SIEB, T_SIEB_ENDE = 112, 152                 # Puderzucker
T_LEUCHT = 152                                 # Augen leuchten nacheinander auf
T_SCHUB = 222                                  # fertige Reihe rutscht hinaus
# Zwinkern: (Plätzchen, von, bis, welche Augen, grinsen)
ZWINKERN = [(1, 180, 191, "r", True), (3, 196, 201, "lr", False), (0, 205, 216, "l", True),
            (2, 209, 213, "lr", False)]


def weich(a):
    a = max(0.0, min(1.0, a))
    return a * a * (3 - 2 * a)


def zustand(i, f):
    """Wie weit Plätzchen i im Bild f ist: Marmelade 0–2, Deckel-Versatz (None = kein Deckel),
    Puderstufe 0–2, Augenhelligkeit 0–3."""
    t = f - (T_MARMELADE + i * JE_M)
    marm = 0 if t < 6 else (1 if t < 8 else 2)
    t = f - (T_DECKEL + i * JE_D)
    deckel = None if t < 0 else -round(13 * (1 - weich(t / 6)))
    mitte = X0 + i * ABSTAND + 6
    if f < T_SIEB:
        puder = 0
    else:
        d = sieb_x(f) - mitte
        puder = 0 if d < -3 else (1 if d < 3 else 2)
    licht = 0 if f < T_LEUCHT else min(3, (f - T_LEUCHT - 4 * i) // 3 + 1) if f >= T_LEUCHT + 4 * i else 0
    return marm, deckel, puder, licht


def sieb_x(f):
    return -8 + (B + 16) * (f - T_SIEB) / (T_SIEB_ENDE - T_SIEB)


def schein(f):
    """Leuchten die Augen gerade so hell, dass der Deckel um die Löcher rosa schimmert?"""
    return f < T_SCHUB and (f - T_LEUCHT) % 24 < 10


def plaetzchen(bild, x0, marm, deckel, puder, licht, f, zu=("", 0), grinsen=False):
    """zu = (welche Augen, Stufe): Stufe 1 halb, 2 ganz geschlossen."""
    for x, y in KREIS_PX:                                         # Boden
        bild.setze(x0 + x, Y0 + y, RAND if (x, y) in RAND_PX else TEIG)
    if marm:
        for x, y in (KLECKS_KLEIN if marm == 1 else KLECKS):
            bild.setze(x0 + x, Y0 + y, MARMELADE)
        if marm == 2 and deckel is None:
            bild.setze(x0 + 4, Y0 + 4, GLANZ)
    if deckel is None:
        return
    y0 = Y0 + deckel
    augen, stufe = zu
    offen = ([] if "l" in augen and stufe == 2 else AUGE_L) + ([] if "r" in augen and stufe == 2 else AUGE_R)
    loecher = set(AUGE_L + AUGE_R + (GRINS if grinsen else MUND))
    hell = licht == 3 and schein(f)
    glimmt = {(x + dx, y + dy) for x, y in offen + (GRINS if grinsen else MUND)
              for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))} if hell else set()
    for x, y in KREIS_PX:
        if (x, y) in loecher:
            farbe = AUGE[licht]
        elif (x, y) in RAND_PX:
            farbe = RAND
        else:
            farbe = SCHEIN if (x, y) in glimmt and puder == 2 else PUDER[puder]
        bild.setze(x0 + x, y0 + y, farbe)
    for seite, auge in (("l", AUGE_L), ("r", AUGE_R)):           # zwinkern: Lid senkt sich
        if seite in augen and stufe:
            for x, y in auge:
                if y == 3 or stufe == 2:
                    bild.setze(x0 + x, y0 + y, LID if y == 4 else PUDER[puder])


def loeffel(bild, x, spitze, voll):
    """Löffel von oben, Stiel nach oben aus dem Bild; spitze = unterste Zeile der Kelle."""
    for y in range(0, spitze - 2):
        bild.setze(x, y, STAHL)
    bild.rechteck(x - 1, spitze - 2, 3, 3, STAHL)
    if voll:
        bild.setze(x, spitze - 1, MARMELADE)


def hand(bild, x0, y_oben):
    """Hand von oben (4 breit), fasst den Deckel an den obersten drei Zeilen, Ärmel darüber."""
    bild.rechteck(x0 + 4, y_oben, 4, 3, HAUT)
    bild.rechteck(x0 + 4, 0, 4, y_oben, AERMEL)


def sieb(bild, x):
    """Sieb von oben, am oberen Rand halb im Bild, Griff nach links."""
    x = round(x)
    bild.rechteck(x - 12, 0, 8, 1, GRIFF)
    for y, (a, b) in enumerate(((-4, 4), (-4, 4), (-3, 3), (-2, 2))):
        for dx in range(a, b + 1):
            innen = a < dx < b and y < 3
            bild.setze(x + dx, y, GITTER if innen else STAHL)


def bilder():
    liste = []
    for f in range(RUNDE):
        bild = Bild(BRETT)
        bild.rechteck(0, 0, 40, 1, MASER)                         # zwei Maserstreifen im Brett
        bild.rechteck(22, 15, 42, 1, MASER)
        if f >= T_SCHUB:                                          # Reihe rutscht nach rechts hinaus
            s = round(B * weich((f - T_SCHUB) / (RUNDE - T_SCHUB)))
            for i in range(-4, 4):
                x0 = X0 + i * ABSTAND + s
                if i < 0:
                    plaetzchen(bild, x0, 0, None, 0, 0, f)
                else:
                    plaetzchen(bild, x0, 2, 0, 2, 3, f)
            liste.append(bild)
            continue
        zwinker = {}
        for i, von, bis, augen, grinsen in ZWINKERN:
            if von <= f <= bis:
                zwinker[i] = ((augen, 1 if f in (von, bis) else 2), grinsen)
        for i in range(4):
            marm, deckel, puder, licht = zustand(i, f)
            zu, grinsen = zwinker.get(i, (("", 0), False))
            plaetzchen(bild, X0 + i * ABSTAND, marm, deckel, puder, licht, f, zu, grinsen)

        # Löffel: kommt über jedem Boden herunter, tupft, hebt sich und wandert weiter
        if T_MARMELADE <= f < T_DECKEL:
            i, t = divmod(f - T_MARMELADE, JE_M)
            x = X0 + i * ABSTAND + 6
            if t < 3:                                             # oben herüberwandern
                x = round(x - ABSTAND * (1 - weich((t + 1) / 3))) if i else x
                spitze = 2
            elif t < 6:
                spitze = 2 + (t - 2) * 2
            elif t < 9:
                spitze = 8
            else:
                spitze = max(-1, 8 - (t - 8) * 2)
            if spitze >= 0:
                loeffel(bild, x, spitze, t < 6)

        # Hand setzt den Deckel auf
        if T_DECKEL <= f < T_DECKEL + 4 * JE_D:
            i, t = divmod(f - T_DECKEL, JE_D)
            x0 = X0 + i * ABSTAND
            if t < 8:
                hand(bild, x0, Y0 + zustand(i, f)[1])
            elif t < 11:
                hand(bild, x0, Y0 - (t - 7) * 2)          # lässt los und zieht sich zurück

        # Sieb stäubt Puderzucker: wenige weiße Körner rieseln
        if T_SIEB - 2 <= f < T_SIEB_ENDE + 2:
            x = sieb_x(f) + (1 if f % 4 < 2 else -1)
            sieb(bild, x)
            for k, dx in enumerate((-3, -1, 1, 3)):
                y = 4 + (f * 2 + k * 5) % 9
                bild.setze(round(x) + dx + (k % 2), y, KORN)
        liste.append(bild)
    return liste
