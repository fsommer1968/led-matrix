"""Brettspiel zwischen den Jahren: Vater (blau) und Tochter (rot) sitzen an den Tischenden, die
Mutter (grün) in der Mitte, vor ihr liegt das gelbe Spielbrett mit der Felderreihe. Die Tochter
schüttelt den Würfel und wirft ihn quer über den Tisch: eine Drei. Ihr roter Kegel hüpft drei
Felder weit auf den blauen des Vaters – der fliegt im hohen Bogen vom Brett. Die Tochter jubelt
mit hochgerissenen Armen, der Vater läuft rot an, schüttelt den Kopf und mault, die Mutter lacht
und klatscht. Dann würfelt der Vater: Sechs, sein Kegel kommt wieder aufs Brett, noch ein Wurf,
drei Felder – und nun fliegt der rote Kegel. Jetzt jubelt der Vater, und die Tochter mault. Sie
würfelt sich mit einer Sechs zurück ins Spiel und zieht zwei Felder vor: Alles steht wieder wie
am Anfang, die Runde geht ohne Sprung in sich über – 255 Bilder.

Sparsam gezeichnet (27.11.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum sind Wand, Tisch und Brett einfarbige Zeilen. Die
Felder wiederholen sich alle vier Spalten und liegen fast nur unter freier Wand: Vater und Tochter
sitzen neben dem Brett, die Mutter ist nur sieben Spalten breit (jedes Feld unter einer Figur
kostet rund 8 Bytes je Bild; mit allen dreien über dem Brett waren es 90 KB). Der Würfel liegt
vor dem, der zuletzt geworfen hat, die Arme stehen senkrecht, es bewegt sich immer nur wenig
zugleich, und die Wand bleibt leer (schon sechs Lichter einer Lichterkette kosten 2,5 KB).
"""
from basis import HAUT, Bild

NAME = "brettspiel"
TITEL = "Spieleabend: rausgeworfen!"

WAND = (10, 6, 26)                             # dunkles Zimmer (wie keksdieb)
TISCH = (33, 11, 0)                            # Holz, sehr dunkel (leuchtet sonst orange)
KANTE = (82, 46, 10)                           # hintere Tischkante
BRETT = (96, 78, 0)                            # Spielbrett: gedämpftes Gelb (große Fläche)
FELD = (225, 225, 235)
WUERFEL = (240, 240, 250)
PUNKT = (0, 0, 0)                              # Würfelaugen: LED aus
AUGE = (0, 0, 0)
MUND = (120, 0, 0)
ZORN = (255, 70, 45)                           # rot angelaufenes Gesicht
DAMPF = (150, 150, 170)
FUNKE = (255, 220, 60)
BLAU = (0, 70, 255)
BLAU_HELL = (120, 175, 255)                    # Kopf des blauen Kegels
ROT = (255, 0, 0)
ROT_HELL = (255, 120, 120)
GRUEN = (0, 165, 0)
HAAR_V = (82, 46, 10)                          # Vater: dunkelbraun mit Bart
HAAR_M = (160, 52, 0)                          # Mutter: rotbraun, lang
HAAR_K = (255, 200, 40)                        # Tochter: blond mit Zöpfen

Y_KANTE = 7                                    # Tischkante; darunter der Tisch von oben
Y_BRETT, Y_FELD = 9, 10                        # Brett: Zeilen 9 bis 11, Felder in Zeile 10
BRETT_X, BRETT_B = 14, 37                      # Brett: Spalten 14 bis 50
Y_KEGEL = 8                                    # oberste Zeile eines stehenden Kegels (drei hoch)
Y_WUERFEL, Y_HAND = 11, 8                      # Würfel liegt (Zeilen 11 bis 15) / in der Hand
FELDER = 9                                     # Feld k: Punkt in Spalte 16 + 4k


def feld_x(k):
    """Linke Spalte eines Kegels auf Feld k."""
    return 15 + 4 * k


