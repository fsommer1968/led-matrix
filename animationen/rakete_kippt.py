"""Rakete kippt: Silvesternacht im verschneiten Garten. Im Schnee steckt eine grüne Sektflasche mit
einer Rakete. Papa hockt daneben, reißt ein Streichholz an und zündet die Lunte, springt zurück, und
alle halten sich die Ohren zu. Die Lunte glimmt, die Rakete faucht los – da wackelt die Flasche und
kippt um. Die Rakete zischt waagerecht knapp über den Schnee davon (Funkenschweif), Mama, Kind und
Opa hüpfen erschrocken hoch und zur Seite, sie saust unter ihnen durch, durch den Gartenzaun ins
Nachbargrundstück und platzt dort mit einem bunten Knall. Alle schauen sich an und lachen. Dann
stellt Papa die Flasche wieder auf, steckt eine neue Rakete hinein und hockt sich mit dem nächsten
Streichholz hin; die anderen gehen auf ihre Plätze – Anfang und Ende zeigen dasselbe Bild, 255 Bilder.

0–22     Papa reißt das Streichholz an (8) und zündet die Lunte (14), 22–30 springt er zurück
30–52    die Lunte glimmt, alle halten sich die Ohren zu; 52–60 wackelt die Flasche und kippt
60–86    die Rakete zischt nach rechts, die drei hüpfen nacheinander, 86 bunter Knall hinterm Zaun
108–132  alle schauen sich an, 132–176 lachen sie
176–254  die drei gehen zurück; Papa stellt die Flasche auf, steckt die neue Rakete hinein, hockt sich hin

Anders als rakete.py (vier Flaschen, Raketen steigen senkrecht) und raketenbatterie.py/feuerwerk.py
(Feuerwerk am Himmel): hier geht die Rakete daneben und fliegt waagerecht durch den Garten.

Sparsam gezeichnet (29.11.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum ein glatter Schneeboden aus zwei Bändern, drei Sterne,
ein Zaun aus gleichen Latten im Zweiertakt (Holz sehr dunkel, mit Schneekappen gegen den dunklen
Himmel), Leute aus fast gleichen Spalten, wenige Funken in deutlichen Helligkeitsstufen.
"""
import math

from basis import (B, BLAU, GELB, GOLD, HAUT, HELLBLAU, HELLBRAUN, HELLGRUEN, LILA, NACHTBLAU, ORANGE,
                   PINK, ROT, TUERKIS, WEISS, Bild, dimmen)

NAME = "rakete_kippt"
TITEL = "Rakete geht daneben"
MODELL = "Opus 5.5 hoch"

RUNDE = 255

# ── Farben ─────────────────────────────────────────────────────────
KANTE = (190, 200, 235)                        # oberste Zeile des Schnees
SCHNEE = (60, 68, 110)                         # darunter gedämpft (große Fläche)
FLASCHE = (0, 120, 30)                         # Sektflasche, grün
ETIKETT = (170, 160, 120)
FOLIE = (200, 140, 0)                          # Goldfolie am Hals
RAKETE = (230, 0, 20)
SPITZE = (255, 190, 0)
LUNTE = (110, 110, 120)
HOLZ = HELLBRAUN                               # Zaunlatten, sehr dunkel (leuchtet sonst orange)
HOSE = (40, 44, 82)
AUGE = (50, 25, 10)
RAUCH = ((70, 70, 88), (44, 44, 58))
STERN = (255, 240, 200)
STERNE = [(15, 1, 0, 51), (33, 3, 13, 85), (44, 0, 25, 51)]           # Spalte, Zeile, Phase, Periode (teilt 255)
MOND = (240, 230, 175)

BODEN = 13                                     # Zeile der Schneekante
FLUG = 11                                      # in dieser Zeile zischt die Rakete
FX = 10                                        # Flasche: Spalten FX … FX+2
DREH = (FX + 3, BODEN)                         # um die rechte untere Ecke kippt sie
ZAUN_X = 46                                    # Zaun ab dieser Spalte bis zum Rand
KNALL = (57, 6)                                # hier platzt sie, im Nachbargarten

