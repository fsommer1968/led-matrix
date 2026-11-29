"""Wichtelpost: In der Poststube beim Weihnachtsmann läuft oben quer eine gläserne Rohrpost-Röhre
mit Messingmündung. Kapsel um Kapsel saust durch die Röhre herein, schießt aus der Mündung und
ploppt in der Luft auf; ein weißer Wunschzettel flattert heraus. Zwei Wichtel mit grünen Mützen
(einer im roten, einer im blauen Gewand) fangen die Zettel abwechselnd mit hochgereckten Armen,
lesen am farbigen Siegel ab, wohin er gehört, flitzen zum Regal mit sechs bunten Fächern und
stopfen ihn ins passende Fach. Das Regal füllt sich; der letzte Zettel findet keinen Platz mehr und
landet dem blauen Wichtel auf dem Kopf, der rote lacht. Dann schiebt der rote das volle Regal auf
seinen Rollen hinaus und zieht ein leeres herein, und der blaue nimmt sich den Zettel vom Kopf und
stopft ihn als ersten ins neue Regal. Die Runde schließt ohne Sprung – 255 Bilder.

Sparsam gezeichnet (29.11.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum einfarbige Wand und Boden, die Röhre aus waagerecht
durchgehenden Zeilen, das Regal aus Brettern und einfarbigen Fächern (die Zettel darin als gerade
Striche), kleine Figuren und kein Fenster. Kein Text auf den Zetteln, nur ein farbiges Siegel.
"""
import math

from basis import B, HAUT, WEISS, Bild, dimmen

NAME = "wichtelpost"
TITEL = "Wichtelpost per Rohrpost"
MODELL = "Opus 5.5 hoch"

# ── Farben ─────────────────────────────────────────────────────────
WAND = (16, 22, 62)
BODEN = (60, 60, 92)
GLAS = (90, 125, 150)                          # Rand der Röhre
ROHR = (0, 26, 38)                             # Innenraum der Röhre (gedämpft)
MESSING = (230, 160, 0)
MESSING_DUNKEL = (150, 90, 0)
KAPPE = (220, 0, 0)
HOLZ = (49, 19, 0)                             # HELLBRAUN: Holz leuchtet orange, darum sehr dunkel
RAD = (120, 120, 135)
ZETTEL = (235, 235, 240)
ZETTEL_FACH = (200, 200, 212)                  # Zettel im Fach etwas matter
FUNKE = (255, 230, 80)
MUETZE = (0, 200, 40)
AUGE = (40, 20, 10)
STIEFEL = (49, 19, 0)
GEWAND_A = (225, 0, 0)                         # roter Wichtel
GEWAND_B = (0, 90, 255)                        # blauer Wichtel

# Fächer 0–2 oben, 3–5 unten (von links): Rückwand gedämpft, Siegel kräftig
SIEGEL = [(255, 0, 0), (255, 210, 0), (0, 110, 255), (0, 220, 60), (190, 0, 255), (0, 230, 200)]
RUECKWAND = [dimmen(c, 0.42) for c in SIEGEL]

# ── Lage ───────────────────────────────────────────────────────────
ROHR_ENDE = 30                                 # Röhre Zeilen 0–3 von Spalte 0 bis hier
RING = 31                                      # Messingring an der Mündung (Zeilen 0–3)
RX = 44                                        # Regal: linkes Brett; Bretter 44, 50, 56, 62
FACH_X = [45, 51, 57]                          # linke Spalte der Fächer (je 5 breit)
FACH_ZEILE = [7, 11]                           # unterste Zeile der oberen bzw. unteren Fächer
FUSS = 14                                      # Füße der Wichtel; Boden Zeile 15
HEIM_A, HEIM_B = 30, 37                        # Plätze der Wichtel (linke Spalte des Sprites)

# ── Ablauf ─────────────────────────────────────────────────────────
TAKT = 14                                      # alle 14 Bilder kommt eine Kapsel
ZIEL_FACH = [1, 5, 3, 2, 0, 4, 4, 5, 1, 2, 0]  # Fach je Zettel (abwechselnd rot, blau)
ERSTES = 3                                     # dieses Fach hat zu Beginn schon einen Zettel
UEBER = len(ZIEL_FACH)                         # Kapsel Nr. 11: kein Platz mehr, landet auf dem Kopf
FANG = 23                                      # Bilder vom Einschuss bis in die Hände
POP = 14                                       # … bis zum Aufploppen
SCHRITT = 2                                    # Spalten je Bild beim Gehen

