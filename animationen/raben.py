"""Raben streiten um eine Nuss: heller Wintertag, verschneites Feld, links ein verschneiter
Weidezaun. Ein Rabe (schwarz, blau glänzend, gelbes Auge) segelt mit einer Nuss im Schnabel herein,
legt sie in den Schnee und krächzt stolz. Ein zweiter landet, hüpft heran und krächzt zurück; beide
packen die Nuss und zerren daran hin und her, schlagen mit den Flügeln – bis sie loslassen und die
Nuss im hohen Bogen zur Seite fliegt. Das merken sie nicht: sie stehen Kopf an Kopf, krächzen
einander an (kleine Schallstriche), flattern und hüpfen. Derweil segelt ein dritter Rabe über sie
hinweg, stößt herab, schnappt die Nuss und steigt steil davon. Die beiden springen vor Schreck auf,
schauen ihm mit langem Hals verdutzt hinterher und fliegen ihm schließlich nach. Anfang und Ende
zeigen dasselbe leere Feld – 255 Bilder.

Sparsam gezeichnet (29.11.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum Himmel in waagerechten Streifen (gleiche Spalten),
Boden waagerecht, kein Schneefall. Die Raben sind echte Schattenrisse (LED aus) mit wenigen
blauen Glanzpixeln – darum stehen und fliegen sie nur vor hellem Himmel und Schnee, nie vor dunklem
Grund, und kreuzen weder Zaun noch einander. Nuss und Zaun sehr dunkel braun (Braun leuchtet auf
den LEDs sonst orange), ebenfalls vor Hellem.
"""
import math

from basis import B, BRAUN, HELLBRAUN, SCHWARZ, Bild

NAME = "raben"
TITEL = "Raben streiten um die Nuss"
MODELL = "Opus 5.5 hoch"

# heller Wintertag: je Zeile eine Farbe, in deutlichen Stufen, unten am hellsten
HIMMEL = [(46, 72, 150)] * 4 + [(72, 100, 176)] * 4 + [(104, 128, 196)] * 4
KANTE = (215, 225, 250)                        # Oberkante der Schneedecke
BODEN = (128, 140, 188)                        # darunter gedämpft (große Fläche)
STAUB = (235, 240, 255)                        # aufstiebender Schnee
SCHALL = (255, 255, 255)                       # Schallstriche beim Krächzen
HOLZ = HELLBRAUN                               # Zaun, sehr dunkel (auf den LEDs Holzbraun)
NUSS = (66, 30, 4)
NUSS_KAPPE = BRAUN

RABE = {"k": SCHWARZ, "g": (40, 70, 255), "a": (255, 220, 0), "l": SCHWARZ}

SCHNEE_Y = 12                                  # Oberkante des Schnees; Füße in Zeile 11

# Raben (Blick nach rechts), 11 Spalten breit; k schwarz, g blauer Glanz, a Auge, l Bein.
# Die letzte Zeile steht auf dem Schnee. Schnabelspitze jeweils in Spalte 10.
STEHT = ["......kkk..",
         ".....kkakkk",
         ".....kkkk..",
         "..kkkgggk..",
         "kkkkkkkkk..",
         "k...kkkk...",
         ".....l.l..."]
KRAECHZT = ["......kkkk.",                     # Kopf hoch, Schnabel offen
            ".....kka...",
            ".....kkkkk.",
            "..kkkgggk..",
            "kkkkkkkkk..",
            "k...kkkk...",
            ".....l.l..."]
PICKT = ["kk.........",                        # Kopf unten an der Nuss
         ".kkkgggk...",
         "..kkkkkkkk.",
         "...kkkk.kak",
         ".....l.l..."]
ZERRT = [".......kk..",                        # zurückgelehnt, Schnabel waagerecht
         "kk....kkakk",
         "kkkkgggkk..",
         "..kkkkkk...",
         "......l.l.."]
ZERRT_FL = ["..ggg......",                     # zerrt und schlägt mit den Flügeln
            "...ggk.....",
            "....kk.kk..",
            "kk..kkkkakk",
            "kkkkkkkkk..",
            "..kkkkkk...",
            "......l.l.."]
