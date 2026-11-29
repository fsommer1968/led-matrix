"""Fischotter: Nachts am Fluss im Winterwald. Links fällt eine verschneite Uferböschung schräg zum
dunklen Wasser ab, eine glatt gerutschte Rinne läuft quer über den Schnee bis hinein in den Fluss,
drüben stehen schwarze Fichten am verschneiten Gegenufer, darüber Mond und drei Sterne. Zwei
Fischotter (lang und schlank, dunkles Fell, helle Kehle) warten oben, lassen sich bäuchlings
hintereinander die Rinne hinabsausen, platschen ins Wasser (Spritzer, Ringe laufen aus), tauchen
weiter draußen auf (Ringe), schwimmen zum Ufer zurück, klettern in Sprüngen unter der Rinne die
Böschung hinauf, verschwinden links und kommen oben wieder herein an ihren Platz. In der zweiten Runde rutscht der vordere auf dem Rücken, die Pfoten in
der Luft, den hellen Bauch nach oben. Die Runde geht ohne Sprung in sich über – 255 Bilder.

0–122    Runde 1: beide bäuchlings hintereinander (der hintere taucht länger)
125–248  Runde 2: der vordere auf dem Rücken, der hintere wieder bäuchlings

Anders als robbe.py (Packeis, Robben robben), po_rutscher.py (Kinder auf Tellern) und eisvogel.py
(Vogel stürzt ins Eisloch): eine schräge Rinne, die bis ins offene Wasser führt, zwei gleiche Tiere,
die sie wieder und wieder hinabrutschen und hinaufklettern.

Sparsam gezeichnet (29.11.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum fallen Böschung und Rinne in Stufen von sechs Spalten,
Schnee, Himmel und Wasser sind einfarbig, drei gleiche Fichten, drei Sterne, kein Schneefall. Das
Fell ist sehr dunkel (Braun leuchtet auf den LEDs sonst orange) und läuft stets vor dem hellen
Schnee; die helle Kehle macht die Otter kenntlich, im Wasser ist nur der Kopf zu sehen.
"""
from basis import B, Bild, dimmen

NAME = "fischotter"
TITEL = "Otter auf der Schneerutsche"
MODELL = "Opus 5.5 hoch"

RUNDE = 255

# ── Farben ─────────────────────────────────────────────────────────
HIMMEL = (0, 0, 24)
STERN = (255, 240, 200)
STERNE = [(30, 0, 0, 51), (44, 2, 20, 85), (52, 0, 37, 51)]          # x, y, Phase, Periode (teilt 255)
MOND = (240, 230, 175)
KANTE = (215, 225, 250)                        # Oberkante der Böschung
SCHNEE = (105, 118, 165)                       # Böschung, große Fläche gedämpft
RINNE = (175, 195, 245)                        # glatt gerutschte Bahn, heller
GEGENUFER = (62, 72, 115)                      # Schnee drüben, dunkler
FICHTE = (0, 34, 18)
WASSER = (0, 14, 52)
SPIEGEL = (0, 34, 96)                          # oberste Wasserzeile
RING = (90, 150, 235)
SPRITZER = (190, 215, 255)
FELL = (45, 17, 0)                             # sehr dunkel (auf den LEDs dunkles Braun)
SCHWANZ = (30, 10, 0)
KEHLE = (225, 210, 170)                        # helle Kehle und Bauch
NASE = (0, 0, 0)

FARBEN = {"d": FELL, "s": SCHWANZ, "k": KEHLE, "n": NASE, "p": SCHWANZ}

# ── Gelände ────────────────────────────────────────────────────────
WY = 12                                        # Wasserspiegel
UFER = 45                                      # letzte Spalte der Böschung


def rinne(x):
    """Zeile der Rutschbahn: alle sechs Spalten eine Stufe tiefer, im Wasser taucht sie ab."""
    if x > UFER:
        return WY + (x - UFER)
    return 5 + max(0, x - 4) // 6


def pfad(x):
    """Kletterweg unter der Rinne (unterste Zeile des Otters)."""
    return min(15, rinne(x) + 4)


