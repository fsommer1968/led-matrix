"""Berliner mit Senf: Silvesternacht, Nahaufnahme am Tisch. Auf dem Teller liegen fünf goldgelbe
Berliner mit Puderzucker, dahinter sitzen vier Leute, hinten ein breites dunkles Fenster. Nacheinander
greifen die Hände zu, führen den Berliner vor den Mund und beißen hinein – rote Marmelade spritzt,
die Gesichter strahlen. Der Rotschopf links greift ein zweites Mal zu und erwischt den letzten:
Gelber Senf quillt heraus, das Gesicht wird grün und verzieht sich, die Augen tränen, aus den Ohren
steigen Rauchwölkchen, der Berliner fällt auf den Teller, und die anderen lachen sich schief. Dann
steigen im Fenster die Raketen, eine Hand von oben nimmt den Senfberliner fort und legt fünf
frische auf den Teller – die Runde geht ohne Sprung in sich über. 255 Bilder.

Sparsam gezeichnet (29.11.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum einfarbige Wand, Tisch und Tellerrand, das Fenster
reicht über alle fünf Plätze (so gleichen sich die Spalten der Berliner), alle Köpfe und Berliner
aus derselben Form, die beiden äußeren Gäste sind Zwillinge in gleichen Farben, Arme als gerade
Linien, Raketen nur im Fenster. Die Berliner sind goldgelb statt braun und der Tisch sehr dunkel,
weil Braun auf den LEDs orange leuchtet.
"""
from basis import B, BRAUN, HAUT, HELLBRAUN, WEISS, Bild, mischen

NAME = "berliner_senf"
TITEL = "Berliner mit Senf"
MODELL = "Opus 5.5 hoch"

WAND = (10, 8, 30)                             # Zimmerwand bei Nacht (große Fläche, dunkel)
RAHMEN = (70, 75, 110)                         # Fensterrahmen
HIMMEL = (0, 0, 14)
TISCH = BRAUN
TISCHKANTE = HELLBRAUN
TELLER = (165, 175, 215)
TELLER_FUSS = (80, 85, 120)
TEIG = (240, 170, 15)                          # goldgelb, nicht braun
RING = (255, 225, 110)                         # heller Ring um den Bauch
ZUCKER = WEISS
MARMELADE = (230, 0, 25)
SENF = (200, 230, 0)                           # grünlich gelb, hebt sich vom Teig ab
GRUENGESICHT = (60, 200, 40)
TRAENE = (0, 130, 255)
RAUCH = (120, 120, 140)
AUGE = (0, 0, 0)
MUND = (130, 20, 30)
ZUNGE = (255, 60, 90)
AERMEL = (220, 220, 235)                       # die Hand von oben (Bluse)

# Leute: Kopf links (5 breit), Haar, Hemd, Seite zum Teller
LEUTE = [(2, (220, 180, 30), (0, 70, 230), 1),
         (9, (200, 50, 0), (200, 0, 40), 1),         # der Rotschopf, isst den Senfberliner
         (50, (130, 130, 145), (140, 0, 220), -1),
         (57, (220, 180, 30), (0, 70, 230), -1)]       # Zwilling des ersten (kostet fast nichts)
OPFER = 1

# Berliner von vorn: Zucker obenauf, Teig, heller Ring, Teig; angebissen von oben (m = Füllung)
BERLINER = [".zgz.", "ggggg", "rrrrr", ".ggg."]
BISS1 = ["z...z", "gmmmg", "rrrrr", ".ggg."]
BISS2 = [".....", ".....", "rmmmr", ".ggg."]
FAECHER = [17 + 6 * s for s in range(5)]               # linke Spalte der fünf Plätze
FENSTER = (16, 47)                                     # Fenster: linke und rechte Rahmenspalte
OBEN = 7                                               # oberste Zeile eines Berliners auf dem Teller
VOR_MUND, AM_MUND = 6, 4                               # Zeile des gehaltenen Berliners, beim Beißen

