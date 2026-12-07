"""Fondue-Abend: großer roter Topf mit Käse auf dem Rechaud (Flamme darunter), links und rechts je
ein Esser mit langer Gabel. Die Frau links taucht ihr Brot ein, zieht es mit Käsefaden hoch – es
rutscht von der Gabel und plumpst in den Topf (Spritzer, beide erschrecken). Dann stochern beide
im Käse (beugen sich im Wechsel vor, Tropfen hüpfen), der Mann rechts fischt das Brot heraus, hält
es hoch und isst es selbst; sie holt sich ein neues Stück aus dem Brotkorb. Damit steht alles
wieder wie am Anfang – 255 Bilder, nahtlose Runde.

Sparsam gezeichnet (jedes Bild wird spaltenweise komprimiert): einfarbige Wand, Topf, Pullover,
Korb und Flamme aus gleichen Nachbarspalten, Unterarm senkrecht statt schräg, die Gabeln enden am
Topfrand (die Spitze steckt im Käse). Bewegt sind nur Gabeln, Arme, Brot und ein paar Käsetropfen.
"""
import math

from basis import HAUT, HELLBRAUN, NACHTBLAU, Bild

NAME = "fondue"
TITEL = "Fondue-Abend"
MODELL = "Fable xhigh"

WAND = NACHTBLAU
TISCH = HELLBRAUN
TOPF = (215, 0, 0)
TOPF_RAND = (255, 45, 30)                      # vorderer Rand, heller
TOPF_TIEF = (110, 0, 8)                        # hinterer Rand, Boden, Griff
KAESE = (255, 200, 0)
KAESE_HELL = (255, 245, 150)                   # Blase
BROT = (235, 205, 150)
GABEL = (185, 190, 215)
GESTELL = (90, 90, 100)
FLAMME_BLAU = (0, 80, 255)
FLAMME_ORANGE = (255, 90, 0)
FLAMME_GELB = (255, 220, 40)
KORB = (70, 34, 6)
AUGE = (50, 25, 10)
MUND = (170, 0, 20)
MUND_ZU = (120, 0, 15)
MUND_OFFEN = (70, 0, 0)

HAAR_L, PULLI_L = (215, 70, 0), (0, 70, 255)   # sie: rotes langes Haar, blauer Pullover
HAAR_R, PULLI_R = (165, 170, 195), (0, 160, 40)  # er: graues Haar, grüner Pullover

# Beide Figuren sind mit Blick nach rechts gezeichnet (er wird gespiegelt); 8 breit, Zeilen 2–14.
# Die vordere Spalte ist nur Schulter: dort setzt der Unterarm ohne Lücke an.
FRAU = ["HHHHHH..", "HHHHHHH.", "HHSSSSS.", "HHSSSSS.", "HHSSSSS.", "HHSSSSS.", "HHSSSSS.",
        "HHJJJJJJ", "HHJJJJJJ", "JJJJJJJJ", "JJJJJJJJ", "JJJJJJJJ", "JJJJJJJJ"]
MANN = ["HHHHHH..", "HHHHHHH.", "HSSSSSS.", "HSSSSSS.", "HSSSSSS.", ".SSSSSS.", ".SSSSSS.",
        "JJJJJJJJ", "JJJJJJJJ", "JJJJJJJJ", "JJJJJJJJ", "JJJJJJJJ", "JJJJJJJJ"]
X_FRAU, X_MANN, Y_FIGUR = 2, 54, 2

Y_KAESE = 6                                    # ab dieser Zeile taucht etwas im Käse unter