FLATTERT = ["gg....kkk..",                     # Flügel hoch über dem Rücken
            ".gk..kkakkk",
            "..gkkkkkk..",
            "..kkkkkkk..",
            "kkkkkkkk...",
            "k...kkkk...",
            ".....l.l..."]
VERDUTZT = ["........k..",                     # Kopf weit hoch, Schnabel schräg nach oben
            ".......kk..",
            "......kak..",
            "......kk...",
            "..kkkgggk..",
            "kkkkkkkkk..",
            "k...kkkk...",
            ".....l.l..."]
# im Flug (Blick nach rechts), Schnabelspitze in Zeile 2, Spalte 10
FLUG_OBEN = ["..kk.......",
             "...gkk..kk.",
             "kkk.kgkkkak",
             "..kkkkkk...",
             "..........."]
FLUG_UNTEN = ["...........",
              "........kk.",
              "kkk.kkkkkak",
              "..kkgkkk...",
              "....gk.....",
              "...kk......"]
GLEITET = ["...........",
           "........kk.",
           "kkkkggkkkak",
           ".kkkkkkk...",
           "..........."]

# Ablauf (Bildnummern)
A_KOMMT, A_LANDET = 6, 36                      # erster Rabe segelt mit der Nuss herein
B_KOMMT, B_LANDET = 46, 74                     # zweiter Rabe kommt von rechts und hüpft heran
PACKEN, ZERREN, LOSLASSEN = 100, 106, 142      # beide packen die Nuss und zerren daran
WURF = 12                                      # beim Loslassen fliegt die Nuss zur Seite
C_SCHNAPPT = 182                               # der dritte Rabe schnappt sie
C_KOMMT = C_SCHNAPPT - 46
SCHRECK, UMDREHEN = 183, 192
B_FLIEGT, A_FLIEGT = 210, 216                  # die beiden fliegen hinterher

NUSS_X = 30                                    # hier legt der erste Rabe die Nuss ab
WEG_X = 56                                     # hierhin fliegt sie beim Loslassen
A_X, B_X = NUSS_X - 11, NUSS_X + 2             # Schnabel links an der Nuss / rechts an der Nuss
A_STREIT, B_STREIT = A_X - 5, B_X - 3          # beim Streit stehen sie Kopf an Kopf


def zaun(bild):
    """Verschneiter Weidezaun links: drei Pfähle, zwei Latten, Schnee obenauf."""
    for x in (1, 6, 11):
        bild.rechteck(x, 6, 1, 6, HOLZ)
        bild.setze(x, 5, KANTE)
    bild.rechteck(0, 7, 13, 1, HOLZ)
    bild.rechteck(0, 6, 13, 1, KANTE)
    bild.rechteck(0, 9, 13, 1, HOLZ)


def rabe(bild, x, y_fuss, figur, links=False, hoch=0):
    """Rabe mit linker Spalte x; die letzte Zeile der Figur liegt in Zeile y_fuss - hoch."""
    bild.figur(x, y_fuss - hoch - len(figur) + 1, figur, RABE, spiegeln=links)


def nuss(bild, x, y):
    bild.rechteck(x, y, 2, 1, NUSS_KAPPE)
    bild.rechteck(x, y + 1, 2, 1, NUSS)


def schall(bild, x, y, links=False, phase=0):
    """Kleine Schallstriche vor dem offenen Schnabel (x, y = Mundwinkel)."""
    r = -1 if links else 1
    for dx, dy in [(1, -1), (2, -2), (1, 1), (2, 2)] if phase else [(2, 0), (3, 0), (2, -2), (2, 2)]:
        bild.setze(x + r * dx, y + dy, SCHALL)


def staub(bild, x, k):
    """Schnee stiebt zu beiden Seiten von Spalte x auf (k = 0, 1, 2: Bilder seit dem Aufsetzen)."""
    for dx in (-3 - k, 3 + k):
        bild.setze(x + dx, SCHNEE_Y - 1 - (k == 1), STAUB)


