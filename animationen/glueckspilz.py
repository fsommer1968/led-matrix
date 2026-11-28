"""Glückspilz: Silvesternacht, eine glatte Schneedecke unter drei Sternen. In der Mitte hebt sich
ein Schneehügel, ein roter Fliegenpilz schiebt sich Stufe um Stufe heraus (das Schneehäubchen
bleibt auf dem Hut), die weißen Punkte ploppen nacheinander auf, er schlägt die Augen auf und
lacht. Von rechts brummt ein Marienkäfer in Wellen heran und landet auf dem Schneehäubchen; links
und rechts sprießen vier Kleeblätter aus dem Schnee und falten sich auf, der Pilz schaut jedem
nach. Am Himmel platzen ferne Silvesterraketen (pink, hellblau, gold, türkis), dann glitzert es
golden rundum, Pilz und Klee wiegen sich. Zum Schluss fliegt der Käfer davon, der Klee zieht
sich zurück, der Pilz schließt die Augen und sinkt unter seinen Schneehügel –
die Runde geht ohne Sprung in sich über, 255 Bilder, kein Text.

Sparsam gezeichnet (28.11.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum einfarbiger Himmel, glatte Schneedecke, drei Sterne
(ihre Perioden teilen 255), ein Hut aus waagerechten Streifen, wenige Glitzersterne zugleich,
kleine Raketensterne aus acht Strahlen. Marienkäfer am 28.11.2026 mit gewölbtem Rücken neu
gezeichnet, Raketen ergänzt (Silvesternacht).
"""
import math

from basis import B, DUNKELROT, GELB, GOLD, H, HELLBLAU, NACHTBLAU, PINK, ROT, TUERKIS, WEISS, Bild, dimmen

NAME = "glueckspilz"
TITEL = "Glückspilz wächst aus dem Schnee"

BODEN_Y = 13                                   # Oberkante der Schneedecke
MITTE = 32                                     # Spalte der Pilzmitte
KANTE = (215, 225, 250)
DECKE = (78, 90, 140)                          # große Fläche gedämpft
STIEL = (245, 228, 185)                        # warmes Weiß (hebt sich vom bläulichen Schnee ab)
AUGE = (15, 5, 25)
MUND = (200, 0, 30)
LID = (170, 150, 120)
KAEFER_KOPF = (130, 130, 150)
FLUEGEL = (170, 190, 235)
KLEE = (0, 210, 40)
KLEE_DUNKEL = (0, 115, 25)
STERN = (255, 240, 200)
STERNE = [(4, 1, 0, 51), (21, 3, 30, 85), (55, 1, 20, 51)]          # x, y, Phase, Periode (teilen 255)

# Wachstum: (Halbbreiten der Hutzeilen von oben nach unten, Halbbreite des Stiels, Höhe des Stiels);
# die oberste Hutzeile ist das Schneehäubchen
STUFEN = [None,
          ([1, 2], 0, 0),
          ([1, 3, 3], 0, 0),
          ([2, 4, 4], 1, 1),
          ([2, 4, 5, 5], 1, 1),
          ([2, 5, 6, 6], 2, 2),
          ([3, 5, 7, 7, 6], 2, 2),
          ([3, 6, 8, 8, 7], 3, 3),
          ([3, 6, 8, 9, 9, 8], 3, 4)]
GROSS = len(STUFEN) - 1
# weiße Punkte auf dem fertigen Hut: Spalte neben der Mitte, Hutzeile, Breite, Höhe – in der Reihenfolge des Aufploppens
PUNKTE = [(-1, 2, 2, 2), (5, 2, 2, 1), (-7, 3, 2, 1), (-5, 1, 2, 1), (2, 4, 2, 1), (-4, 4, 1, 1), (7, 4, 1, 1)]

