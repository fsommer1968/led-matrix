"""Flockenfänger: Ein Kind mit Bommelmütze steht abends im verschneiten Dorf im Schneefall, legt den
Kopf in den Nacken und streckt die Zunge heraus. Die erste dicke Flocke landet ihm auf der Nase
(es schüttelt sie ab), der zweiten läuft es mit herausgestreckter Zunge hinterher, sie schwebt
aber immer ein Stück voraus und sinkt in den Schnee (Kopf hängt). Die dritte setzt sich genau auf
die Zungenspitze – das Kind dreht sich nach vorn, strahlt und hüpft mit erhobenen Armen.
Kein Text – 255 Bilder.

0–14     steht, blinzelt, schaut hinauf
14–52    Zunge heraus, läuft der ersten Flocke entgegen – zu weit: sie landet auf der Nase
52–76    blinzelt, schüttelt den Kopf, die Flocke fällt in den Schnee
76–134   dreht sich um, läuft der zweiten nach links hinterher und streckt sich; sie sinkt vor ihm
         in den Schnee und schmilzt weg, der Kopf hängt
134–184  dreht sich zurück, wartet mit der Zunge: die dritte schwebt genau auf die Spitze
184–240  Funken springen ab, es schmeckt, dreht sich nach vorn, strahlt und hüpft dreimal
240–255  steht wieder da wie am Anfang

Die Runde schließt ohne Sprung: Am Ende steht das Kind wieder an seinem Platz und schaut nach
rechts, die leisen Flocken im Hintergrund fallen im Takt von 255 Bildern über die Naht hinweg.

Sparsam gezeichnet: Die Matrix speichert nur 80 KB je Animation, jedes Bild wird einzeln und
spaltenweise komprimiert. Darum Himmel und Schnee als waagerechte Bänder, die Häuser im Hintergrund
mit Dachstufen aus je zwei gleichen Spalten, eine schlanke Laterne, neun leise Flocken (hinter allem, meist sind
weniger zu sehen) und immer nur eine dicke.
"""
import math

from basis import B, GELB, HAUT, HELLBRAUN, NACHTBLAU, ROT, WEISS, Bild

NAME = "flockenfaenger"
TITEL = "Kind fängt Schneeflocken mit der Zunge"

KANTE = (215, 225, 250)                        # Oberkante des Schnees
KOERPER = (90, 102, 155)                       # Schnee darunter, gedämpft (große Fläche)
DACH = (150, 160, 200)                         # Schnee auf den Dächern im Hintergrund
FLOCKE = (95, 105, 150)                        # leise Flocken im Hintergrund
ARM = (150, 170, 230)                          # Arme der dicken Flocke
WAND = HELLBRAUN                               # Holzhäuser, dunkel gehalten (sonst leuchten sie orange)
TURM = (50, 52, 70)
FENSTER = (255, 190, 40)
LAMPE = (255, 200, 70)
MAST = (60, 60, 72)
LATERNE_X = 49

FARBEN = {"p": WEISS, "m": ROT, "w": WEISS, "h": HAUT, "a": (50, 25, 10), "s": (0, 190, 70),
          "j": (0, 110, 255), "g": ROT, "b": (60, 64, 110), "o": (110, 0, 10), "t": (255, 40, 110),
          "l": (150, 0, 20), "f": WEISS}

# Kind von der Seite (Blick nach rechts), 11 breit, der Körper in den Spalten 1–6
MUETZE = ["...pp......",
          "..mmmm.....",
          ".mmmmmm....",
          ".wwwwww...."]
KOPF_STEHT = MUETZE + ["..hhhah....",
                       "..hhhhhh...",
                       "..hhhhh....",
                       "..sssss...."]
KOPF_ZU = MUETZE + ["..hhhhh...."] + KOPF_STEHT[5:]                        # Augen zu
NACKEN = ["..pp.......",                       # Kopf im Nacken: die Mütze rutscht nach hinten
          ".mmmm......",
          "mmmmww.....",
          "mmwwhha...."]
KOPF_HOCH = NACKEN + ["wwhhhhhh...",           # Mund noch zu
                      "..hhhhh....",
                      "..hhhhh....",
                      "..sssss...."]