# Ablauf (Bilder)
ANREISSEN, ZUENDEN, ZURUECK = 8, 14, 22
WACKELN, KIPPEN, LOS = 52, 56, 60
AUFSTEHEN, LACHEN, LACHEN_AUS = 108, 132, 176
HEIM = 182                                     # ab hier gehen die drei zurück
PAPA_GEHT, AUFRICHTEN, NEUE, HOCKEN = 186, 200, 214, 234

# Leute: Spalte, groß?, Mütze, Bommel, Jacke, zur Seite (beim Hüpfen), Blick
PAPA = dict(muetze=ROT, bommel=WEISS, jacke=BLAU)
LEUTE = [dict(x=26, gross=True, muetze=PINK, bommel=None, jacke=TUERKIS, seite=-2, blick=-1),
         dict(x=33, gross=False, muetze=GELB, bommel=ROT, jacke=(0, 190, 60), seite=2, blick=-1),
         dict(x=40, gross=True, muetze=HELLBLAU, bommel=None, jacke=LILA, seite=2, blick=-1)]
PAPA_HOCKT, PAPA_STEHT, PAPA_BUECKT = 6, 1, 7     # Spalten: an der Lunte, beim Zusehen, beim Aufstellen


# ── Flasche und Rakete ─────────────────────────────────────────────
def flaschenbild(mit_rakete, rakete_hoch=0):
    """Pixel der aufrechten Flasche (Spalte, Zeile) → Farbe; die Rakete steckt im Hals."""
    px = {}
    for y in range(BODEN - 4, BODEN):                                # Bauch, drei breit
        for dx in range(3):
            px[(FX + dx, y)] = FLASCHE
    px[(FX + 1, BODEN - 2)] = ETIKETT
    px[(FX + 1, BODEN - 5)] = FLASCHE                                # Hals
    px[(FX + 1, BODEN - 6)] = FOLIE
    if mit_rakete:
        for y in range(BODEN - 9 - rakete_hoch, BODEN - 6 - rakete_hoch):
            px[(FX + 1, y)] = RAKETE
        px[(FX + 1, BODEN - 10 - rakete_hoch)] = SPITZE
    return px


def flasche(bild, winkel, mit_rakete):
    """Flasche (mit Rakete) um winkel Grad nach rechts gekippt (um die rechte untere Ecke)."""
    px = flaschenbild(mit_rakete)
    if winkel == 0:
        for (x, y), c in px.items():
            bild.setze(x, y, c)
        return
    w = math.radians(winkel)
    cw, sw = math.cos(w), math.sin(w)
    px0, py0 = DREH
    for y in range(0, BODEN):
        for x in range(FX - 1, FX + 14):
            dx, dy = x + 0.5 - px0, y + 0.5 - py0
            lx, ly = cw * dx + sw * dy, -sw * dx + cw * dy           # zurückdrehen
            c = px.get((math.floor(px0 + lx), math.floor(py0 + ly)))
            if c:
                bild.setze(x, y, c)


def raketenkopf(f):
    """Spalte der Raketenspitze im Flug (ab LOS): erst anfahren, dann 1,6 Spalten je Bild."""
    u = f - LOS
    liegt = FX + 3 + 9                                               # Spitze bei liegender Flasche
    return liegt + 0.2 * u * u if u < 4 else liegt + 3.2 + 1.6 * (u - 4)


def bild_bei(x):
    """Erstes Bild, in dem die Raketenspitze Spalte x erreicht."""
    f = LOS
    while raketenkopf(f) < x:
        f += 1
    return f


KNALL_BILD = bild_bei(KNALL[0])


def rakete_fliegt(bild, f):
    kopf = round(raketenkopf(f))
    bild.setze(kopf, FLUG, SPITZE)
    for k in range(1, 4):
        bild.setze(kopf - k, FLUG, RAKETE)
    # Funkenschweif: wenige Funken, deutliche Stufen
    for k, (hell, farbe) in enumerate(((1.0, GELB), (1.0, GOLD), (0.7, ORANGE), (0.45, ORANGE), (0.25, ORANGE))):
        x = kopf - 4 - k
        dy = ((f * 3 + k * 5) % 7 - 3) // 2 if k else 0               # springen etwas auf und ab
        bild.setze(x, FLUG + max(-1, min(1, dy)), dimmen(farbe, hell))
    if f % 2:
        bild.setze(kopf - 7 - f % 3, FLUG - 1, dimmen(GELB, 0.45))


