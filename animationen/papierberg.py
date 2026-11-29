"""Papierberg: Heiligabend nach der Bescherung im Wohnzimmer. Links am Christbaum knien zwei
Kinder und reißen ihre Pakete auf; das bunte, zerknüllte Geschenkpapier werfen sie über die
Schulter hinter sich – genau dahin, wo Papa im Sessel sitzt. Der Papierberg wächst und wächst,
bis nur noch Papas Kopf herausschaut, dann ist auch der weg, und nur noch seine Hand reckt den
Daumen in die Höhe. Plötzlich taucht Papa prustend auf, das Papier fliegt in alle Richtungen,
er schüttelt sich (das Stück auf seinem Kopf fliegt zuletzt), alle lachen, die Kinder hüpfen.
Dann setzt er sich wieder, die Kinder holen das nächste Paket. Die Runde geht ohne Sprung in
sich über – 255 Bilder.

Sparsam gezeichnet (29.11.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum einfarbige Wand und Teppich, das Papier in großen
Flecken: der Berg besteht aus vier Lagen Knäuel (6 breit, um 3 versetzt), so gleichen sich im Berg
je drei Nachbarspalten, und die runden Ecken gibt es nur obenauf. Der Christbaum ist aus
Spaltenpaaren gebaut, der Sessel einfarbig grün mit dunklen Holzkappen, beide Kinder tragen den
gleichen Schlafanzug; kein Flimmern.
"""
import random

from basis import B, BLAU, GELB, HAUT, HELLBRAUN, LILA, PINK, ROT, TUERKIS, WEISS, Bild

NAME = "papierberg"
TITEL = "Papa im Papierberg"
MODELL = "Opus 5.5 hoch"

WAND = (10, 6, 34)
TEPPICH = (60, 40, 80)                         # Zeilen 13–15
TANNE = (0, 100, 30)
STAMM = HELLBRAUN
STERN = GELB
SESSEL = (0, 80, 45)                           # Polster, gedämpft
LEHNE_HOLZ = HELLBRAUN                         # Holzkappen der Armlehnen (auf Grün, nicht auf Wand)
HAAR = (120, 120, 135)
PULLI = (200, 0, 30)                           # Papa: roter Pulli
HOSE = (60, 60, 85)
SCHUH = (25, 25, 30)
AUGE = (40, 20, 10)
MUND = (150, 0, 20)
PAPIER = [ROT, GELB, BLAU, PINK, (0, 190, 0), LILA, TUERKIS, (255, 110, 0)]
# Christbaum in drei Stufen aus Spaltenpaaren (je zwei gleiche Spalten, links wie rechts):
# Spaltenpaar, oberste Zeile; Kugeln zwei Spalten breit: Spaltenpaare, Zeile, Farbe, Gruppe
BAUM = [(0, 9), (2, 6), (4, 3), (6, 6), (8, 9)]
KUGELN = [((4,), 5, (255, 200, 80), 0), ((2, 6), 9, PINK, 1)]

PX = 46                                        # Papas Mitte
BODEN = 13                                     # unterste Zeile des Bergs (auf dem Teppich)

# ── Ablauf (Bildnummern) ───────────────────────────────────────────
WURF_ENDE = 118                                # danach wirft keiner mehr
AUF = 162                                      # Papa taucht auf
SCHUETTELN, LACHEN, SETZEN, KINDER_ZURUECK = 172, 194, 232, 238
HUT_WEG = 186                                  # das Papier auf Papas Kopf fliegt herunter

# ── Figuren ────────────────────────────────────────────────────────
# Papa im Sessel (von vorn), 7 breit, ab Zeile 5: h Haar, s Haut, a Auge, j Pulli, g Hand,
# b Hose, f Schuh
SITZT = ["..hhh..", "..asa..", "..sss..", ".jjjjj.", "jjjjjjj", "g.jjj.g", ".bbbbb.", ".bb.bb.",
         ".ff.ff."]
SITZT_OH = ["..hhh..", "..asa..", "..sms..", ".jjjjj.", "jjjjjjj", "g.jjj.g", ".bbbbb.", ".bb.bb.",
            ".ff.ff."]                         # das Papier steht ihm bis zum Kinn: Mund auf
# stehend, Arme hoch, Mund offen (prustet); 12 Zeilen, Füße auf Zeile 13 bei y0 = 2
STEHT_HOCH = ["g.hhh.g", "j.sss.j", "j.asa.j", "j.sms.j", "jjjjjjj", ".jjjjj.", ".jjjjj.",
              ".bbbbb.", ".bb.bb.", ".bb.bb.", ".bb.bb.", ".ff.ff."]