# Essen: Person, Platz, Start
ESSEN = [(0, 0, 4), (3, 4, 32), (1, 1, 60), (2, 3, 88)]
SENF_START = 118
SENF_PLATZ = 2
BISS = 16                                              # so lange nach Start bis zum ersten Biss
GRUEN_AB, GRUEN_BIS = SENF_START + BISS, 202
LACHEN_AB, LACHEN_BIS = SENF_START + BISS + 3, 188
WEG = 196                                              # Hand von oben holt den Senfberliner
NEU = 208                                              # … und legt ab hier fünf frische hin
RAKETEN = [(146, 23, (255, 0, 160)), (160, 40, (0, 200, 255)), (174, 31, (255, 210, 0)),
           (188, 43, (0, 230, 80)), (203, 21, (255, 0, 160)), (216, 35, (255, 120, 0)),
           (230, 26, (0, 200, 255))]
# Spritzer: Versatz je Bild (nach außen, nach oben); Senf spritzt weiter und länger
SPRITZER = [(0, 0), (1, -1), (1, -2), (2, -2), (2, -1), (3, 0)]
SENFSPRITZER = [(0, 0), (1, -1), (2, -2), (2, -3), (3, -3), (4, -2), (4, -1), (5, 0)]


def berliner(bild, x, y, zeilen=BERLINER, fuell=MARMELADE):
    bild.figur(x, y, zeilen, {"z": ZUCKER, "g": TEIG, "r": RING, "m": fuell})


def kopf(bild, x, y, haar, haut, art, f, p):
    """Kopf von vorn (5×6), y = Haarzeile."""
    bild.rechteck(x + 1, y, 3, 1, haar)
    bild.rechteck(x, y + 1, 5, 4, haut)
    bild.setze(x, y + 1, haar)
    bild.setze(x + 4, y + 1, haar)
    bild.rechteck(x + 1, y + 5, 3, 1, haut)
    if not (art == "ruhig" and (f + 23 * p) % 85 in (40, 41)):     # ab und zu blinzeln
        bild.setze(x + 1, y + 2, AUGE)
        bild.setze(x + 3, y + 2, AUGE)
    if art == "ruhig":
        bild.rechteck(x + 1, y + 4, 3, 1, MUND)
    elif art == "kauen":
        if f % 4 < 2:
            bild.rechteck(x + 1, y + 4, 3, 1, MUND)
        else:
            bild.setze(x + 2, y + 4, MUND)
    elif art == "freude":                                            # breites Lächeln
        bild.setze(x, y + 3, MUND)
        bild.setze(x + 4, y + 3, MUND)
        bild.rechteck(x + 1, y + 4, 3, 1, MUND)
    elif art == "lachen":                                            # Mund weit offen
        bild.rechteck(x + 1, y + 3, 3, 2, MUND)
        bild.setze(x + 2, y + 4, ZUNGE)
    elif art == "senf":                                              # verzogen: Mundwinkel hängen, zittern
        w = f // 3 % 2
        bild.rechteck(x + 1, y + 3 + w, 3, 1, MUND)
        bild.setze(x, y + 4, MUND)
        bild.setze(x + 4, y + 4, MUND)


def hand(bild, schulter, ziel, hemd):
    bild.linie(*schulter, *ziel, hemd)
    bild.setze(*ziel, HAUT)


def spritzer(bild, x, y, a, farbe, bahn):
    """Zwei Spritzer fliegen aus dem Biss nach links und rechts."""
    if a < len(bahn):
        dx, dy = bahn[a]
        bild.setze(x + 1 - dx, y + dy, farbe)
        bild.setze(x + 3 + dx, y + dy, farbe)


