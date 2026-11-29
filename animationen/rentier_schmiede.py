"""Neue Hufeisen beim Weihnachtsmann: In der Werkstatt (Steinwand, Tannengirlande mit drei Lämpchen,
links die glimmende Esse und eine Kiste voller Hufeisen, rechts die offene Tür in die Schneenacht)
wartet ein Wichtel-Schmied mit roter Zipfelmütze. Ein Rentier mit rotem Schal kommt mit stumpfen,
alten Hufen zur Tür herein und bleibt seitlich stehen. Der Wichtel holt ein glänzendes Hufeisen aus
der Kiste, geht nach hinten, hebt den Hinterhuf an und nagelt das Eisen mit drei Schlägen an (kleine
Funken), dann dasselbe vorn. Beim Absetzen klickt der neue Huf zum ersten Mal und blitzt silbern.
Der Wichtel geht zurück an seinen Platz, das Rentier probiert vorsichtig zweimal den Vorderhuf –
und dann steppt es auf dem Steinboden: Huf um Huf, jeder Schritt klickt mit kleinen weißen
Klickstrichen, es springt zu einer Pirouette (von der Seite, von vorn, andersherum, von hinten),
landet mit allen vier Hufen zugleich, trommelt im doppelten Takt und verbeugt sich vor dem Wichtel,
der begeistert klatscht. Zum Schluss dreht es sich um und trabt klickend zur Tür hinaus, der Wichtel
winkt. Die Runde geht ohne Sprung in sich über – 255 Bilder.

Sparsam gezeichnet (29.11.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum Wand, Girlande und Boden als durchgehende Zeilen, nur
drei Lämpchen, keine Hufeisen an der Wand (kosteten 6 KB), Esse, Kiste und Tür aus gleichen
Nachbarspalten, ein Wichtel drei Spalten breit, je Hammerschlag zwei Funken, je Schritt nur vier
Klickpunkte. Das Fell ist sehr dunkel (Braun leuchtet auf den LEDs sonst orange) und steht vor der
helleren Steinwand.

0–26     das Rentier kommt zur Tür herein (alte, stumpfe Hufe)
14–46    der Wichtel holt ein Hufeisen aus der Kiste und geht nach hinten
46–77    Hinterhuf anheben, drei Schläge, absetzen (erster Klick)
77–97    der Wichtel geht nach vorn; 97–128 Vorderhuf ebenso
128–136  der Wichtel geht an seinen Platz; 134–148 das Rentier probiert zweimal
148–184  Stepptanz, Huf um Huf; 184–200 Pirouette mit Sprung; 200–216 doppelter Takt
216–232  Verbeugung, der Wichtel klatscht; 232–238 umdrehen; 238–252 klickend hinaus
"""
from basis import BRAUN, GOLD, HAUT, HELLBRAUN, NACHTBLAU, ROT, WEISS, Bild

NAME = "rentier_schmiede"
TITEL = "Neue Hufeisen fürs Rentier"
MODELL = "Opus 5.5 hoch"

RUNDE = 255

# ── Farben ─────────────────────────────────────────────────────────
WAND = (58, 64, 100)                           # Steinwand (große Fläche, gedämpft, heller als das Fell)
GIRLANDE = (0, 80, 28)
LICHTER = [(16, ROT), (32, GOLD), (48, ROT)]
KANTE = (125, 128, 152)                        # Steinboden: helle Oberkante, darunter dunkler
BODEN = (82, 85, 108)
STEIN = (100, 102, 122)                        # Esse
STEIN_HELL = (140, 142, 160)
GLUT = (235, 45, 0)
FLAMME = (255, 150, 0)
HOLZ = (66, 38, 9)                             # Kiste, Türrahmen (sehr dunkel)
SCHNEE = (190, 200, 235)
STERN = (255, 240, 200)
SILBER = (215, 220, 245)                       # neue Hufeisen
SILBER_MATT = (130, 134, 160)                  # Hufeisen in der Kiste
HUF_ALT = (55, 52, 62)                         # alte, stumpfe Hufe
FELL = HELLBRAUN                               # (49,19,0): auf den LEDs Braun, am Bildschirm fast schwarz
LAUF = BRAUN                                   # die fernen Läufe noch dunkler
GEWEIH = (205, 180, 145)                       # blass, sonst leuchtet es orange
AUGE = (230, 230, 245)
SCHNAUZE = HAUT
SCHWANZ = (190, 175, 160)
SCHAL = ROT
KLICK = WEISS
KLICK_MATT = (150, 155, 185)
FUNKE = (255, 220, 60)
MUETZE = ROT
JACKE = (0, 150, 50)
STIEFEL = (30, 30, 40)
WICHTEL_AUGE = (40, 20, 10)
STIEL = HOLZ
HAMMERKOPF = (120, 122, 145)                   # dunkler als die neuen Eisen

