"""Sternsinger: Dorfstraße an einem Januarabend, verschneite Häuser in einer Reihe, dazwischen
der Nachthimmel. Drei Kinder in langen bunten Gewändern mit goldenen Papierkronen ziehen die Straße
entlang, vorn eines mit dem goldenen Stern an der Stange, der sich dreht, das mittlere mit der
Spendendose. Vor einer Haustür bleiben sie stehen und singen (Noten steigen auf), die Tür geht
auf und warmes Licht fällt auf den Schnee, eine Hand wirft eine goldene Münze in die Dose (es
glitzert), über der Tür entsteht Strich für Strich der Kreidesegen (nur Striche und Sternchen,
keine Buchstaben), die Tür geht zu und die Kinder ziehen weiter zum nächsten Haus.

Die Straße läuft unter den Kindern durch (die Kinder gehen auf der Stelle): In einer Runde rückt
sie genau um einen Hausabstand weiter, und alle Häuser sind gleich – das eben besuchte trägt den
Segen, das nächste noch nicht. So schließt die Runde ohne Sprung – 255 Bilder.

Sparsam gezeichnet: Die Matrix speichert nur 80 KB je Animation, jedes Bild wird einzeln und
spaltenweise komprimiert. Darum einfarbige Hauswände, Dach aus zwei Zeilen, Kinder drei Spalten
breit, ein einziger Stern am Himmel, keine Tannen (eine kostete 10 KB), kein Schneefall.
"""
import math

from basis import B, BRAUN, GELB, GOLD, HAUT, HELLBRAUN, NACHTBLAU, WEISS, Bild, dimmen, mischen

NAME = "sternsinger"
TITEL = "Sternsinger ziehen von Tür zu Tür"
MODELL = "Opus 5.5 hoch"

RUNDE = 255
# ── Farben ─────────────────────────────────────────────────────────
WAND = (62, 64, 90)                            # Hauswand: große Fläche, gedämpft, heller als die Tür
DACHSCHNEE = (150, 160, 200)
DACH = (95, 12, 12)
FENSTER = (170, 105, 0)                        # warm erleuchtet
TUER = BRAUN                                   # sehr dunkles Holz (leuchtet sonst orange)
LICHT = (255, 175, 60)                         # offene Tür
KANTE = (200, 210, 240)                        # Schneekante der Straße
STRASSE = (70, 80, 120)
KREIDE = (215, 215, 225)
DOSE = (220, 0, 40)
SCHUH = (28, 28, 45)
AERMEL = (0, 120, 110)                         # Ärmel der Hand in der Tür
STERN_HIMMEL = (255, 240, 200)

# ── Straße ─────────────────────────────────────────────────────────
ABSTAND = 46                                   # von Haus zu Haus
HAUS_B = 30
TUER_REL = 21                                  # linke Türspalte im Haus (4 breit)
TUER_X = 44                                    # hier steht die Tür, wenn die Kinder singen
FENSTER_REL = [(5, 6), (13, 6), (26, 6)]       # alle in einer Zeile: gleiche Spalten kosten fast nichts

# ── Ablauf ─────────────────────────────────────────────────────────
HALT, WEITER = 60, 200                         # stehen an der Tür
GEHEN = RUNDE - (WEITER - HALT)                # Bilder zu Fuß je Runde
SINGEN = (6, 62)                               # (relativ zu HALT)
TUER_AUF, TUER_ZU = 24, 116
HAND = (60, 84)
MUENZE = (66, 76)                              # Flug der Münze
GLITZER = (76, 92)
KREIDE_VON, KREIDE_SCHRITT = 88, 6

# ── Kinder ─────────────────────────────────────────────────────────
# Blick nach rechts; g Krone, h Gesicht/Hand, u Umhang, j Gewand, b Schuhe
KIND = ["g.g.", "ggg.", "hhh.", "uuuh", "jjj.", "jjj.", "jjj."]
FUESSE = ["b.b.", ".bb.", "bb..", ".bb."]       # Schrittfolge; stehend die erste
# (linke Spalte, Umhang, Gewand)
KINDER = [(34, (230, 0, 40), (0, 80, 255)),     # vorn: trägt den Stern
          (28, (255, 200, 0), (150, 0, 255)),   # Mitte: Spendendose
          (22, (0, 200, 255), (0, 160, 40))]