# Gabel der Frau: (Bild, (Hand x, Hand y, Spitze x, Spitze y))
LINKS = [(0, (11, 6, 23, 2)), (4, (11, 6, 23, 2)),
         (16, (12, 4, 27, 1)),                 # über den Topf
         (28, (11, 4, 27, 7)), (46, (11, 4, 27, 7)),      # eintauchen, rühren
         (60, (13, 3, 28, 0)), (86, (13, 3, 28, 0)),      # hochziehen – Brot fällt bei 70
         (96, (12, 3, 26, 3)),                 # schaut nach
         (106, (11, 4, 27, 7)), (136, (11, 4, 27, 7)),    # fischen
         (144, (12, 3, 27, 2)), (152, (12, 3, 27, 2)),    # nur ein Käsefaden
         (160, (11, 4, 27, 7)), (204, (11, 4, 27, 7)),
         (214, (11, 4, 24, 3)), (222, (11, 4, 24, 3)),    # schaut zu, wie er es herausholt
         (236, (11, 6, 17, 11)), (240, (11, 6, 17, 11)),  # neues Stück aus dem Korb
         (255, (11, 6, 23, 2))]
RECHTS = [(0, (52, 4, 36, 7)), (196, (52, 4, 36, 7)),
          (208, (50, 3, 35, 0)), (220, (50, 3, 35, 0)),   # gefunden, hochhalten
          (227, (47, 8, 46, 0)),                # Gabel schwenkt über die Senkrechte …
          (233, (46, 9, 54, 6)), (239, (46, 9, 54, 6)),   # … zum Mund
          (246, (47, 8, 46, 1)),                # und zurück in den Topf
          (253, (52, 4, 36, 7)), (255, (52, 4, 36, 7))]

RUTSCHT, FAELLT, PLUMPS = 62, 70, 79           # Brot wackelt, fällt, landet
X_FALL = 28


def weich(t):
    t = max(0.0, min(1.0, t))
    return t * t * (3 - 2 * t)


def spur(punkte, f):
    """Weich zwischen den Stützpunkten überblendete Werte."""
    for (f0, a), (f1, b) in zip(punkte, punkte[1:]):
        if f0 <= f <= f1:
            t = weich((f - f0) / (f1 - f0))
            return [x + (y - x) * t for x, y in zip(a, b)]
    return list(punkte[-1][1])


def rampe(f, an, aus, breite=5):
    """0…1: zwischen an und aus eingeschaltet, mit weichen Rändern."""
    return max(0.0, min(1.0, (f - an) / breite, (aus - f) / breite))


