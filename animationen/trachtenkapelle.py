"""Trachtenkapelle im Schnee: Vor einem verschneiten Schwarzwaldhaus spielt eine kleine Blaskapelle
in Tracht – links der Posaunist (der Zug fährt aus und ein), die Klarinettistin mit dem Bollenhut,
der Trompeter und rechts an der Hausecke der kleine, runde Tubist; die Männer mit schwarzem
Hut, roter Weste und weißen Strümpfen, alle Instrumente glänzen gold. Sie spielen im Takt und wippen
mit, bunte Noten steigen in den Abendhimmel, die Tuba macht bei jedem Schlag ein Wölkchen. Dann holt
der Tubist tief Luft und bläst einen gewaltigen Ton gegen das Vordach: Der Schnee am Dachrand zittert,
schiebt sich über die Dachkante, bricht ab und landet als weiße Haube auf seinem Hut. Die anderen
setzen ab und lachen, dass sie wackeln; er aber bläst unbeirrt weiter, und bald spielen alle wieder
mit. Nach und nach wird das kahle Stück am Dach wieder weiß, und zum Schluss schüttelt der Tubist
die Haube ab – Anfang und Ende zeigen dasselbe Bild, 255 Bilder (Geschichte „Schwarzwald“).

0–100    alle spielen, wippen im 15er-Takt, Noten steigen
100–110  der Tubist holt Luft (wippt nicht mehr); 110 der große Tuba-Stoß
114–122  der Schnee am Dachrand zittert; 122–134 schiebt er sich über die Kante, 134–140 fällt er, 140 plumps
140–178  die anderen lachen; ab 156 spielt der Tubist mit der Haube weiter, ab 178 wieder alle
192/214  das kahle Dachstück wird wieder weiß; 222–234 er schüttelt die Haube ab

Sparsam gezeichnet (29.11.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum ein Himmel in einer Farbe ohne Sterne und Flocken
(drei Flocken kosteten 2,3 KB), das Haus aus Rechtecken mit glatter Dachkante und zwei gleichen
Fenstern (Eckpfosten und Dachschräge kosteten zusammen rund 5 KB), Posaunist und Trompeter mit
demselben spiegelgleichen Körper, die Instrumente aus waagerechten Linien, die Musikantin von vorn
(Bollenhut aus gleichen Spaltenpaaren) und höchstens zwei, drei Noten zugleich. Das Hausholz sehr
dunkel (auf den LEDs Holzbraun), die schwarzen Hüte stehen als Schattenriss vor dem blauen
Abendhimmel. Kein Text.
"""
import math

from basis import B, BRAUN, GELB, GOLD, HAUT, HELLBRAUN, Bild, dimmen

NAME = "trachtenkapelle"
TITEL = "Trachtenkapelle im Schnee"
MODELL = "Opus 5.5 hoch"

RUNDE = 255
TAKT = 15                                      # 17 Takte je Runde; im ersten Drittel wippen alle

# ── Farben ─────────────────────────────────────────────────────────
HIMMEL = (10, 16, 62)
KANTE = (215, 225, 250)                        # Schneedecke oben
BODEN = (100, 112, 160)
DACHSCHNEE = (160, 172, 215)
SCHINDEL = HELLBRAUN                           # kahles Dach und Dachbrett, sehr dunkel
WAND = BRAUN
FENSTER = (255, 175, 40)
HAUCH = (120, 130, 175)                        # Tuba-Wölkchen
NOTEN_FARBEN = [(255, 0, 60), (0, 210, 255), (255, 0, 200), (60, 255, 60), (255, 230, 0), (170, 60, 255)]

TRACHT = {"k": (0, 0, 0), "h": HAUT, "a": (90, 20, 20), "w": (225, 228, 240), "r": (230, 0, 0),
          "s": (0, 0, 0), "l": (225, 228, 240), "f": (0, 0, 0), "g": GOLD, "G": GELB,
          "b": (110, 0, 230), "R": (255, 0, 0), "W": (240, 240, 250)}

# Mann (Blick nach rechts, spiegelgleich): k Hut, h Gesicht, w Hemdärmel, r Weste, s Kniebundhose,
# l weiße Strümpfe, f Schuhe
MANN = [".kkk.", "kkkkk", ".hhh.", ".hhh.", "wrrrw", ".rrr.", ".sss.", ".l.l.", ".f.f."]
# Musikantin von vorn mit Bollenhut (R Bollen, W Hut), schwarzes Mieder und Rock, b Schürze;
# die Klarinette hält sie senkrecht vor sich
FRAU = [".R.R.R.", "RWRWRWR", "WWWWWWW", "..hhh..", "..hhh..", ".wsssw.", "..sbs..", ".ssbss.",
        "..l.l..", "..f.f.."]