KOPF_FANG = NACKEN + ["wwhhhhhh.t.",           # Mund auf, Zunge heraus
                      "..hhhhott..",
                      "..hhhhh....",
                      "..sssss...."]
KOPF_STRECKT = NACKEN + ["wwhhhhhh..t",        # … und noch ein Stück weiter
                         "..hhhhottt.",
                         "..hhhhh....",
                         "..sssss...."]
KOPF_HAT = NACKEN + ["wwhhhhhh.f.",            # die Flocke sitzt auf der Zungenspitze
                     "..hhhhott..",
                     "..hhhhh....",
                     "..sssss...."]
KOPF_SCHMECKT = NACKEN[:3] + ["mmwwhhh....",   # Mund zu, Augen zu
                              "wwhhhhhh...",
                              "..hhhhh....",
                              "..hhhhh....",
                              "..sssss...."]
KOPF_UNTEN = ["...........",                   # Kopf hängt
              "....pp.....",
              "..mmmm.....",
              ".mmmmmm....",
              ".wwwwww....",
              "..hhhah....",
              "..hhhhhh...",
              "..sssss...."]
RUMPF = [".jjjjjj....",
         ".jjjgjj....",
         ".jjjjjj...."]
BEINE = [["..bb.bb....", "..bb.bb...."],       # steht
         ["..bb.bb....", ".bb...bb..."],       # Schritt
         ["...bbb.....", "...bbb....."]]
# von vorn: lacht; beim Hüpfen die Arme hoch
VORN = MUETZE + [".hahhah....",
                 ".hllllh....",
                 ".hhllhh....",
                 "..ssss.....",
                 ".jjjjjj....",
                 "gjjjjjjg...",
                 ".jjjjjj....",
                 "..bb.bb....",
                 "..bb.bb...."]
JUBEL = ["...pp......",
         "g.mmmm.g...",
         "jmmmmmmj...",
         "jwwwwwwj...",
         "jhahhahj...",
         ".hllllh....",
         ".hhllhh....",
         "..ssss.....",
         ".jjjjjj....",
         ".jjjjjj....",
         ".jjjjjj....",
         "..bb.bb....",
         ".bb...bb..."]

FUSS = 13                                      # unterste Zeile des Kindes; Schnee in Zeile 14 und 15
OBEN = FUSS - 12                               # oberste Zeile des Kindes
ZUNGE = OBEN + 4                               # Zeile der Zungenspitze (5 Spalten rechts der Mitte)

# ── Ablauf (Bildnummern) ───────────────────────────────────────────
PLATZ, RECHTS, LINKS = 32, 40, 26              # Mitte des Kindes: am Anfang und Ende, bei Flocke 1, bei Flocke 2
# Weg des Kindes: (Bild, Mitte); dazwischen gleichmäßig
WEG = [(0, PLATZ), (16, PLATZ), (40, RECHTS), (82, RECHTS), (110, LINKS), (142, LINKS), (160, PLATZ),
       (255, PLATZ)]
NASE, SCHUETTELT, AB = 50, 62, 66              # erste Flocke: landet auf der Nase, wird abgeschüttelt
UM, LINKS_LOS, LINKS_HALT, LIEGT, WEG_IST_SIE = 78, 82, 110, 124, 134
ZURUECK, TREFFER, SCHMECKT, STRAHLT, HUEPFT, FERTIG = 134, 184, 190, 196, 200, 240
SPRUNG = 11                                    # Bilder je Hüpfer, drei Hüpfer
FUNKEN = [(-7, 3), (7, 1), (9, 8), (-6, 9), (8, 5), (-9, 0)]        # um das Kind, wenn es strahlt
# leise Flocken: Spalte, Fallen in Fünfzehntel-Zeilen je Bild (255 Bilder = ganze Umläufe über 17 Zeilen), Phase
LEISE = [(9, 4, 3), (17, 6, 8), (21, 4, 11), (28, 5, 7), (34, 4, 5), (38, 6, 0), (46, 4, 14),
         (52, 5, 2), (60, 5, 9)]


def linear(punkte, f):
    """Wert zwischen Stützstellen (Bild, Wert …), gleichmäßig; davor/danach der Randwert."""
    if f <= punkte[0][0]:
        return punkte[0][1:]
    for (f0, *a), (f1, *b) in zip(punkte, punkte[1:]):
        if f0 <= f <= f1:
            t = (f - f0) / (f1 - f0)
            return tuple(x + (y - x) * t for x, y in zip(a, b))
    return punkte[-1][1:]