# ── Rentier von der Seite (Blick nach links, 15 breit, Zeilen 0–9 ohne Läufe): a Geweih, h Fell,
#    e Auge, m Schnauze, s Schal, t Schwanz. Die Läufe (Zeilen 10–12) zeichnet beine().
KOERPER = ["..a..a.........",
           "..aa.a.........",
           "...aa..........",
           ".hhhh..........",
           "mhehh..........",
           "...ss..........",
           "...sss.......t.",
           "...hhhhhhhhhh..",
           "...hhhhhhhhhh..",
           "....hhhhhhhh..."]
# Verbeugung: Kopf tief vor der Brust, Hinterteil oben, der vordere Lauf weit nach vorn gestreckt (mit Läufen, v/w Hufe)
VERBEUGT = ["...............",
            "...............",
            "...............",
            "...............",
            "..a..a.........",
            "..aa.a.........",
            "...aa........t.",
            ".hhhh..hhhhhh..",
            "mhehhsshhhhhh..",
            "....shhhhhhhh..",
            "..h..d...d.h...",
            ".h...d...d.h...",
            "v....v...w.w..."]
# von vorn und von hinten (7 breit), für die Pirouette und das Umdrehen
VORN = ["a.....a", "aa...aa", ".aa.aa.", "..hhh..", "..ehe..", "..hmh..", ".hsssh.",
        ".hhhhh.", ".hhhhh.", "..hhh..", "..h.h..", "..h.h..", "..v.v.."]
HINTEN = ["a.....a", "aa...aa", ".aa.aa.", "..hhh..", "..hhh..", "..hhh..", ".hsssh.",
          ".hhhhh.", ".hhthh.", "..hhh..", "..h.h..", "..h.h..", "..w.w.."]

# Läufe: Spalte in der Figur, Farbe, vorn/hinten. v… vordere, h… hintere; n nah, f fern.
LAEUFE = {"vn": (3, FELL, "v"), "vf": (5, LAUF, "v"), "hf": (9, LAUF, "h"), "hn": (11, FELL, "h")}

RY = 1                                         # Oberkante der Figur; die Hufe stehen auf Zeile 13
STAND_X = 24                                   # Rentier beim Beschlagen (Spalten 24–38)
DRAUSSEN = 64                                  # ganz rechts draußen

# ── Wichtel (Blick nach rechts, 3 breit, Zeilen 7–13): w Bommel, r Mütze, h Gesicht, a Auge,
#    g Jacke, b Stiefel
WICHTEL = ["w..", "rr.", "rrr", "hha", "ggg", "ggg", "b.b"]
WICHTEL_GEHT = ["w..", "rr.", "rrr", "hha", "ggg", "ggg", ".b."]
W_FARBEN = {"w": WEISS, "r": MUETZE, "h": HAUT, "a": WICHTEL_AUGE, "g": JACKE, "b": STIEFEL}
WY = 7
HEIM_X = 12                                    # sein Platz neben der Kiste
HINTEN_X, VORN_X = 39, 21                      # beim Hinterhuf (Blick nach links), beim Vorderhuf
HUFEISEN = ["x.x", "xxx"]

# ── Ablauf ─────────────────────────────────────────────────────────
EIN_BIS = 26                                   # Rentier kommt herein
DREHT_KISTE, BUECKT, HAT_EISEN, GEHT_1 = 14, 17, 22, 24
HEBT_H, NAGEL_H, ABSETZEN_H, GEHT_2 = 46, 50, 75, 77
HEBT_V, NAGEL_V, ABSETZEN_V, GEHT_3 = 97, 101, 126, 128
DAHEIM = 136
TAKT = 7                                       # ein Hammerschlag; trifft im vierten Bild
SCHLAEGE = 3
PROBE = [(134, "vn", 3), (140, "vn", 3)]       # Beginn, Lauf, Bilder in der Luft
STEPP = [(148 + 6 * i, l, 3) for i, l in enumerate(["vn", "hn", "vf", "hf", "vn", "hn"])]
SPRUNG_VON, SPRUNG_BIS = 185, 199              # Pirouette in der Luft, Landung in 199
DREHUNG = [(185, "l"), (188, "vorn"), (191, "r"), (194, "hinten"), (197, "l")]
SCHNELL = [(200 + 4 * i, l, 2) for i, l in enumerate(["vn", "vf", "hn", "hf"])]
VERBEUGT_VON, VERBEUGT_BIS = 216, 230
KLATSCHT_VON, KLATSCHT_BIS = 216, 236
UMDREHEN, RAUS_VON, RAUS_BIS = 232, 238, 252
WINKT_VON, WINKT_BIS = 240, 250