# kleiner runder Tubist von vorn: Tuba vor dem Bauch, Trichter rechts neben dem Kopf
TUBIST = [".kkk.GG", "kkkkkgg", ".hhh.g.", ".hhh.g.", "wrgggg.", ".rggg..", ".l..l..", ".f..f.."]
HAUBE = [".WWW...", "WWWWW.."]                 # Schnee auf dem Hut des Tubisten

# Haus rechts: Dachschnee bis Zeile 3 (oben links abgewalmt), Dachbrett in Zeile 4, Wand darunter
DACH_LINKS = {0: 45, 1: 44, 2: 44, 3: 44}
TRAUFE_Y, TRAUFE_X = 4, 44
WAND_X = 44
LAWINE = [(x, y) for y in (2, 3) for x in range(44, 48)]          # das Schneebrett an der Dachecke

# Musikanten: linke Spalte (Füße stehen in Zeile 13)
POS_X, FRAU_X, TROMP_X, TUBA_X = 1, 16, 25, 37
BODEN_Y = 13

STOSS, RUTSCH, FLUG, PLUMPS = 110, 122, 134, 140
TUBA_WIEDER, ALLE_WIEDER = 156, 178
ABSCHUETTELN = 222


def zeichne(bild, x0, zeilen, farben, dip, ersetzen=None):
    """Figur mit Füßen auf BODEN_Y; beim Wippen sackt alles über den Schuhen eine Zeile ab
    (die Strümpfe verschwinden, die Knie sind gebeugt). Liefert die oberste Zeile."""
    oben = BODEN_Y - len(zeilen) + 1
    for dy, zeile in enumerate(zeilen[:-2] if dip else zeilen[:-1]):
        for dx, c in enumerate(zeile):
            if c != ".":
                c = (ersetzen or {}).get((dx, dy), c)
                bild.setze(x0 + dx, oben + dy + dip, farben[c])
    for dx, c in enumerate(zeilen[-1]):
        if c != ".":
            bild.setze(x0 + dx, BODEN_Y, farben[c])
    return oben + dip


def note(bild, x, y, farbe, fahne):
    """Note: Kopf zwei breit unten, Hals rechts, mit oder ohne Fähnchen."""
    bild.rechteck(x, y + 2, 2, 1, farbe)
    bild.rechteck(x + 1, y, 1, 2, farbe)
    if fahne:
        bild.setze(x + 2, y, farbe)


def spielen(f):
    """Spielen die drei linken Musikanten gerade?"""
    return not (PLUMPS <= f < ALLE_WIEDER)


def tuba_spielt(f):
    return not (STOSS <= f < TUBA_WIEDER)


