"""Hornschlittenrennen im Schwarzwald: An einem hellen Wintertag rasen vier Männer in bunten Trikots
und Pudelmützen auf einem großen Hornschlitten die Piste hinab ins Tal; der vorderste sitzt vorn und
lenkt an den hochgebogenen Hörnern. Hinter dem roten Absperrband jubeln die Zuschauer. In der
Kurve schwenkt der Schlitten quer (er wird kürzer, Schnee spritzt auf), kippt – eine Schneewolke –
und alle vier purzeln durch die Luft in den Schnee. Der Schlitten liegt kopfüber, die Männer zappeln,
rappeln sich auf und lachen, stellen den Schlitten wieder auf die Kufen, setzen sich hinein und
rodeln gemächlich rechts aus dem Bild. Am Ende ist die Piste leer wie am Anfang, darum geht die
Runde ohne Sprung in sich über – 255 Bilder.

0–12     leere Piste, die Zuschauer warten
12–66    der Schlitten rast von links herab, immer schneller
66–82    Kurve: er schwenkt quer (wird kürzer), rutscht, Schnee spritzt, das Heck hebt ab
82–100   er kippt, Schneewolke, die vier purzeln in hohem Bogen in den Schnee
100–142  sie liegen und zappeln, der Schlitten liegt kopfüber; einer nach dem anderen steht auf
142–162  sie lachen, zwei stemmen den Schlitten wieder auf die Kufen
162–190  jeder geht zu seinem Platz und setzt sich
198–246  sie rodeln gemächlich rechts hinaus, die Zuschauer jubeln

Sparsam gezeichnet (29.11.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum fällt die Piste in vier Stufen von je 10 Spalten (in
einer Stufe sind alle Spalten gleich), Himmel, Wald und Hang sind einfarbige Bänder, das Band ist
einfarbig rot mit nur zwei Pfosten, fünf Zuschauer stehen alle auf dem ebenen Stück (gleiche Farben
wiederholen sich), keine Tannenspitzen, kein Schneefall. Der Schlitten ist starr (nicht an den
Stufen geknickt), die Männer sind je drei gleiche Spalten. Das Schlittenholz nach der Braun-Regel sehr dunkel und nur vor hellem Schnee.
"""
import math

from basis import B, BRAUN, GELB, HAUT, HELLBRAUN, PINK, ROT, WEISS, Bild, dimmen

NAME = "hornschlitten"
TITEL = "Hornschlittenrennen"
MODELL = "Opus 5.5 hoch"

RUNDE = 255

# ── Farben ─────────────────────────────────────────────────────────
HIMMEL = (40, 80, 160)                         # heller Wintertag, gedämpft
SONNE = (255, 225, 110)
WALD = (0, 52, 26)
KANTE = (215, 225, 250)                        # Schneekanten
PISTE = (140, 150, 190)                        # Pistenschnee: hell, damit das dunkle Holz zu sehen ist
HANG = (78, 90, 140)                           # Schnee vorn, gedämpft
WOLKE = (235, 240, 255)                        # aufgewirbelter Schnee
PFOSTEN = (90, 90, 100)
HOSE = (30, 30, 60)
KUFE = BRAUN
DECK = HELLBRAUN
GRUEN = (0, 190, 70)
BLAU = (0, 110, 255)
LILA = (200, 40, 255)
TUERKIS = (0, 220, 220)

# Die vier Männer, von hinten nach vorn (der vierte lenkt): Mütze, Trikot
MAENNER = [(BLAU, ROT), (ROT, GELB), (GELB, BLAU), (PINK, GRUEN)]

# Zuschauer hinter dem Band: x, Mütze, Jacke, Phase
ZUSCHAUER = [(42, ROT, TUERKIS, 0), (46, GELB, LILA, 1), (50, WEISS, ROT, 0), (55, ROT, TUERKIS, 1),
             (59, GELB, LILA, 0)]
PFOSTEN_X = (14, 40)

# ── Ablauf ─────────────────────────────────────────────────────────
START, KURVE, KIPPT, WOLKE_AUS = 12, 66, 82, 100
AUFSTEHEN, AUFSTELLEN, GEHEN, LOS, WEG = 124, 150, 162, 198, 246
X_START, X_KURVE, X_STURZ = -18, 26, 32        # linke Spalte des Schlittens