# Marienkäfer (Blick nach links): r rot, k schwarzer Punkt, h Kopf, w Flügel
SITZT = ["..rrr.", ".rkrrr", "hrrrkr"]                         # gewölbter Rücken, zwei Punkte
FLIEGT = [["..w.w.", ".rkrrr", "hrrrkr"], [".w...w", ".rkrrr", "hrrrkr"]]
KAEFER_FARBEN = {"r": ROT, "k": (0, 0, 0), "h": KAEFER_KOPF, "w": FLUEGEL}
KAEFER_X, KAEFER_Y = MITTE - 2, 0              # Landeplatz: auf dem Schneehäubchen

# Kleeblatt: G hell, g dunkle Mitte
OFFEN = ["GG.GG", "GGgGG", ".ggg.", "GGgGG", "GG.GG"]
KNOSPE = ["GGG", "GgG", "GGG"]
KLEE_FARBEN = {"G": KLEE, "g": KLEE_DUNKEL}
# Mitte x, Stielhöhe, Start – erst die beiden inneren, dann die äußeren
KLEEBLAETTER = [(15, 2, 122), (49, 3, 137), (5, 4, 152), (59, 2, 167)]
KLEE_SCHRITT = 3                               # Bilder je Wachstumsstufe (fünf Stufen)

# Drehbuch
BEBT, WAECHST, JE_STUFE = 8, 16, 5             # der Hügel hebt sich, der Pilz wächst
FERTIG = WAECHST + (GROSS - 1) * JE_STUFE      # 51
AUGEN_AUF = FERTIG + 3
PUNKTE_AB, JE_PUNKT = FERTIG + 7, 2
KAEFER_AB, LANDET = 72, 106
GLITZER_AB, GLITZER_BIS = 184, 222
KAEFER_WEG = 220                               # hebt ab
KLEE_WEG = 226                                 # zieht sich zurück (je drei Bilder versetzt)
AUGEN_ZU = 232
SINKT = 236                                    # zwei Bilder je Stufe, bis 252

# ferne Silvesterraketen am Himmel: x, y, Start, Farbe (14 Bilder)
RAKETEN = [(10, 2, 128, PINK), (54, 2, 146, HELLBLAU), (17, 1, 164, GOLD), (47, 1, 182, TUERKIS),
           (10, 2, 198, PINK), (54, 2, 210, GOLD)]

# Glitzersterne im Finale: x, y, Start (acht Bilder: Punkt → Kreuz → Punkt)
GLITZER = [(22, 3, 0), (42, 5, 3), (10, 2, 6), (54, 3, 9), (26, 9, 12), (39, 1, 15), (1, 7, 18),
           (44, 10, 21), (20, 7, 24), (62, 5, 27), (25, 1, 30)]