# Noten: je Takt eine, jeden zweiten Takt eine zweite; die Musikanten reihum (Startbild, Musikant 0–3)
NOTEN = ([(t * TAKT + 2, t % 4) for t in range(RUNDE // TAKT)]
         + [(t * TAKT + 9, (t + 2) % 4) for t in range(1, RUNDE // TAKT, 2)])
NOTEN_LEBEN = 32
SCHALLTRICHTER = {0: (POS_X + 8, 5), 1: (FRAU_X + 4, 3), 2: (TROMP_X + 9, 6), 3: (TUBA_X + 5, 4)}


def bilder():
    liste = []
    for f in range(RUNDE):
        bild = Bild(HIMMEL)

        # ── Haus ──
        for y, x0 in DACH_LINKS.items():
            for x in range(x0, B):
                bild.setze(x, y, KANTE if y == 0 else DACHSCHNEE)
        bild.rechteck(TRAUFE_X, TRAUFE_Y, B - TRAUFE_X, 1, SCHINDEL)
        bild.rechteck(WAND_X, TRAUFE_Y + 1, B - WAND_X, BODEN_Y - TRAUFE_Y, WAND)
        for fx in (51, 58):
            bild.rechteck(fx, 7, 3, 2, FENSTER)
            bild.rechteck(fx, 9, 3, 1, KANTE)                        # Schnee auf dem Sims
        # Dachlawine: zittert, rutscht, fliegt; das kahle Stück wird wieder weiß
        if RUTSCH <= f < 214:
            for x, y in LAWINE:
                if f < 192 or (x + y) % 2:
                    bild.setze(x, y, SCHINDEL)
        elif 114 <= f < RUTSCH and f % 2:                            # zittert
            bild.setze(43, 3, KANTE)
        if RUTSCH <= f < FLUG:                                       # schiebt sich über die Kante
            schritt = 1 + (f - RUTSCH) // 4
            for x, y in LAWINE:
                bild.setze(x - schritt, y + (schritt == 3 and x - schritt < 43), KANTE)
        elif FLUG <= f < PLUMPS:                                     # bricht ab und fällt
            t = (f - FLUG + 1) / (PLUMPS - FLUG)
            lx = round(41 - 3 * t)
            ly = round(4 + 2 * t * t)
            bild.rechteck(lx, ly - 2, 4, 2, KANTE)

        # ── Boden ──
        bild.rechteck(0, 14, B, 1, KANTE)
        bild.rechteck(0, 15, B, 1, BODEN)

        # ── Musikanten ──
        im_takt = f % TAKT < 5
        lachen = PLUMPS <= f < ALLE_WIEDER
        mund = "a" if lachen else "h"

        def dip(k):
            if lachen:
                return (f // 2 + k) % 2                              # schütteln sich vor Lachen
            return 1 if im_takt else 0

        # Posaunist: der Zug fährt im Takt aus und ein
        oben = zeichne(bild, POS_X, MANN, TRACHT, dip(0), {(2, 3): mund})
        zug = round(6 + 3 * math.sin(2 * math.pi * f / (2 * TAKT))) if spielen(f) else 4
        bild.rechteck(POS_X + 4, oben + 2, 4, 1, GOLD)                  # Schallstück
        bild.rechteck(POS_X + 8, oben + 1, 1, 3, GELB)                  # Trichter
        bild.rechteck(POS_X + 4, oben + 3, 1, 1, GOLD)                  # Mundstück
        bild.rechteck(POS_X + 4, oben + 4, zug + 1, 1, GOLD)            # Zug
        # Klarinettistin mit Bollenhut, Klarinette senkrecht; beim Lachen abgesetzt
        oben = zeichne(bild, FRAU_X, FRAU, TRACHT, dip(1), {(3, 4): mund})
        ab = 1 if lachen else 0
        bild.rechteck(FRAU_X + 3, oben + 4 + ab, 1, 4, GOLD)
        bild.rechteck(FRAU_X + 2, oben + 8 + ab, 3, 1, GELB)            # Becher
        # Trompeter
        oben = zeichne(bild, TROMP_X, MANN, TRACHT, dip(0), {(2, 3): mund})
        bild.rechteck(TROMP_X + 4, oben + 3, 5, 1, GOLD)
        bild.rechteck(TROMP_X + 9, oben + 2, 1, 3, GELB)                # Trichter
        # Tubist
        if 100 <= f < STOSS or not tuba_spielt(f):                   # holt Luft / steht verdutzt
            d = 0
        else:
            d = 1 if im_takt else 0
        wackel = (1 if f % 4 < 2 else -1) if ABSCHUETTELN - 6 <= f < ABSCHUETTELN else 0
        oben = zeichne(bild, TUBA_X + wackel, TUBIST, TRACHT, d)
        if PLUMPS <= f < ABSCHUETTELN:
            bild.figur(TUBA_X + wackel, oben - 2, HAUBE, TRACHT)
        elif ABSCHUETTELN <= f < ABSCHUETTELN + 10:                  # Brocken fallen links und rechts
            t = f - ABSCHUETTELN
            y = round(oben - 1 + t * 0.9)
            if y < 14:
                bild.rechteck(TUBA_X - 1 - t // 3, y, 2, 1, KANTE)
                bild.rechteck(TUBA_X + 4 + t // 3, y, 2, 1, KANTE)
        # Tuba-Wölkchen im Takt, beim großen Stoß eine Wolke gegen das Vordach
        bx, by = TUBA_X + 5, oben - 1
        if STOSS <= f < STOSS + 10:
            t = f - STOSS
            for k in range(min(t + 1, 4)):
                bild.rechteck(bx - k // 2, by - k, 2 + k, 1, dimmen(KANTE, 0.9 - 0.15 * k))
        elif tuba_spielt(f) and f % TAKT < 4:
            bild.setze(bx + 1, by - f % TAKT // 2, HAUCH)
        if PLUMPS <= f < PLUMPS + 6:                                 # Schnee stiebt beim Aufprall
            t = f - PLUMPS
            for sx in (-2 - t, 6 + t):
                bild.setze(TUBA_X + sx, oben - 2 + t // 2, dimmen(KANTE, 0.8))

        # ── Noten ──
        for start, wer in NOTEN:
            a = (f - start) % RUNDE
            if a >= NOTEN_LEBEN:
                continue
            if not (tuba_spielt(start) if wer == 3 else spielen(start)) or STOSS - 8 <= start < STOSS + 8:
                continue
            x0, y0 = SCHALLTRICHTER[wer]
            x = x0 + round(a * (-0.15 if wer == 3 else 0.1) + math.sin(a / 5 + wer))   # Tuba-Noten weg vom Dach
            y = y0 - 1 - round(a * 0.35)
            if y > -3:
                note(bild, x, y, NOTEN_FARBEN[(start // 5) % len(NOTEN_FARBEN)], (start // 7) % 2)
        if STOSS <= f < STOSS + 22:                                  # der große Ton: dicke Note
            a = f - STOSS
            note(bild, TUBA_X + 3 - a // 4, 3 - a // 3, GELB, True)

        liste.append(bild)
    return liste
