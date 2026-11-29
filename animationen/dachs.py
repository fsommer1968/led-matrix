"""Dachs im Bau: Winternacht, ein verschneiter Erdhügel, oben ein Baumstamm, dessen dicke, verschneite
Wurzel sich über den dunklen Eingang des Baus legt und zu beiden Seiten den Hügel hinabläuft. Erst
glimmen zwei Augen im Dunkeln, dann schiebt der Dachs langsam den schwarz-weiß gestreiften Kopf
heraus, blinzelt verschlafen, gähnt und schnuppert. Eine dicke Flocke trudelt herab und landet ihm
genau auf der Nase – er schielt sie an, holt Luft und niest, dass der Schnee stiebt und von der
Wurzel rieselt; beleidigt legt er die Ohren an und taucht ab. Später lugt er noch einmal kurz mit
Ohren und Augen heraus, schaut nach links und rechts und verschwindet wieder. Anfang und Ende zeigen
denselben leeren Bau, 255 Bilder.

Sparsam gezeichnet (29.11.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum einfarbiger Himmel, Hügel und Wurzel in Stufen von
zwei und mehr gleichen Spalten und links wie rechts gleich (gespiegelte Spalten kosten fast
nichts), eine Mondsichel, zwei Sterne, nur wenige Flocken, die vor dem Himmel fallen.
Wurzel und Stamm sind sehr dunkel, damit sie auf den LEDs braun statt orange leuchten. Das Bauloch
ist dunkle Erde statt Schwarz: so heben sich die schwarzen Streifen des weißen Dachskopfes ab, und
der graue Nacken füllt den Eingang.
"""
import math

from basis import B, NACHTBLAU, SCHWARZ, WEISS, Bild, dimmen

NAME = "dachs"
TITEL = "Dachs schaut aus dem Bau"
MODELL = "Opus 5.5 hoch"

HIMMEL = NACHTBLAU
KANTE = (215, 225, 250)                        # Oberkante des Schnees
SCHNEE = (78, 90, 140)                         # darunter gedämpft (große Fläche)
FLOCKE = (150, 160, 200)
STERN = (255, 240, 200)
STERNE = [(17, 1, 0, 51), (52, 0, 30, 85)]          # x, y, Phase, Periode (teilen 255)
MOND = (240, 230, 170)
MOND_FIGUR = [".mm", "m..", "m..", ".mm"]           # schmale Sichel
STAMM = (66, 30, 4)
BORKE = (33, 11, 0)
WURZEL = (66, 30, 4)
LOCH = (33, 11, 0)                             # dunkle Erde im Bau: die schwarzen Streifen heben sich ab
FELL = (105, 105, 120)                         # grauer Nacken und Rücken
OHR = (130, 130, 145)
AUGE_HALB = (110, 110, 125)                    # verschlafen: nur ein Schimmer
AUGE_AUF = (235, 235, 255)
MAUL = (255, 40, 80)
GLIMMEN = (120, 120, 60)                       # Augen im Dunkeln

RUNDE = 255
BODEN_Y = 14                                   # Boden vor dem Eingang: hier endet das Loch
MITTE = 31                                     # Mitte von Stamm, Wurzel und Eingang

# Drehbuch
GLIMMT, GLIMMT_AUS = 8, 26                     # Augen im Dunkeln
HOCH, OBEN = 28, 60                            # der Kopf kommt heraus (vier Bilder je Zeile)
GAEHNT, GAEHNT_AUS = 74, 92
SCHNUPPERT, SCHNUPPERT_AUS = 98, 120
FLOCKE_AB, LANDET = 100, 132                   # die dicke Flocke trudelt herab
HOLT_LUFT, NIEST = 150, 158
TAUCHT, WEG = 172, 196                         # beleidigt hinab
LUGT, LUGT_AB, LUGT_WEG = 216, 242, 252     # zweites, kurzes Herausschauen (oben ab 226)
TIEF = 8                                       # so weit unten ist der Kopf ganz verborgen

# Kopf von vorn, 9 breit: e Ohr, w weiß, k schwarz, n Nase
KOPF = ["e.......e",
        "wkkwwwkkw",
        "wkkwwwkkw",
        "wkkwwwkkw",
        ".wkkwkkw.",
        "..wkwkw..",
        "...knk..."]
KOPF_FARBEN = {"e": OHR, "w": WEISS, "k": SCHWARZ, "n": SCHWARZ}