# stehend, Arme unten (schüttelt sich / lacht): m offener Mund
STEHT = ["..hhh..", "..sss..", "..asa..", "..sss..", ".jjjjj.", "jjjjjjj", "jjjjjjj",
         "g.jjj.g", ".bbbbb.", ".bb.bb.", ".bb.bb.", ".ff.ff."]
LACHT = ["..hhh..", "..sss..", "..asa..", "..sms..", ".jjjjj.", "jjjjjjj", "jjjjjjj",
         "g.jjj.g", ".bbbbb.", ".bb.bb.", ".bb.bb.", ".ff.ff."]
LACHT_HOCH = ["g.hhh.g", "j.sss.j", "j.asa.j", "j.sms.j", "jjjjjjj", ".jjjjj.", ".jjjjj.",
              ".bbbbb.", ".bb.bb.", ".bb.bb.", ".bb.bb.", ".ff.ff."]
PAPA = {"h": HAAR, "s": HAUT, "a": AUGE, "m": MUND, "j": PULLI, "g": HAUT, "b": HOSE, "f": SCHUH}
# die Hand mit erhobenem Daumen, 3 breit (unten der Ärmel, steckt im Berg)
DAUMEN = ["s..", "sss", "sss", "jjj", "jjj", "jjj"]

# Kinder knien (Blick nach links, zum Baum; die Hand greift ins Paket): m Haar/Mütze, h Haut,
# a Auge, j Schlafanzug, g Hand, b Beine
REISST = [[".mmm", ".ahh", "gjjj", ".jjj", ".bbb", ".bbb"],
          [".mmm", ".ahh", ".jjj", "gjjj", ".bbb", ".bbb"]]
HOLT_AUS = [".mmmg", ".ahhj", ".jjj.", ".jjj.", ".bbb.", ".bbb."]       # Arm über der Schulter
JUBELT = [["gmmmg", "jhhaj", ".jjj.", ".jjj.", ".bbb.", ".bbb."],          # Blick nach rechts
          [".mmm.", "ghhag", ".jjj.", ".jjj.", ".bbb.", ".bbb."]]
SCHLAFANZUG = (0, 80, 255)
# Kind: x, Haar bzw. Mütze, Oberteil, Beine, Pakete (Papier, Band), erster Wurf. Beide tragen den
# gleichen blauen Schlafanzug (dann sind ihre Spalten bis auf den Kopf gleich – spart Speicher).
KINDER = [(15, (255, 200, 0), SCHLAFANZUG, SCHLAFANZUG, [(ROT, GELB), (PINK, WEISS), (TUERKIS, ROT)], 8),
          (23, ROT, SCHLAFANZUG, SCHLAFANZUG, [(LILA, GELB), (GELB, ROT), ((0, 190, 0), WEISS)], 13)]
KIND_Y = 9                                     # oberste Zeile, unten Zeile 14
TAKT = 16                                      # jedes Kind wirft alle 16 Bilder (7 Knäuel)
FLUG = 14                                      # Bilder in der Luft


def wuerfe():
    """Zufallsquelle und alle Würfe, nach Landebild sortiert: [Landebild, Wurfbild, Kind, Start-x, Start-y]."""
    z = random.Random(157)
    liste = []
    for k, (kx, *_rest, start) in enumerate(KINDER):
        for t in range(start, WURF_ENDE, TAKT):
            liste.append([t + FLUG, t, k, kx + 4, KIND_Y - 1])
    liste.sort()
    return z, liste


KB = 6                                         # Knäuel im Berg: 6 breit
# Der Berg in Lagen, jede um ein halbes Knäuel versetzt und eins schmaler: (Spalten, Höhe).
# Lage 1 reicht Papa bis zur Brust, Lage 2 bis zum Kinn, Lage 3 deckt den Kopf zu.
LAGEN = [([31, 37, 43, 49, 55], 3), ([34, 40, 46, 52], 2), ([37, 43, 49], 3), ([40, 46], 2)]