def _sanft(a):
    a = max(0.0, min(1.0, a))
    return a * a * (3 - 2 * a)


# ── Rentier ────────────────────────────────────────────────────────
def zustand(f):
    """Lage des Rentiers in Bild f: Spalte, Blick ('l', 'r', 'vorn', 'hinten', 'verbeugt'),
    Höhe über dem Boden und Stellung jedes Laufs ('steht', 'hoch', 'vor', 'zurueck')."""
    f %= RUNDE
    x, blick, dy = STAND_X, "l", 0
    beine = {l: "steht" for l in LAEUFE}
    if f < EIN_BIS:                                                  # kommt herein, Schritt im Wechsel
        x = round(DRAUSSEN + (STAND_X - DRAUSSEN) * _sanft(f / EIN_BIS))
        if f < EIN_BIS - 3:
            _gang(beine, f)
    elif HEBT_H <= f < ABSETZEN_H:
        beine["hn"] = "zurueck"
    elif HEBT_V <= f < ABSETZEN_V:
        beine["vn"] = "vor"
    elif SPRUNG_VON <= f < SPRUNG_BIS:
        dy = -1
        blick = [b for s, b in DREHUNG if f >= s][-1]
    elif VERBEUGT_VON <= f < VERBEUGT_BIS:
        blick = "verbeugt"
    elif UMDREHEN <= f < RAUS_VON:
        blick = "vorn" if f < UMDREHEN + 4 else "r"
    elif f >= RAUS_VON:
        blick = "r"
        x = round(STAND_X + (DRAUSSEN - STAND_X) * _sanft((f - RAUS_VON) / (RAUS_BIS - RAUS_VON)))
        if f < RAUS_BIS - 1:
            _gang(beine, f)
    for start, lauf, dauer in PROBE + STEPP + SCHNELL:
        if start <= f < start + dauer:
            beine[lauf] = "hoch"
    return x, blick, dy, beine