KIND_Y = 5
STANGE_X = 38
DOSE_X, DOSE_Y = 31, 9

# Kreidesegen über der Tür: nur Sternchen und Striche, keine Buchstaben (x relativ zur Tür,
# Zeilen 2–4). Spiegelgleich um die Türmitte, alle Striche gleich hoch: So gibt es nur drei
# verschiedene Spalten (Punkt auf der Wand, Strich auf der Wand, Strich über der Tür).
SEGEN = [[(-4, 3), (-3, 2), (-3, 3), (-3, 4), (-2, 3)],          # Sternchen
         [(0, 2), (0, 3), (0, 4)],
         [(3, 2), (3, 3), (3, 4)],
         [(5, 3), (6, 2), (6, 3), (6, 4), (7, 3)]]                # Sternchen


def gang(f):
    """Bilder zu Fuß seit dem letzten Haus (GEHEN = am nächsten Haus angekommen)."""
    if f >= WEITER:
        return f - WEITER
    if f < HALT:
        return f + RUNDE - WEITER
    return GEHEN


def versatz(u):
    """Wie weit die Straße seit dem letzten Haus gerückt ist: sanft an- und abfahren."""
    t = u / GEHEN
    return round(ABSTAND * (t - 0.12 * math.sin(2 * math.pi * t)))


def haus(bild, x0, segen):
    """Haus mit Dach, Fenstern und Tür; segen = Anzahl der Kreidezeichen über der Tür."""
    bild.rechteck(x0 - 1, 0, HAUS_B + 2, 1, DACHSCHNEE)
    bild.rechteck(x0 - 1, 1, HAUS_B + 2, 1, DACH)
    bild.rechteck(x0, 2, HAUS_B, 11, WAND)
    for fx, fy in FENSTER_REL:
        bild.rechteck(x0 + fx, fy, 3, 2, FENSTER)
    bild.rechteck(x0 + TUER_REL, 5, 4, 8, TUER)
    bild.setze(x0 + HAUS_B + 5, 3, STERN_HIMMEL)                  # ein Stern in der Lücke (wandert mit)
    for k in range(segen):
        for dx, y in SEGEN[k]:
            bild.setze(x0 + TUER_REL + dx, y, KREIDE)