def kante(x):
    """Hintere Pistenkante: alle 10 Spalten eine Zeile tiefer (3 … 7), ab Spalte 40 eben."""
    return 3 + min(4, max(0, int(x) // 10))


# ── Schlitten (Blick nach rechts), 16 breit, 7 hoch ────────────────
# h Horn, d Deck, k Kufe; die Männer sitzen in den Spalten 1–12, der vorderste greift die Hörner
SCHLITTEN = ["..............hh",
             "...............h",
             "...............h",
             "...............h",
             "...............h",
             ".dddddddddddddh.",
             "kkkkkkkkkkkkkk.."]
KOPFUEBER = ["kkkkkkkkkkkkkk..",
             ".dddddddddddddh.",
             "...............h",
             "...............h",
             "..............hh"]
HOLZ = {"h": KUFE, "d": DECK, "k": KUFE}


def schlitten_zeilen(maenner, f, bommel_weht=True):
    """Schlitten mit den sitzenden Männern (Liste von Indizes) als Zeichenfeld + Farben."""
    zeilen = [list(z) for z in SCHLITTEN]
    farben = dict(HOLZ)
    for i in maenner:
        muetze, trikot = MAENNER[i]
        m, t = "ABCD"[i], "abcd"[i]
        farben[m], farben[t] = muetze, trikot
        x = 1 + 3 * i
        b = x + (0 if bommel_weht and (f // 2 + i) % 2 else 1)          # Bommel flattert
        zeilen[0][b] = m
        for dx in range(3):
            zeilen[1][x + dx] = m
            zeilen[2][x + dx] = "f"
            zeilen[3][x + dx] = t
            zeilen[4][x + dx] = t
        if i == 3:                                                   # der Lenker greift die Hörner
            zeilen[3][13] = t
            zeilen[3][14] = t
    farben["f"] = HAUT
    return ["".join(z) for z in zeilen], farben


def auf_piste(bild, x0, zeilen, farben, unten, breite=None, dy=0, kipp=0):
    """Zeichnet die Figur starr auf die Piste: ihre unterste Zeile liegt auf kante(Mitte)+unten.
    Mit breite wird sie waagerecht gestaucht (Schlitten schwenkt quer), kipp hebt das Heck an."""
    n = len(zeilen[0])
    breite = breite or n
    boden = kante(x0 + breite // 2) + unten + dy
    for dx in range(breite):
        q = round(dx * (n - 1) / max(1, breite - 1))
        hub = round(kipp * (1 - dx / max(1, breite - 1)))
        for k, zeile in enumerate(zeilen):
            if zeile[q] != ".":
                bild.setze(x0 + dx, boden - hub - len(zeilen) + 1 + k, farben[zeile[q]])


# ── Männer zu Fuß und im Flug ──────────────────────────────────────
STEHT = [".m.", "mmm", "fff", "ttt", "ttt", "bbb", "b.b"]
LIEGT = [["..t..b", "mfttbb"], ["......", "mfttbb"]]                    # zappelt mit Arm und Bein


def mann_farben(i):
    muetze, trikot = MAENNER[i]
    return {"m": muetze, "f": HAUT, "t": trikot, "b": HOSE}


def mann_stehend(bild, x, fuss, i, lacht=False, f=0, hebt=False, schritt=0):
    """Stehender Mann (3 breit), Füße in Zeile fuss; lacht: hüpft und reißt die Arme hoch,
    hebt: beide Arme oben (stemmt den Schlitten), schritt 1: Beine zusammen."""
    farben = mann_farben(i)
    hops = 1 if lacht and (f // 3 + i) % 2 else 0
    y0 = fuss - len(STEHT) + 1 - hops
    bild.figur(x, y0, STEHT if not schritt else STEHT[:-1] + [".b."], farben)
    if hebt:
        for dy in (1, 2):
            bild.setze(x - 1, y0 + dy, farben["t"])
            bild.setze(x + 3, y0 + dy, farben["t"])
    elif lacht:
        arm = farben["t"]
        if (f // 3 + i) % 2:                                         # Arme hoch
            bild.setze(x - 1, y0 + 1, arm)
            bild.setze(x + 3, y0 + 1, arm)
            bild.setze(x - 1, y0 + 2, arm)
            bild.setze(x + 3, y0 + 2, arm)
        else:                                                        # hält sich den Bauch
            bild.setze(x - 1, y0 + 4, arm)
            bild.setze(x + 3, y0 + 4, arm)


def mann_fliegt(bild, cx, cy, i, f):
    """Purzelnder Mann: ein Kreuz aus Kopf, Rumpf, Armen und Beinen, das sich dreht."""
    farben = mann_farben(i)
    teile = [(0, -1, "f"), (0, 0, "t"), (-1, 0, "t"), (1, 0, "t"), (0, 1, "b"), (-1, -1, "m"), (1, 1, "b")]
    for _ in range((f // 2 + i) % 4):
        teile = [(-dy, dx, c) for dx, dy, c in teile]
    for dx, dy, c in teile:
        bild.setze(cx + dx, cy + dy, farben[c])


# Wohin jeder fliegt: Landestelle (linke Spalte der liegenden Figur), Zeile unter der Kante, Start, Dauer
LANDUNG = [(22, 3, KIPPT + 2, 10), (29, 8, KIPPT + 4, 12), (50, 7, KIPPT + 3, 13), (53, 3, KIPPT + 1, 14)]
STAND_X = [23, 30, 48, 54]                     # hier steht er auf (die zwei mittleren neben dem Schlitten)


def sitzplatz(i, sx):
    return sx + 1 + 3 * i


def hintergrund(bild):
    for x in range(B):
        e = kante(x)
        for y in range(2, e):
            bild.setze(x, y, WALD)
        bild.setze(x, e, KANTE)
        for y in range(e + 1, e + 7):
            bild.setze(x, y, PISTE)
        bild.setze(x, e + 7, KANTE)
        for y in range(e + 8, 16):
            bild.setze(x, y, HANG)
    bild.rechteck(4, 0, 3, 2, SONNE)                                 # Wintersonne über dem Wald


def zuschauer(bild, f, jubel):
    for x, muetze, jacke, phase in ZUSCHAUER:
        e = kante(x)
        hoch = jubel and (f // 4 + phase) % 2
        y = e - 5 - (1 if hoch else 0)
        bild.rechteck(x, y, 3, 1, muetze)
        bild.rechteck(x, y + 1, 3, 1, HAUT)
        bild.rechteck(x, y + 2, 3, 3, jacke)
        if jubel:
            ay = y if hoch else y + 2
            bild.setze(x - 1, ay, jacke)
            bild.setze(x + 3, ay, jacke)
            if hoch:
                bild.setze(x - 1, ay - 1, jacke)
                bild.setze(x + 3, ay - 1, jacke)
    for x in range(B):                                               # Absperrband davor
        e = kante(x)
        bild.setze(x, e - 1, ROT)
    for x in PFOSTEN_X:
        e = kante(x)
        bild.setze(x, e - 2, PFOSTEN)
        bild.setze(x, e - 1, PFOSTEN)


def schlitten_x(f):
    if f < KURVE:
        u = max(0, f - START) / (KURVE - START)
        return X_START + (X_KURVE - X_START) * u ** 1.5
    if f < KIPPT:
        u = (f - KURVE) / (KIPPT - KURVE)
        return X_KURVE + (X_STURZ - X_KURVE) * (1 - (1 - u) ** 2)
    if f < LOS:
        return X_STURZ
    u = (f - LOS) / (WEG - LOS)
    return X_STURZ + (B + 2 - X_STURZ) * u ** 1.6


def stand_platz(i):
    return STAND_X[i], LANDUNG[i][1]


def bilder():
    liste = []
    for f in range(RUNDE):
        bild = Bild(HIMMEL)
        hintergrund(bild)
        jubel = 30 <= f < 112 or AUFSTEHEN + 8 <= f < GEHEN or LOS + 6 <= f < WEG - 6
        zuschauer(bild, f, jubel)
        sx = round(schlitten_x(f))

        if START <= f < KURVE:                                       # Abfahrt
            zeilen, farben = schlitten_zeilen(range(4), f)
            auf_piste(bild, sx, zeilen, farben, 5)
            if f > START + 10:                                       # Schnee stäubt hinter den Kufen
                boden = kante(sx + 8) + 5
                for k in range(3):
                    x = sx - 1 - k * 2 - (f % 2)
                    bild.setze(x, boden - (k + f) % 2 * (k > 0), dimmen(WEISS, 0.9 - k * 0.25))
        elif KURVE <= f < KIPPT:                                     # Kurve: schwenkt quer, rutscht
            u = (f - KURVE) / (KIPPT - KURVE)
            zeilen, farben = schlitten_zeilen(range(4), f, bommel_weht=False)
            breite = round(16 - 6 * u)
            kipp = max(0, f - (KIPPT - 5)) * 0.8                       # zuletzt hebt das Heck ab
            auf_piste(bild, sx, zeilen, farben, 5, breite, dy=round(u), kipp=kipp)
            boden = kante(sx + breite // 2) + 5 + round(u)
            for k in range(2 + round(u * 4)):                        # Schnee spritzt vorn hoch auf
                x = sx + breite + (k * 3 + f) % 4
                y = boden - (k * 2 + f) % 6
                bild.setze(x, y, WOLKE)
        elif KIPPT <= f < LOS:
            if f < AUFSTELLEN + 4:                                   # kopfüber (zuletzt angehoben)
                auf_piste(bild, X_STURZ + 1, KOPFUEBER, HOLZ, 7, dy=-1 if f >= AUFSTELLEN else 0)
            else:                                                    # wieder auf den Kufen
                sitzen = [i for i in range(4) if f >= sitzt_ab(i)]
                zeilen, farben = schlitten_zeilen(sitzen, f, bommel_weht=False)
                auf_piste(bild, X_STURZ, zeilen, farben, 5, dy=-1 if f < AUFSTELLEN + 8 else 0)
        elif f >= LOS:                                               # rodeln hinaus
            zeilen, farben = schlitten_zeilen(range(4), f, bommel_weht=f > LOS + 20)
            auf_piste(bild, sx, zeilen, farben, 5)

        if KIPPT <= f < WOLKE_AUS:                                   # Schneewolke beim Kippen
            u = (f - KIPPT) / (WOLKE_AUS - KIPPT)
            r = 5 - 3 * max(0, u - 0.4) / 0.6 if u > 0.4 else 4 + u * 2.5
            cx, cy = X_STURZ + 9, kante(X_STURZ + 9) + 3
            bild_wolke(bild, cx, cy, r)

        # die vier Männer außerhalb des Schlittens
        if KIPPT <= f < LOS:
            for i in range(4):
                lx, unter, ab, dauer = LANDUNG[i]
                gelandet = ab + dauer
                sitz_x = sitzplatz(i, X_STURZ)
                if f < ab:
                    continue                                         # noch in der Wolke
                if f < gelandet:                                     # fliegt im Bogen
                    u = (f - ab) / dauer
                    x0, y0 = sitzplatz(i, X_STURZ) + 1, kante(X_STURZ) + 2
                    x1, y1 = lx + 2, kante(lx) + unter
                    cx = x0 + (x1 - x0) * u
                    cy = y0 + (y1 - y0) * u - 4 * math.sin(math.pi * u)
                    mann_fliegt(bild, round(cx), round(cy), i, f)
                elif f < AUFSTEHEN + 6 * i:                          # liegt im Schnee und zappelt
                    zappelt = f < gelandet + 14 and (f // 3 + i) % 2
                    zeilen = LIEGT[0 if zappelt else 1]
                    bild.figur(lx, kante(lx) + unter - 1, zeilen, mann_farben(i), spiegeln=i % 2 == 1)
                    if f < gelandet + 4:                             # Schnee staubt beim Aufprall
                        for k in range(3):
                            bild.setze(lx + k * 2 + 1, kante(lx) + unter - 2 - (f + k) % 2, WOLKE)
                elif f < sitzt_ab(i):
                    stx, unter = stand_platz(i)
                    fuss0 = kante(stx) + unter
                    hebt = i in (1, 2) and AUFSTELLEN - 2 <= f < AUFSTELLEN + 8
                    if hebt:                                         # stellt den Schlitten auf
                        mann_stehend(bild, stx, fuss0, i, hebt=True)
                    elif f < GEHEN:                                  # steht und lacht
                        mann_stehend(bild, stx, fuss0, i, lacht=True, f=f)
                    else:                                            # geht zu seinem Platz
                        u = (f - GEHEN) / (sitzt_ab(i) - GEHEN)
                        x = round(stx + (sitzplatz(i, X_STURZ) - stx) * u)
                        fuss = round(fuss0 + (kante(x) + 5 - fuss0) * u)
                        mann_stehend(bild, x, fuss, i, schritt=(f // 3) % 2)

        liste.append(bild)
    return liste


def bild_wolke(bild, cx, cy, r):
    """Schneewolke: flache Ellipse, oben mit zwei Buckeln."""
    for y in range(int(cy - r), int(cy + r) + 1):
        for x in range(int(cx - r * 1.9), int(cx + r * 1.9) + 1):
            d = ((x - cx) / 1.9) ** 2 + (y - cy) ** 2
            buckel = (y < cy - r * 0.6) and abs(abs(x - cx) - r * 0.8) > r * 0.6
            if d <= r * r and not buckel:
                bild.setze(x, y, WOLKE)


def sitzt_ab(i):
    """Bild, ab dem Mann i wieder im Schlitten sitzt: je weiter weg, desto später (½ Spalte je Bild)."""
    stx, _ = stand_platz(i)
    return GEHEN + 3 + 2 * abs(stx - sitzplatz(i, X_STURZ))