def _gang(beine, f):
    """Schritt im Wechsel: diagonal gegenüberliegende Läufe zugleich in der Luft."""
    phase = (f // 2) % 4
    if phase == 0:
        beine["vn"] = beine["hf"] = "hoch"
    elif phase == 2:
        beine["hn"] = beine["vf"] = "hoch"


def hufe_neu(f):
    """Welche Hufe schon die neuen Eisen tragen (das Eisen sitzt, sobald der Huf angehoben ist)."""
    f %= RUNDE
    return {"h": HEBT_H <= f, "v": HEBT_V <= f}


def huf_farbe(f, gruppe):
    if not hufe_neu(f)[gruppe]:
        return HUF_ALT
    ab = ABSETZEN_H if gruppe == "h" else ABSETZEN_V
    if 0 <= f - ab < 6 and (f - ab) % 2 == 0:                       # blitzt nach dem Absetzen
        return WEISS
    return SILBER


def _setzer(bild, x0, rechts, breite=15):
    def p(dx, dy, farbe):
        bild.setze(x0 + (breite - 1 - dx if rechts else dx), dy, farbe)
    return p


def bein_punkte(stellung, spalte):
    """Pixel eines Laufs in Figurkoordinaten (Zeilen 10–12) und wo der Huf sitzt."""
    if stellung == "hoch":                                           # angewinkelt, Huf eine Zeile höher
        return [(spalte, 10)], (spalte - 1, 11)
    if stellung == "vor":                                            # zum Beschlagen nach vorn gehoben
        return [(spalte - 1, 10)], (spalte - 2, 10)
    if stellung == "zurueck":                                        # nach hinten gehoben
        return [(spalte + 1, 10)], (spalte + 2, 10)
    return [(spalte, 10), (spalte, 11)], (spalte, 12)


def huf_orte(f):
    """Bildpunkte aller Hufe, die gerade fest auf dem Boden stehen (für die Klicks)."""
    x, blick, dy, beine = zustand(f)
    if dy or blick not in ("l", "r"):
        return {}
    orte = {}
    for lauf, (spalte, _, _) in LAEUFE.items():
        if beine[lauf] == "steht":
            hx, hy = bein_punkte("steht", spalte)[1]
            orte[lauf] = (x + (15 - hx if blick == "r" else hx), RY + hy)
    return orte


def rentier(bild, f):
    x, blick, dy, beine = zustand(f)
    y0 = RY + dy
    farben = {"a": GEWEIH, "h": FELL, "e": AUGE, "m": SCHNAUZE, "s": SCHAL, "t": SCHWANZ,
              "d": LAUF, "v": huf_farbe(f, "v"), "w": huf_farbe(f, "h")}
    if blick in ("vorn", "hinten"):
        bild.figur(x + 4, y0, VORN if blick == "vorn" else HINTEN, farben)
        return
    if blick == "verbeugt":
        bild.figur(x, y0, VERBEUGT, farben)
        return
    rechts = blick == "r"
    p = _setzer(bild, x + rechts, rechts)                            # gespiegelt: Rumpf bleibt stehen
    kopf = kopf_wiegen(f)
    for dy_, zeile in enumerate(KOERPER):
        for dx, c in enumerate(zeile):
            if c != ".":
                p(dx + (kopf if dy_ < 5 else 0), y0 + dy_, farben[c])
    for lauf, (spalte, farbe, gruppe) in LAEUFE.items():
        punkte, huf = bein_punkte(beine[lauf], spalte)
        for dx, dy_ in punkte:
            p(dx, y0 + dy_, farbe)
        p(huf[0], y0 + huf[1], farben["v" if gruppe == "v" else "w"])


def kopf_wiegen(f):
    """Beim Steppen wiegt der Kopf im Takt: jeder zweite Schritt eine Spalte nach vorn."""
    f %= RUNDE
    schritte = [i for i, (start, _, _) in enumerate(PROBE + STEPP + SCHNELL) if start <= f]
    if not schritte or f >= VERBEUGT_VON:
        return 0
    return -1 if schritte[-1] % 2 else 0


def klicks(bild, f):
    """Setzt ein neuer Huf auf, klickt es: zwei weiße Striche, im nächsten Bild weiter außen."""
    for alter in (0, 1):
        jetzt, vorher = huf_orte(f - alter), huf_orte(f - alter - 1)
        neu = hufe_neu(f - alter)
        for lauf, (hx, hy) in jetzt.items():
            if lauf in vorher or not neu[LAEUFE[lauf][2]]:
                continue
            for s in (-1, 1):
                if alter == 0:
                    bild.setze(hx + s, hy - 1, KLICK)
                else:
                    bild.setze(hx + 2 * s, hy - 2, KLICK_MATT)


# ── Wichtel ────────────────────────────────────────────────────────
def _gehen(f, von, bis, a, b):
    x = round(von + (bis - von) * _sanft((f - a + 1) / (b - a)))
    return x, a <= f < b - 1 and (f // 2) % 2 == 1


def wichtel(bild, f):
    """Zeichnet den Wichtel; liefert, wo er gerade hämmert (Huf, Richtung, Schlagstufe) oder None."""
    rechts, geht, tief, eisen, arbeit = True, False, 0, False, None
    if f < DREHT_KISTE:
        x = HEIM_X
    elif f < GEHT_1:                                                 # dreht sich zur Kiste, bückt sich
        x, rechts = HEIM_X, False
        tief = 1 if BUECKT <= f < HAT_EISEN else 0
        eisen = f >= HAT_EISEN
    elif f < HEBT_H:                                                 # trägt das Eisen nach hinten
        x, geht = _gehen(f, HEIM_X, HINTEN_X, GEHT_1, HEBT_H)
        eisen = True
    elif f < GEHT_2:                                                 # beschlägt den Hinterhuf
        x, rechts = HINTEN_X, False
        arbeit = (f - HEBT_H, f - NAGEL_H)
    elif f < HEBT_V:                                                 # holt das zweite Eisen aus der Tasche
        x, geht = _gehen(f, HINTEN_X, VORN_X, GEHT_2, HEBT_V)
        rechts, eisen = False, True
    elif f < GEHT_3:                                                 # beschlägt den Vorderhuf
        x = VORN_X
        arbeit = (f - HEBT_V, f - NAGEL_V)
    elif f < DAHEIM:                                                 # zurück an seinen Platz
        x, geht = _gehen(f, VORN_X, HEIM_X, GEHT_3, DAHEIM)
        rechts = False
    else:
        x = HEIM_X
    zeilen = WICHTEL_GEHT if geht else WICHTEL
    bild.figur(x, WY + tief, zeilen, W_FARBEN, spiegeln=not rechts)
    vorn = x + 3 if rechts else x - 1                                # Spalte vor ihm
    s = 1 if rechts else -1
    if eisen:                                                        # hält das Hufeisen vor sich
        bild.figur(vorn if rechts else vorn - 2, WY + 3 + tief, HUFEISEN, {"x": SILBER})
    elif tief:
        bild.setze(vorn, WY + 5, HAUT)                               # greift in die Kiste
    if arbeit:
        _haemmern(bild, vorn, s, *arbeit)
    elif KLATSCHT_VON <= f < KLATSCHT_BIS:                           # klatscht vor der Brust
        if (f // 2) % 2:
            bild.setze(vorn, WY + 4, HAUT)
            bild.setze(vorn + s, WY + 3, KLICK_MATT)
        else:
            bild.setze(vorn, WY + 3, HAUT)
            bild.setze(vorn, WY + 5, HAUT)
    elif WINKT_VON <= f < WINKT_BIS:                                 # winkt dem Rentier nach
        bild.setze(vorn, WY + (1 if (f // 3) % 2 else 2), HAUT)
        bild.setze(vorn, WY + 3, JACKE)


def _haemmern(bild, vorn, s, seit_heben, seit_nagel):
    """Hält den Huf mit der einen Hand und schlägt mit der anderen; Huf liegt zwei Spalten vor ihm."""
    hx, hy = vorn + s, 11
    bild.setze(vorn, hy + 1, HAUT)                                   # Hand unter dem Huf
    if seit_nagel < 0 or seit_nagel >= TAKT * SCHLAEGE:              # Hammer ruht an der Seite
        bild.setze(vorn, hy - 1, HAUT)
        bild.setze(vorn, hy - 2, HAMMERKOPF)
        return
    stufe = [0, 0, 1, 2, 2, 1, 0][seit_nagel % TAKT]
    if stufe == 0:                                                   # ausgeholt
        bild.setze(vorn, hy - 2, HAUT)
        bild.setze(vorn, hy - 3, STIEL)
        bild.setze(vorn, hy - 4, HAMMERKOPF)
        bild.setze(vorn + s, hy - 4, HAMMERKOPF)
    elif stufe == 1:
        bild.setze(vorn, hy - 2, HAUT)
        bild.setze(hx, hy - 3, HAMMERKOPF)
        bild.setze(hx, hy - 2, HAMMERKOPF)
    else:                                                            # Schlag aufs Eisen
        bild.setze(vorn, hy - 1, HAUT)
        bild.setze(hx, hy - 1, HAMMERKOPF)
        bild.setze(hx + s, hy - 1, HAMMERKOPF)
        t = seit_nagel % TAKT - 3                                    # zwei Funken stieben weg
        if t == 0:
            bild.setze(hx + 2 * s, hy - 2, WEISS)
            bild.setze(hx - s, hy - 2, FUNKE)
        elif t == 1:
            bild.setze(hx + 3 * s, hy - 3, FUNKE)
            bild.setze(hx - s, hy - 4, FUNKE)


# ── Werkstatt ──────────────────────────────────────────────────────
def werkstatt(bild, f):
    bild.rechteck(0, 0, 64, 1, GIRLANDE)
    for x, farbe in LICHTER:
        bild.setze(x, 0, farbe)
    bild.rechteck(0, 14, 64, 1, KANTE)
    bild.rechteck(0, 15, 64, 1, BODEN)
    # Esse: Rauchfang, Feueröffnung mit Glut, Sockel
    bild.rechteck(1, 1, 4, 5, STEIN)
    bild.rechteck(0, 6, 6, 1, STEIN_HELL)
    bild.rechteck(1, 7, 4, 2, NACHTBLAU)
    bild.rechteck(1, 9, 4, 1, GLUT)
    bild.setze(2 + (1 if (f // 5) % 3 == 1 else 0), 8, FLAMME)      # Flämmchen (Periode 15 teilt 255)
    bild.rechteck(0, 10, 6, 4, STEIN)
    bild.rechteck(0, 10, 6, 1, STEIN_HELL)
    # Kiste voller Hufeisen
    bild.rechteck(7, 11, 4, 3, HOLZ)
    bild.rechteck(7, 10, 4, 1, SILBER_MATT)
    # offene Tür in die Schneenacht
    bild.rechteck(56, 1, 8, 13, HOLZ)
    bild.rechteck(57, 2, 7, 10, NACHTBLAU)
    bild.rechteck(57, 12, 7, 2, SCHNEE)
    bild.setze(61, 4, STERN)


def bilder():
    liste = []
    for f in range(RUNDE):
        bild = Bild(WAND)
        werkstatt(bild, f)
        klicks(bild, f)
        rentier(bild, f)
        wichtel(bild, f)
        liste.append(bild)
    return liste
