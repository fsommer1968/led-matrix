"""Bausatz macht Puff: Heiligabend zu Hause. Links der Christbaum, in der Mitte der Gabentisch mit
rotem Tuch; hinter dem Tisch steht Papa (blauer Pulli), links von ihm die offene Geschenkkiste,
rechts neben dem Tisch schauen die beiden Kinder zu. Papa holt drei Teile aus der Kiste und setzt
einen Roboter zusammen: Rumpf, Kopf, Antenne. Er drückt den Knopf – die Lampen blinken, Papa reckt
stolz die Arme, die Kinder hüpfen. Dann blinkt es immer schneller und rot, der Roboter ruckelt und
qualmt, Papa beugt sich vor – Puff! Ein Blitz, die Teile fliegen davon, eine graue Rauchwolke
quillt über Tisch und Familie und steigt auf. Darunter stehen alle drei mit rußschwarzen
Gesichtern, weißen Augen und zu Berge stehenden Haaren, die bei den Kindern noch qualmen. Die Teile
plumpsen eins nach dem anderen zurück in die Kiste, Papa wischt sich mit dem Taschentuch das
Gesicht sauber, die Kinder mit dem Ärmel – und die Kinder hüpfen schon wieder: noch einmal! Die
Runde geht ohne Sprung in sich über – 255 Bilder.

Sparsam gezeichnet (09.12.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum einfarbige Wand ohne Bodenzeile, der Tisch ein glatter
Block (alle Spalten gleich), alle Figuren von vorn und spiegelgleich (linke und rechte Spalten
gleich), die Kinder gleich gebaut und im gleichen Takt (nur das Kleid hat eine andere Farbe, das
allein kostet rund 6000 Bytes), der Baum ein glatter Kegel.

Braun-Regel (Matrix 25.11.2026): Braun leuchtet auf den LEDs orange – Papa hat darum gleich
rotblondes Haar, die Kinder gelbes; der Ruß ist ein deutliches Grau (auf der dunklen Wand noch
sichtbar), die Augen darin weiß.
"""
import math

from basis import BLAU, GELB, GOLD, HAUT, LILA, ORANGE, PINK, ROT, TUERKIS, WEISS, Bild

NAME = "bausatz_puff"
TITEL = "Papas Bausatz macht Puff"
MODELL = "Fable xhigh"

RUNDE = 255
WAND = (14, 8, 36)
BLITZ = [(95, 70, 20), (50, 35, 12)]           # Wand im Schein des Knalls, je drei Bilder

# ── Ablauf (Bildnummern) ───────────────────────────────────────────
TEIL_AB, SCHRITT = [8, 30, 52], 22             # je Teil: greifen, herausheben, hinübertragen, absetzen
SITZT = 16                                     # ab diesem Bild des Schritts steht das Teil am Platz
KNOPF, AN = 74, 80                             # Papa drückt den Knopf, die Lampen gehen an
SCHNELL = 108                                  # es blinkt schneller, der Roboter ruckelt
PUFF = 126
WOLKE = PUFF + 5                               # die Rauchwolke wächst, ab WOLKE + 12 steigt sie
RUSS_AB = WOLKE + 10                           # unter der Wolke werden die Gesichter schwarz
FALL_AB = [176, 186, 196]                      # die Teile fallen zurück in die Kiste
WISCH_P, WISCH_K, WISCH_DAUER = 206, 220, 10   # Papa wischt sich sauber, dann die Kinder
NOCHMAL, NOCHMAL_BIS = 238, 250                # die Kinder hüpfen: noch einmal!

# ── Christbaum (links) ─────────────────────────────────────────────
BAUM_X = 4
TANNE = (0, 120, 30)
STUFEN = [0, 0, 1, 1, 2, 2, 2, 3, 3, 3, 4, 4, 4, 4]         # halbe Breite der Zeilen 2 bis 15
KERZEN = [(2, 6, 0, 15), (3, 9, 6, 17), (4, 12, 3, 15)]     # Abstand zur Mitte, Zeile, Phase, Periode

# ── Gabentisch und Kiste ───────────────────────────────────────────
TISCH_X, TISCH_B, TISCH_Y = 12, 30, 12
TUCH = (95, 0, 15)
TUCHKANTE = (200, 0, 25)
KISTE_X, KISTE_Y = 14, 8                       # sechs breit, vier hoch, Band in der Mitte
PAPIER = LILA

# ── Papa (hinter dem Tisch, von vorn) ──────────────────────────────
PAPA_X = 23                                    # linke Spalte des Kopfes (fünf breit), Augen in Zeile 4
PULLI = BLAU
HAAR_P = (190, 90, 0)
AUGE = (20, 10, 0)
RUSS = (58, 58, 64)