def stern(bild, x, y, f):
    """Goldener Stern an der Stange; dreht sich: Kreuz, Schräge, Kreuz mit langen Zacken (drei
    Stufen à 5 Bilder, 255 = 17 · 15, die Runde schließt ohne Sprung)."""
    stufe = (f // 5) % 3
    if stufe == 1:
        zacken = ((-1, -1), (1, -1), (-1, 1), (1, 1))
    else:
        zacken = ((0, -1), (-1, 0), (1, 0), (0, 1))
    for dx, dy in zacken:
        bild.setze(x + dx, y + dy, GOLD)
        if stufe == 2:
            bild.setze(x + 2 * dx, y + 2 * dy, dimmen(GOLD, 0.6))
    bild.setze(x, y, GELB)


def note(bild, x, y, farbe):
    bild.setze(x + 1, y, farbe)
    bild.setze(x + 1, y + 1, farbe)
    bild.setze(x, y + 2, farbe)
    bild.setze(x + 1, y + 2, farbe)


def bilder():
    liste = []
    for f in range(RUNDE):
        bild = Bild(NACHTBLAU)
        steht = HALT <= f < WEITER
        r = f - HALT

        # Straße: Haus k steht mit der Tür bei TUER_X + k·ABSTAND − Versatz
        s = versatz(gang(f))
        for k in range(-1, 3):
            tuer = TUER_X + k * ABSTAND - s
            x0 = tuer - TUER_REL
            if x0 > B or x0 + HAUS_B + 16 < 0:
                continue
            if k <= 0:
                segen = len(SEGEN)
            elif k == 1 and steht:
                segen = max(0, min(len(SEGEN), (r - KREIDE_VON) // KREIDE_SCHRITT + 1))
            else:
                segen = 0
            haus(bild, x0, segen)
        bild.rechteck(0, 13, B, 1, KANTE)
        bild.rechteck(0, 14, B, 2, STRASSE)

        # Tür des besuchten Hauses: geht auf, warmes Licht
        offen = 0
        if steht:
            if TUER_AUF <= r < TUER_ZU:
                offen = min(3, (r - TUER_AUF) // 2 + 1)
            elif TUER_ZU <= r < TUER_ZU + 6:
                offen = 3 - (r - TUER_ZU) // 2
        if offen:
            bild.rechteck(TUER_X, 5, offen, 8, LICHT)               # Flügel schwenkt nach innen
            bild.rechteck(TUER_X - 1, 13, 6, 1, mischen(KANTE, LICHT, 0.2 * offen))     # Schein auf dem Schnee
            bild.rechteck(TUER_X - 2, 14, 8, 1, mischen(STRASSE, LICHT, 0.12 * offen))
        # Hand aus der Tür
        if steht and HAND[0] <= r < HAND[1]:
            lang = min(2, (r - HAND[0]) // 3 + 1, (HAND[1] - r) // 3 + 1)
            bild.setze(TUER_X, 9, AERMEL)
            if lang >= 2:
                bild.setze(TUER_X - 1, 9, AERMEL)
            bild.setze(TUER_X - lang, 9, HAUT)

        # Kinder
        u = gang(f)
        for i, (x, umhang, gewand) in enumerate(KINDER):
            y = KIND_Y
            farben = {"g": GOLD, "h": HAUT, "u": umhang, "j": gewand, "b": SCHUH}
            bild.figur(x, y, KIND, farben)
            schritt = 0 if steht else ((u + i * 2) // 4) % 4
            bild.figur(x, y + 7, [FUESSE[schritt]], farben)
            if i == 0:                                              # Sternstange
                hub = 1 if (not steht and (u // 4) % 2) else 0
                bild.linie(STANGE_X, 3 + hub, STANGE_X, 8, HELLBRAUN)
                stern(bild, STANGE_X, 1 + hub, f)
            if i == 1:                                              # Spendendose
                bild.rechteck(DOSE_X, DOSE_Y, 2, 2, DOSE)
                bild.setze(DOSE_X, DOSE_Y, dimmen(DOSE, 0.6))

        if steht:
            # Noten steigen auf, reihum über den Kindern
            for n in range(3):
                start = SINGEN[0] + n * 6
                for t0 in range(start, SINGEN[1] - 16, 18):
                    t = r - t0
                    if 0 <= t < 18:
                        kx = KINDER[n][0]
                        farbe = [WEISS, (120, 220, 255), (255, 140, 200)][n]
                        nx = kx + round(math.sin(t / 4 + n))
                        ny = 3 - t // 4
                        note(bild, nx, ny, farbe if t < 14 else dimmen(farbe, 0.5))
            # Münze fliegt im Bogen in die Dose
            if MUENZE[0] <= r < MUENZE[1]:
                t = (r - MUENZE[0]) / (MUENZE[1] - MUENZE[0] - 1)
                mx = TUER_X - 3 + (DOSE_X + 1 - (TUER_X - 3)) * t
                my = 8 - 5 * math.sin(math.pi * t)
                bild.setze(mx, my, WEISS if r % 2 else GELB)        # dreht sich im Flug
            if GLITZER[0] <= r < GLITZER[1]:
                t = r - GLITZER[0]
                for k, (dx, dy) in enumerate(((0, -2), (2, -1), (1, -3), (2, 1), (2, -3))):
                    if (t + k * 3) % 6 < 3 and t < 13 + k:
                        bild.setze(DOSE_X + dx, DOSE_Y + dy, WEISS if k % 2 else GELB)
            # Kreide: kleiner Funke, wo gerade geschrieben wird
            k = (r - KREIDE_VON) // KREIDE_SCHRITT
            if 0 <= k < len(SEGEN) and (r - KREIDE_VON) % KREIDE_SCHRITT < 3:
                dx, y = SEGEN[k][-1]
                bild.setze(TUER_X + dx, y - 1 if y > 2 else y, WEISS)
        liste.append(bild)
    return liste
