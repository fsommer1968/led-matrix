"""Uhrmacher: Nahaufnahme an der Werkbank. Links groß das Gesicht des Uhrmachers im Profil, so nah,
dass der Hinterkopf am Rand angeschnitten ist: graues Haar, die Lupe im Auge (Messingrand, blaues
Glas), weiße Braue und Schnauzbart, blauer Kittel. Von rechts gleitet das leere Werk heran (Steg
mit Pendelhaken und Glöckchen, drei Zapfen). Mit der Pinzette holt er ein goldenes Zahnrad nach
dem anderen unter der Bank herauf und setzt es auf seinen Zapfen: ein großes, ein kleines Ritzel,
noch ein großes. Ein Stups ans große Rad – die Räder greifen ineinander und drehen sich, erst
schnell, dann langsamer. Dann hängt er das Pendel ein und gibt ihm einen Stups; es schwingt los,
die Räder rücken im Takt weiter, das Glöckchen schlägt dreimal (Schallringe laufen nach außen), und
er lächelt (Braue hoch, Mundwinkel hoch). Zum Schluss gleitet das laufende Werk nach rechts
hinaus; die Bank ist leer wie am Anfang – 255 Bilder, die Runde schließt ohne Sprung.

Abgrenzung zu kuckucksuhr.py (fertige Uhr an der Stubenwand), uhrentraeger.py (Wanderer mit Kraxe
am Berg) und holzschnitzer.py (ganze Figur an der Bank, schnitzt einen Kuckuck): hier ganz nah am
Werk, ein großes Gesicht im Profil, Messingräder und Pendel.

Sparsam gezeichnet (29.11.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum schwarzer Grund ohne Platine, ein Gesicht aus
paarweise gleichen Spalten, Räder mit einfachen Speichen in nur zwei spiegelgleichen Stellungen,
zwei gleiche große Räder auf gleicher Höhe (ihre Spalten wiederholen sich), ein Unterarm, der
meist waagerecht liegt, eine Bank in einer Farbe, Holz sehr dunkel (Braun leuchtet sonst orange).
"""
import math

from basis import GELB, HAUT, Bild, dimmen

NAME = "uhrmacher"
TITEL = "Der Uhrmacher"
MODELL = "Opus 5.5 hoch"

RUNDE = 255

# ── Farben ─────────────────────────────────────────────────────────
BANK = (49, 19, 0)                             # Werkbank (wie HELLBRAUN)
STEGFARBE = (90, 90, 105)
ZAPFEN = (120, 120, 135)
MESSING = (255, 175, 0)                        # Räder und Pendel, kräftig gold
NABE = (150, 70, 0)
GLOCKE = GELB
SCHALL = (230, 230, 160)
HAAR = (150, 150, 165)
BRAUE = (215, 215, 225)
BART = (215, 215, 225)
MUND = (150, 0, 20)
LUPE = (75, 75, 90)
RAND = MESSING
GLAS = (0, 170, 230)
KITTEL = (0, 50, 170)
PINZETTE = (170, 175, 190)

# ── Lage ───────────────────────────────────────────────────────────
BANK_Y = 14
STEG = (22, 1, 38)                             # Steg oben: x, y, Länge; trägt Pendel und Glocke
# Räder: Mitte x, y, Radius, Zähne, Speichen, Winkel der beiden Stellungen. Beide Stellungen sind
# spiegelgleich, und die beiden großen Räder gleichen sich Spalte für Spalte – das spart Speicher.
RAEDER = [(25, 8, 4, 8, 4, (0, 45)), (32, 8, 2, 4, 2, (45, 135)), (39, 8, 4, 8, 4, (0, 45))]
HAKEN = (50, 3)                                # hier hängt das Pendel
STANGE = 7                                     # Länge bis zur Linsenmitte
GLOCKE_X, GLOCKE_Y = 57, 3                     # Mitte oben der Glocke
WEG = 46                                       # so weit liegt das Werk außerhalb (rechts)

ELLBOGEN = (12, 13)
RUHE = (17, 13)                                # Hand liegt auf der Bank, Pinzette zeigt nach rechts
UNTEN = 20                                     # so tief unter der Bank liegen die Teile (Spitze)

# ── Zeitplan ───────────────────────────────────────────────────────
HEREIN = 14                                    # das leere Werk gleitet herein
SETZEN = [18, 52, 86]                          # je Rad: Beginn (34 Bilder)
DREHEN = 128                                   # Stups ans große Rad, die Räder drehen sich
PROBELAUF = [0, 2, 4, 6, 9, 12, 16, 21]        # Schritte nach dem Stups ans Rad
PENDEL = 150                                   # Pendel holen und einhängen (34 Bilder)
STUPS = 192                                    # Stups ans Pendel
SCHWINGE = 20                                  # Bilder je ganzer Schwingung
SCHLAEGE = [207, 217, 227]                     # Glöckchen, je Schlag eine halbe Schwingung
LAECHELN = (210, 250)
HINAUS = 236                                   # das Werk gleitet nach rechts hinaus