# ── Kinder (rechts neben dem Tisch, von vorn) ──────────────────────
KINDER = (45, 54)                              # linke Spalte (fünf breit), Augen in Zeile 9
KLEIDER = (PINK, ORANGE)
HOSE = (70, 70, 110)

# ── Roboter: Rumpf, Kopf, Antenne ──────────────────────────────────
ROBO_X = 32
RUMPF = TUERKIS
SILBER = (200, 205, 220)
LAMPE_AUS = (100, 0, 0)
AUS = ((30, 30, 45), (0, 95, 70), (0, 95, 70), LAMPE_AUS)   # Augen, Brust links, Brust rechts, Antenne
TEILE = [(5, 3), (3, 3), (1, 2)]               # Breite, Höhe
ZIEL = [(ROBO_X, 11), (ROBO_X + 1, 8), (ROBO_X + 2, 5)]     # linke Spalte, unterste Zeile
MITTE = (ROBO_X + 2, 8)                        # hier knallt es
RAUCH = (110, 110, 122)
RAUCH_HELL = (158, 158, 172)
BALLEN = [(7, 6), (7.5, 5.5), (8.5, 4.5), (9.5, 4)]         # Rauchballen von der Mitte nach außen: Zeile, Radius


def baum(bild, f):
    for k, halb in enumerate(STUFEN):
        bild.rechteck(BAUM_X - halb, 2 + k, 2 * halb + 1, 1, TANNE)
    bild.rechteck(BAUM_X, 0, 1, 2, GELB)
    for dx, y, phase, periode in KERZEN:
        farbe = GELB if (f + phase) % periode < periode * 0.6 else GOLD
        bild.setze(BAUM_X - dx, y, farbe)
        bild.setze(BAUM_X + dx, y, farbe)


def kopf(bild, x, y, haar, f, wisch_ab, tuch, kinn, zu, spitzen):
    """Kopf von vorn, fünf breit, Augen in Zeile y. Zwischen RUSS_AB und dem Wischen rußschwarz mit
    weißen Augen und Haaren zu Berge; beim Wischen wandert das Tuch von rechts nach links, rechts
    davon ist das Gesicht schon sauber."""
    russig = RUSS_AB <= f < wisch_ab + WISCH_DAUER
    tuch_x = x + 4 - (f - wisch_ab) // 2 if russig and f >= wisch_ab else None
    bild.rechteck(x, y - 1, 5, 1, haar)
    if russig:
        for dx, hoch in zip((0, 2, 4), spitzen):            # ungleich lang, sonst sieht es wie eine Krone aus
            bild.rechteck(x + dx, y - 1 - hoch, 1, hoch, haar)
    else:
        bild.rechteck(x + 1, y - 2, 3, 1, haar)
    for dx in range(5):
        sauber = not russig or (tuch_x is not None and x + dx > tuch_x + 1)
        haut = HAUT if sauber else RUSS
        auge = AUGE if sauber else (RUSS if f in zu else WEISS)
        bild.setze(x + dx, y, auge if dx in (1, 3) else haut)
        bild.setze(x + dx, y + 1, haut)
        if kinn and 0 < dx < 4:
            bild.setze(x + dx, y + 2, haut)
    if tuch_x is not None:
        bild.rechteck(tuch_x, y, 2, 2, tuch)
    return tuch_x


def arm(bild, hx, hy):
    """Papas Arm von der näheren Schulter zur Hand; vor dem Pulli sieht man nur die Hand."""
    if hx <= PAPA_X - 2:
        bild.linie(PAPA_X - 2, 8, hx + 1, hy, PULLI)
    elif hx >= PAPA_X + 6:
        bild.linie(PAPA_X + 6, 8, hx - 1, hy, PULLI)
    bild.setze(hx, hy, HAUT)


def bauschritt(f):
    """(Teil, Bild im Schritt) des laufenden Bauschritts oder None."""
    for k, ab in enumerate(TEIL_AB):
        if ab <= f < ab + SCHRITT:
            return k, f - ab
    return None


def teil_ort(k, u):
    """Linke Spalte und unterste Zeile des Teils k im Bild u seines Bauschritts (None: noch in der Kiste)."""
    x0 = KISTE_X + 6 - TEILE[k][0]              # liegt rechts in der Kiste, neben Papas Hand
    if u < 4:
        return None
    if u <= 8:                                  # steigt aus der Kiste
        return x0, 15 - u
    a = min(1, (u - 8) / (SITZT - 8))           # hinüber zum Platz
    return round(x0 + (ZIEL[k][0] - x0) * a), round(7 + (ZIEL[k][1] - 7) * a)