START_B, START_R = 0, 8                        # hier kommen die Kegel aufs Brett
TREFF = 3                                      # hier wird rausgeworfen (anfangs steht Blau dort)
ROT_0 = 6                                      # hier steht Rot am Anfang
HAUS_B, HAUS_R = 10, 52                        # linke Spalte des wartenden Kegels neben dem Brett
ORT_L, ORT_R = 3, 56                           # linke Spalte des liegenden Würfels vor Vater / Tochter
ARM_V, ARM_K = 5, 57                           # linke Spalte des Wurfarms (zwei breit)
X_V, X_M, X_K = 1, 29, 54                      # linke Spalte von Vater, Mutter, Tochter

# ── Ablauf ─────────────────────────────────────────────────────────
GREIFEN, HEBEN, SCHUETTELN = 2, 2, 4
FLUG_LANG, FLUG_KURZ = 15, 8
VORLAUF = GREIFEN + HEBEN + SCHUETTELN
ZEIGEN = 4                                     # Würfel liegt, dann zieht der Kegel
HUPF = 5                                       # Bilder je Feld
HUPF_WEG = [(1, -1), (2, -2), (3, -1), (4, 0), (4, 0)]         # Versatz je Bild: Bogen, dann ein Bild Halt
LANDEN = 2                                     # so viele Bilder vor dem Ende des letzten Hüpfers steht der Kegel schon
REIN = 6                                       # von draußen aufs Startfeld
RAUS = 13                                      # Flug des geworfenen Kegels
REAKTION = 40                                  # Jubel und Gemaule, bis der Nächste würfelt

W1 = 3                                         # Tochter würfelt 3 (quer über den Tisch)
ZUG1 = W1 + VORLAUF + FLUG_LANG + ZEIGEN       # Rot zieht 3 Felder
KICK1 = ZUG1 + 3 * HUPF - LANDEN               # Rot setzt auf, Blau fliegt
W2 = KICK1 + REAKTION                          # Vater würfelt 6 (kurz)
REIN2 = W2 + VORLAUF + FLUG_KURZ + ZEIGEN      # Blau kommt aufs Brett
W3 = REIN2 + REIN + 1                          # Vater würfelt 3 (quer)
ZUG3 = W3 + VORLAUF + FLUG_LANG + ZEIGEN       # Blau zieht 3 Felder
KICK2 = ZUG3 + 3 * HUPF - LANDEN               # Blau setzt auf, Rot fliegt
W4 = KICK2 + REAKTION                          # Tochter würfelt 6 (kurz)
REIN4 = W4 + VORLAUF + FLUG_KURZ + ZEIGEN      # Rot kommt aufs Brett
W5 = REIN4 + REIN + 1                          # Tochter würfelt 2 (kurz)
ZUG5 = W5 + VORLAUF + FLUG_KURZ + ZEIGEN       # Rot zieht 2 Felder
ENDE = ZUG5 + 2 * HUPF                         # alles steht wie am Anfang
assert ENDE <= 252, ENDE

# Würfe: Beginn, wer ("v"/"k"), von, nach, Flugdauer, Augen
WUERFE = [(W1, "k", ORT_R, ORT_L, FLUG_LANG, 3), (W2, "v", ORT_L, ORT_L, FLUG_KURZ, 6),
          (W3, "v", ORT_L, ORT_R, FLUG_LANG, 3), (W4, "k", ORT_R, ORT_R, FLUG_KURZ, 6),
          (W5, "k", ORT_R, ORT_R, FLUG_KURZ, 2)]
AUGEN_0 = 2                                    # liegt am Anfang da (vom letzten Wurf der Runde)
TAUMELN = [0, 2, 0, 5, 0, 1, 0, 4, 0, 6, 0, 3]  # 0 = Würfel steht auf der Ecke
AUGEN = {1: [(2, 2)], 2: [(1, 1), (3, 3)], 3: [(1, 1), (2, 2), (3, 3)],
         4: [(1, 1), (3, 1), (1, 3), (3, 3)], 5: [(1, 1), (3, 1), (2, 2), (1, 3), (3, 3)],
         6: [(1, 1), (1, 2), (1, 3), (3, 1), (3, 2), (3, 3)]}