def kind(bild, mitte, kopf, beine=0, links=False, kopf_dx=0):
    """Kind von der Seite; mitte = Spalte 4 der Figur (beim Blick nach links gespiegelt)."""
    x0 = mitte - 7 if links else mitte - 4
    bild.figur(x0, OBEN + 8, RUMPF + BEINE[beine], FARBEN, spiegeln=links)
    bild.figur(x0 + kopf_dx, OBEN, kopf, FARBEN, spiegeln=links)


def dicke_flocke(bild, x, y, arme=True):
    """Weißer Kern, vier blassere Arme – die Arme nur vor dem Himmel (nie über dem Kind)."""
    x, y = round(x), round(y)
    if arme:
        for dx, dy in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            if bild.hole(x + dx, y + dy) == NACHTBLAU:
                bild.setze(x + dx, y + dy, ARM)
    bild.setze(x, y, WEISS)


def dorf(bild):
    """Hintergrund: Haus und Kirchturm links, Laterne und Haus rechts; die Mitte bleibt frei."""
    bild.rechteck(0, 9, 8, 5, WAND)                                  # Haus links
    bild.rechteck(0, 8, 9, 1, DACH)
    bild.rechteck(1, 7, 6, 1, DACH)
    bild.rechteck(3, 6, 2, 1, DACH)
    bild.rechteck(1, 10, 2, 2, FENSTER)
    bild.rechteck(5, 10, 2, 2, FENSTER)
    bild.rechteck(11, 5, 3, 9, TURM)                                 # Kirchturm
    bild.rechteck(11, 4, 3, 1, DACH)
    bild.rechteck(12, 2, 1, 2, DACH)
    bild.rechteck(12, 7, 1, 2, FENSTER)
    bild.rechteck(54, 9, 10, 5, WAND)                                # Haus rechts
    bild.rechteck(53, 8, 11, 1, DACH)
    bild.rechteck(55, 7, 8, 1, DACH)
    bild.rechteck(57, 6, 4, 1, DACH)
    bild.rechteck(55, 10, 2, 2, FENSTER)
    bild.rechteck(61, 10, 2, 2, FENSTER)
    bild.rechteck(LATERNE_X, 6, 1, 8, MAST)                          # Laterne (vorn, groß)
    bild.rechteck(LATERNE_X - 1, 4, 3, 2, LAMPE)
    bild.rechteck(LATERNE_X - 1, 3, 3, 1, KANTE)


