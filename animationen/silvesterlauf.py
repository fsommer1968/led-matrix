"""Silvesterlauf: Zwei Läufer mit Bommelmützen laufen durch die Silvesternacht am verschneiten Wald
entlang, die Ansicht fährt mit. Jeder trägt eine Stirnlampe, deren Lichtkegel schräg vor ihm auf den
Schnee fällt und dort einen hellen Fleck wirft; Tannen im Kegel leuchten auf. Dann kommt von rechts
das Ziel ins Bild: rot-weiße Pfosten, Karo-Banner, Karo-Linie im Schnee. Die beiden laufen mit
hochgerissenen Armen hindurch, drehen sich dahinter nach vorn (die Lampe blickt den Betrachter an)
und hüpfen jubelnd, links über dem Wald platzen drei Silvesterraketen. Danach traben sie
nacheinander wieder an, das Ziel bleibt links zurück, und der Lauf durch den Wald beginnt von vorn –
255 Bilder.

Die Runde schließt ohne Sprung: Die Welt (Tannen, Ziel) wiederholt sich alle 171 Pixel,
genau so weit fährt die Ansicht in 255 Bildern; die Läufer stehen am Ende wieder im alten Abstand
an derselben Stelle im Bild, die Schritte zählen ab dem Antraben.

Sparsam gezeichnet: Die Matrix speichert nur 80 KB je Animation, jedes Bild wird einzeln und
spaltenweise komprimiert. Darum nur zwei Läufer (ein dritter kostet rund 15 KB), dafür groß und
jeder in eigenen Farben; einfarbiger Himmel mit zwei Sternen, einfarbiger Schnee ohne Spuren, der
Lichtkegel einfarbig und in Stufen aus je zwei gleichen Spalten, drei Tannen je Strecke.
"""
from basis import B, GELB, GOLD, HAUT, NACHTBLAU, PINK, ROT, TUERKIS, WEISS, Bild, dimmen

NAME = "silvesterlauf"
TITEL = "Silvesterlauf mit Stirnlampen"
MODELL = "Fable xhigh"

BODEN = 13                                     # Schneekante; die Füße stehen in Zeile 12
KANTE = (150, 160, 205)
SCHNEE = (58, 68, 110)                         # große Fläche gedämpft
LICHT = (86, 70, 14)                           # Lichtkegel der Stirnlampe
LICHTFLECK = (255, 240, 150)                   # Schnee im Lampenlicht
LAMPE = (255, 255, 210)
TANNE = (0, 70, 28)
TANNE_LICHT = (40, 160, 40)                    # Tanne im Lichtkegel
STAMM = (49, 19, 0)
HOSE = (60, 60, 105)
SCHUH = (220, 220, 235)
AUGE = (50, 25, 10)
KARO_DUNKEL = (35, 35, 70)
STERN = (255, 240, 200)
STERNE = [(18, 1, 0, 51), (46, 0, 20, 85)]                           # x, y, Phase, Periode (teilt 255)

# Läufer von vorn nach hinten: Mütze (und Handschuhe), Jacke
LAEUFER = [(GELB, ROT), (PINK, (0, 200, 255))]

# Ablauf (Bild der Runde); Läufer k ist jeweils VERSATZ * k Bilder später dran
X_VORN, ABSTAND, ENG = 38, 22, 11              # Platz des ersten im Bild, Abstand im Lauf und beim Jubeln
VERSATZ = ABSTAND - ENG                        # so viele Bilder ist der zweite später dran
ANLAUF = 118                                   # der erste ist kurz vor dem Ziel, die Ansicht wird langsamer
AN = ANLAUF + 28                               # der erste bleibt hinter dem Ziel stehen und jubelt
AB = AN + 70                                   # er trabt wieder an; 39 Bilder später ist die Runde um
TRAB = 28                                      # so lange mit halbem Tempo, dann wieder Lauftempo
WELT = 171                                     # nach so vielen Pixeln wiederholt sich die Strecke
LINIE = X_VORN + ANLAUF + 4                    # Ziellinie (Welt), der Bogen steht sechs Pixel davor und dahinter
TANNEN = [(26, 9), (84, 9), (140, 6)]          # Welt-x der Mitte, Höhe
RAKETEN = [(AN + 4, 14, GOLD), (AN + 26, 5, PINK), (AN + 48, 13, TUERKIS)]   # Start, x im Bild, Farbe

