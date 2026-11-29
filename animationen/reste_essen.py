"""Reste essen zwischen den Jahren: Nachts in der dunklen Küche steht Papa vor dem Kühlschrank und
macht ihn auf – helles Licht fällt heraus, drinnen stapeln sich die Reste vom Fest: Bratenrest auf
dem Teller, Klöße und Rotkohl in Schüsseln, eine rote Dose, die blaue Plätzchendose. Papa holt
Stück für Stück heraus und stapelt alles auf dem Unterarm zu einem immer höheren Turm, der bei
jedem neuen Stück wackelt. Er dreht sich um und trägt den Turm zum Tisch; unterwegs schwankt er
bedrohlich, Papa bleibt stehen und gleicht aus. Heil am Tisch setzt er den Turm ab – da kippt in
letzter Sekunde die Plätzchendose oben herunter, und Papa fängt sie mit dem Kopf. Er strahlt und
reißt den Arm hoch, hinter ihm fällt die Kühlschranktür zu, es wird dunkel. Die Runde geht über
ein kurzes Schwarz ohne Sprung in sich über – 255 Bilder.

Sparsam gezeichnet (29.11.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum einfarbige Wand, Kühlschrank aus einfarbigen Flächen
mit durchgehenden Fachböden, alle Reste zwei Zeilen hoch und fünf breit, Papa von der Seite drei
Spalten breit, Licht nur als ein Streifen auf dem Boden; das Dunkel ist ein gemeinsamer Faktor.
"""
import math

from basis import HAUT, HELLBRAUN, Bild, dimmen

NAME = "reste_essen"
TITEL = "Reste essen"
MODELL = "Opus 5.5 hoch"

WAND = (8, 8, 26)
BODEN = (28, 26, 44)                           # Zeile 15
LICHT_BODEN = (95, 95, 80)                     # Lichtstreifen vor dem offenen Kühlschrank
FENSTER = (45, 45, 80)
NACHT = (0, 8, 40)
STERN = (230, 220, 170)
KUEHL = (100, 106, 128)                        # Tür von außen
GRIFF = (200, 205, 225)
RAHMEN = (140, 146, 170)
INNEN = (150, 150, 130)                        # beleuchteter Innenraum, warm (große Fläche, gedämpft)
LAMPE = (255, 250, 200)
FACH = (235, 240, 255)                         # Fachböden
TUER_INNEN = (85, 90, 112)
MILCH = (240, 240, 250)
SAFT = (255, 120, 0)
KETCHUP = (230, 0, 20)
DECKE = (230, 35, 45)                          # Tischdecke: Oberkante hell, Überhang dunkel
UEBERHANG = (120, 0, 15)
HAAR = (120, 120, 135)
AUGE = (40, 20, 10)
MUND = (190, 0, 40)
PULLI = (0, 150, 60)
HOSE = (50, 55, 100)
SCHUH = (90, 90, 105)
FUNKEN = (255, 220, 60)

# Reste, je zwei Zeilen und fünf Spalten
BRATEN = (["bbbg.", "ppppp"], {"b": HELLBRAUN, "g": (0, 170, 40), "p": (190, 200, 235)})
KLOESSE = ([".kkk.", "sssss"], {"k": (255, 238, 175), "s": (0, 80, 235)})
ROTKOHL = ([".lll.", "wwwww"], {"l": (150, 0, 210), "w": (205, 210, 240)})
DOSE = ([".ddd.", ".rrr."], {"d": (180, 185, 205), "r": (235, 0, 25)})
PLAETZCHEN = ([".BBB.", "BBYBB"], {"B": (0, 60, 235), "Y": (255, 190, 0)})
GRUENE_DOSE = (["ddd", "ggg"], {"d": (180, 185, 205), "g": (0, 170, 40)})
# Reihenfolge im Turm (unten zuerst) und Platz im Kühlschrank (linke Spalte, oberste Zeile)
RESTE = [(BRATEN, 5, 11), (KLOESSE, 10, 7), (ROTKOHL, 5, 7), (DOSE, 10, 3), (PLAETZCHEN, 5, 3)]