# ── Figuren ────────────────────────────────────────────────────────
# Wichtel, 5 breit, 7 Zeilen (Zeilen 8–14): w Bommel, m Mütze, h Haut, a Auge, j Gewand, s Stiefel
# von der Seite (Blick nach rechts)
STEHT = ["w....", ".mm..", ".mmm.", ".hah.", ".jjj.", ".jjj.", ".s.s."]
GEHT = ["w....", ".mm..", ".mmm.", ".hah.", ".jjj.", ".jjj.", "..s.."]
TRAEGT = ["w.....", ".mm...", ".mmmZc", ".hahZZ", ".jjjh.", ".jjj..", ".s.s.."]
TRAEGT_GEHT = ["w.....", ".mm...", ".mmmZc", ".hahZZ", ".jjjh.", ".jjj..", "..s..."]
STOPFT = ["w....", ".mm..", ".mmm.", ".hah.", ".jjjj", ".jjj.", ".s.s."]     # Arm wird eigens gezeichnet
SCHIEBT = ["w....", ".mm..", ".mmm.", ".hahh", ".jjjj", ".jjj.", ".s.s."]
SCHIEBT_GEHT = ["w....", ".mm..", ".mmm.", ".hahh", ".jjjj", ".jjj.", "..s.."]
ZIEHT = ["w....", ".mm..", ".mmm.", ".hah.", "hjjj.", ".jjj.", ".s.s."]      # Hand hinten (gespiegelt)
ZIEHT_GEHT = ["w....", ".mm..", ".mmm.", ".hah.", "hjjj.", ".jjj.", "..s.."]
# von vorn
VORN = ["..w..", ".mmm.", ".mmm.", ".aha.", "jjjjj", ".jjj.", ".s.s."]
ARME_HOCH = ["h...h", "j.w.j", "jmmmj", ".aha.", ".jjj.", ".jjj.", ".s.s."]
LACHT = ["..w..", ".mmm.", ".mmm.", ".aha.", "hjjjh", ".jjj.", "s...s"]       # hüpft vor Lachen
POSEN = {"steht": STEHT, "geht": GEHT, "traegt": TRAEGT, "traegt_geht": TRAEGT_GEHT,
         "stopft": STOPFT, "schiebt": SCHIEBT, "schiebt_geht": SCHIEBT_GEHT, "zieht": ZIEHT,
         "zieht_geht": ZIEHT_GEHT, "vorn": VORN, "arme_hoch": ARME_HOCH, "lacht": LACHT}

# Zettel im Flug, 3 breit: flach, gekippt, andersherum gekippt (c = Siegel)
FLATTERN = [["ZZc", "ZZZ"], ["ZZ.", ".cZ"], [".ZZ", "Zc."], ["ZZZ", "cZZ"]]


def einschuss(k):
    return k * TAKT