# Figuren 7 breit, 10 hoch, Blick nach rechts: p Bommel, m Mütze, L Lampe, h Haut, a Auge, j Jacke,
# g Handschuh, b Hose, s Schuh
KOPF = ["...p...", "..mmm..", "..mmmL.", "..hha.."]
KOPF_ARME = ["g..p..g", ".jmmmj.", "..mmmL.", "..hha.."]            # Arme hochgerissen
WEIT = ["..bbb..", ".bb.bb.", "ss...ss"]                             # Beine weit auseinander
ENGE = ["..bbb..", "..bbbb.", "..ss..."]                             # Standbein, Knie vorn
LAUF = [KOPF + ["..jjjg.", ".gjjj..", "..jjj.."] + WEIT,
        KOPF + [".gjjj..", "..jjjg.", "..jjj.."] + ENGE]
ZIEL = [KOPF_ARME + ["..jjj..", "..jjj..", "..jjj.."] + WEIT,
        KOPF_ARME + ["..jjj..", "..jjj..", "..jjj.."] + ENGE]
# Jubel von vorn: in der Luft die Arme hoch, am Boden zur Seite
JUBEL_HOCH = ["g..p..g", "j.mmm.j", ".jmLmj.", "..aha..", "..jjj..", "..jjj..", "..jjj..",
              "..bbb..", "..b.b..", ".ss.ss."]
JUBEL_TIEF = ["...p...", "..mmm..", "g.mLm.g", ".jahaj.", "..jjj..", "..jjj..", "..jjj..",
              "..bbb..", "..b.b..", "..s.s.."]
HUPF = [0, 0, -1, -2, -2, -2, -1, 0, 0, 0]

# Lichtkegel ab der Spalte hinter der Lampe: oberste und unterste Zeile je Spalte; der Fleck im Schnee
KEGEL = [(5, 6), (5, 6), (6, 8), (6, 8), (7, 10), (7, 10), (8, 12), (8, 12), (9, 12), (9, 12)]
FLECK = range(7, 12)


def kamera(f):
    """Linker Bildrand in der Welt: fährt mit, wird vor dem Ziel langsamer, steht beim Jubel."""
    if f < ANLAUF:
        return f
    if f < AN:
        return ANLAUF + (f - ANLAUF) // 2
    if f < AB:
        return ANLAUF + 14
    return ANLAUF + 14 + (f - AB)


def laeufer(k, f):
    """Welt-x (linke Kante), Zustand und Takt des Läufers k im Bild f."""
    an, ab = AN + VERSATZ * k, AB + VERSATZ * k
    halt = X_VORN + AN - ENG * k
    if f < an:                                                       # im Lauf, hinter der Linie Arme hoch
        x = X_VORN - ABSTAND * k + f
        return x, ("ziel" if x + 2 >= LINIE else "lauf"), f + 255 - ab - TRAB
    if f < ab:
        return halt, "jubel", f - an
    t = f - ab
    if t < TRAB:
        return halt + t // 2, "trab", t
    return halt + TRAB // 2 + t - TRAB, "lauf", t - TRAB


def im_bild(welt_x, kam):
    """Bild-x einer Stelle der Strecke (die Strecke wiederholt sich)."""
    return (welt_x - kam + 20) % WELT - 20