def zug(f):
    """Beim Zerren schwanken beide Raben samt Nuss hin und her."""
    if ZERREN <= f < LOSLASSEN:
        return round(1.4 * math.sin((f - ZERREN) / 5))
    return 0


def flug(f):
    return FLUG_OBEN if (f // 3) % 2 else FLUG_UNTEN


def streit(v, wer):
    """Nach dem Loslassen: abwechselnd krächzen, flattern, hüpfen (wer = 0 oder 1)."""
    if v < 4:                                                        # taumeln zurück
        return STEHT, 1 if v >= 2 else 0
    schritt = ((v - 4) // 4 + 2 * wer) % 4
    return [KRAECHZT, STEHT, FLATTERT, STEHT][schritt], (1 if schritt == 2 else 0)


def rabe_a(bild, f):
    """Der erste Rabe (Blick nach rechts)."""
    if A_KOMMT <= f < A_LANDET:                                      # segelt mit der Nuss herein
        t = (f - A_KOMMT) / (A_LANDET - A_KOMMT)
        x = round(-11 + (A_X + 11) * t)
        y = round(1 + 9 * t ** 3)                                    # Zeile der Schnabelspitze
        rabe(bild, x, y + 2, GLEITET if 0.3 < t < 0.7 or t > 0.85 else flug(f))
        return (x + 11, y - 1)
    if f >= A_FLIEGT:                                                # fliegt hinterher nach rechts
        t = f - A_FLIEGT
        rabe(bild, A_STREIT + round(t * 2), SCHNEE_Y - 1 - round(t * 0.5), flug(f))
        return None
    if f < A_KOMMT:
        return None
    u = f - A_LANDET
    figur, hoch, x = STEHT, 0, A_X - 1
    if u < 6:                                                        # legt die Nuss ab
        figur, x = PICKT, A_X
    elif 12 <= u < 20 or 60 <= u < 64:                               # krächzt: meins!
        figur = KRAECHZT
    if PACKEN <= f < LOSLASSEN:                                      # zerren
        x = A_X + zug(f)
        figur = PICKT if f < ZERREN else (ZERRT_FL if (f // 3) % 4 == 0 else ZERRT)
    elif LOSLASSEN <= f < SCHRECK:                                   # streiten weiter
        x = A_STREIT
        figur, hoch = streit(f - LOSLASSEN, 0)
    elif SCHRECK <= f < SCHRECK + 6:                                 # Schreck: springt auf
        x, figur, hoch = A_STREIT, FLATTERT, [1, 2, 3, 3, 2, 1][f - SCHRECK]
    elif f >= SCHRECK + 6:                                           # schaut verdutzt hinterher
        x, figur = A_STREIT, VERDUTZT if f < A_FLIEGT - 4 else STEHT
    rabe(bild, x, SCHNEE_Y - 1, figur, hoch=hoch)
    if u < 3:                                                        # Landung
        staub(bild, A_X + 6, u)
    if figur is KRAECHZT and (f // 2) % 2 == 0:
        schall(bild, x + 10, SCHNEE_Y - 6 - hoch, phase=(f // 4) % 2)
    if u < 6:
        return (NUSS_X, SCHNEE_Y - 2)
    return None


def rabe_b(bild, f):
    """Der zweite Rabe (Blick nach links)."""
    if B_KOMMT <= f < B_LANDET:                                      # kommt von rechts oben
        t = (f - B_KOMMT) / (B_LANDET - B_KOMMT)
        x = round(B + (B_X + 6 - B) * t)
        y = round(-3 + 10 * t * t)
        rabe(bild, x, y + 4, GLEITET if t > 0.7 else flug(f), links=True)
        return
    if f >= B_FLIEGT:
        t = f - B_FLIEGT
        rabe(bild, B_STREIT + round(t * 2), SCHNEE_Y - 1 - round(t * 0.5), flug(f))
        return
    if f < B_KOMMT:
        return
    u = f - B_LANDET
    figur, hoch, x = STEHT, 0, B_X + 2
    if u < 16:                                                       # hüpft in zwei Sätzen heran
        x = B_X + 6 - 2 * (u // 8) - (2 if u % 8 >= 4 else 0)
        hoch = 1 if u % 8 in (2, 3, 4, 5) else 0
    elif 16 <= u < 22:                                               # krächzt: her damit!
        figur = KRAECHZT
    if PACKEN <= f < LOSLASSEN:
        x = B_X + zug(f)
        figur = PICKT if f < ZERREN else (ZERRT_FL if (f // 3) % 4 == 2 else ZERRT)
    elif LOSLASSEN <= f < SCHRECK:
        x = B_STREIT
        figur, hoch = streit(f - LOSLASSEN, 1)
    elif SCHRECK <= f < SCHRECK + 6:
        x, figur, hoch = B_STREIT, FLATTERT, [1, 2, 3, 3, 2, 1][f - SCHRECK]
    elif f >= SCHRECK + 6:
        x, figur = B_STREIT, VERDUTZT if f < B_FLIEGT - 4 else STEHT
    links = f < UMDREHEN                                             # dreht sich nach dem Dieb um
    rabe(bild, x, SCHNEE_Y - 1, figur, links=links, hoch=hoch)
    if u < 3:
        staub(bild, B_X + 10, u)
    if figur is KRAECHZT and (f // 2) % 2 == 0:
        schall(bild, x, SCHNEE_Y - 6 - hoch, links=True, phase=(f // 4) % 2)


def rabe_c(bild, f):
    """Der Dieb: segelt von links oben über die Streithähne, stößt auf die Nuss herab und
    steigt mit ihr steil nach rechts davon. Liefert die Lage der Nuss im Schnabel."""
    t = f - C_SCHNAPPT
    if t < 0:
        x = WEG_X - 11 + round(t * 1.2)
        y = round(max(1 - max(0, -t - 34) * 0.4, SCHNEE_Y - 2 - 0.12 * t * t))
    else:
        x = WEG_X - 11 + round(t * 1.6)
        y = round(SCHNEE_Y - 2 - 0.15 * t * t)
    if x > B or y < -4:
        return None
    rabe(bild, x, y + 2, GLEITET if t < 3 else flug(f))
    if 0 <= t < 3:
        staub(bild, WEG_X, t)
    return (x + 11, y - 1) if t >= 0 else None


def nuss_lage(f):
    """Wo die Nuss liegt, solange sie keiner im Schnabel trägt."""
    if A_LANDET + 6 <= f < ZERREN:
        return (NUSS_X, SCHNEE_Y - 2)
    if ZERREN <= f < LOSLASSEN:                                      # zwischen den Schnäbeln
        return (NUSS_X + zug(f), SCHNEE_Y - 4)
    if LOSLASSEN <= f < C_SCHNAPPT:                                  # fliegt im Bogen zur Seite
        u = min(1, (f - LOSLASSEN + 3) / WURF)
        hops = 1 if WURF <= f - LOSLASSEN + 3 < WURF + 3 else 0      # springt einmal auf
        return (round(NUSS_X + (WEG_X - NUSS_X) * u * u),           # erst steil hoch, über die Köpfe
                round(SCHNEE_Y - 4 + 2 * u - 9 * math.sin(math.pi * u)) - hops)
    return None


def bilder():
    liste = []
    for f in range(255):
        bild = Bild()
        for y, farbe in enumerate(HIMMEL):
            bild.rechteck(0, y, B, 1, farbe)
        zaun(bild)
        bild.rechteck(0, SCHNEE_Y, B, 1, KANTE)
        bild.rechteck(0, SCHNEE_Y + 1, B, 3, BODEN)
        rabe_b(bild, f)
        lage = rabe_a(bild, f)
        if C_KOMMT <= f:
            lage = rabe_c(bild, f) or lage
        lage = lage or nuss_lage(f)
        if lage:
            nuss(bild, *lage)
        liste.append(bild)
    return liste