class Ablauf:
    """Bild für Bild: Lage, Pose, Blickrichtung und Beiwerk eines Wichtels."""

    def __init__(self, x):
        self.x, self.links, self.bilder = x, False, []

    def halte(self, n, pose, **beiwerk):
        for _ in range(n):
            self.bilder.append((self.x, pose, self.links, beiwerk))

    def bis(self, f, pose, **beiwerk):
        assert len(self.bilder) <= f, (len(self.bilder), f)
        self.halte(f - len(self.bilder), pose, **beiwerk)

    def gehe(self, ziel, posen=("steht", "geht"), links=None, schritt=SCHRITT, **beiwerk):
        self.links = ziel < self.x if links is None else links
        k = 0
        while self.x != ziel:
            self.x += max(-schritt, min(schritt, ziel - self.x))
            self.bilder.append((self.x, posen[k % 2 == 0], self.links, beiwerk))
            k += 1

    def fange(self, k):
        """Arme hoch, der Zettel aus Kapsel k kommt in die Hände."""
        self.links = False
        self.bis(einschuss(k) + FANG - 3, "steht")
        self.halte(3, "arme_hoch")
        self.halte(2, "arme_hoch", oben=SIEGEL[ziel(k)])

    def stopfe(self, fach, nr, siegel):
        """Zum Fach gehen, Zettel Nr. nr (0 unten, 1 darüber) hineinschieben, heimkehren."""
        heim = self.x
        sx = FACH_X[fach % 3] - 5
        self.gehe(sx, ("traegt", "traegt_geht"), siegel=siegel)
        zeile = FACH_ZEILE[fach // 3] - nr
        for d in (-2, -1, 0):
            self.halte(1, "stopft", arm=(sx + 4, zeile), schiebt=(FACH_X[fach % 3] + nr + d, zeile))
        ereignisse.append((len(self.bilder) - 1, fach))
        self.halte(1, "steht")
        self.gehe(heim)
        self.links = False


def ziel(k):
    return ZIEL_FACH[k] if k < UEBER else ERSTES


# ── Ablauf beider Wichtel und des Regals ───────────────────────────
ereignisse = []                                # (Bild, Fach): ab hier liegt ein Zettel mehr im Fach
A, Bw = Ablauf(HEIM_A), Ablauf(HEIM_B)
belegt = {ERSTES: 1}
for k, fach in enumerate(ZIEL_FACH):
    w = A if k % 2 == 0 else Bw
    w.fange(k)
    w.stopfe(fach, belegt.get(fach, 0), SIEGEL[fach])
    belegt[fach] = belegt.get(fach, 0) + 1
assert all(belegt[f] == 2 for f in range(6))

T_KOPF = einschuss(UEBER) + FANG               # der letzte Zettel landet auf dem blauen Kopf
Bw.bis(T_KOPF, "steht")
Bw.halte(3, "steht", kopf=True)
Bw.halte(4, "vorn", kopf=True)                 # schaut verdutzt nach vorn
# der Rote lacht, dann schiebt er das volle Regal hinaus und zieht ein leeres herein
A.bis(max(len(A.bilder), T_KOPF + 1), "steht")
for i in range(6):
    A.halte(1, "lacht" if i % 2 == 0 else "vorn", dy=-1 if i % 2 == 0 else 0)
A.gehe(RX - 5)
T_SCHIEBEN = len(A.bilder)
A.gehe(64, ("schiebt", "schiebt_geht"), links=False, schritt=1)    # schwer: langsam
T_DRAUSSEN = len(A.bilder)
A.halte(2, "steht")
A.x = 64
A.links = True
T_ZURUECK = len(A.bilder)
A.gehe(RX - 5, ("zieht", "zieht_geht"), links=True, schritt=1)
T_DRIN = len(A.bilder)
A.gehe(HEIM_A)
A.links = False
A.bis(255, "steht")

for j, i in enumerate(range(T_KOPF + 7, T_ZURUECK + 8, 6)):          # schaut sich ratlos um
    Bw.links = j % 4 == 1
    Bw.bis(min(i + 6, T_ZURUECK + 8), "vorn" if j % 2 == 0 else "steht", kopf=True)
Bw.halte(3, "arme_hoch", oben=SIEGEL[ERSTES])  # nimmt den Zettel vom Kopf …
Bw.links = False
Bw.bis(T_DRIN, "traegt", siegel=SIEGEL[ERSTES])                      # … und wartet aufs leere Regal
Bw.stopfe(ERSTES, 0, SIEGEL[ERSTES])
T_ERSTES = ereignisse.pop()[0]                  # dieser Zettel ist schon der Anfangszustand
Bw.bis(255, "steht")
assert len(A.bilder) == len(Bw.bilder) == 255, (len(A.bilder), len(Bw.bilder))


def regal_versatz(f):
    """Wie weit das Regal nach rechts geschoben ist (0 = an seinem Platz)."""
    if T_SCHIEBEN <= f < T_DRAUSSEN:
        return min(64 - RX, A.bilder[f][0] - (RX - 5))
    if T_DRAUSSEN <= f < T_ZURUECK:
        return 64 - RX
    if T_ZURUECK <= f < T_DRIN:
        return A.bilder[f][0] - (RX - 5)
    return 0


def fuellung(f):
    """Zettel je Fach im Bild f."""
    if T_DRAUSSEN <= f:                        # leeres Regal (bis der Kopf-Zettel hineinkommt)
        voll = [0] * 6
        if f >= T_ERSTES:
            voll[ERSTES] = 1
        return voll
    voll = [0] * 6
    voll[ERSTES] = 1
    for t, fach in ereignisse:
        if t <= f:
            voll[fach] += 1
    return voll


# ── Zeichnen ───────────────────────────────────────────────────────
def regal(bild, f):
    dx = regal_versatz(f)
    voll = fuellung(f)
    for x in (RX, RX + 6, RX + 12, RX + 18):                         # senkrechte Bretter
        bild.rechteck(x + dx, 4, 1, 9, HOLZ)
    for y in (4, 8, 12):                                             # Böden
        bild.rechteck(RX + dx, y, 19, 1, HOLZ)
    for fach in range(6):
        x0 = FACH_X[fach % 3] + dx
        unten = FACH_ZEILE[fach // 3]
        bild.rechteck(x0, unten - 2, 5, 3, RUECKWAND[fach])
        for nr in range(voll[fach]):
            bild.rechteck(x0 + nr, unten - nr, 4, 1, ZETTEL_FACH)
    for x in (RX + 1, RX + 17):                                      # Beine mit Rollen
        bild.setze(x + dx, 13, HOLZ)
        bild.rechteck(x - 1 + dx, 14, 3, 1, RAD)


def roehre(bild):
    bild.rechteck(0, 0, ROHR_ENDE + 1, 1, GLAS)
    bild.rechteck(0, 1, ROHR_ENDE + 1, 2, ROHR)
    bild.rechteck(0, 3, ROHR_ENDE + 1, 1, GLAS)
    bild.rechteck(RING, 0, 2, 4, MESSING)
    for x in (8, 20):                                                # Schellen
        bild.rechteck(x, 0, 1, 4, MESSING_DUNKEL)


def kapsel(bild, f, k):
    """Kapsel k: saust durch die Röhre, schießt heraus, ploppt auf; dann flattert der Zettel."""
    t = f - einschuss(k)
    siegel = SIEGEL[ziel(k)]
    if 0 <= t < 12:                                                  # in der Röhre
        x = -4 + 3 * t
        bild.rechteck(x, 1, 3, 2, MESSING)
        bild.rechteck(x + 3, 1, 1, 2, KAPPE)
    elif 12 <= t < POP:                                              # aus der Mündung heraus
        x, y = 33 + 2 * (t - 12), 1 + (t - 12)
        bild.rechteck(x, y, 3, 2, MESSING)
        bild.rechteck(x + 3, y, 1, 2, KAPPE)
    elif t == POP:                                                   # Plopp!
        for sx, sy in ((35, 1), (40, 1), (35, 5), (40, 5)):
            bild.setze(sx, sy, FUNKE)
        bild.rechteck(36, 2, 4, 2, ZETTEL)
        bild.setze(39, 2, siegel)
    elif POP < t < FANG:                                             # Hälften fliegen weg, Zettel flattert
        if t <= POP + 2:
            s = t - POP
            bild.rechteck(35 - 2 * s, 2 + s, 2, 1, MESSING_DUNKEL)
            bild.rechteck(40 + 2 * s, 2 + s, 1, 1, KAPPE)
            bild.setze(40 + 2 * s - 1, 2 + s, MESSING_DUNKEL)
        a = (t - POP) / (FANG - POP)
        if k == UEBER:                                               # landet auf dem blauen Kopf
            zx, zy = HEIM_B + 1, 6
        else:
            w = A if k % 2 == 0 else Bw
            zx, zy = w.bilder[einschuss(k) + FANG][0] + 1, 6
        x = round(36 + (zx - 36) * a + 1.4 * math.sin(a * math.pi * 3))
        y = round(3 + (zy - 3) * a)
        bild.figur(x, y, FLATTERN[t % 4], {"Z": ZETTEL, "c": siegel})


def wichtel(bild, f, ablauf, gewand):
    x, pose, links, beiwerk = ablauf.bilder[f]
    dy = beiwerk.get("dy", 0)
    farben = {"w": WEISS, "m": MUETZE, "h": HAUT, "a": AUGE, "j": gewand, "s": STIEFEL,
              "Z": ZETTEL, "c": beiwerk.get("siegel", ZETTEL)}
    zeilen = POSEN[pose]
    bild.figur(x, FUSS - len(zeilen) + 1 + dy, zeilen, farben, spiegeln=links)
    if "oben" in beiwerk:                                            # Zettel über den Händen
        bild.figur(x + 1, 6, ["ZZc", "ZZZ"], {"Z": ZETTEL, "c": beiwerk["oben"]})
    if beiwerk.get("kopf"):                                          # Zettel auf dem Kopf
        bild.figur(x + 1, 6, ["..cZ", "ZZZ."], {"Z": ZETTEL, "c": SIEGEL[ERSTES]})
    if "arm" in beiwerk:                                             # Arm zum Fach hinauf
        hx, hy = beiwerk["arm"]
        sx, sy = beiwerk["schiebt"]
        bild.rechteck(sx, sy, 4, 1, ZETTEL)
        for y in range(hy + 1, 12):
            bild.setze(hx, y, gewand)
        bild.setze(hx, hy, HAUT)


def bilder():
    liste = []
    for f in range(255):
        bild = Bild(WAND)
        bild.rechteck(0, 15, B, 1, BODEN)
        regal(bild, f)
        roehre(bild)
        for k in range(UEBER + 1):
            kapsel(bild, f, k)
        wichtel(bild, f, Bw, GEWAND_B)
        wichtel(bild, f, A, GEWAND_A)
        liste.append(bild)
    return liste