def hintergrund(bild, f):
    for x, y, phase, periode in STERNE:                              # wenige Sterne, funkeln langsam
        bild.setze(x, y, dimmen(STERN, 1.0 if (f + phase) % periode < periode * 0.6 else 0.5))
    bild.kreis(59, 2, 1.6, MOND)
    for cx in (50, 55, 61):                                          # drei gleiche Fichten drüben
        for k, halb in enumerate((0, 0, 1, 1, 2)):
            bild.rechteck(cx - halb, 6 + k, 2 * halb + 1, 1, FICHTE)
    bild.rechteck(UFER + 1, 11, B - UFER - 1, 1, GEGENUFER)
    bild.rechteck(UFER + 1, WY, B - UFER - 1, 1, SPIEGEL)
    bild.rechteck(UFER + 1, WY + 1, B - UFER - 1, 3, WASSER)
    for x in range(UFER + 1):
        y0 = rinne(x)
        bild.setze(x, y0 - 4, KANTE)
        bild.rechteck(x, y0 - 3, 1, 16, SCHNEE)
        bild.setze(x, y0, RINNE)


# ── Figuren ────────────────────────────────────────────────────────
# immer mit Blick nach rechts gezeichnet, die Nase ist die letzte Spalte (12 breit):
# d Fell, s Schwanz, k Kehle/Bauch, n Nase, p Pfoten
BAUCH = ["........ddd.", "...ddddddddn", "sssdddddkkk."]                 # rutscht bäuchlings
RUECKEN = [["....p...p...", "...kkkkkkkkn", "sssdddddddd."],             # auf dem Rücken, heller
           [".....p...p..", "...kkkkkkkkn", "sssdddddddd."]]             # Bauch oben, Pfoten strampeln
LAUF = [["........ddd.", "ssdddddddddn", "...d.....dk."],                # klettert in Sprüngen:
        ["....ddd.ddd.", "sssddddddddn", "....dd.dk..."]]                # gestreckt, gebuckelt
WARTET = [["........ddd.", "..dddddddddn", "ss.dd...ddk."],
          [".........ddd", "..ddddddddkn", "ss.dd...dk.."]]              # reckt den Kopf
SCHWIMMT = ["....ddd", "dd..kkn"]                                        # Kopf und Rücken im Wasser
BREIT = 12


def otter(bild, nase, zeilen, boden, rechts=True):
    """Zeichnet den Otter; boden(x) liefert die unterste Zeile je Spalte (oder eine feste Zahl).
    Was jenseits des Ufers unter den Wasserspiegel gerät, verschwindet."""
    nase = round(nase)
    breite = len(zeilen[0])
    for dx in range(breite):
        x = nase - (breite - 1 - dx) if rechts else nase + (breite - 1 - dx)
        b = boden(x) if callable(boden) else boden
        for dy, zeile in enumerate(zeilen):
            c = zeile[dx]
            y = b - len(zeilen) + 1 + dy
            if c != "." and not (x > UFER and y > WY):
                bild.setze(x, y, FARBEN[c])


def auf_rinne(x):
    return rinne(x) - 1


def ringe(bild, cx, t):
    """Wellenringe auf dem Wasserspiegel (24 Bilder)."""
    if 0 <= t < 24:
        r = 1 + t // 3
        farbe = dimmen(RING, 1.0 if t < 12 else 0.6)
        for x in (cx - r, cx + r):
            if x > UFER:
                bild.setze(x, WY, farbe)
        if r > 2:
            for x in (cx - r + 2, cx + r - 2):
                if x > UFER:
                    bild.setze(x, WY + 1, dimmen(farbe, 0.6))


def platsch(bild, cx, t):
    """Wasser spritzt auf (9 Bilder)."""
    if 0 <= t < 9:
        for vx, vy in ((-0.8, 1.6), (-0.3, 2.1), (0.4, 2.0), (0.9, 1.5)):
            x = cx + vx * t * 1.2
            y = WY - 1 - vy * t + 0.28 * t * t
            if y < WY:
                bild.setze(x, y, SPRITZER)


def stieben(bild, x, f):
    """Hinter dem Schwanz stiebt der Schnee aus der Rinne."""
    for k in range(2):
        sx = x - 1 - 2 * k - f % 2
        if sx <= UFER:
            bild.setze(sx, rinne(sx) - 1 - (k + f) % 2, KANTE if k else SPRITZER)