# ── Ablauf (Bildnummern) ───────────────────────────────────────────
GREIFT, AUF, ZURUECK = 10, 18, 24              # Hand an den Griff, Tür auf, Schritte zurück
HOLEN, TAKT = 36, 22                           # fünf Reste, je 22 Bilder
DREHEN = 152                                   # dreht sich mit dem Turm um
GEHEN, PAUSE_AB, PAUSE_BIS = 162, 184, 198     # zum Tisch; dazwischen schwankt der Turm stark
ABSETZEN, KIPPEN, STRAHLEN = 214, 220, 228
ZU, AUS = 244, 250                             # Tür fällt zu, dann ins Schwarz
X_KUEHL, X_HOLEN, X_TISCH = 18, 22, 44         # Papas Bezugsspalte (Körper rechts daneben)
TISCH_X = 48


def licht_und_tuer(f):
    """Helligkeitsfaktor der ganzen Szene und Zustand der Tür (0 zu … 3 offen)."""
    if f < AUF:
        tuer = 0
    elif f < ZU:
        tuer = min(3, 1 + (f - AUF) // 2)
    else:
        tuer = max(0, 2 - (f - ZU) // 2)
    licht = {0: 0.4, 1: 0.6, 2: 0.8, 3: 1.0}[tuer]
    if f < 4:                                                        # aus dem Schwarz herein
        licht = (0.13, 0.27)[f // 2]
    elif f >= AUS:                                                   # ins Schwarz hinaus
        licht = (0.27, 0.27, 0.13, 0, 0)[f - AUS]
    return licht, tuer


def kuehlschrank(bild, tuer, genommen):
    """Kühlschrank an der linken Wand (Spalten 4 … 16); `genommen` Reste sind schon fort."""
    if tuer == 0:
        bild.rechteck(4, 1, 13, 14, KUEHL)
        bild.rechteck(4, 5, 13, 1, RAHMEN)                           # Fuge zum Gefrierfach
        bild.rechteck(15, 7, 1, 4, GRIFF)
        return
    bild.rechteck(4, 1, 13, 14, RAHMEN)
    bild.rechteck(5, 2, 11, 12, INNEN)
    for y in (5, 9, 13):
        bild.rechteck(5, y, 11, 1, FACH)
    bild.rechteck(9, 2, 3, 1, LAMPE)                                 # Lämpchen oben
    for k, ((zeilen, farben), x, y) in enumerate(RESTE):
        if k >= genommen:
            bild.figur(x, y, zeilen, farben)
    bild.figur(12, 11, *GRUENE_DOSE)                                 # die bleibt drin
    if tuer == 1:                                                    # Tür halb offen, schräg
        bild.rechteck(4, 1, 8, 14, KUEHL)
    elif tuer == 2:
        bild.rechteck(2, 1, 4, 14, KUEHL)
    else:                                                            # ganz offen: Innenseite der Tür
        bild.rechteck(1, 1, 3, 14, TUER_INNEN)
        bild.rechteck(2, 3, 1, 3, MILCH)
        bild.rechteck(2, 8, 1, 2, SAFT)
        bild.rechteck(2, 11, 1, 3, KETCHUP)


def kueche(bild, tuer):
    bild.rechteck(0, 15, 64, 1, BODEN)
    if tuer:
        bild.rechteck(17, 15, 8 * tuer, 1, LICHT_BODEN)
    bild.rechteck(31, 2, 8, 6, FENSTER)                              # Fenster in die Nacht
    bild.rechteck(32, 3, 6, 4, NACHT)
    bild.setze(33, 4, STERN)
    bild.setze(36, 3, STERN)
    bild.rechteck(TISCH_X, 11, 15, 1, DECKE)
    bild.rechteck(TISCH_X, 12, 15, 3, UEBERHANG)                     # Decke hängt bis fast zum Boden


# Papa von der Seite (Blick nach rechts), Spalten 1 … 3 relativ zur Bezugsspalte, ab Zeile 4
KOPF = ["hhh", "has", "sss"]
KOPF_LACHT = ["hhh", "has", "ssm"]
BEINE = [["bb.", "b.b", "b.b", "f.f"], [".b.", ".b.", ".bb", ".ff"], ["bbb", "b.b", "b.b", "f.f"]]
PAPA = {"h": HAAR, "s": HAUT, "a": AUGE, "m": MUND, "j": PULLI, "b": HOSE, "f": SCHUH, "g": HAUT}


def papa(bild, cx, rechts, beine=2, lacht=False, kopf_dx=0, dy=0):
    """Kopf, Pulli und Beine; `rechts` = Blick nach rechts. Bei Blick nach links wird um die
    Körpermitte gespiegelt, der Körper bleibt in den Spalten cx+1 … cx+3."""
    def x(rx):
        return cx + rx if rechts else cx + 4 - rx
    for zeilen, y0, versatz in (((KOPF_LACHT if lacht else KOPF), 4, kopf_dx), (["jjj"] * 4, 7, 0),
                                (BEINE[beine], 11, 0)):
        for k, zeile in enumerate(zeilen):
            for i, c in enumerate(zeile):
                if c != ".":
                    bild.setze(x(i + 1) + versatz, y0 + k + dy, PAPA[c])


def arm(bild, cx, rechts, punkte):
    """Arm als Folge von (rx, y) relativ zur Bezugsspalte; der letzte Punkt ist die Hand."""
    for k, (rx, y) in enumerate(punkte):
        bild.setze(cx + rx if rechts else cx + 4 - rx, y, HAUT if k == len(punkte) - 1 else PULLI)


def turm(bild, links, unten, anzahl, s, ohne_oben=False):
    """Turm aus `anzahl` Resten, linke Spalte `links`, unterste Zeile `unten`; s = Schwanken
    (Versatz der Spitze in Spalten), die Stücke darunter weichen anteilig aus."""
    for k in range(anzahl):
        if ohne_oben and k == anzahl - 1:
            break
        zeilen, farben = RESTE[k][0]
        bild.figur(links + round(s * k / 4), unten - 1 - 2 * k, zeilen, farben)


def schwanken(f):
    """Versatz der Turmspitze je Bild."""
    if HOLEN <= f < DREHEN:                                          # nach jedem neuen Stück
        t = (f - HOLEN) % TAKT - 13
        if t >= 0:
            return 1.6 * math.sin(t * 1.3) * (1 - t / 9)
        return 0
    if DREHEN <= f < GEHEN:
        return 1.2 * math.sin((f - DREHEN) * 0.7)
    if GEHEN <= f < ABSETZEN:
        t = f - GEHEN
        s = 0.9 * math.sin(t * 2 * math.pi / 14)
        if PAUSE_AB - 4 <= f < PAUSE_BIS:                           # bedrohlich: weit nach beiden Seiten
            u = f - (PAUSE_AB - 4)
            s = 3.2 * math.sin(u * 2 * math.pi / 9) * (1 - u / (PAUSE_BIS - PAUSE_AB + 6))
        return s
    return 0


def bilder():
    liste = []
    for f in range(255):
        licht, tuer = licht_und_tuer(f)
        bild = Bild(WAND)
        kueche(bild, tuer)
        genommen = 0 if f < HOLEN else min(5, (f - HOLEN) // TAKT + ((f - HOLEN) % TAKT >= 4))
        kuehlschrank(bild, tuer, genommen)
        s = schwanken(f)
        lehnt = 1 if s >= 1.5 else (-1 if s <= -1.5 else 0)         # Papa geht mit dem Kopf mit

        if f < ZURUECK:
            # ── im Dunkeln vor dem Kühlschrank, Hand an den Griff, Tür auf ──
            papa(bild, X_KUEHL, False)
            if GREIFT <= f < AUF + 4:
                arm(bild, X_KUEHL, False, [(4, 8), (5, 8)])
        elif f < HOLEN:
            # ── zwei Schritte zurück, Arm nach vorn ──
            t = f - ZURUECK
            cx = min(X_HOLEN, X_KUEHL + (t + 1) // 2)
            papa(bild, cx, False, beine=t // 2 % 2 if cx < X_HOLEN else 2)
            arm(bild, cx, False, [(4, 10), (5, 10), (6, 10), (7, 10), (8, 10)])
        elif f < DREHEN:
            # ── holen: die freie Hand greift ins Fach, das Stück fliegt im Bogen auf den Turm ──
            nr, t = divmod(f - HOLEN, TAKT)
            nr = min(nr, 4) if f < HOLEN + 5 * TAKT else 5
            cx = X_HOLEN
            links = cx - 4
            if nr < 5:
                (zeilen, farben), sx, sy = RESTE[nr]
                ex, ey = links + round(s * nr / 4), 8 - 2 * nr
                turm(bild, links, 9, nr, s)
                if t < 4:                                            # Hand fährt ins Fach
                    a = (t + 1) / 4
                    hand = (round(cx - 1 + (sx + 4 - (cx - 1)) * a), round(7 + (sy - 7) * a))
                elif t < 13:                                         # Stück im Bogen heraus
                    a = (t - 3) / 9
                    ix = round(sx + (ex - sx) * a)
                    iy = round(sy + (ey - sy) * a - 4 * math.sin(math.pi * a))
                    bild.figur(ix, iy, zeilen, farben)
                    hand = (ix + 5, iy + 1)
                else:                                                # liegt oben, Hand zurück
                    turm(bild, links, 9, nr + 1, s)
                    a = max(0, 1 - (t - 12) / 4)
                    hand = (round(cx - 1 - 2 * a), round(9 - 3 * a)) if a else None
                papa(bild, cx, False, kopf_dx=lehnt)
                if hand:
                    bild.linie(cx + 1, 7, hand[0], hand[1], PULLI)
                    bild.setze(hand[0], hand[1], HAUT)
            else:
                turm(bild, links, 9, 5, s)
                papa(bild, cx, False, kopf_dx=lehnt)
            arm(bild, cx, False, [(4, 10), (5, 10), (6, 10), (7, 10), (8, 10)])
        elif f < GEHEN:
            # ── umdrehen: der Turm schwenkt vor dem Körper herum ──
            t = f - DREHEN
            a = min(1, max(0, (t - 1) / 8))
            rechts = t >= 5
            links = round(X_HOLEN - 4 + 8 * a)
            papa(bild, X_HOLEN, rechts, kopf_dx=lehnt)
            bild.rechteck(links, 10, 5, 1, PULLI)
            bild.setze(links + (4 if rechts else 0), 10, HAUT)
            turm(bild, links, 9, 5, s)                               # beim Herumschwenken vor dem Körper
        elif f < ABSETZEN:
            # ── zum Tisch; in der Mitte bleibt er stehen und gleicht aus ──
            gelaufen = min(f, PAUSE_AB) - GEHEN + max(0, f - PAUSE_BIS)
            gesamt = (PAUSE_AB - GEHEN) + (ABSETZEN - 4 - PAUSE_BIS)
            cx = min(X_TISCH, X_HOLEN + round((X_TISCH - X_HOLEN) * gelaufen / gesamt))
            steht = PAUSE_AB <= f < PAUSE_BIS or cx == X_TISCH
            turm(bild, cx + 4, 9, 5, s)
            papa(bild, cx, True, beine=2 if steht else (f // 3) % 2, kopf_dx=lehnt)
            arm(bild, cx, True, [(4, 10), (5, 10), (6, 10), (7, 10), (8, 10)])
        else:
            # ── absetzen, die Plätzchendose kippt, Papa fängt sie mit dem Kopf und strahlt ──
            cx = X_TISCH
            t = f - ABSETZEN
            unten = 9 if t < 2 else 10
            knicks = 1 if KIPPEN + 5 <= f < KIPPEN + 7 else 0
            lacht = f >= KIPPEN + 7
            papa(bild, cx, True, lacht=lacht, dy=knicks, beine=2)
            if f < KIPPEN:
                turm(bild, cx + 4, unten, 5, 0)
                if t < 4:
                    arm(bild, cx, True, [(4, unten + 1), (5, unten + 1), (6, unten + 1), (7, unten + 1),
                                         (8, unten + 1)])
            else:
                turm(bild, cx + 4, unten, 5, 0, ohne_oben=True)
                zeilen, farben = PLAETZCHEN
                k = f - KIPPEN
                bahn = [(0, 0), (0, 0), (-1, -1), (-2, -1), (-3, 0), (-4, 1)]   # hüpft hinunter
                bx, by = bahn[min(k, len(bahn) - 1)]
                if k < 2:                                            # neigt sich nach hinten
                    bild.figur(cx + 4 - k, 1, [zeilen[0]], farben)
                    bild.figur(cx + 4, 2, [zeilen[1]], farben)
                else:
                    bild.figur(cx + 4 + bx, 1 + by + knicks, zeilen, farben)
            if lacht:                                                # Arm hoch, Funken um den Kopf
                arm(bild, cx, True, [(0, 7), (-1, 6), (-1, 5), (-2, 4)])
                if f < ZU + 4:
                    for k, (fx, fy) in enumerate([(cx - 2, 1), (cx + 1, 0), (cx - 4, 3)]):
                        if (f // 2 + k) % 3:
                            bild.setze(fx, fy, FUNKEN)
            else:
                bild.setze(cx + 2, 11 + knicks, HAUT)               # Hand hängt
        if licht < 1:
            for y in range(16):
                bild.px[y] = [dimmen(p, licht) for p in bild.px[y]]
        liste.append(bild)
    return liste
