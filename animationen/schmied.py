"""Schmied am Mittelaltermarkt: Abends unter dem Vordach eines Marktstands (Tannengirlande mit einem
Lämpchen) steht links die gemauerte Esse mit Rauchabzug. Der Schmied (rotes Kopftuch, sehr dunkle
Lederschürze, kräftige nackte Arme) hält mit der Zange eine dunkelrot glühende Stange in die Kohlen
und pumpt mit dem Blasebalg – mit jedem Stoß wird die Glut heller, Funken stieben, das Eisen glüht
rot, orange, gelb. Er zieht es heraus, dreht sich zum Amboss, nimmt den Hammer und schlägt im Takt
(bei jedem Schlag sprühen ein paar Funken in Bögen), dann biegt er es mit vier Schlägen zum Hufeisen
und hält es rotglühend hoch. Am Wassereimer taucht er es ein – es brodelt, eine Dampfwolke zischt
auf, das Eisen ist grau. Er zeigt das fertige Hufeisen, das Kind unter den Zuschauern läuft herbei,
bekommt es geschenkt, trägt es stolz über dem Kopf zurück und hüpft vor Freude, bevor es das
Hufeisen einsteckt. Der Schmied geht zurück zur Esse, deren Glut inzwischen wieder ruhig glimmt, und
zieht die nächste Stange aus der Glut. Das Kind hält sich beim Hämmern die Ohren zu, beim glühenden
Hufeisen staunen Kind und Mutter (rote Kapuze), beim Dampf reißt das Kind die Arme hoch, die Mutter
klatscht. Die Runde geht ohne Sprung in sich über – 255 Bilder.

Sparsam gezeichnet (29.11.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum ein dunkler Hintergrund, Dach, Girlande und Boden als
durchgehende Zeilen, nur ein Lämpchen, Esse, Amboss und Eimer aus gleichen Nachbarspalten, die Glut
nur in vier deutlichen Stufen, je Hammerschlag höchstens drei Funken, wenige Dampfballen und nur zwei
Zuschauer, die Mutter einfarbig rot und halb hinter dem Kind (jede eigene Spalte kostet in jedem
Bild). Leder und Holz bleiben sehr dunkel (Braun leuchtet auf den LEDs sonst orange), Glut, Eisen
und Funken dürfen kräftig gelb und orange sein.
"""
from basis import GELB, GOLD, HAUT, NACHTBLAU, ORANGE, ROT, WEISS, Bild

NAME = "schmied"
TITEL = "Der Hufschmied"
MODELL = "Opus 5.5 hoch"

RUNDE = 255

# ── Farben ─────────────────────────────────────────────────────────
DACH = (70, 12, 12)                            # Vordach des Marktstands (große Fläche, gedämpft)
GIRLANDE = (0, 80, 28)
LICHTER = [40]                                 # Lämpchen an der Girlande
BODEN = (70, 74, 105)                          # festgetretener Schnee, eine Zeile
STEIN = (62, 64, 80)                           # Esse und Rauchfang
STEIN_HELL = (120, 122, 140)
KERN = (255, 245, 170)                         # hellste Glut
GLUT_ROT = (235, 45, 0)
DUNKELGLUT = (140, 12, 0)
EISEN = (110, 112, 130)                        # kaltes Eisen
ZANGE = (150, 150, 175)
HAMMERKOPF = (175, 175, 195)
HOLZ = (66, 38, 9)                             # Stiele, Bretter, Kanten (sehr dunkel)
LEDER = (33, 11, 0)                            # Blasebalg
DAUBE = (49, 19, 0)                            # Eimer
WASSER = (0, 40, 125)
AMBOSS = (85, 85, 102)
AMBOSS_HELL = (150, 150, 170)
DAMPF = [WEISS, (160, 165, 185), (85, 90, 112)]                      # frisch, mittel, verweht
SCHUERZE = (45, 16, 0)
HOSE = (60, 60, 78)
TUCH = (170, 0, 20)
AUGE = (50, 25, 10)
MUND = (90, 20, 20)