def gabel_links(f):
    """Beim Stochern pumpt die Hand auf und ab (die Spitze steckt im Käse)."""
    hx, hy, tx, ty = spur(LINKS, f)
    stochern = 0.7 * rampe(f, 28, 46) + 1.0 * rampe(f, 106, 136) + 1.0 * rampe(f, 160, 204)
    d = stochern * math.sin(2 * math.pi * f / 17 + math.pi)
    zittern = (0, 1, 0, -1)[(f - RUTSCHT) // 2 % 4] if RUTSCHT <= f < FAELLT else 0
    vor = 1 if stochern >= 1 and d > 0.2 else 0                      # beugt sich beim Zustoßen vor
    return round(hx) + vor, round(hy + d), round(tx + zittern), round(ty), vor


def gabel_rechts(f):
    hx, hy, tx, ty = spur(RECHTS, f)
    stochern = 0.7 * rampe(f, -9, 100) + 1.0 * rampe(f, 104, 196)
    d = stochern * math.sin(2 * math.pi * f / 17)
    vor = 1 if stochern >= 1 and d > 0.2 else 0
    return round(hx) - vor, round(hy + d), round(tx), round(ty), vor


def im_kaese(x, y):
    """Vom Käse oder von der Topfwand verdeckt."""
    return (y >= Y_KAESE and 23 <= x <= 40) or (y > Y_KAESE and 22 <= x <= 41)


def gabel(bild, hx, hy, tx, ty):
    n = max(abs(tx - hx), abs(ty - hy), 1)
    for i in range(n + 1):
        x, y = round(hx + (tx - hx) * i / n), round(hy + (ty - hy) * i / n)
        if not im_kaese(x, y):
            bild.setze(x, y, GABEL)


def brot(bild, x, y, kaese=False, breite=3):
    """Brotstück 3×2 (oben links x-1, y); mit Käse ist die untere Zeile gelb. Was im Käse steckt, fehlt."""
    for dy in range(2):
        for dx in range(breite):
            if not im_kaese(x - 1 + dx, y + dy):
                bild.setze(x - 1 + dx, y + dy, KAESE if kaese and dy else BROT)


def faden(bild, x, y):
    """Käsefaden von der Brotunterkante bis zum Käse."""
    for yy in range(y, Y_KAESE):
        bild.setze(x, yy, KAESE)


def figur(bild, zeilen, x0, haar, pulli, mund, spiegeln, hoch=0):
    y0 = Y_FIGUR - hoch
    bild.figur(x0, y0, zeilen, {"H": haar, "S": HAUT, "J": pulli}, spiegeln)
    if hoch:
        bild.rechteck(x0, 14, 8, 1, pulli)

    def px(dx, dy, farbe):
        bild.setze(x0 + (7 - dx if spiegeln else dx), y0 + dy, farbe)

    px(4, 3, AUGE)
    px(6, 3, AUGE)
    if mund == "lach":
        px(4, 5, MUND)
        px(5, 5, MUND)
    elif mund == "oh":
        for dx in (4, 5):
            px(dx, 4, MUND_OFFEN)
            px(dx, 5, MUND_OFFEN)
    else:                                       # zu
        px(5, 5, MUND_ZU)


def arm(bild, hx, hy, pulli, richtung, vor=0):
    """Unterarm senkrecht vor der Schulter (zwei gleiche Spalten), oben die Hand 2×2 am Gabelende;
    greift die Hand weiter vor, kommt ein waagerechter Oberarm dazu. richtung +1: Frau, -1: Mann."""
    x0 = hx - 1 if richtung > 0 else hx                              # linke Spalte von Hand und Unterarm
    if richtung > 0:
        bild.rechteck(10 + vor, 10, max(0, x0 - 10 - vor), 2, pulli)
    else:
        bild.rechteck(x0 + 2, 10, max(0, 54 - vor - x0 - 2), 2, pulli)
    bild.rechteck(x0, hy + 2, 2, max(0, 12 - hy - 2), pulli)
    bild.rechteck(x0, hy, 2, 2, HAUT)


def kulisse(bild, f):
    bild.rechteck(0, 15, 64, 1, TISCH)
    # Rechaud: zwei Beine, Brenner, Flamme (sechs gleiche Spalten, flackert zwischen gelb und orange)
    for x in (23, 39):
        bild.rechteck(x, 12, 2, 3, GESTELL)
    bild.rechteck(29, 14, 6, 1, GESTELL)
    bild.rechteck(29, 13, 6, 1, FLAMME_BLAU)
    bild.rechteck(29, 12, 6, 1, FLAMME_GELB if "YYYOYYOOYYYOYOO"[f % 15] == "Y" else FLAMME_ORANGE)
    # Topf
    bild.rechteck(25, 5, 14, 1, TOPF_TIEF)                           # hinterer Rand
    bild.rechteck(23, 6, 18, 1, TOPF)
    bild.rechteck(25, 6, 14, 1, KAESE)
    bild.rechteck(22, 7, 20, 1, TOPF)
    bild.rechteck(23, 7, 18, 1, KAESE)
    bild.rechteck(22, 8, 20, 1, TOPF_RAND)
    bild.rechteck(22, 9, 20, 2, TOPF)
    bild.rechteck(23, 11, 18, 1, TOPF)
    # Brotkorb
    bild.rechteck(14, 13, 6, 2, KORB)                                # sechs gleiche Spalten
    bild.rechteck(14, 12, 6, 1, BROT)


def blase(bild, f):
    """Alle 17 Bilder platzt an anderer Stelle eine Käseblase."""
    n, t = divmod(f, 17)
    if t < 6:
        bild.setze(24 + (n * 7 + 3) % 16, 7, KAESE_HELL)


def spritzer(bild, t):
    """Vier Käsetropfen fliegen vom Einschlag im Bogen nach außen."""
    for vx, vy in ((-0.55, 1.1), (-0.25, 1.4), (0.3, 1.3), (0.6, 1.0)):
        x = X_FALL + vx * t
        y = Y_KAESE - (vy * t - 0.13 * t * t)
        if y < Y_KAESE:
            bild.setze(x, y, KAESE)


def tropfen(bild, f):
    """Beim Fischen hüpft bei jedem Zustoßen ein Käsetropfen aus dem Topf."""
    n, t = divmod(f, 17)
    for seite, start, an, aus in ((0, 13, 106, 136), (0, 13, 160, 204), (1, 4, 104, 196)):
        k = t - start
        if an + 5 <= f < aus and 0 <= k < 6:
            x = 38 - n % 3 if seite else 25 + n % 3
            bild.setze(x, (4, 3, 2, 2, 3, 4)[k], KAESE)


def mund_links(f):
    if RUTSCHT + 2 <= f < 104 or 204 <= f < 224:
        return "oh"
    return "zu" if 104 <= f < 236 else "lach"


def mund_rechts(f):
    if FAELLT + 2 <= f < 92:
        return "oh"
    if 106 <= f < 198:
        return "zu"
    if 233 <= f < 251:                                               # abbeißen, kauen
        return ("oh", "zu")[(f - 233) // 3 % 2]
    return "lach"


def bilder():
    liste = []
    for f in range(255):
        bild = Bild(WAND)
        kulisse(bild, f)
        blase(bild, f)
        tropfen(bild, f)
        schreck = 1 if PLUMPS <= f < PLUMPS + 4 else 0
        lhx, lhy, ltx, lty, lvor = gabel_links(f)
        rhx, rhy, rtx, rty, rvor = gabel_rechts(f)
        figur(bild, FRAU, X_FRAU + lvor, HAAR_L, PULLI_L, mund_links(f), False, schreck)
        figur(bild, MANN, X_MANN - rvor, HAAR_R, PULLI_R, mund_rechts(f), True, schreck)

        # Gabeln: was im Topf steckt, verdeckt der Käse
        gabel(bild, lhx, lhy, ltx, lty)
        gabel(bild, rhx, rhy, rtx, rty)

        # Brot der Frau
        if f >= 238 or f < 28:                                       # frisch aus dem Korb
            brot(bild, ltx, lty)
        elif 46 <= f < FAELLT:                                       # mit Käse, am Faden
            unten = 1 if f >= RUTSCHT + 4 else 0
            brot(bild, ltx, lty + unten, kaese=True)
            faden(bild, ltx, lty + unten + 2)
        elif FAELLT <= f < PLUMPS:                                   # fällt
            y = 1 + 5 * ((f - FAELLT) / (PLUMPS - FAELLT)) ** 2
            brot(bild, X_FALL, round(y), kaese=True)
        elif PLUMPS <= f < PLUMPS + 14:                              # schwimmt kurz, versinkt
            t = f - PLUMPS
            breite = 3 if t < 7 else (2 if t < 11 else 1)
            bild.rechteck(X_FALL - 1, Y_KAESE, breite, 1, BROT)
        if PLUMPS <= f < PLUMPS + 12:
            spritzer(bild, f - PLUMPS + 1)
        if 138 <= f < 158 and lty < Y_KAESE - 1:                     # Fehlgriff: nur ein Faden
            faden(bild, ltx, lty + 1)

        # Brot des Mannes: herausgefischt, hochgehalten, gegessen
        if 198 <= f < 239:
            breite = 3 if f < 235 else (2 if f < 237 else 1)
            brot(bild, rtx, rty, kaese=True, breite=breite)
            if f < 222:
                faden(bild, rtx, rty + 2)

        arm(bild, lhx, lhy, PULLI_L, 1, lvor)
        arm(bild, rhx, rhy, PULLI_R, -1, rvor)
        liste.append(bild)
    return liste