# Gesicht im Profil (Blick nach rechts), Spalten paarweise gleich: g Haar, h Haut (Ohr in den
# Spalten 2–3), b Braue, l Lupe, r Rand, s Glas, m Schnauzbart, e Mund, k Kittel
GESICHT = ["gggggggg......",
           "gggggggggg....",
           "gggghhhhhhhh..",
           "gggghhhhhhhh..",
           "gggghhhhbbbb..",
           "gggghhhhllllrr",
           "gghhhhhhllllss",
           "gghhhhhhllllrr",
           "gghhhhhhhhhh..",
           "gggghhhhhhhhhh",
           "gggghhhhmmmmhh",
           "gggghhhhhhee..",
           "gggghhhhhhhh..",
           "gggghhhhhh....",
           "kkkkkkkkkkkk..",
           "kkkkkkkkkkkk.."]
FARBEN = {"g": HAAR, "h": HAUT, "b": BRAUE, "l": LUPE, "r": RAND, "s": GLAS, "m": BART, "e": MUND,
          "k": KITTEL}


def _sanft(a):
    a = max(0.0, min(1.0, a))
    return a * a * (3 - 2 * a)


def _weg(p, q, a):
    a = _sanft(a)
    return (round(p[0] + (q[0] - p[0]) * a), round(p[1] + (q[1] - p[1]) * a))


def _versatz(f):
    """Wie weit das Werk nach rechts verschoben ist: herein am Anfang (bremst), hinaus am Ende
    (beschleunigt); im letzten Bild ist es ganz draußen, im ersten schaut der Steg schon herein."""
    if f < HEREIN:
        return round(WEG * (1 - (f + 1) / (HEREIN + 1)) ** 2)
    if f >= HINAUS:
        return round(WEG * ((f - HINAUS + 1) / (RUNDE - HINAUS)) ** 2)
    return 0


def _rad(bild, cx, cy, r, zaehne, speichen, winkel):
    """Zahnrad: Kranz, Zähne außen, Speichen zur Nabe; winkel in Grad."""
    for y in range(cy - r - 1, cy + r + 2):
        for x in range(cx - r - 1, cx + r + 2):
            if r - 0.6 <= math.hypot(x - cx, y - cy) <= r + 0.4:
                bild.setze(x, y, MESSING)
    for k in range(zaehne):
        a = math.radians(winkel + k * 360 / zaehne)
        bild.setze(cx + (r + 1) * math.cos(a), cy + (r + 1) * math.sin(a), MESSING)
    for k in range(speichen):
        a = math.radians(winkel + k * 360 / speichen)
        for t in range(1, r):
            bild.setze(cx + t * math.cos(a), cy + t * math.sin(a), MESSING)
    bild.setze(cx, cy, NABE)