# Glut in vier Stufen: (obere Brocken, Glutbett, Mitte des Glutbetts)
GLUT = [(DUNKELGLUT, GLUT_ROT, GLUT_ROT), (GLUT_ROT, ORANGE, ORANGE),
        (ORANGE, GELB, GELB), (GELB, GELB, KERN)]

# ── Orte ───────────────────────────────────────────────────────────
ESSE_X = 14                                    # Schmied an der Esse (linke Spalte)
AMBOSS_X = 16                                  # … am Amboss
EIMER_X = 22                                   # … am Eimer
REICH_X = 25                                   # … wenn er dem Kind das Hufeisen reicht
X_AMBOSS, Y_AMBOSS = 22, 11                    # Amboss: Spalten 22–28, Oberkante Zeile 11
X_EIMER = 30                                   # Eimer: Spalten 30–34, Wasser in Zeile 11

# Schmied (Blick nach rechts), Spalten 0–4, Zeilen 4–14: t Kopftuch, h Haut, a Auge, w Hemd,
# s Schürze, b Hose. Die Arme (oben an den Schultern) zeichnet jede Haltung selbst.
SCHMIED = [".ttt.", ".hha.", ".hhh.", "hsssh", ".sss.", ".sss.", ".sss.", ".sss.", ".sss."]
BEINE = [[".bbb.", ".b.b."], [".bb..", ".b.b."], ["..bb.", ".b.b."]]  # stehen, Schritt, Schritt
S_FARBEN = {"t": TUCH, "h": HAUT, "a": AUGE, "s": SCHUERZE, "b": HOSE}
S_Y = 4

# Eisenformen, unterste Zeile zuletzt: Stange, gestreckt, angebogen, Hufeisen
STANGE, LANG = ["XXXX"], ["XXXXX"]
BOGEN, HUFEISEN = ["X..X", ".XX."], ["X..X", "X..X", ".XX."]

# Zeitplan der Runde
PUMPEN = [5, 15, 25, 35]                       # Blasebalg gedrückt ab diesen Bildern (je 5 Bilder)
T_RAUS, T_DREHT, T_GEHT, T_HAMMER = 45, 48, 50, 57
TAKT = 8                                       # ein Hammerschlag: hoch, Mitte, Schlag, Mitte, hoch
T_BIEGEN, T_ZEIGT, T_ZUM_EIMER, T_TAUCHT = 121, 153, 163, 173
T_IM_WASSER, T_HEBT, T_GRAU, T_ZUM_KIND = 178, 191, 197, 207
T_REICHT, T_GENOMMEN, T_ZURUECK, T_ESSE = 213, 216, 219, 241

# Zuschauer (Blick nach links): Kind und Mutter
KIND_X, KIND_VORN, FRAU_X = 46, 39, 48               # die Mutter steht hinter dem Kind
KIND = ["..w", "mmm", "ahh", "hhh", "jjj", "jjj", "bbb"]                                # Zeilen 7–13
KIND_BEINE = [["b.b"], [".b."]]
K_FARBEN = {"w": WEISS, "m": (0, 150, 255), "h": HAUT, "a": AUGE, "j": GOLD, "b": (0, 40, 170)}
K_Y = 7
FRAU = [".rr", "rrr", "ahr", "hhr", "rrr", "rrr", "rrr", "rrr", "rrr", "rrr", "rrr", "rrr"]  # Zeilen 3–14
F_FARBEN = {"r": ROT, "h": HAUT, "a": AUGE, "b": HOSE}
T_KIND_LOS, T_KIND_DA = T_ZUM_KIND, T_REICHT                        # Kind läuft zum Schmied
T_KIND_ZURUECK, T_KIND_HEIM, T_EINGESTECKT = 219, 232, 246          # … zurück, steckt es ein


def _sanft(a):
    a = max(0.0, min(1.0, a))
    return a * a * (3 - 2 * a)