def stufe(f):
    """Wachstumsstufe des Pilzes im Bild f (0 = noch/wieder unter dem Schnee)."""
    if f < WAECHST:
        return 0
    if f < SINKT:
        return min(GROSS, 1 + (f - WAECHST) // JE_STUFE)
    return max(0, GROSS - 1 - (f - SINKT) // 2)


def boden(bild, huegel):
    """Schneedecke; huegel 0 = glatt, 1 = flacher Hügel in der Mitte, 2 = höher."""
    bild.rechteck(0, BODEN_Y, B, 1, KANTE)
    bild.rechteck(0, BODEN_Y + 1, B, H - BODEN_Y - 1, DECKE)
    if huegel:
        bild.rechteck(MITTE - 4, BODEN_Y - 1, 9, 1, KANTE)
        bild.rechteck(MITTE - 4, BODEN_Y, 9, 1, DECKE)
    if huegel == 2:
        bild.rechteck(MITTE - 2, BODEN_Y - 2, 5, 1, KANTE)
        bild.rechteck(MITTE - 2, BODEN_Y - 1, 5, 1, DECKE)


def pilz(bild, s, punkte, augen, mund, schwung=0):
    """Der Pilz in Wachstumsstufe s; punkte = Zahl der weißen Punkte, augen: zu/auf/links/rechts,
    mund: None/ruhig/lacht/staunt, schwung: der Hut wiegt sich um so viele Spalten."""
    hut, sw, sh = STUFEN[s]
    oben = BODEN_Y - sh - len(hut)
    bild.rechteck(MITTE - sw, BODEN_Y - sh, 2 * sw + 1, sh, STIEL)
    if sw == 3:                                                    # Gesicht (erst am breiten Stiel)
        y = BODEN_Y - sh
        dx = {"links": -1, "rechts": 1}.get(augen, 0)
        for seite in (-1, 1):
            if augen == "zu":
                bild.setze(MITTE + seite, y + 1, LID)
            else:
                bild.rechteck(MITTE + seite + dx, y, 1, 2, AUGE)
        if sh >= 4 and mund:
            if mund == "staunt":
                bild.rechteck(MITTE, y + 2, 1, 2, MUND)
            else:
                bild.rechteck(MITTE - 1, y + 3, 3, 1, MUND)
                if mund == "lacht":
                    bild.setze(MITTE - 2, y + 2, MUND)
                    bild.setze(MITTE + 2, y + 2, MUND)
    for j, hw in enumerate(hut):
        farbe = KANTE if j == 0 else (DUNKELROT if s >= 6 and j == len(hut) - 1 else ROT)
        bild.rechteck(MITTE + schwung - hw, oben + j, 2 * hw + 1, 1, farbe)
    for dx, j, b, h in PUNKTE[:punkte]:
        bild.rechteck(MITTE + schwung + dx, oben + j, b, h, WEISS)


def kaefer(bild, f, schwung):
    if f < KAEFER_AB or f >= KAEFER_WEG + 22:
        return
    if f < LANDET:                                                 # brummt in Wellen heran
        a = (f - KAEFER_AB) / (LANDET - KAEFER_AB)
        x = KAEFER_X + 37 * (1 - a) ** 1.2
        y = KAEFER_Y + 7 * (1 - a) * (0.55 + 0.45 * math.cos(2 * math.pi * 1.75 * a))
        bild.figur(round(x), round(y), FLIEGT[f % 2], KAEFER_FARBEN)
    elif f < KAEFER_WEG:                                           # sitzt auf dem Schneehäubchen
        bild.figur(KAEFER_X + schwung, KAEFER_Y, SITZT, KAEFER_FARBEN)
    else:                                                          # fliegt nach links oben davon
        a = (f - KAEFER_WEG) / 22
        x = KAEFER_X - 38 * a ** 1.3
        y = KAEFER_Y + 4 * math.sin(math.pi * a * 1.5) * a
        bild.figur(round(x), round(y), FLIEGT[f % 2], KAEFER_FARBEN)


def klee(bild, x, hoch, t, neigung=0):
    """Kleeblatt in Stufe t: 1–2 Stiel wächst, 3 Knospe, 4 offen."""
    if t <= 0:
        return
    kopf = BODEN_Y - hoch - 3                                      # Zeile der Kopfmitte
    stiel = min(hoch + 2, t * (hoch + 2) // 2) if t < 3 else hoch + 2
    for k in range(stiel):
        y = BODEN_Y - 1 - k
        bild.setze(x + (1 if k < hoch // 2 else 0), y, KLEE_DUNKEL)
    if t == 3:
        bild.figur(x - 1, kopf - 1, KNOSPE, KLEE_FARBEN)
    elif t >= 4:
        bild.figur(x - 2 + neigung, kopf - 2, OFFEN, KLEE_FARBEN)


def rakete(bild, x, y, t, farbe):
    """Ferne Rakete: steigt vier Bilder, platzt als Stern aus acht Strahlen (Radius 1 → 3),
    die Funken sinken ein wenig und verglimmen."""
    if not 0 <= t < 14:
        return
    if t < 4:                                                      # Aufstieg mit kurzem Schweif
        bild.setze(x, y + 4 - t, GOLD)
        bild.setze(x, y + 5 - t, dimmen(GOLD, 0.4))
        return
    if t == 4:                                                     # Knall
        for dx, dy in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)):
            bild.setze(x + dx, y + dy, WEISS)
        return
    r = min(3, t - 4)
    f = 1.0 if t < 9 else (0.6 if t < 12 else 0.35)
    sinkt = (t - 8) // 2 if t >= 8 else 0
    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (-1, 1), (1, -1), (-1, -1)):
        weit = min(r, 2) if dx and dy else r                       # Diagonalen etwas kürzer
        bild.setze(x + dx * weit, y + dy * weit + sinkt, dimmen(farbe, f))
        if 1 <= weit - 1 and t < 9 and (r < 3 or not (dx and dy)):  # Schweif hinter dem Funken
            bild.setze(x + dx * (weit - 1), y + dy * (weit - 1) + sinkt, dimmen(farbe, f * 0.45))


def funkeln(bild, x, y, t):
    """Glitzerstern: Punkt → Kreuz → Punkt (acht Bilder)."""
    if not 0 <= t < 8:
        return
    if 2 <= t < 6:
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            bild.setze(x + dx, y + dy, GOLD if t in (2, 5) else GELB)
    bild.setze(x, y, WEISS if 1 <= t < 7 else GELB)


def bilder():
    liste = []
    for f in range(255):
        bild = Bild(NACHTBLAU)
        for x, y, phase, periode in STERNE:                          # wenige Sterne, funkeln langsam
            bild.setze(x, y, dimmen(STERN, 1.0 if (f + phase) % periode < periode * 0.6 else 0.5))
        for x, y, start, farbe in RAKETEN:
            rakete(bild, x, y, f - start, farbe)
        s = stufe(f)
        if s == 0:
            huegel = 2 if BEBT + 4 <= f < WAECHST else 1
        else:
            huegel = 1 if s <= 2 else 0
        boden(bild, huegel)
        finale = GLITZER_AB <= f < GLITZER_BIS
        schwung = (0, 1, 0, -1)[((f - GLITZER_AB) // 5) % 4] if finale else 0
        # Klee
        for i, (x, hoch, start) in enumerate(KLEEBLAETTER):
            if f < KLEE_WEG + 3 * i:
                t = (f - start) // KLEE_SCHRITT + 1 if f >= start else 0
            else:
                t = 4 - (f - KLEE_WEG - 3 * i) // 2
            neigung = (0, 1, 0, -1)[((f - GLITZER_AB) // 5 + i) % 4] if finale else 0
            klee(bild, x, hoch, min(t, 4), neigung)
            if start + 4 * KLEE_SCHRITT <= f:
                funkeln(bild, x + 3, BODEN_Y - hoch - 6, f - start - 4 * KLEE_SCHRITT)
        # Pilz
        if s:
            punkte = max(0, min(len(PUNKTE), (f - PUNKTE_AB) // JE_PUNKT + 1)) if s == GROSS and f < SINKT else 0
            augen = "auf"
            if f < AUGEN_AUF or f >= AUGEN_ZU or f % 47 in (45, 46):
                augen = "zu"
            elif KAEFER_AB + 6 <= f < LANDET - 6:
                augen = "rechts"
            else:
                for i, (x, hoch, start) in enumerate(KLEEBLAETTER):
                    if start + 3 <= f < start + 14:
                        augen = "links" if x < MITTE else "rechts"
            mund = "ruhig"
            if f < AUGEN_AUF or f >= AUGEN_ZU:
                mund = None
            elif LANDET <= f < LANDET + 6:
                mund = "staunt"
            elif f >= PUNKTE_AB:
                mund = "lacht"
            pilz(bild, s, punkte, augen, mund, schwung)
        kaefer(bild, f, schwung)
        if finale:
            for x, y, start in GLITZER:
                funkeln(bild, x, y, f - GLITZER_AB - start)
        liste.append(bild)
    return liste