def berg():
    """Rechnet den Berg Knäuel für Knäuel aus: jedes ein Rechteck auf der Lage darunter; innerhalb
    einer Lage landen erst die äußeren, zuletzt die mittleren Knäuel. Liefert die Knäuel mit ihren
    Zellen (die runden Ecken setzt erst papierberg())."""
    z, liste = wuerfe()
    plaetze = []
    for spalten, hoehe in LAGEN:
        reihe = sorted(spalten, key=lambda x0: -abs(x0 + KB / 2 - PX) + z.uniform(0, 4))
        plaetze += [(x0, hoehe) for x0 in reihe]
    assert len(plaetze) == len(liste), (len(plaetze), len(liste))
    oben = {x: BODEN + 1 for x in range(B)}        # erste belegte Zeile je Spalte
    knaeuel = []
    farbe_bei = {}
    letzte = None
    for (lande, wurf, k, sx, sy), (x0, hoehe) in zip(liste, plaetze):
        rast = min(oben[x] for x in range(x0, x0 + KB))
        zellen = [(x, y) for x in range(x0, x0 + KB) for y in range(rast - hoehe, rast)]
        nachbarn = {farbe_bei.get((x, y)) for x, y in zellen for x, y in
                    ((x - 1, y), (x + 1, y), (x, y + 1))} | {letzte}
        farbe = z.choice([c for c in PAPIER if c not in nachbarn])   # keine zwei gleichen nebeneinander
        letzte = farbe
        farbe_bei.update({zelle: farbe for zelle in zellen})
        for x in range(x0, x0 + KB):
            oben[x] = rast - hoehe
        knaeuel.append(dict(lande=lande, wurf=wurf, kind=k, sx=sx, sy=sy, x0=x0,
                            ziel_y=rast - hoehe, farbe=farbe, zellen=zellen,
                            vx=(x0 + KB / 2 - PX) * 0.3 + (1 if x0 + KB / 2 >= PX else -1), vy=z.uniform(-2.4, -1.4)))
    return knaeuel


KNAEUEL = berg()


def oben_bei(f, x):
    """Oberste Zeile des Bergs in Spalte x zum Bild f (vor dem Auftauchen)."""
    y = BODEN + 1
    for kn in KNAEUEL:
        if kn["lande"] <= f:
            for cx, cy in kn["zellen"]:
                if cx == x:
                    y = min(y, cy)
    return y


# Kopf weg, sobald der Berg über Papas Haar reicht; danach kommt die Hand
KOPF_WEG = next((f for f in range(255) if max(oben_bei(f, x) for x in range(PX - 1, PX + 2)) <= 5), 150)
HAND_AB = KOPF_WEG + 10
HAND_X = PX + 1