def lunte(bild, f):
    """Lunte links am Raketenende; brennt sie, glimmt ein Funke und wandert zur Rakete."""
    if f < ZUENDEN or f >= HOCKEN:
        bild.setze(FX, BODEN - 6, LUNTE)
    elif f < WACKELN:
        y = BODEN - 6 if f < 40 else BODEN - 7
        bild.setze(FX, y, WEISS if f % 2 else GELB)
        if f % 3 == 0:                                               # ab und zu ein Funke mehr
            bild.setze(FX - 1, y - 1 - f % 2, dimmen(GOLD, 0.7))


def knall(bild, f):
    """Bunter Knall hinterm Zaun: weißer Blitz, dann ein bunter Kranz, der sich öffnet und verglimmt."""
    t = f - KNALL_BILD
    cx, cy = KNALL
    if t < 0 or t >= 26:
        return
    if t < 2:
        bild.kreis(cx, cy, 1.4 + t, WEISS)
        return
    k = t - 2
    hell = 1.0 if k < 10 else 0.7 if k < 15 else 0.45 if k < 20 else 0.25
    farben = (ROT, GELB, HELLGRUEN, HELLBLAU, PINK, ORANGE, LILA, TUERKIS)
    for weit, anzahl, versatz in ((7, 12, 0), (3.5, 6, 3)):        # großer Kranz außen, kleiner innen
        r = weit * (1 - math.exp(-(k + 1) / 2.5))
        for i in range(anzahl):
            if k >= 15 and (i + k // 2) % 2:                         # verlöschen funkelnd
                continue
            w = 2 * math.pi * (i + 0.5 * (versatz > 0)) / anzahl
            x = round(cx + r * math.cos(w) * 1.15)
            y = round(cy + r * math.sin(w) * 0.85 + 0.02 * k * k)
            if y < BODEN:
                bild.setze(x, y, dimmen(farben[(i + versatz) % len(farben)], hell))
    if k < 4:
        bild.setze(cx, cy, GELB)


def rauch(bild, f):
    """Ein Wölkchen steigt nach dem Knall auf und löst sich auf."""
    t = f - KNALL_BILD - 6
    if 0 <= t < 40:
        x, y = round(KNALL[0] - 1 + 0.1 * t), round(KNALL[1] - 0.12 * t)
        farbe = RAUCH[0] if t < 24 else RAUCH[1]
        for dx, dy in ((0, 0), (1, 0), (2, 0), (1, -1)) if t < 30 else ((0, 0), (1, 0)):
            if bild.hole(x + dx, y + dy) == NACHTBLAU:
                bild.setze(x + dx, y + dy, farbe)


def zaun(bild):
    """Gartenzaun: Latten im Zweiertakt mit Schneekappen, zwei Querlatten (die Rakete fliegt dazwischen)."""
    for x in range(ZAUN_X, B, 2):
        bild.rechteck(x, BODEN - 5, 1, 5, HOLZ)
        bild.setze(x, BODEN - 6, KANTE)
    bild.rechteck(ZAUN_X, BODEN - 4, B - ZAUN_X, 1, HOLZ)
    bild.rechteck(ZAUN_X, BODEN - 1, B - ZAUN_X, 1, HOLZ)


# ── Leute ──────────────────────────────────────────────────────────
def mensch(bild, x, fuss, gross, muetze, bommel, jacke, haende=None, blick=0, hockt=False):
    """Figur, drei Spalten breit. haende: None, 'ohren', 'hoch', 'bauch'; blick −1/1 (Auge links/rechts),
    0 = Augen zu (lacht)."""
    klein = hockt or not gross
    kopf = fuss - (3 if klein else 5)
    if bommel:
        bild.setze(x + 1, kopf - 2, bommel)
    bild.rechteck(x, kopf - 1, 3, 1, muetze)
    bild.rechteck(x, kopf, 3, 1, HAUT)
    if blick:
        bild.setze(x + (0 if blick < 0 else 2), kopf, AUGE)
    bild.rechteck(x, kopf + 1, 3, fuss - kopf - (1 if klein else 2), jacke)
    bild.rechteck(x, fuss - (0 if klein else 1), 3, 1 if klein else 2, HOSE)
    if not hockt:
        bild.setze(x + 1, fuss, bild.grund)                          # Lücke zwischen den Beinen
    if haende == "ohren":
        bild.setze(x - 1, kopf, HAUT)
        bild.setze(x + 3, kopf, HAUT)
    elif haende == "hoch":
        for xx in (x - 1, x + 3):
            bild.setze(xx, kopf, jacke)
            bild.setze(xx, kopf - 1, HAUT)
    elif haende == "kratzt":                                         # eine Hand an der Mütze
        bild.setze(x + 3, kopf, jacke)
        bild.setze(x + 3, kopf - 1, HAUT)
    elif haende == "bauch":
        bild.setze(x - 1, kopf + 2, HAUT)
        bild.setze(x + 3, kopf + 2, HAUT)


def huepfen(f, x):
    """Sprung, wenn die Rakete kommt: (Höhe, Anteil der Seitwärtsbewegung 0…1)."""
    start = bild_bei(x - 5)
    t = f - start
    dauer = 13
    if t < 0:
        return 0, 0.0
    if t >= dauer:
        return 0, 1.0
    return round(4 * math.sin(math.pi * t / dauer)), t / dauer


def die_drei(bild, f):
    for nr, p in enumerate(LEUTE):
        hoch, anteil = huepfen(f, p["x"]) if f < HEIM else (0, 1.0)
        x = p["x"] + round(p["seite"] * anteil)
        if f >= HEIM:                                                # schrittweise zurück auf den Platz
            schritte = min(abs(p["seite"]), (f - HEIM - nr * 4) // 6) if f >= HEIM + nr * 4 else 0
            x = p["x"] + p["seite"] - schritte * (1 if p["seite"] > 0 else -1)
            hoch = 1 if 0 <= f - HEIM - nr * 4 < 6 * abs(p["seite"]) and (f // 3) % 2 else 0
        blick, haende = p["blick"], None
        if ZURUECK + 4 + nr * 2 <= f < AUFSTEHEN:
            haende = "ohren"
        if hoch > 0 and f < HEIM:
            haende = "hoch"
        if AUFSTEHEN <= f < LACHEN:                                  # schauen sich an
            blick = (-1, 1, -1, 1)[((f - AUFSTEHEN) // 6 + nr) % 4] if nr < 2 else (-1 if (f // 8) % 2 else 1)
        elif LACHEN <= f < LACHEN_AUS:                               # lachen: Augen zu, wippen
            blick, haende = 0, "bauch"
            hoch = 1 if ((f + nr * 2) // 3) % 2 else 0
        mensch(bild, x, BODEN - 1 - hoch, p["gross"], p["muetze"], p["bommel"], p["jacke"], haende, blick)
        if hoch == 0 and 0 < f - bild_bei(p["x"] - 5) - 13 < 4 and f < HEIM:    # Schnee stiebt beim Landen
            bild.setze(x - 1, BODEN - 1, KANTE)
            bild.setze(x + 3, BODEN - 1, KANTE)


def papa(bild, f):
    """Papa: hockt mit dem Streichholz an der Flasche, springt zurück, hält sich die Ohren zu, lacht,
    stellt die Flasche wieder auf und steckt eine neue Rakete hinein."""
    fuss = BODEN - 1
    if f < ZURUECK or f >= HOCKEN:                                   # hockt an der Flasche
        mensch(bild, PAPA_HOCKT, fuss, True, hockt=True, blick=1, **PAPA)
        bild.setze(PAPA_HOCKT + 3, fuss - 3, PAPA["jacke"])           # Arm zur Lunte
        bild.setze(PAPA_HOCKT + 3, fuss - 4, HAUT)
        if ANREISSEN <= f < ZURUECK:                                 # Streichholz brennt
            bild.setze(FX, BODEN - 5, WEISS if f == ANREISSEN else (GELB if f % 3 else ORANGE))
        return
    if f < ZURUECK + 8:                                              # Satz zurück
        t = (f - ZURUECK) / 8
        x = round(PAPA_HOCKT + (PAPA_STEHT - PAPA_HOCKT) * t)
        mensch(bild, x, fuss - round(3 * math.sin(math.pi * t)), True, haende="hoch", blick=1, **PAPA)
        return
    x, haende, blick, hoch = PAPA_STEHT, None, 1, 0
    if f < AUFSTEHEN:
        haende = "ohren"
    elif LACHEN <= f < LACHEN_AUS:
        haende, blick, hoch = "bauch", 0, 1 if ((f + 1) // 3) % 2 else 0
    elif f < LACHEN and (f - AUFSTEHEN) % 12 < 6:                    # kratzt sich am Kopf
        haende = "kratzt"
    if f >= PAPA_GEHT:                                               # geht zur Flasche …
        x = min(PAPA_BUECKT, PAPA_STEHT + (f - PAPA_GEHT) // 3)
        hoch = 1 if x < PAPA_BUECKT and (f // 3) % 2 else 0
    mensch(bild, x, fuss - hoch, True, haende=haende, blick=blick, **PAPA)
    if AUFRICHTEN - 2 <= f < NEUE:                                   # … fasst sie an und richtet sie auf
        bild.setze(x + 3, fuss - 2, PAPA["jacke"])
        bild.setze(x + 4, fuss - 2, HAUT)
    elif f >= NEUE:                                                  # steckt die neue Rakete hinein
        hand = BODEN - 8 - neue_hoehe(f)
        for y in range(hand + 1, fuss - 3):
            bild.setze(x + 3, y, PAPA["jacke"])
        bild.setze(x + 3, hand, HAUT)


def neue_hoehe(f):
    """Wie hoch die neue Rakete noch über ihrem Platz im Flaschenhals steckt."""
    return max(0, 3 - (f - NEUE) // 4)


def flaschenzustand(f):
    """(Winkel, Rakete drin?, Rakete wie hoch über dem Platz) oder None für die neue Rakete in der Hand."""
    if f < WACKELN:
        return 0, True, 0
    if f < KIPPEN:                                                   # die Rakete faucht, die Flasche wackelt
        return (0, 6, 0, 10)[f - WACKELN], True, 0
    if f < LOS:
        t = (f - KIPPEN + 1) / (LOS - KIPPEN)
        return 90 * t * t, True, 0
    if f < AUFRICHTEN:
        return 90, False, 0
    if f < AUFRICHTEN + 10:                                          # Papa richtet sie auf
        return 90 * (1 - (f - AUFRICHTEN + 1) / 10), False, 0
    return 0, False, 0


def bilder():
    liste = []
    for f in range(RUNDE):
        grund = (24, 18, 50) if 0 <= f - KNALL_BILD < 2 else NACHTBLAU     # der Himmel blitzt kurz auf
        bild = Bild(grund)
        bild.grund = grund
        for x, y, phase, periode in STERNE:
            bild.setze(x, y, dimmen(STERN, 1.0 if (f + phase) % periode < periode * 0.6 else 0.5))
        bild.kreis(4, 2, 1.6, MOND)
        knall(bild, f)
        rauch(bild, f)
        if LOS <= f < KNALL_BILD:
            rakete_fliegt(bild, f)
        zaun(bild)
        bild.rechteck(0, BODEN, B, 1, KANTE)
        bild.rechteck(0, BODEN + 1, B, 2, SCHNEE)
        winkel, drin, _ = flaschenzustand(f)
        flasche(bild, winkel, drin)
        if f < WACKELN or f >= HOCKEN:
            lunte(bild, f)
        elif f < LOS:                                                # Funken sprühen aus dem Hals
            bild.setze(FX + 1 + (f % 2), BODEN - 6 - (f % 3 == 0), GELB)
        if NEUE <= f < HOCKEN:                                       # neue Rakete gleitet in den Hals
            h = neue_hoehe(f)
            for y in range(BODEN - 9 - h, BODEN - 6 - h):
                bild.setze(FX + 1, y, RAKETE)
            bild.setze(FX + 1, BODEN - 10 - h, SPITZE)
        elif f >= HOCKEN:
            for (x, y), c in flaschenbild(True).items():
                bild.setze(x, y, c)
        papa(bild, f)
        die_drei(bild, f)
        liste.append(bild)
    return liste