def wurzel_y(d):
    """Oberste Zeile der Wurzel im Abstand d von der Mitte oder None: vom Stammfuß waagerecht über
    den Eingang, dann zu beiden Seiten in Zweierstufen den Hügel hinab, bis sie in der Erde
    verschwindet."""
    if 4 <= d <= 8:
        return 3
    if 9 <= d <= 16:
        return 4 + (d - 9) // 2
    return None


def huegel_y(d):
    """Oberkante des Hügels (wo keine Wurzel liegt): links und rechts gleich, die gespiegelten
    Spalten kosten fast nichts."""
    for bis, y in ((20, 7), (24, 8), (28, 10)):
        if d <= bis:
            return y
    return 12


def im_loch(d, y):
    """Der Eingang unter der Wurzel: oben gewölbt, unten auf dem Boden."""
    return 6 <= y < BODEN_Y and d <= (3 if y == 6 else 5 if y == 7 else 6)


def landschaft(bild, f):
    for x, y, phase, periode in STERNE:
        bild.setze(x, y, dimmen(STERN, 1.0 if (f + phase) % periode < periode * 0.6 else 0.5))
    bild.figur(6, 1, MOND_FIGUR, {"m": MOND})
    for x in range(B):
        d = abs(x - MITTE)
        w = wurzel_y(d)
        oben = 2 if d <= 3 else w - 1 if w is not None else huegel_y(d)
        bild.setze(x, oben, KANTE)
        bild.rechteck(x, oben + 1, 1, 15 - oben, SCHNEE)
        if d <= 3:                                                   # Stamm, oben aus dem Bild
            bild.rechteck(x, 0, 1, 5, BORKE if d == 3 else STAMM)
        if w is not None:                                            # Wurzel, oben verschneit
            bild.rechteck(x, w, 1, 2, WURZEL)
        for y in range(6, BODEN_Y):
            if im_loch(d, y):
                bild.setze(x, y, LOCH)
        if d <= 7:
            bild.setze(x, BODEN_Y, KANTE)                            # Schneelippe vor dem Eingang