def _gehen(f, von, bis, a, b):
    """Gang von Spalte von nach bis zwischen den Bildern a und b; liefert Spalte und Schrittbild."""
    x = round(von + (bis - von) * _sanft((f - a + 1) / (b - a)))
    return x, (1 + (f // 2) % 2) if a <= f < b - 1 else 0


# ── Esse und Blasebalg ─────────────────────────────────────────────
def _glutstufe(f):
    """Mit jedem Stoß des Blasebalgs eine Stufe heller, danach langsam wieder ruhig."""
    if f < T_RAUS:
        return min(3, sum(1 for p in PUMPEN if f >= p))
    return 3 if f < 62 else (2 if f < 88 else (1 if f < 125 else 0))


def _esse(bild, f):
    bild.rechteck(3, 0, 3, 4, STEIN)                                # Rauchabzug durchs Dach
    bild.rechteck(0, 9, 8, 1, STEIN_HELL)                           # Esse mit heller Oberkante
    bild.rechteck(0, 10, 8, 5, STEIN)
    stufe = _glutstufe(f)
    oben, bett, mitte = GLUT[stufe]
    bild.rechteck(1, 8, 7, 1, bett)                                 # Glutbett, die Mitte heller
    bild.rechteck(3, 8, 3, 1, mitte)
    bild.rechteck(2, 7, 5, 1, oben)                                 # Kohlen obenauf
    if stufe >= 2:                                                  # Flämmchen über der hellen Glut
        bild.setze(4 + (1 if (f // 4) % 3 == 1 else 0), 6, ORANGE)
    for p in PUMPEN:                                                # jeder Stoß wirbelt zwei Funken auf
        for k, (x0, drift) in enumerate([(3, 0.3), (5, -0.2)]):
            t = f - p - k * 2
            if 0 <= t < 5:
                bild.setze(x0 + drift * t, 6 - t, GELB if t < 3 else ORANGE)


def _blasebalg(bild, f):
    """Liegt rechts neben der Esse, der Griff steht in Spalte 13; liefert, wo die Hand greift."""
    deckel = 12 if any(p <= f < p + 5 for p in PUMPEN) else 11
    bild.rechteck(9, 14, 4, 1, HOLZ)                                # Bodenbrett
    bild.rechteck(9, deckel + 1, 4, 13 - deckel, LEDER)             # Leder dazwischen
    bild.rechteck(9, deckel, 5, 1, HOLZ)                            # Deckel mit Griff
    return 13, deckel - 1


# ── Amboss und Eimer ───────────────────────────────────────────────────
def _amboss(bild, hammer_liegt):
    x, y = X_AMBOSS, Y_AMBOSS
    bild.rechteck(x, y, 7, 1, AMBOSS_HELL)                          # Bahn
    bild.rechteck(x + 2, y + 1, 3, 3, AMBOSS)                       # Fuß
    if hammer_liegt:                                                # Hammer liegt auf der Bahn
        bild.rechteck(x + 3, y - 1, 3, 1, HOLZ)
        bild.setze(x + 6, y - 1, HAMMERKOPF)


def _eimer(bild, f):
    x = X_EIMER
    bild.rechteck(x, 11, 5, 1, WASSER)
    bild.rechteck(x, 12, 5, 3, DAUBE)
    if T_IM_WASSER - 2 <= f < T_HEBT + 2:                           # das Wasser zischt und blubbert
        bild.setze(x + 1 + (f % 3), 11, WEISS)


# ── Eisen und Werkzeug ─────────────────────────────────────────────
def _eisen(bild, x, y, form, farbe, links=False):
    """Eisen mit der unteren Zeile in y; nach rechts ab Spalte x (links=True: endet in Spalte x)."""
    if links:
        x = x - len(form[0]) + 1
    bild.figur(x, y - len(form) + 1, form, {"X": farbe})


def _farbe_eisen(f):
    """In der Glut dunkelrot, rot, orange, gelb; beim Schmieden kühlt es ab, im Wasser wird es grau.
    Die nächste Stange liegt schon in der Glut, wenn der Schmied zurückkommt."""
    if f >= T_ESSE:
        return DUNKELGLUT
    if f >= T_IM_WASSER + 2:
        return EISEN
    if f < 16:
        return DUNKELGLUT
    if f < 26:
        return GLUT_ROT
    if f < 36:
        return ORANGE
    if f < 89:
        return GELB
    if f < 137:
        return ORANGE
    return GLUT_ROT if f < 170 else DUNKELGLUT


def _hammer(bild, hand, kopf):
    """Stiel von der Hand zum Kopf, der Kopf zwei Felder groß; die Hand obenauf."""
    (hx, hy), (k1, k2) = hand, kopf
    bild.linie(hx, hy, k1[0], k1[1], HOLZ)
    bild.setze(*k1, HAMMERKOPF)
    bild.setze(*k2, HAMMERKOPF)
    bild.setze(hx, hy, HAUT)


def _haut(bild, punkte):
    for x, y in punkte:
        bild.setze(x, y, HAUT)


def _zange(bild, hand, ende):
    bild.setze(*hand, HAUT)
    bild.linie(hand[0] + (1 if ende[0] > hand[0] else -1), hand[1], ende[0], ende[1], ZANGE)


# ── Schmied ────────────────────────────────────────────────────────
def _figur(bild, x0, rechts, schritt=0):
    bild.figur(x0, S_Y, SCHMIED + BEINE[schritt], S_FARBEN, spiegeln=not rechts)


def _schlag(t):
    """Hammer und Arm im Takt: 0 hoch, 1 Mitte, 2 Schlag."""
    return [0, 0, 1, 2, 2, 1, 0, 0][t % TAKT]


def _am_amboss(bild, f, form, farbe):
    x0 = AMBOSS_X
    _figur(bild, x0, True)
    _haut(bild, [(x0 + 4, 8)])                                      # Zangenarm
    _zange(bild, (x0 + 5, 9), (x0 + 7, 10))
    _eisen(bild, x0 + 8, 10, form, farbe)
    stufe = _schlag(f - T_HAMMER)
    if stufe == 0:                                                  # weit ausgeholt
        _haut(bild, [(x0 + 4, 6), (x0 + 4, 5)])
        _hammer(bild, (x0 + 4, 4), ((x0 + 4, 2), (x0 + 5, 2)))
    elif stufe == 1:
        _haut(bild, [(x0 + 5, 6)])
        _hammer(bild, (x0 + 6, 5), ((x0 + 8, 4), (x0 + 8, 5)))
    else:                                                           # Schlag aufs Eisen
        _haut(bild, [(x0 + 5, 8)])
        _hammer(bild, (x0 + 6, 8), ((x0 + 9, 8), (x0 + 9, 9)))


def _funken(bild, f):
    """Bei jedem Schlag ein paar Funken in Bögen (wenige, damit es ruhig bleibt)."""
    for n in range((T_ZEIGT - T_HAMMER) // TAKT):
        hit = T_HAMMER + n * TAKT + 3
        t = f - hit
        if not 0 <= t < 7:
            continue
        for k in range(3 if hit < T_BIEGEN else 2):
            vx = [1.3, -0.9, 0.6][(k + n) % 3] * (1 if (n + k) % 2 == 0 else 1.2)
            vy = [1.4, 1.1, 1.7][(k + 2 * n) % 3]
            y = 9 - vy * t + 0.32 * t * t
            if y < 11:
                bild.setze(AMBOSS_X + 9 + vx * t, y, GELB if t < 3 else ORANGE)


def _schmied(bild, f):
    """Zeichnet den Schmied mit Zange, Hammer und Eisen; liefert, ob der Hammer auf dem Amboss liegt."""
    farbe = _farbe_eisen(f)
    gx, gy = _blasebalg(bild, f)
    if f < T_RAUS or f >= T_ESSE:                                   # an der Esse: Eisen in der Glut, pumpen
        x0 = ESSE_X
        _figur(bild, x0, False)
        t = 99 if f < T_RAUS else f - T_ESSE
        if t < 4:                                                   # stochert nach der nächsten Stange,
            _zange(bild, (x0 - 1, 9), (9, 8))                       # die schon in der Glut liegt
        else:                                                       # … und zieht sie obenauf
            sy = 8 if t < 7 else 7
            _zange(bild, (x0 - 1, 9 if t < 7 else 8), (9, sy))
            _eisen(bild, 8, sy, STANGE, farbe, links=True)
        _haut(bild, [(x0, 8), (x0, 9), (gx, gy)])                   # zweite Hand am Griff des Blasebalgs
        return True
    if f < T_DREHT:                                                 # zieht das Eisen heraus …
        x0 = ESSE_X
        _figur(bild, x0, False)
        _haut(bild, [(x0, 8), (x0, 9)])
        _zange(bild, (x0 - 1, 8), (10, 8))
        _eisen(bild, 9 + f - T_RAUS + 1, 8, STANGE, farbe, links=True)
        return True
    if f < T_HAMMER:                                                # … dreht sich und trägt es zum Amboss
        x0, s = _gehen(f, ESSE_X, AMBOSS_X, T_GEHT, T_HAMMER) if f >= T_GEHT else (ESSE_X, 0)
        _figur(bild, x0, True, s)
        _haut(bild, [(x0 + 4, 8), (x0, 8), (x0, 9)])
        _zange(bild, (x0 + 5, 9), (x0 + 7, 9))
        _eisen(bild, x0 + 8, 9, STANGE, farbe)
        return True
    if f < T_ZEIGT:                                                 # hämmert, dann biegt er das Hufeisen
        n = (f - T_HAMMER) // TAKT                                  # der wievielte Schlag
        da = (f - T_HAMMER) % TAKT >= 3                             # dieser Schlag hat schon getroffen
        if f < T_BIEGEN:
            form = STANGE if n + da < 4 else LANG
        else:
            m = n - (T_BIEGEN - T_HAMMER) // TAKT + da
            form = LANG if m < 1 else (BOGEN if m < 3 else HUFEISEN)
        _am_amboss(bild, f, form, farbe)
        return False
    if f < T_ZUM_KIND:
        if f < T_ZUM_EIMER:                                         # hält das glühende Hufeisen hoch
            x0, s, hand, y = AMBOSS_X, 0, (AMBOSS_X + 5, 6), 5
        elif f < T_TAUCHT:                                          # trägt es zum Eimer
            x0, s = _gehen(f, AMBOSS_X, EIMER_X, T_ZUM_EIMER, T_TAUCHT)
            hand, y = (x0 + 5, 8), 8
        else:                                                       # taucht es ins Wasser und hebt es wieder
            x0, s = EIMER_X, 0
            if f < T_IM_WASSER:
                y = 8 + min(4, f - T_TAUCHT)
            elif f < T_HEBT:
                y = 13
            else:
                y = max(8, 13 - (f - T_HEBT + 1))
            hand = (x0 + 5, 8 if y < 11 else 9)
            if f >= T_GRAU and (f - T_GRAU) // 3 % 2 == 0:          # zeigt es stolz: kurz höher
                y, hand = 7, (x0 + 5, 7)
        _figur(bild, x0, True, s)
        _haut(bild, [(x0 + 4, 7), (x0 + 4, 8), (x0, 8), (x0, 9)])
        _zange(bild, hand, (hand[0] + 2, min(y, hand[1] + 2)))
        _eisen(bild, hand[0] + 3, y, HUFEISEN, farbe)
        return True
    if f < T_ZURUECK:                                               # reicht es dem Kind
        x0, s = _gehen(f, EIMER_X, REICH_X, T_ZUM_KIND, T_REICHT)
        _figur(bild, x0, True, s)
        _haut(bild, [(x0 + 4, 7), (x0 + 4, 8), (x0, 8), (x0, 9)])
        _zange(bild, (x0 + 5, 9), (x0 + 9, 9))
        if f < T_GENOMMEN:
            _eisen(bild, x0 + 10, 9, HUFEISEN, farbe)
        return True
    x0, s = _gehen(f, REICH_X, ESSE_X, T_ZURUECK, T_ESSE)           # zurück zur Esse
    _figur(bild, x0, False, s)
    _haut(bild, [(x0, 8), (x0 + 4, 8), (x0 + 4, 9)])
    _zange(bild, (x0 - 1, 9), (x0 - 3, 9))
    return True


# ── Dampf ──────────────────────────────────────────────────────────
DAMPFBALLEN = [(T_TAUCHT + 3, 31, 0.15), (T_TAUCHT + 5, 33, 0.35), (T_TAUCHT + 8, 32, 0.25),
               (T_TAUCHT + 11, 31, 0.4), (T_TAUCHT + 14, 33, 0.3)]


def _dampf(bild, f):
    for start, x0, drift in DAMPFBALLEN:
        t = f - start
        if not 0 <= t < 16:
            continue
        x, y = round(x0 + drift * t), round(9 - 0.55 * t)
        farbe = DAMPF[0 if t < 5 else (1 if t < 11 else 2)]
        if t < 3:
            bild.setze(x, y, farbe)
        else:                                                       # ein kleines Wölkchen (Kreuz)
            bild.rechteck(x - 1, y, 3, 1, farbe)
            bild.rechteck(x, y - 1, 1, 3, farbe)


# ── Zuschauer ──────────────────────────────────────────────────────
def _kind(bild, f, staunen, haemmern):
    if T_KIND_LOS <= f < T_KIND_DA:
        x, s = _gehen(f, KIND_X, KIND_VORN, T_KIND_LOS, T_KIND_DA)
    elif T_KIND_DA <= f < T_KIND_ZURUECK:
        x, s = KIND_VORN, 0
    elif T_KIND_ZURUECK <= f < T_KIND_HEIM:
        x, s = _gehen(f, KIND_VORN, KIND_X, T_KIND_ZURUECK, T_KIND_HEIM)
    else:
        x, s = KIND_X, 0
    hoch = T_GENOMMEN <= f < T_KIND_HEIM and x < KIND_X - 2         # trägt das Hufeisen über dem Kopf,
    vorn = T_GENOMMEN <= f < T_EINGESTECKT and not hoch             # … bei der Mutter vor der Brust
    y = K_Y - (1 if vorn and f >= T_KIND_HEIM and (f // 3) % 2 else 0)  # und hüpft vor Freude
    zurueck = s > 0 and f >= T_KIND_ZURUECK                         # auf dem Rückweg Blick nach rechts
    bild.figur(x, y, KIND + KIND_BEINE[1 if s == 1 else 0], K_FARBEN, spiegeln=zurueck)
    if staunen or haemmern:
        bild.setze(x, y + 3, MUND)
    if vorn:
        _eisen(bild, x - 1, y + 5, HUFEISEN, EISEN)
        bild.setze(x - 1, y + 5, HAUT)
    elif haemmern:                                                  # hält sich die Ohren zu
        bild.setze(x - 1, y + 2, HAUT)
        bild.setze(x + 3, y + 2, HAUT)
    elif T_IM_WASSER <= f < T_GRAU or hoch:                         # reißt die Arme hoch
        for dx in (-1, 3):
            bild.setze(x + dx, y, HAUT)
            bild.setze(x + dx, y + 1, K_FARBEN["j"])
        if hoch:
            _eisen(bild, x, y - 1, HUFEISEN, EISEN)
    elif T_REICHT <= f < T_GENOMMEN:                                # greift nach dem Hufeisen
        bild.setze(x - 1, y + 2, HAUT)


def _zuschauer(bild, f):
    staunen = T_ZEIGT <= f < T_ZUM_EIMER + 4 or T_IM_WASSER <= f < T_GRAU
    haemmern = T_HAMMER <= f < T_ZEIGT
    bild.figur(FRAU_X, 3, FRAU, F_FARBEN)                            # Mutter hinter dem Kind
    if staunen or (haemmern and (f - T_HAMMER) % TAKT in (3, 4, 5)):
        bild.setze(FRAU_X, 6, MUND)
    if staunen:
        bild.setze(FRAU_X - 1, 6, HAUT)                             # Hand vor den Mund
    elif T_GRAU <= f < T_KIND_HEIM:                                 # klatscht
        bild.setze(FRAU_X - 1, 5 + (f // 2) % 2, HAUT)
    _kind(bild, f, staunen, haemmern)


def bilder():
    liste = []
    for f in range(RUNDE):
        bild = Bild(NACHTBLAU)
        bild.rechteck(0, 0, 64, 1, DACH)
        bild.rechteck(0, 1, 64, 1, GIRLANDE)
        for x in LICHTER:
            bild.setze(x, 1, GOLD)
        bild.rechteck(0, 15, 64, 1, BODEN)
        _esse(bild, f)
        hammer_liegt = _schmied(bild, f)
        _amboss(bild, hammer_liegt)
        _eimer(bild, f)
        _dampf(bild, f)
        _funken(bild, f)
        _zuschauer(bild, f)
        liste.append(bild)
    return liste