def raum(bild, f):
    bild.rechteck(0, 13, B, 3, TEPPICH)
    # Christbaum links
    for x, y in BAUM:
        bild.rechteck(x, y, 2, 13 - y, TANNE)
    bild.rechteck(4, 2, 2, 1, STERN)
    bild.rechteck(4, 13, 2, 1, STAMM)
    for xs, y, farbe, gruppe in KUGELN:
        if (f // 15 + gruppe) % 3:                 # blinken in zwei Gruppen
            for x in xs:
                bild.rechteck(x, y, 2, 1, farbe)
    # Sessel: Lehne, Armlehnen mit Holzkappen (je drei gleiche Spalten)
    bild.rechteck(PX - 5, 4, 11, 9, SESSEL)
    bild.rechteck(PX - 8, 9, 3, 4, SESSEL)
    bild.rechteck(PX + 6, 9, 3, 4, SESSEL)
    bild.rechteck(PX - 8, 9, 3, 1, LEHNE_HOLZ)
    bild.rechteck(PX + 6, 9, 3, 1, LEHNE_HOLZ)


def papa(bild, f):
    if f < AUF:
        oh = oben_bei(f, PX) <= 8
        bild.figur(PX - 3, 5, SITZT_OH if oh else SITZT, PAPA)
        return
    if f >= SETZEN:                                # plumpst in den Sessel und sinkt ein
        bild.figur(PX - 3, 4 if f < SETZEN + 2 else 5, SITZT, PAPA)
        return
    t = f - AUF
    if f < SCHUETTELN:                             # springt heraus, landet
        zeilen, dx, y0 = STEHT_HOCH, 0, 1 if t < 5 else 2
    elif f < LACHEN:
        zeilen, dx, y0 = STEHT, (1, 1, -1, -1)[t % 4], 2
    else:
        hoch = ((f - LACHEN) // 4) % 2
        zeilen, dx, y0 = (LACHT_HOCH if hoch else LACHT), 0, 1 if hoch else 2
    bild.figur(PX - 3 + dx, y0, zeilen, PAPA)
    if f < HUT_WEG:                                # ein Stück Papier klebt noch auf dem Kopf
        bild.rechteck(PX - 2 + dx, y0 - 1, 4, 1, PINK)
    elif f < HUT_WEG + 10:                         # fliegt im Bogen nach rechts weg
        s = f - HUT_WEG
        bild.rechteck(PX - 1 + dx + s * 2, round(y0 - 1 - 2.2 * s + 0.35 * s * s), 3, 1, PINK)
    if AUF + 2 <= f < AUF + 12 and (f - AUF) % 5 < 4:   # prustet Papierschnipsel aus
        s = (f - AUF - 2) % 5
        bild.setze(PX - 1 - s, y0 + 3 - (s > 1), WEISS)


def papierberg(bild, f):
    """Liegende Knäuel: oben sind die Ecken rund, aber nur, solange nichts darauf liegt – innen
    ist der Berg aus Rechtecken, so gleichen sich im Berg je drei Nachbarspalten (spart Speicher)."""
    if f < AUF:
        liegt = [kn for kn in KNAEUEL if kn["lande"] <= f]
        belegt = {z for kn in liegt for z in kn["zellen"]}
        for kn in liegt:
            top = kn["ziel_y"]
            for x, y in kn["zellen"]:
                ecke = y == top and x in (kn["x0"], kn["x0"] + KB - 1)
                if not ecke or (x, y - 1) in belegt:
                    bild.setze(x, y, kn["farbe"])
        return
    t = f - AUF + 1                                # alles fliegt auseinander
    for kn in KNAEUEL:
        dx = kn["vx"] * t
        dy = kn["vy"] * t + 0.45 * t * t
        for x, y in kn["zellen"]:
            ny = y + dy
            if ny <= BODEN and not (y == kn["ziel_y"] and x in (kn["x0"], kn["x0"] + KB - 1)):
                bild.setze(x + dx, ny, kn["farbe"])


def fliegend(bild, f):
    """Knäuel in der Luft: Bogen von der Kinderschulter zum Landeplatz, 2×2."""
    for kn in KNAEUEL:
        s = (f - kn["wurf"]) / FLUG
        if 0 <= s < 1:
            x = kn["sx"] + (kn["x0"] + KB // 2 - 1 - kn["sx"]) * s
            y = kn["sy"] + (kn["ziel_y"] - kn["sy"]) * s - 9 * s * (1 - s)
            bild.rechteck(round(x), round(y), 2, 2, kn["farbe"])


def kinder(bild, f):
    for k, (kx, muetze, pulli, hose, pakete, start) in enumerate(KINDER):
        farben = {"m": muetze, "h": HAUT, "a": AUGE, "j": pulli, "g": HAUT, "b": hose}
        # Paket vor dem Kind (links); nach je drei Würfen kommt das nächste
        n = sum(1 for kn in KNAEUEL if kn["kind"] == k and kn["wurf"] <= f)
        papier, band = pakete[0 if f >= KINDER_ZURUECK else (n // 3) % len(pakete)]
        bild.rechteck(kx - 3, 11, 4, 3, papier)          # die Hand greift ins Paket
        bild.rechteck(kx - 3, 12, 4, 1, band)
        if AUF + 4 <= f < KINDER_ZURUECK:          # umdrehen, lachen, hüpfen
            hupf = ((f + k * 2) // 4) % 2
            bild.figur(kx, KIND_Y - hupf, JUBELT[hupf], farben)
            continue
        wirft = any(0 <= kn["wurf"] - f < 3 and kn["kind"] == k for kn in KNAEUEL)
        if wirft:
            bild.figur(kx, KIND_Y, HOLT_AUS, farben)
        else:
            bild.figur(kx, KIND_Y, REISST[((f + k) // 3) % 2], farben)


def hand(bild, f):
    if not HAND_AB <= f < AUF:
        return
    t = f - HAND_AB
    top = min(oben_bei(f, x) for x in range(HAND_X, HAND_X + 3))
    raus = min(3, t // 2 + 1)                      # schiebt sich langsam heraus
    wackeln = 1 if t > 8 and (t // 6) % 2 else 0
    bild.figur(HAND_X, top - raus - wackeln, DAUMEN[:raus + 1 + wackeln], PAPA)


def bilder():
    liste = []
    for f in range(255):
        bild = Bild(WAND)
        raum(bild, f)
        papa(bild, f)
        papierberg(bild, f)
        hand(bild, f)
        fliegend(bild, f)
        kinder(bild, f)
        liste.append(bild)
    return liste