def bilder():
    liste = []
    for f in range(255):
        bild = Bild(NACHTBLAU)
        for x, tempo, phase in LEISE:                                # leise Flocken, hinter allem
            y = (phase + f * tempo / 15) % 17 - 1
            bild.setze(x + round(math.sin(2 * math.pi * (3 * f / 255) + phase)), y, FLOCKE)
        dorf(bild)
        bild.rechteck(0, 14, B, 1, KANTE)
        bild.rechteck(0, 15, B, 1, KOERPER)

        mitte = round(linear(WEG, f)[0])
        geht = linear(WEG, f)[0] != linear(WEG, f + 1)[0]
        schritt = (1 + (f // 3) % 2) if geht else 0
        if f < 8:                                                    # steht, schaut
            kind(bild, mitte, KOPF_ZU if 3 <= f < 5 else KOPF_STEHT)
        elif f < 14:                                                 # entdeckt die erste Flocke
            kind(bild, mitte, KOPF_HOCH)
        elif f < NASE + 2:                                           # läuft ihr entgegen – zu weit
            kind(bild, mitte, KOPF_FANG, schritt)
        elif f < SCHUETTELT:                                         # Flocke auf der Nase: blinzelt
            kind(bild, mitte, KOPF_ZU if (f - NASE) % 5 >= 3 else KOPF_STEHT)
        elif f < SCHUETTELT + 8:                                     # schüttelt den Kopf
            kind(bild, mitte, KOPF_ZU, kopf_dx=1 if (f // 2) % 2 else -1)
        elif f < 74:
            kind(bild, mitte, KOPF_STEHT)
        elif f < UM:                                                 # schaut wieder hinauf
            kind(bild, mitte, KOPF_HOCH)
        elif f < LINKS_LOS:                                          # da links!
            kind(bild, mitte, KOPF_HOCH, links=True)
        elif f < LINKS_HALT:                                         # hinterher
            kind(bild, mitte, KOPF_FANG, schritt, links=True)
        elif f < LINKS_HALT + 8:                                     # streckt sich – reicht nicht
            kind(bild, mitte, KOPF_STRECKT, links=True)
        elif f < ZURUECK:                                            # Kopf hängt
            kind(bild, mitte, KOPF_STEHT if f < LINKS_HALT + 11 else KOPF_UNTEN, links=True)
        elif f < ZURUECK + 4:                                        # dreht sich zurück
            kind(bild, mitte, KOPF_STEHT)
        elif f < ZURUECK + 8:
            kind(bild, mitte, KOPF_HOCH)
        elif f < TREFFER:                                            # dritte Flocke: wartet darunter
            kind(bild, mitte, KOPF_FANG, schritt)
        elif f < SCHMECKT:                                           # getroffen!
            kind(bild, mitte, KOPF_HAT)
        elif f < STRAHLT:                                            # schmeckt
            kind(bild, mitte, KOPF_SCHMECKT)
        elif f < FERTIG:                                             # strahlt und hüpft dreimal
            t = f - HUEPFT
            hoch = round(2.3 * abs(math.sin(t / SPRUNG * math.pi))) if 0 <= t < 3 * SPRUNG else 0
            bild.figur(mitte - 4, OBEN - hoch, JUBEL if hoch else VORN, FARBEN)
            for k, (dx, dy) in enumerate(FUNKEN):                    # Funkeln ringsum, zwei Gruppen im Wechsel
                if (f // 4 + k) % 2 and f < FERTIG - 4:
                    bild.setze(mitte + dx, OBEN + dy, GELB)
        else:
            kind(bild, mitte, KOPF_ZU if 247 <= f < 249 else KOPF_STEHT)

        # ── die drei dicken Flocken ──
        if 4 <= f < NASE:                                            # 1: schwebt herab …
            x, y = linear([(4, RECHTS + 8, -2), (NASE, RECHTS + 3, OBEN + 3)], f)
            dicke_flocke(bild, x + math.sin(f / 5) * (NASE - f) / 46, y)
        elif NASE <= f < SCHUETTELT:                                 # … und sitzt auf der Nase
            dicke_flocke(bild, mitte + 3, OBEN + (3 if f < NASE + 2 else 4))
        elif SCHUETTELT <= f < AB:
            dicke_flocke(bild, mitte + 3 + (1 if (f // 2) % 2 else -1), OBEN + 4)
        elif AB <= f < AB + 10:                                      # fällt in den Schnee
            t = f - AB
            dicke_flocke(bild, mitte + 5 + t / 4, min(FUSS, OBEN + 4 + t * t / 9))
        if 72 <= f < LIEGT:                                          # 2: immer ein Stück voraus
            x, y = linear([(72, RECHTS - 5, -2), (LINKS_LOS, RECHTS - 9, 1), (LINKS_HALT, LINKS - 9, ZUNGE),
                           (LIEGT, LINKS - 10, FUSS)], f)
            dicke_flocke(bild, x, y + (math.sin(f / 4) * 0.6 if f < LINKS_HALT else 0))
        elif LIEGT <= f < WEG_IST_SIE:                               # liegt im Schnee und schmilzt weg
            dicke_flocke(bild, LINKS - 10, FUSS, arme=f < LIEGT + 4)
        if 128 <= f < TREFFER:                                       # 3: genau auf die Zunge
            x, y = linear([(128, PLATZ + 12, -2), (TREFFER, PLATZ + 5, ZUNGE - 1)], f)
            dicke_flocke(bild, x + math.sin(f / 5) * (TREFFER - f) / 40, y)
        elif TREFFER <= f < TREFFER + 4:                             # Pling: Funken springen ab
            weit = 1 + (f - TREFFER) // 2
            for dx, dy in ((-1, -1), (1, -1), (1, 1)):
                bild.setze(PLATZ + 5 + dx * weit, ZUNGE + dy * weit, GELB)
        liste.append(bild)
    return liste