def blasen(bild, x0, x1, t, dauer):
    """Unter Wasser steigen Luftblasen auf, wo der Otter entlangtaucht."""
    x = x0 + (x1 - x0) * t / dauer
    for k in range(2):
        y = WY + 3 - (t + 2 * k) % 4
        if y > WY:
            bild.setze(round(x) - 2 * k, y, dimmen(RING, 0.7))


# ── Ablauf ─────────────────────────────────────────────────────────
X_TIEF = 60                                    # so weit gleitet die Nase unter Wasser
X_AUF = 57                                     # hier taucht der Kopf auf
X_LAND = 47                                    # hier geht er an Land
SCHWIMM, KLETTER, GEHEN = 0.9, 1.2, 1.2        # Tempo (Spalten je Bild)
HINTEN = 4                                     # so lange ist er links hinter dem Bildrand

# Otter: Warteplatz (Nase), Runden als (Start, auf dem Rücken, Tauchzeit); der hintere taucht
# länger, damit beide mit Abstand die Böschung hinaufklettern
OTTER = [(28, [(0, False, 8), (125, True, 8)]),
         (14, [(12, False, 10), (140, False, 8)])]


def stand(t, x0, ruecken, tauch, f):
    """Was der Otter t Bilder nach seiner Abfahrt tut: (Nase, Zeilen, Boden, Blick nach rechts),
    None (unsichtbar) oder "da" (wieder am Platz), dazu die Wasserereignisse."""
    T = 20 + (X_TIEF - x0) // 8
    weg = lambda s: x0 + (X_TIEF - x0) * (s / T) ** 1.6
    t_platsch = next(s for s in range(T + 1) if weg(s) >= UFER + 3)
    wasser = [(platsch, UFER + 4, t - t_platsch)]
    if t < T:                                                        # rutscht, immer schneller
        figur = RUECKEN[(f // 2) % 2] if ruecken else BAUCH
        if t > 3:
            wasser.append((stieben, round(weg(t)) - BREIT, f))
        return (weg(t), figur, auf_rinne, True), wasser
    t -= T
    if t < tauch:                                                    # taucht
        wasser.append((lambda b, x, s: blasen(b, UFER + 5, X_AUF, s, tauch), 0, t))
        return None, wasser
    t -= tauch
    wasser.append((ringe, X_AUF, t))
    n = round((X_AUF - X_LAND) / SCHWIMM)
    if t < n:                                                        # schwimmt zum Ufer
        return (X_AUF - t * SCHWIMM, SCHWIMMT, WY, False), wasser
    t -= n
    n = round((UFER - 1 + BREIT) / KLETTER)
    if t < n:                                                        # klettert unter der Rinne hinauf
        return (UFER - 1 - t * KLETTER, LAUF[(t // 2) % 2], pfad, False), wasser
    t -= n
    if t < HINTEN:                                                   # links hinter dem Bildrand
        return None, wasser
    t -= HINTEN
    x = -1 + t * GEHEN                                               # kommt oben wieder herein
    if x >= x0:
        return "da", wasser
    return (x, LAUF[(t // 2) % 2], auf_rinne, True), wasser


def zustaende(f):
    """Je Otter: (Figur oder None, Wasserereignisse)."""
    liste = []
    for platz, runden in OTTER:
        figur, wasser = (platz, WARTET[1 if (f + platz) % 51 < 8 else 0], auf_rinne, True), []
        for start, ruecken, tauch in runden:
            t = (f - start) % RUNDE
            if t < 125:
                z, w = stand(t, platz, ruecken, tauch, f)
                if z != "da":
                    figur, wasser = z, w
                    break
        liste.append((figur, wasser))
    return liste


def bilder():
    liste = []
    for f in range(RUNDE):
        bild = Bild(HIMMEL)
        hintergrund(bild, f)
        for figur, wasser in zustaende(f):
            for art, x, alter in wasser:
                art(bild, x, alter)
            if figur is not None:
                otter(bild, *figur)
        liste.append(bild)
    return liste