def tanne(bild, x, hoch):
    breit = 3 if hoch > 7 else 2
    for k in range(hoch - 1):
        halb = min(breit, (k + 1) // 2)
        bild.rechteck(x - halb, BODEN - hoch + k, 2 * halb + 1, 1, TANNE)
    bild.setze(x, BODEN - 1, STAMM)
    bild.setze(x, BODEN - hoch, KANTE)                               # Schneehaube


def rakete(bild, t, x, farbe):
    """Steigt acht Bilder lang hinter dem Wald auf und platzt in Zeile 4 zu einem Stern, der
    größer wird und verblasst; gemalt wird nur auf den Himmel."""
    punkte = []
    if 0 <= t < 8:
        punkte = [(x, 11 - t, (255, 230, 150)), (x, 12 - t, dimmen(farbe, 0.35))]
    elif 8 <= t < 20:
        r = (1, 2, 3, 3, 4, 4, 4, 4, 5, 5, 5, 5)[t - 8]
        hell = 1.0 if t < 15 else (0.6 if t < 18 else 0.3)
        s = round(r * 0.7)
        fall = (t - 8) // 5                                          # die Funken sinken langsam
        for dx, dy in ((r, 0), (-r, 0), (0, r), (0, -r), (s, s), (-s, s), (s, -s), (-s, -s)):
            punkte.append((x + dx, 4 + dy + fall, dimmen(farbe, hell)))
        if t < 11:
            punkte.append((x, 4, WEISS))
    for px, py, f in punkte:
        if bild.hole(px, py) == NACHTBLAU and py < BODEN:
            bild.setze(px, py, f)


def ziel(bild, x0):
    """Zielbogen: zwei rot-weiße Pfosten, darüber das Karo-Banner; x0 = linker Pfosten."""
    for dx in range(14):
        for y in range(4):
            bild.setze(x0 + dx, y, WEISS if (dx // 2 + y // 2) % 2 == 0 else KARO_DUNKEL)
    for dx in (0, 1, 12, 13):
        for y in range(4, BODEN):
            bild.setze(x0 + dx, y, ROT if (y // 2) % 2 == 0 else WEISS)


def bilder():
    liste = []
    for f in range(255):
        bild = Bild(NACHTBLAU)
        kam = kamera(f)
        for x, y, phase, periode in STERNE:
            bild.setze(x, y, dimmen(STERN, 1.0 if (f + phase) % periode < periode * 0.6 else 0.5))
        for wx, hoch in TANNEN:
            tanne(bild, im_bild(wx, kam), hoch)
        figuren = []
        for k, (muetze, jacke) in enumerate(LAEUFER):
            wx, zustand, takt = laeufer(k, f)
            x = wx - kam
            if zustand == "jubel":
                dy = HUPF[takt % 10]
                figuren.append((x, 3 + dy, JUBEL_HOCH if dy else JUBEL_TIEF, muetze, jacke))
                continue
            schritt = (takt // (4 if zustand == "trab" else 3)) % 2
            figuren.append((x, 3, (ZIEL if zustand == "ziel" else LAUF)[schritt], muetze, jacke))
            for dx, (oben, unten) in enumerate(KEGEL):               # Lichtkegel vor der Lampe
                for y in range(oben, unten + 1):
                    alt = bild.hole(x + 6 + dx, y)
                    if alt == NACHTBLAU:
                        bild.setze(x + 6 + dx, y, LICHT)
                    elif alt == TANNE:
                        bild.setze(x + 6 + dx, y, TANNE_LICHT)
            for dx in FLECK:
                bild.setze(x + 6 + dx, BODEN, LICHTFLECK)
        linie = im_bild(LINIE, kam)
        ziel(bild, linie - 6)
        for start, x, farbe in RAKETEN:
            rakete(bild, f - start, x, farbe)
        for x in range(B):                                           # Schnee, Lichtflecken bleiben
            if bild.hole(x, BODEN) != LICHTFLECK:
                bild.setze(x, BODEN, KANTE)
            for y in range(BODEN + 1, 16):
                bild.setze(x, y, SCHNEE)
        for dx in (0, 1):                                            # Ziellinie im Schnee
            for y in range(BODEN, 16):
                bild.setze(linie + dx, y, WEISS if (dx + y) % 2 else KARO_DUNKEL)
        for x, y, zeilen, muetze, jacke in reversed(figuren):        # der erste Läufer liegt vorn
            bild.figur(x, y, zeilen, {"p": WEISS, "m": muetze, "L": LAMPE, "h": HAUT, "a": AUGE,
                                      "j": jacke, "g": muetze, "b": HOSE, "s": SCHUH})
        liste.append(bild)
    return liste