# ── Figuren ────────────────────────────────────────────────────────
# Vater (neun breit, Bürstenschnitt): h Haar und Bart, s Haut, a Auge, m Mund, p Pulli
VATER = ["..hhhhh..", "..hhhhh..", "..sasas..", "..sssss..", "..hhmhh..", ".ppppppp.", "ppppppppp"]
# Mutter (sieben breit): langes Haar bis auf die Schultern
MUTTER = [".hhhhh.", "hhhhhhh", "hsasash", "hsssssh", "hhsmshh", "hppppph", "ppppppp"]
# Tochter (neun breit, eine Zeile kleiner): Zöpfe stehen ab
KIND = ["...hhh...", "z.hhhhh.z", "z.sasas.z", "...sms...", "..ppppp..", ".ppppppp."]
KIND_JUBEL = ["...hhh...", "..hhhhh..", "..sasas..", "...sms...", ".ppppppp.", ".ppppppp."]
# Blickrichtung: Vater und Tochter schauen aufs Brett, die Mutter dem Würfel nach
VATER_BRETT = VATER[:2] + ["..ssasa.."] + VATER[3:]
KIND_BRETT = KIND[:2] + ["z.asass.z"] + KIND[3:]
MUTTER_L = MUTTER[:2] + ["hasassh"] + MUTTER[3:]
MUTTER_R = MUTTER[:2] + ["hssasah"] + MUTTER[3:]
KEGEL = [".k.", "ccc", "ccc"]
KEGEL_KOPF = ["ccc", "ccc", ".k."]            # überschlägt sich im Flug


def flugbahn(u, n, x0, y0, x1, y1, hoch, sprung=0):
    """Ort im Bild u von n: Bogen von (x0, y0) nach (x1, y1), `hoch` Zeilen über der Sehne;
    mit `sprung` setzt er nach zwei Dritteln auf und hüpft noch einmal."""
    s = (u + 1) / n
    x = x0 + (x1 - x0) * s
    a = 0.68 if sprung else 1.0
    if s <= a:
        q = s / a
        y = y0 + (y1 - y0) * q - hoch * 4 * q * (1 - q)
    else:
        q = (s - a) / (1 - a)
        y = y1 - sprung * 4 * q * (1 - q)
    return round(x), round(y)


def huepfen(t, von, nach):
    """Kegel zieht Feld für Feld von `von` nach `nach` (t Bilder seit Beginn)."""
    richtung = 1 if nach > von else -1
    n, u = divmod(t, HUPF)
    if n >= abs(nach - von):
        return feld_x(nach), Y_KEGEL
    dx, dy = HUPF_WEG[u]
    return feld_x(von + richtung * n) + richtung * dx, Y_KEGEL + dy


def kegel_ort(f, anfang, zug_ab, kick, haus, rein_ab, start, zieht_ab, ziel):
    """Linke Spalte, oberste Zeile und ob er sich überschlägt. Der Kegel steht auf `anfang`,
    zieht (zug_ab, falls nicht None) aufs Treff-Feld, wird bei `kick` hinausgeworfen, kommt bei
    `rein_ab` aufs Startfeld und zieht ab `zieht_ab` nach `ziel`."""
    if f < kick:
        if zug_ab is None or f < zug_ab:
            return feld_x(anfang), Y_KEGEL, False
        return (*huepfen(f - zug_ab, anfang, TREFF), False)
    if f < kick + RAUS:
        x, y = flugbahn(f - kick, RAUS, feld_x(TREFF), Y_KEGEL, haus, Y_KEGEL, 8)
        return x, y, (f - kick) // 2 % 2 == 0
    if f < rein_ab:
        return haus, Y_KEGEL, False
    if f < rein_ab + REIN:
        return (*flugbahn(f - rein_ab, REIN, haus, Y_KEGEL, feld_x(start), Y_KEGEL, 3), False)
    if f < zieht_ab:
        return feld_x(start), Y_KEGEL, False
    return (*huepfen(f - zieht_ab, start, ziel), False)


def ort_blau(f):
    return kegel_ort(f, TREFF, None, KICK1, HAUS_B, REIN2, START_B, ZUG3, TREFF)