def essen(bild, p, platz, t, senf=False):
    """Arm, Hand und Berliner eines Essers (t = Bilder seit dem Zugreifen); liefert den Ausdruck."""
    hx, _, hemd, seite = LEUTE[p]
    schulter = (hx + 5, 8) if seite > 0 else (hx - 1, 8)
    sx = FAECHER[platz]
    griff = (sx + 2, OBEN + 3)                                       # unter dem Berliner
    if t < 6:                                                        # greift zum Teller
        a = t / 6
        hand(bild, schulter, (round(schulter[0] + (griff[0] - schulter[0]) * a),
                              round(schulter[1] + (griff[1] - schulter[1]) * a)), hemd)
        return "ruhig"
    if t < 14:                                                       # hebt ihn vor den Mund
        a = (t - 6) / 8
        x, y = round(sx + (hx - sx) * a), round(OBEN + (VOR_MUND - OBEN) * a)
        berliner(bild, x, y)
        hand(bild, schulter, (x + 2, min(y + 4, OBEN + 3)), hemd)
        return "ruhig"
    fuell = SENF if senf else MARMELADE
    if senf and t >= BISS:                                           # Senf! Lässt ihn fallen
        u = t - BISS
        spritzer(bild, hx, VOR_MUND, u, SENF, SENFSPRITZER)
        if u < 2:
            berliner(bild, hx, VOR_MUND, BISS1, SENF)
            hand(bild, schulter, (hx + 2, VOR_MUND + 4), hemd)
        elif u < 8:
            a = (u - 2) / 6
            berliner(bild, round(hx + (sx - hx) * a), round(VOR_MUND + (OBEN - VOR_MUND) * a ** 2), BISS1, SENF)
        return "senf"
    if t < 48:
        stufen = [(BISS, 28, BERLINER, BISS1), (28, 40, BISS1, BISS2), (40, 48, BISS2, None)]
        for von, bis, vorher, nachher in stufen:
            if von - 2 <= t < bis:
                break
        if t < von:                                                  # beißt zu
            berliner(bild, hx, AM_MUND, vorher, fuell)
            hand(bild, schulter, (hx + 2, AM_MUND + 4), hemd)
            return "ruhig"
        a = t - von
        if nachher:
            berliner(bild, hx, VOR_MUND, nachher, fuell)
            hand(bild, schulter, (hx + 2, VOR_MUND + 4), hemd)
            spritzer(bild, hx, VOR_MUND, a, fuell, SPRITZER)
        return "freude" if a < 8 and nachher else "kauen"
    return "ruhig"