def zustand(f):
    """Lage des Kopfes (Zeilen unter der Ruhelage), Augen, Blick, Maul, Ohren, Nase verschneit."""
    tief, augen, blick, maul, ohren, flocke = TIEF, "halb", (0, 0), False, True, False
    if HOCH <= f < OBEN:
        tief = TIEF - (f - HOCH) // 4
    elif OBEN <= f < TAUCHT:
        tief = 0
    elif TAUCHT <= f < WEG:
        tief = min(TIEF, (f - TAUCHT) // 3)
    elif LUGT <= f < LUGT_WEG:
        tief = max(3, TIEF - (f - LUGT) // 2) if f < LUGT_AB else min(TIEF, 3 + (f - LUGT_AB) // 2)
    t = f
    if 64 <= t < 67 or 70 <= t < 72 or 94 <= t < 96:                 # blinzelt
        augen = "zu"
    if GAEHNT <= t < GAEHNT_AUS:                                     # gähnt mit geschlossenen Augen
        augen = "zu"
        tief = -1
        maul = 77 <= t < 89
    if SCHNUPPERT <= t < SCHNUPPERT_AUS:                             # schnuppert: der Kopf wippt
        tief = -((t - SCHNUPPERT) // 3 % 2)
        blick = (0, -1)
    if 112 <= t < LANDET:                                            # sieht die Flocke kommen
        augen = "auf"
        blick = (1, -1) if t < 122 else (0, 0)
    if LANDET <= t < NIEST:
        flocke = True
        augen = "auf"
        blick = (0, 1)                                               # schielt auf die Nase
        if 141 <= t < 143:
            augen = "zu"
    if HOLT_LUFT <= t < NIEST:                                       # holt Luft …
        augen, tief, blick = "zu", -1, (0, 0)
    if NIEST <= t < NIEST + 4:                                       # … und niest
        augen, tief = "zu", 1
    if NIEST + 4 <= t < WEG:                                         # beleidigt
        augen, ohren = ("zu" if 166 <= t < 168 else "halb"), False
    if LUGT <= t < LUGT_WEG:
        augen = "auf" if t < 238 else "halb"
        blick = (-1, 0) if t < 231 else (1, 0) if t < 238 else (0, 0)
        if 234 <= t < 236:
            augen = "zu"
    return tief, augen, blick, maul, ohren, flocke


def dachs(bild, f):
    tief, augen, blick, maul, ohren, flocke = zustand(f)
    x0, y0 = MITTE - 4, 6 + tief
    if GLIMMT <= f < GLIMMT_AUS and not 17 <= f < 19:                # zwei Augen glimmen im Dunkeln
        for dx in (-2, 2):
            bild.setze(MITTE + dx, 12, GLIMMEN)
    if tief >= TIEF:
        return
    punkte = []
    for y in range(y0 + 4, BODEN_Y):                                 # Nacken hinter dem Kopf
        for x in range(MITTE - 5, MITTE + 6):
            punkte.append((x, y, FELL))
    for dy, zeile in enumerate(KOPF):
        for dx, z in enumerate(zeile):
            if z == "e" and not ohren:
                continue
            if z != ".":
                punkte.append((x0 + dx, y0 + dy, KOPF_FARBEN[z]))
    if not ohren:                                                    # angelegte Ohren
        punkte += [(x0, y0 + 1, FELL), (x0 + 8, y0 + 1, FELL)]
    if augen != "zu":
        farbe = AUGE_AUF if augen == "auf" else AUGE_HALB
        bx, by = blick
        if by == 1:                                                  # schielt hinab auf die Nase
            spalten = (3, 5)
        else:                                                        # im schwarzen Streifen
            spalten = {-1: (1, 6), 0: (2, 6), 1: (2, 7)}[bx]
        for ax in spalten:
            punkte.append((x0 + ax, y0 + 3 + by, farbe))
    if maul:
        punkte += [(x0 + 3, y0 + 7, MAUL), (x0 + 4, y0 + 7, MAUL), (x0 + 5, y0 + 7, MAUL),
                   (x0 + 4, y0 + 8, MAUL)]
    if flocke:
        punkte += [(x0 + 4, y0 + 6, WEISS), (x0 + 5, y0 + 6, WEISS), (x0 + 5, y0 + 5, WEISS)]
    for x, y, farbe in punkte:
        if y < BODEN_Y:
            bild.setze(x, y, farbe)


def dicke_flocke(bild, f):
    """Die eine dicke Flocke: trudelt von rechts oben auf die Nase."""
    if not FLOCKE_AB <= f < LANDET:
        return
    t = (f - FLOCKE_AB) / (LANDET - FLOCKE_AB)
    x = round(52 + (MITTE + 1 - 52) * t + 2 * math.sin(t * 9))
    y = round(-1 + 13 * t)
    bild.setze(x, y, WEISS)
    if t > 0.3:
        bild.setze(x + 1, y, WEISS)


def niesen(bild, f):
    """Beim Niesen stiebt der Schnee in einem Fächer von der Nase, und von der bebenden Wurzel
    rieseln drei Brocken herab."""
    t = f - NIEST
    if 0 <= t < 9:
        for vx, vy in ((-1.6, -0.6), (-1.0, -1.2), (0.4, -1.5), (1.1, -1.1), (1.7, -0.5), (-0.3, -1.6)):
            x = MITTE + 1 + vx * (t + 1)
            y = 13 + vy * (t + 1) + 0.12 * t * t
            bild.setze(x, y, WEISS if t < 5 else FLOCKE)
    for dx, verzug in ((-6, 1), (5, 2), (8, 4)):
        y = 3 + t - verzug
        if 3 <= y < BODEN_Y:
            bild.setze(MITTE + dx, y, KANTE)


FLOCKEN = [(3, 0.0, 5), (13, 0.4, 4), (25, 0.15, 6), (38, 0.7, 5), (55, 0.55, 4), (61, 0.85, 6)]


def flocken(bild, f):
    """Wenige Flocken, nur vor dem Himmel; Tempo so, dass die Runde aufgeht."""
    for x, phase, n in FLOCKEN:
        y = (phase * 20 + f * 20 * n / RUNDE) % 20 - 2
        dx = round(math.sin(2 * math.pi * (f * 3 / RUNDE + phase)))
        if bild.hole(x + dx, y) == HIMMEL:
            bild.setze(x + dx, y, FLOCKE)


def bilder():
    liste = []
    for f in range(RUNDE):
        bild = Bild(HIMMEL)
        landschaft(bild, f)
        flocken(bild, f)
        dachs(bild, f)
        dicke_flocke(bild, f)
        niesen(bild, f)
        liste.append(bild)
    return liste