def ort_rot(f):
    return kegel_ort(f, ROT_0, ZUG1, KICK2, HAUS_R, REIN4, START_R, ZUG5, ROT_0)


def wuerfel_lage(f):
    """Würfel im Bild f: Spalte, Zeile, Augen (0 = auf der Ecke) und der Wurfarm
    (wer, Zeile der Hand) oder None."""
    x, y, augen, arm = ORT_R, Y_WUERFEL, AUGEN_0, None
    for start, wer, von, nach, flug, zahl in WUERFE:
        t = f - start
        if t < 0:
            break
        if t < GREIFEN:                                              # Arm kommt
            arm = (wer, Y_WUERFEL - 3 + t * 2)
        elif t < GREIFEN + HEBEN:                                    # hebt den Würfel an
            y = Y_WUERFEL - 1 - 2 * (t - GREIFEN)
            arm = (wer, y - 1)
        elif t < VORLAUF:                                            # schüttelt
            y = Y_HAND + (-1, 1)[(t - GREIFEN - HEBEN) % 2]
            augen, arm = TAUMELN[t // 2 % len(TAUMELN)], (wer, y - 1)
        elif t < VORLAUF + flug:                                     # fliegt und kullert
            u = t - VORLAUF
            x, y = flugbahn(u, flug, von, Y_HAND, nach, Y_WUERFEL, 4, 2)
            augen = zahl if u >= flug - 2 else TAUMELN[t // 2 % len(TAUMELN)]
            arm = (wer, Y_HAND - 1) if u < 2 else None
        else:
            x, y, augen, arm = nach, Y_WUERFEL, zahl, None
    return x, y, augen, arm


def wuerfel(bild, x, y, augen):
    if augen == 0:                                                   # auf der Ecke
        for dy, breit in enumerate((1, 3, 5, 3, 1)):
            bild.rechteck(x + 2 - breit // 2, y + dy, breit, 1, WUERFEL)
        return
    bild.rechteck(x, y, 5, 5, WUERFEL)
    for px, py in AUGEN[augen]:
        bild.setze(x + px, y + py, PUNKT)


def stimmung(f, wer):
    """'jubel', 'maulen' oder None für Vater ("v") oder Tochter ("k")."""
    for kick, sieger in ((KICK1, "k"), (KICK2, "v")):
        if kick <= f < kick + REAKTION + 6 and sieger == wer:
            return "jubel"
        if kick + 3 <= f < kick + REAKTION - 2 and sieger != wer:
            return "maulen"
    return None


def person(bild, x0, y0, zeilen, farben, bis=Y_KANTE):
    """Zeichnet die Figur; der Rumpf reicht immer bis zur Tischkante."""
    bild.figur(x0, y0, zeilen, farben)
    for y in range(y0 + len(zeilen), bis):
        bild.figur(x0, y, zeilen[-1:], farben)


def arme_hoch(bild, x0, y_hand, y_schulter, farbe):
    """Beide Arme senkrecht nach oben (Spalten x0 und x0 + 8)."""
    for x in (x0, x0 + 8):
        bild.rechteck(x, y_hand + 1, 1, y_schulter - y_hand, farbe)
        bild.setze(x, y_hand, HAUT)


def dampf(bild, x0, f):
    """Zornwölkchen links und rechts vom Kopf (Kopf fünf breit ab x0), steigen auf."""
    stufe = f // 2 % 4
    if stufe < 3:
        bild.setze(x0 - 1 - stufe, 2 - stufe, DAMPF)
        bild.setze(x0 + 5 + stufe, 2 - stufe, DAMPF)


def bilder():
    liste = []
    for f in range(255):
        bild = Bild(WAND)
        wx, wy, augen, arm = wuerfel_lage(f)
        lacht = any(k <= f < k + REAKTION - 6 for k in (KICK1, KICK2))

        # Vater
        s = stimmung(f, "v")
        farben = {"h": HAAR_V, "s": HAUT, "a": AUGE, "m": HAAR_V, "p": BLAU}
        haende = [X_V, X_V + 8]
        if s == "jubel":
            tief = f // 3 % 2                                        # wippt auf dem Stuhl
            person(bild, X_V, tief, VATER, {**farben, "m": MUND})
            arme_hoch(bild, X_V, tief, 5 + tief, BLAU)
            haende = []
        elif s == "maulen":
            person(bild, X_V + (0, 1, 0, -1)[f // 2 % 4], 0, VATER[:5], {**farben, "s": ZORN})
            bild.figur(X_V, 5, VATER[5:], farben)
            dampf(bild, X_V + 2, f)
        else:
            person(bild, X_V, 0, VATER_BRETT, farben)
        if arm and arm[0] == "v":
            haende = haende[:1]

        # Mutter
        farben = {"h": HAAR_M, "s": HAUT, "a": AUGE, "m": HAUT, "p": GRUEN}
        klatscht = []
        if lacht:
            person(bild, X_M, f // 3 % 2, MUTTER, {**farben, "m": MUND})
            klatscht = [X_M + 3] if f // 2 % 2 else [X_M + 2, X_M + 4]  # Hände vor der Brust
        else:
            person(bild, X_M, 0, MUTTER_L if wx < 24 else MUTTER_R if wx > 35 else MUTTER, farben)

        # Tochter
        s = stimmung(f, "k")
        farben = {"h": HAAR_K, "z": HAAR_K, "s": HAUT, "a": AUGE, "m": HAUT, "p": ROT}
        haende_k = [X_K + 1, X_K + 7]
        if s == "jubel":
            hoch = f // 3 % 2
            person(bild, X_K, 1 - hoch, KIND_JUBEL, {**farben, "m": MUND})
            arme_hoch(bild, X_K, 1 - hoch, 5 - hoch, ROT)
            haende_k = []
        elif s == "maulen":
            person(bild, X_K + (0, 1, 0, -1)[f // 2 % 4], 2, KIND[:4], {**farben, "s": ZORN})
            bild.figur(X_K, 6, KIND[5:], farben)
            dampf(bild, X_K + 2, f + 1)
        else:
            person(bild, X_K, 1, KIND_BRETT, farben)
        if arm and arm[0] == "k":
            haende_k = haende_k[1:]

        # Tisch und Brett
        bild.rechteck(0, Y_KANTE, 64, 1, KANTE)
        bild.rechteck(0, Y_KANTE + 1, 64, 16 - Y_KANTE - 1, TISCH)
        bild.rechteck(BRETT_X, Y_BRETT, BRETT_B, 3, BRETT)
        for k in range(FELDER):
            bild.setze(feld_x(k) + 1, Y_FELD, BLAU if k == START_B else ROT if k == START_R else FELD)
        for x in haende + haende_k:                                  # Hände liegen auf der Tischkante
            bild.setze(x, Y_KANTE, HAUT)
        for x in klatscht:
            bild.setze(x, Y_KANTE - 1, HAUT)

        # Kegel
        for ort, hell, farbe in ((ort_blau, BLAU_HELL, BLAU), (ort_rot, ROT_HELL, ROT)):
            x, y, kopf = ort(f)
            bild.figur(x, y, KEGEL_KOPF if kopf else KEGEL, {"k": hell, "c": farbe})
        for kick in (KICK1, KICK2):                                  # Funken beim Rauswurf
            if 0 <= f - kick < 3:
                d = f - kick + 1
                for dx, dy in ((-1 - d, -1), (3 + d, -1), (1, -1 - d)):
                    bild.setze(feld_x(TREFF) + dx, Y_KEGEL + dy, FUNKE)

        # Würfel und Wurfarm
        if arm:
            wer, y_hand = arm
            ax, farbe = (ARM_V, BLAU) if wer == "v" else (ARM_K, ROT)
            bild.rechteck(ax, Y_KANTE, 2, max(0, y_hand - Y_KANTE), farbe)
            bild.rechteck(ax, y_hand, 2, 1, HAUT)
        wuerfel(bild, wx, wy, augen)
        liste.append(bild)
    return liste