def rakete(bild, f, start, x, farbe):
    t = f - start
    if 0 <= t < 6:                                                   # steigt
        y = 4 - t * 3 // 6
        bild.setze(x, y, (255, 230, 160))
        if y + 1 <= 4:
            bild.setze(x, y + 1, (160, 80, 0))
    elif 6 <= t < 17:                                                # platzt: Sternchen ziehen auseinander
        r = min(3, (t - 4) // 2)
        hell = 1.0 if t < 12 else (0.55 if t < 15 else 0.3)
        c = tuple(round(v * hell) for v in farbe)
        if t < 8:
            bild.setze(x, 2, WEISS)
        for dx, dy in ((r, 0), (-r, 0), (0, r), (0, -r), (r - 1, r - 1), (1 - r, r - 1),
                       (r - 1, 1 - r), (1 - r, 1 - r)):
            px, py = x + dx, 2 + dy
            if FENSTER[0] < px < FENSTER[1] and 0 <= py <= 4:
                bild.setze(px, py, c)


def hand_von_oben(bild, f):
    """Holt den Senfberliner und legt danach fünf frische auf den Teller (je 8 Bilder)."""
    for start, s, holen in [(WEG, SENF_PLATZ, True)] + [(NEU + 8 * s, s, False) for s in range(5)]:
        t = f - start
        if not 0 <= t < 8:
            continue
        sx = FAECHER[s]
        if t < 4:                                                    # herab
            y = OBEN - (4 - t) * 3
        else:                                                        # wieder hinauf
            y = OBEN - (t - 4) * 4
        if (holen and t >= 4) or (not holen and t < 4):
            berliner(bild, sx, y, BISS1 if holen else BERLINER, SENF)
        if y > 1:
            bild.rechteck(sx + 2, 0, 1, y - 1, AERMEL)
        bild.setze(sx + 2, y - 1, HAUT)


def bilder():
    liste = []
    for f in range(255):
        bild = Bild(WAND)
        # Fenster mit Nachthimmel und Raketen
        bild.rechteck(FENSTER[0], 0, FENSTER[1] - FENSTER[0] + 1, 6, RAHMEN)
        bild.rechteck(FENSTER[0] + 1, 0, FENSTER[1] - FENSTER[0] - 1, 5, HIMMEL)
        for start, x, farbe in RAKETEN:
            rakete(bild, f, start, x, farbe)
        # Tisch und Teller
        bild.rechteck(0, 11, B, 1, TISCHKANTE)
        bild.rechteck(0, 12, B, 4, TISCH)
        bild.rechteck(14, 11, 36, 1, TELLER)
        bild.rechteck(16, 12, 32, 1, TELLER_FUSS)
        # Berliner auf dem Teller
        for s, sx in enumerate(FAECHER):
            genommen = [start for _, platz, start in ESSEN if platz == s]
            if s == SENF_PLATZ:
                genommen.append(SENF_START)
            da = not (genommen and f >= genommen[0] + 6) or f >= NEU + 8 * s + 4
            if da:
                berliner(bild, sx, OBEN)
        if SENF_START + BISS + 8 <= f < WEG + 4:                     # angebissen zurück auf dem Teller
            berliner(bild, FAECHER[SENF_PLATZ], OBEN, BISS1, SENF)
        # Leute
        lachen = LACHEN_AB <= f < LACHEN_BIS
        for p, (hx, haar, hemd, seite) in enumerate(LEUTE):
            haut, art, x, y = HAUT, "ruhig", hx, 1
            if p == OPFER and GRUEN_AB <= f < GRUEN_BIS:
                u = f - GRUEN_AB
                haut = GRUENGESICHT if 2 <= u < GRUEN_BIS - GRUEN_AB - 6 else mischen(HAUT, GRUENGESICHT, 0.5)
                if u < GRUEN_BIS - GRUEN_AB - 14:
                    art = "senf"
                    if u < 14:                                       # schüttelt sich
                        x += (f // 2 % 2) * 2 - 1
            elif p != OPFER and lachen:
                art = "lachen"
                y = 1 - (f // 3 + (p == 2)) % 2                      # hüpfen vor Lachen (Zwillinge im Gleichtakt)
            bild.rechteck(hx - 1, 6, 7, 5, hemd)
            mahlzeiten = [(platz, f - start, False) for q, platz, start in ESSEN if q == p]
            if p == OPFER:
                mahlzeiten.append((SENF_PLATZ, f - SENF_START, True))
            vorn = [(platz, t, senf) for platz, t, senf in mahlzeiten if 0 <= t < 48]
            ausdruck = None
            for platz, t, senf in vorn:                              # erst den Ausdruck bestimmen
                probe = Bild()
                ausdruck = essen(probe, p, platz, t, senf)
            if art == "ruhig" and ausdruck:
                art = ausdruck
            kopf(bild, x, y, haar, haut, art, f, p)
            for platz, t, senf in vorn:                              # Berliner und Hand vor dem Kopf
                essen(bild, p, platz, t, senf)
            if art == "senf":
                u = f - GRUEN_AB
                for k, ax in enumerate((x, x + 4)):                  # Tränen kullern
                    v = (u + k * 3) % 7
                    if v < 5:
                        bild.setze(ax, y + 3 + v, TRAENE)
                for k, ox in enumerate((x - 2, x + 5)):              # Rauch aus den Ohren
                    v = (u + k * 4) % 8
                    if u >= 4 and v < 6:
                        bild.rechteck(ox, y + 2 - v // 2, 2 if v < 4 else 1, 1, WEISS if v < 2 else RAUCH)
        hand_von_oben(bild, f)
        liste.append(bild)
    return liste