def teil(bild, k, x, yb, lichter=AUS):
    """Bauteil k (0 Rumpf, 1 Kopf, 2 Antenne) mit linker Spalte x und unterster Zeile yb."""
    auge, brust_l, brust_r, lampe = lichter
    if k == 0:
        bild.rechteck(x, yb - 2, 5, 3, RUMPF)
        bild.setze(x + 1, yb - 1, brust_l)
        bild.setze(x + 3, yb - 1, brust_r)
    elif k == 1:
        bild.rechteck(x, yb - 2, 3, 3, SILBER)
        bild.setze(x, yb - 1, auge)
        bild.setze(x + 2, yb - 1, auge)
    else:
        bild.setze(x, yb, SILBER)
        bild.setze(x, yb - 1, lampe)


def lichter(f):
    if f < AN:
        return AUS
    if f < SCHNELL:                             # gemütlich: Brustlampen im Wechsel, Antenne blinkt
        w = (f // 4) % 2
        return (GELB, ROT if w else GELB, GELB if w else ROT, ROT if w else LAMPE_AUS)
    w = (f // 2) % 2 if f < SCHNELL + 10 else f % 2          # Alarm: alles rot/gelb, immer schneller
    return (ROT, ROT, ROT, GELB) if w else (GELB, GELB, GELB, ROT)


def ruckeln(f):
    if f < SCHNELL:
        return 0
    if f < SCHNELL + 10:
        return (f // 2) % 2
    return (-1, 1)[f % 2]


def in_der_kiste(bild, f):
    """Teile, die aus der Kiste steigen oder hineinfallen – vor der Kiste gezeichnet, sie verdeckt sie."""
    schritt = bauschritt(f)
    if schritt and 4 <= schritt[1] <= 8:
        teil(bild, schritt[0], *teil_ort(*schritt))
    for k, ab in enumerate(FALL_AB):
        yb = -1 + 2 * (f - ab)
        if f >= ab and yb - TEILE[k][1] < 11:
            teil(bild, k, KISTE_X + 6 - TEILE[k][0], yb)


def roboter(bild, f):
    if f >= PUFF:
        return
    dx = ruckeln(f)
    for k, ab in enumerate(TEIL_AB):
        if f >= ab + SITZT:
            teil(bild, k, ZIEL[k][0] + dx, ZIEL[k][1], lichter(f))
    if f >= SCHNELL + 8:                        # es qualmt schon
        u = (f - SCHNELL) // 2
        bild.setze(ROBO_X + 2 + u % 2, 3 - u % 4, RAUCH)


def papa(bild, f):
    bild.rechteck(PAPA_X - 1, 7, 7, 5, PULLI)
    neigt = 1 if SCHNELL + 8 <= f < PUFF else 0             # beugt sich zum Roboter
    tuch_x = kopf(bild, PAPA_X + neigt, 4, HAAR_P, f, WISCH_P, WEISS, True, (170, 171, 190, 191), (2, 3, 1))
    if tuch_x is not None:                      # Arm zum Taschentuch
        bild.linie(PAPA_X + 6, 9, tuch_x + 2, 6, PULLI)


def papas_haende(bild, f):
    """Arm, Hand und das getragene Teil (vor Tisch, Kiste und Roboter)."""
    schritt = bauschritt(f)
    if schritt:
        k, u = schritt
        ort = teil_ort(k, u)
        if u < 4:                               # greift neben die Kiste
            arm(bild, *[(21, 9), (20, 10), (20, 11), (20, 11)][u])
        elif u <= 18:
            x, yb = ort
            if 8 < u < SITZT:
                teil(bild, k, x, yb)
            b = TEILE[k][0]
            arm(bild, x + b if x + b / 2 < PAPA_X + 2.5 else x - 1, yb)
        else:                                   # zieht die Hand zurück
            arm(bild, *[(30, 9), (29, 10), (29, 10)][u - 19])
    elif KNOPF <= f < AN + 3:                   # drückt den Knopf an der Seite
        arm(bild, *((30, 9) if f < KNOPF + 2 or f >= AN + 1 else (31, 10)))
    elif AN + 5 <= f < SCHNELL:                 # stolz: beide Arme hoch
        hoch = (f // 4) % 2
        arm(bild, 20, 5 - hoch)
        arm(bild, 30, 5 - hoch)


def kind(bild, x, f, kleid):
    jubelt = AN + 2 <= f < SCHNELL or NOCHMAL <= f < NOCHMAL_BIS
    wippt = any(ab + SITZT <= f < ab + SITZT + 3 for ab in TEIL_AB)   # ein Hüpfer, wenn ein Teil sitzt
    y = 9 - (1 if wippt or (jubelt and (f // 3) % 2) else 0)
    bild.rechteck(x, y + 2, 5, 3, kleid)
    for dx in (1, 3):
        bild.rechteck(x + dx, y + 5, 1, 15 - (y + 4), HOSE)
    kopf(bild, x, y, GELB, f, WISCH_K, kleid, False, (178, 179, 198, 199), (1, 3, 2))
    if jubelt:                                  # Arme hoch
        for ax in (x - 1, x + 5):
            bild.rechteck(ax, y + 1, 1, 2, kleid)
            bild.setze(ax, y, HAUT)
    if RUSS_AB + 20 <= f < WISCH_K:             # die Haare qualmen noch
        u = (f // 2) % 6
        if u < 4:
            bild.setze(x + 2 + u % 2, y - 5 - u, RAUCH)


def knall(bild, f):
    """Blitz mit Strahlen; die drei Teile fliegen nach oben davon."""
    t = f - PUFF
    if not 0 <= t < 11:
        return
    mx, my = MITTE
    stufe = t // 3
    if stufe < 3:
        r0, r1, farbe = [(4, 7, GELB), (7, 10, GELB), (10, 12, ORANGE)][stufe]
        for grad in range(0, 181, 30):          # Strahlen nach oben und zur Seite
            c, s = math.cos(math.radians(grad)), math.sin(math.radians(grad))
            for r in range(r0, r1):
                bild.setze(mx + r * c, my - r * s * 0.8, farbe)
        if stufe == 0:
            bild.kreis(mx, my, 3, WEISS)
        elif stufe == 1:
            bild.kreis(mx, my, 5, GELB)
            bild.kreis(mx, my, 2.5, WEISS)
    teil(bild, 0, ROBO_X + round(1.2 * t), 11 - round(1.6 * t))
    teil(bild, 1, ROBO_X + 1 - round(1.6 * t), 8 - round(1.2 * t))
    teil(bild, 2, ROBO_X + 2 + t // 2, 5 - round(1.6 * t))


def wolke(bild, f):
    """Rauchwolke aus sieben Ballen: quillt vom Roboter aus nach beiden Seiten und steigt dann auf."""
    t = f - WOLKE
    if t < 0:
        return
    steigt = max(0, t - 12)
    for hell in (False, True):                  # erst alle Ballen, dann ihre hellen Kuppen
        for k in range(-3, 4):
            cy, r_voll = BALLEN[abs(k)]
            wuchs = min(1, (t - 2 * abs(k) + 3) / 6)        # die äußeren quellen später heraus
            r = r_voll * wuchs * max(0.6, 1 - steigt * 0.012)
            y = cy - steigt * (0.45 + 0.07 * ((k + 3) % 3))
            if wuchs <= 0 or y + r < -1:
                continue
            if not hell:
                bild.kreis(MITTE[0] + k * 7, y, r, RAUCH)
            elif r > 3:
                bild.kreis(MITTE[0] + k * 7 - 1, y - 1.5, r - 2.5, RAUCH_HELL)
    if t < 5:                                   # im Kern glüht es noch
        bild.kreis(MITTE[0], MITTE[1], 2 if t < 3 else 1, ORANGE)


def schwelt(bild, f):
    """Wo der Roboter stand, steigt noch ein dünner Rauchfaden auf."""
    if 160 <= f < 204:
        for j in range(2 if f < 192 else 1):
            u = (f + 8 * j) // 2 % 8
            bild.setze(MITTE[0] + (u // 2) % 2, 11 - u, RAUCH)


def bilder():
    liste = []
    for f in range(RUNDE):
        t = f - PUFF
        bild = Bild(BLITZ[t // 3] if 0 <= t < 3 * len(BLITZ) else WAND)
        baum(bild, f)
        papa(bild, f)
        in_der_kiste(bild, f)
        bild.rechteck(TISCH_X, TISCH_Y, TISCH_B, 1, TUCHKANTE)
        bild.rechteck(TISCH_X, TISCH_Y + 1, TISCH_B, 3, TUCH)
        bild.rechteck(KISTE_X, KISTE_Y, 6, 4, PAPIER)
        bild.rechteck(KISTE_X + 2, KISTE_Y, 2, 4, GELB)
        roboter(bild, f)
        schwelt(bild, f)
        papas_haende(bild, f)
        for x, kleid in zip(KINDER, KLEIDER):
            kind(bild, x, f, kleid)
        wolke(bild, f)
        knall(bild, f)
        liste.append(bild)
    return liste