def _schritte(f):
    """Wie viele Schritte die Räder bis Bild f gemacht haben."""
    n = sum(1 for k in PROBELAUF if f >= DREHEN + k)                 # Probelauf: erst schnell, dann langsamer
    if f >= STUPS + SCHWINGE // 4:
        n += (f - STUPS - SCHWINGE // 4) // (SCHWINGE // 2) + 1        # dann im Takt des Pendels
    return n


def _ausschlag(f):
    """Ausschlag des Pendels in Pixeln an der Linse (positiv nach rechts)."""
    if f < STUPS:
        return 0
    t = f - STUPS
    return 3 * min(1.0, 0.4 + t / 25) * math.sin(2 * math.pi * t / SCHWINGE)


def _pendel(bild, hx, hy, aus):
    """Stange vom Haken bis zur Linse, aus = Versatz der Linse nach rechts."""
    lx, ly = round(hx + aus), hy + STANGE
    bild.linie(hx, hy, lx, ly - 2, MESSING)
    bild.rechteck(lx - 1, ly - 1, 3, 3, MESSING)
    bild.setze(lx, ly, GELB)


def _glocke(bild, x, y, wackeln):
    bild.setze(x, y - 1, ZAPFEN)                                     # am Steg
    x += wackeln
    bild.rechteck(x - 1, y, 3, 2, GLOCKE)
    bild.rechteck(x - 2, y + 2, 5, 1, GLOCKE)
    bild.setze(x, y + 3, NABE)                                       # Klöppel


def _schall(bild, x, y, k):
    """Schallringe: Klammern links und rechts der Glocke, die nach außen laufen und verblassen."""
    for j in range(2):
        d = 3 + k // 2 - j * 3
        if not 3 <= d <= 7:
            continue
        farbe = dimmen(SCHALL, 1 - (d - 3) / 6)
        for s in (-1, 1):
            bild.rechteck(x + s * d, y, 1, 3, farbe)
            bild.setze(x + s * (d - 1), y - 1, farbe)
            bild.setze(x + s * (d - 1), y + 3, farbe)


def _arm(bild, hand):
    """Unterarm liegt auf der Bank; hebt er die Hand, knickt er kurz hinter dem Gesicht nach oben ab
    und läuft dann waagerecht zur Hand (waagerechte Linien sind billig)."""
    hx, hy = hand
    ex, ey = ELLBOGEN
    bild.linie(ex, ey, ex + 3, hy, KITTEL)
    bild.linie(ex + 3, hy, hx - 1, hy, KITTEL)
    bild.setze(hx, hy, HAUT)
    bild.setze(hx, hy - 1, HAUT)
    bild.rechteck(hx + 1, hy, 3, 1, PINZETTE)


def _hand(spitze):
    return (spitze[0] - 4, spitze[1])


def _holen(k, ziel):
    """Hand mit Pinzette holt ein Teil unter der Bank und hebt es senkrecht zum Ziel (Spitze);
    34 Bilder. Liefert Hand und Spitze, solange sie das Teil trägt."""
    unten = (ziel[0], UNTEN)
    if k < 8:
        return _weg(RUHE, _hand(unten), k / 7), None
    if k < 26:
        spitze = _weg(unten, ziel, (k - 8) / 15)
        return _hand(spitze), spitze
    return _weg(_hand(ziel), RUHE, (k - 26) / 7), None


def _stups(k, spitze):
    """Hand fährt zur Spitze, stupst und kehrt zurück (18 Bilder, Stups bei k = 8)."""
    ziel = _hand(spitze)
    return _weg(RUHE, ziel, k / 7) if k < 9 else _weg(ziel, RUHE, (k - 10) / 7)


def _hand_und_teil(f):
    """Wo die Hand ist und was die Pinzette gerade trägt."""
    for i, s in enumerate(SETZEN):                                   # Räder holen und setzen
        if 0 <= f - s < 34:
            cx, cy, r = RAEDER[i][:3]
            hand, spitze = _holen(f - s, (cx - r - 1, cy))          # Spitze greift den Kranz links
            return hand, (spitze and ("rad", i, spitze))
    if 0 <= f - PENDEL < 34:                                         # Pendel holen und einhängen
        hand, spitze = _holen(f - PENDEL, HAKEN)
        return hand, (spitze and ("pendel", spitze))
    k = f - DREHEN + 8                                               # Stups ans große Rad
    if 0 <= k < 18:
        cx, cy, r = RAEDER[0][:3]
        return _stups(k, (cx - r, cy + 3)), None
    k = f - STUPS + 8                                                # Stups an die Pendellinse
    if 0 <= k < 18:
        return _stups(k, (HAKEN[0] - 2, HAKEN[1] + STANGE)), None
    return RUHE, None


def bilder():
    liste = []
    for f in range(RUNDE):
        bild = Bild()
        dx = _versatz(f)
        sx, sy, sl = STEG
        bild.rechteck(sx + dx, sy, sl, 1, STEGFARBE)

        # Räder: liegen auf ihren Zapfen, sobald gesetzt; je Schritt wechseln sie die Stellung
        stellung = _schritte(f) % 2
        for i, (cx, cy, r, z, sp, winkel) in enumerate(RAEDER):
            if f >= SETZEN[i] + 26:
                _rad(bild, cx + dx, cy, r, z, sp, winkel[(stellung + i) % 2])   # Nachbarn gegenläufig
            else:
                bild.setze(cx + dx, cy, ZAPFEN)

        # Pendel und Glocke
        hx, hy = HAKEN[0] + dx, HAKEN[1]
        bild.setze(hx, hy - 1, ZAPFEN)
        if f >= PENDEL + 26:
            _pendel(bild, hx, hy, _ausschlag(f))
        wackeln = 0
        for s in SCHLAEGE:
            k = f - s
            if 0 <= k < 16:
                wackeln = (1, -1, 1, -1)[k] if k < 4 else 0
                _schall(bild, GLOCKE_X + dx, GLOCKE_Y, k)
        _glocke(bild, GLOCKE_X + dx, GLOCKE_Y, wackeln)

        # Gesicht; beim Lächeln hebt sich die Braue und der Mundwinkel
        bild.figur(0, 0, GESICHT, FARBEN)
        if LAECHELN[0] <= f < LAECHELN[1]:
            bild.rechteck(8, 3, 4, 1, BRAUE)
            bild.rechteck(8, 4, 4, 1, HAUT)
            bild.rechteck(8, 11, 4, 1, MUND)
            bild.setze(7, 10, MUND)

        hand, teil = _hand_und_teil(f)
        if teil and teil[0] == "rad":
            _, i, (sx, sy) = teil
            cx, cy, r, z, sp, winkel = RAEDER[i]
            _rad(bild, sx + r + 1, sy, r, z, sp, winkel[i % 2])
        elif teil:
            _pendel(bild, teil[1][0], teil[1][1], 0)
        _arm(bild, hand)
        bild.rechteck(12, BANK_Y, 52, 2, BANK)                       # die Bank verdeckt, was darunter liegt
        liste.append(bild)
    return liste
