"""Eisbrecher: Polarnacht im hohen Norden, von der Seite gesehen. Ein roter Eisbrecher mit weißem
Aufbau, erleuchteten Fenstern und rauchendem Schornstein steht groß im Bild, die Kamera fährt mit;
das Eis kommt ihm von rechts entgegen. Immer wieder schiebt sich sein Bug auf die Eisdecke, hebt
sich, kracht hinunter (es spritzt), und die Decke zerbricht in Schollen. Die Schollen kippen,
werden unter den Bug gedrückt, schieben sich am Rumpf entlang nach hinten und schaukeln in der
dunklen Rinne. Zwei Robben dösen an ihrem Eisloch, schrecken beim Krachen hoch und springen eine
nach der anderen kopfüber ins Loch, tauchen unter dem Schiff durch und stecken hinter dem Heck
die Köpfe aus dem Wasser; zwei Takte später folgt eine dritte allein an ihrem eigenen Loch.
Die Runde geht ohne Sprung in sich über – 255 Bilder.

Sparsam gezeichnet (08.12.2026, Neubau): Die Matrix speichert nur 80 KB je Animation, jedes Bild
wird einzeln und spaltenweise komprimiert. Darum ein Rumpf aus gleichen Spalten, der sich beim
Aufreiten nur an zwei Stellen stuft (Heck bleibt, Mitte ein Pixel, Bug zwei Pixel höher), Eisdecke
und Wasser als waagerechte Bänder, wenige große Schollen, zwei Sterne, ein Mond (ein Rettungsboot
auf dem Achterdeck hätte 2,6 KB gekostet und fehlt darum). Alles hat eine
Periode, die in 255 aufgeht: fünf Takte zu 51 Bildern (Fahrt durch die Schollen, Aufreiten,
Krachen), je Takt 17 Pixel Fahrt, die Eiswelt wiederholt sich nach 85 Pixeln.
"""
from basis import B, Bild, dimmen

NAME = "eisbrecher"
TITEL = "Eisbrecher im Packeis"
MODELL = "Fable xhigh"

HIMMEL = (0, 0, 26)                            # Polarnacht, fast schwarz
WASSER = (0, 26, 58)                           # große Fläche: gedämpft
KANTE = (120, 175, 245)                        # Oberseite des Eises, hellblau (die Robben sind weißer)
EIS = (40, 84, 160)                            # darunter: die Dicke der Decke
ROT = (255, 0, 0)
KIEL = (120, 0, 10)                            # dunkler Streifen an der Wasserlinie
AUFBAU = (220, 225, 235)
FENSTER = (255, 190, 0)
SCHLOT = (255, 150, 0)
SCHLOT_OBEN = (80, 80, 95)
MAST = (110, 110, 125)
LAMPE = (255, 230, 120)
RAUCH = (80, 80, 95)
ROBBE = (165, 165, 178)
FLOSSE = (100, 104, 122)
NASE = (50, 50, 60)
AUGE = (0, 0, 0)
TAUCHT = (70, 92, 135)                         # Robbe unter Wasser
TROPFEN = (170, 215, 255)
WELLE = (0, 110, 190)
MOND = (240, 230, 170)
STERN = (255, 240, 200)
STERNE = [(62, 8, 0, 51), (48, 2, 9, 85)]                            # x, y, Phase, Periode

TAKT = 51                                      # ein Anlauf: fahren, aufreiten, krachen
FAHRT = 17                                     # Pixel je Takt; fünf Takte = 85 Pixel = eine Eiswelt
WELT = 85
X0 = 10                                        # Heck des Schiffs (das Schiff steht, die Welt zieht)
EIS_Y = 11                                     # Oberseite der Eisdecke; Wasser ab Zeile 12

# Schiff, Bug rechts, 28 Spalten, oberste Zeile = Bildzeile 1:
# l Lampe, m Mast, k Schlotkappe, y Schlot, w Aufbau, g Fenster, r Rumpf, d Wasserlinie
SCHIFF = [
    "." * 15 + "l" + "." * 12,
    "." * 9 + "kkk" + "..." + "m" + "." * 12,
    "." * 9 + "yyy" + "." + "wwwwww" + "." * 9,
    "." * 9 + "yyy" + "." + "wggggw" + "." * 9,
    "." * 7 + "w" * 13 + "." * 8,
    "." * 7 + "wgwgwgwgwgwww" + "." * 8,
    "r......" + "w" * 13 + "." * 6 + "rr",
    "r" * 28,
    "r" * 27 + ".",
    "." + "r" * 24 + "...",                                           # der Bug ist stark geneigt:
    "." + "r" * 22 + "." * 5,                                         # er schiebt sich aufs Eis
    ".." + "d" * 19 + "." * 7,
]
SCHIFF_FARBEN = {"l": LAMPE, "m": MAST, "k": SCHLOT_OBEN, "y": SCHLOT, "w": AUFBAU, "g": FENSTER,
                 "r": ROT, "d": KIEL}
BUG_AB = 20                                    # ab dieser Spalte hebt sich der Bug, der Aufbau endet davor
MITTE_AB = 7

# Robben, Blick nach rechts: b Körper, h Kopf, n Nase, f Schwanzflosse, a Auge
LIEGT = [".bbbbhh.",
         "fbbbbbhn"]
WEDELT = ["f.bbbhh.",                          # im Schlaf wippt die Schwanzflosse
          ".bbbbbhn"]
WACH = [".....hh.",
        ".bbbbhhn",
        "fbbbbb.."]
SPRUNG_AUF = ["....bhh.",
              ".bbbbbhn",
              "fbbb...."]
SPRUNG_AB = [".bbbb...",
             "fbbbbbh.",
             ".....hhn"]
KOPFUEBER = ["f..",
             "bb.",
             "bb.",
             ".hh",
             ".hn"]
SCHWIMMT = [".bbbbbh.",
            "fbbbbbhh"]
KOPF = [".hh.",
        "hhah",
        "hhhn"]
ROBBE_FARBEN = {"b": ROBBE, "h": ROBBE, "n": NASE, "f": FLOSSE, "a": AUGE}
TIEF_FARBEN = dict.fromkeys("bhnf", TAUCHT)

LOCH = X0 + 75                                 # Weltspalte des Eislochs (5 breit), rechtes Ende einer Scholle
ROBBE_1, ROBBE_2 = LOCH - 6, LOCH + 5          # eine Robbe links vom Loch (Blick nach rechts), eine rechts
SCHRECK = 102                                  # beim Krachen in Bild 102 heben beide den Kopf
SPRUNG_1, SPRUNG_2 = 110, 122                  # Absprung; acht Bilder später sind sie unter Wasser
KOPF_1, KOPF_2, KOPF_3 = 5, 0, 3               # hier tauchen die Köpfe hinter dem Heck auf
AB_1, AB_2 = 204, 208                          # und hier wieder ab
SPAETER = 2 * TAKT                             # die dritte Robbe: zwei Takte (34 Pixel) später, allein


def weg(f):
    """Gefahrene Pixel bis Bild f: nach dem Krachen kurz still, dann zügig durch die Schollen,
    beim Aufreiten langsam."""
    n, p = divmod(f, TAKT)
    if p < 3:
        c = 0
    elif p <= 30:
        c = (p - 1) // 2
    else:
        c = 14 + (p - 30) // 6
    return FAHRT * n + c


def neigung(p):
    """Bug im Takt: fällt beim Krachen kurz unter die Wasserlinie, fährt eben, reitet auf (1, dann 2)."""
    if p == 0:
        return 0
    if p < 4:
        return -1
    if p < 32:
        return 0
    return 1 if p < 42 else 2


def kante(f):
    """Weltspalte, ab der die Eisdecke noch ganz ist: springt beim Krachen (9 Spalten) und einmal
    mitten im Takt (8 Spalten)."""
    n, p = divmod(f, TAKT)
    return X0 + 29 + FAHRT * n + (8 if p >= 13 else 0)


def im_loch(wx):
    return (wx - LOCH) % WELT < 5 or (wx - LOCH - FAHRT * 2) % WELT < 5


def schiff(bild, neig):
    for c in range(28):
        hoch = (neig >= 1 and c >= MITTE_AB) + (neig == 2 and c >= BUG_AB) - (neig < 0 and c >= BUG_AB)
        for r, zeile in enumerate(SCHIFF):
            if zeile[c] != ".":
                bild.setze(X0 + c, 1 + r - hoch, SCHIFF_FARBEN[zeile[c]])


def scholle(bild, x0, x1, tief, kipp):
    """Scholle von x0 bis x1-1, um `tief` Zeilen eingesunken; kipp > 0 hebt die rechte Hälfte um
    eine Zeile, kipp < 0 die linke."""
    n = x1 - x0
    for i in range(n):
        d = tief
        if (kipp > 0 and i >= n - n // 2) or (kipp < 0 and i < n // 2):
            d -= 1
        bild.setze(x0 + i, EIS_Y + d, KANTE)
        bild.setze(x0 + i, EIS_Y + 1 + d, EIS)


def schollen(bild, f, s):
    """Alle gebrochenen Schollen im Bild. Je 17 Weltspalten zwei Schollen (9 und 8 breit): die
    erste bricht beim Krachen unter dem Bug, die zweite 13 Bilder später vor dem Bug."""
    for k in range((s - X0 - 20) // FAHRT - 1, (s + B - X0) // FAHRT + 1):
        a = X0 + 3 + FAHRT * k
        t0 = TAKT * (k - 1)
        for i, (von, bis, t) in enumerate(((a, a + 9, t0), (a + 9, a + 17, t0 + 13))):
            alter = f - t
            if alter < 0:
                continue
            if i == 0 and k % 5 in (4, 1):                            # rechts davon ist das Eisloch
                bis = von + 4
            if alter < 2:                                             # eben gerissen: nur der Spalt
                tief, kipp = 0, 0
            elif alter < 12:                                          # gekippt: der Bug drückt sie weg
                tief, kipp = ((1, 1), (0, -1))[i] if alter < 7 or i == 0 else (1, 1)
            else:                                                     # treibt und schaukelt
                tief, kipp = 1, (0, 1, 0, -1)[(alter + 11 * ((k % 5) * 2 + i)) // 12 % 4]
            scholle(bild, von + 1 - s, bis - (alter >= 12) - s, tief, kipp)


def gischt(bild, p, x, teile):
    for vx, vy in teile:
        y = 10.5 - vy * p + 0.2 * p * p
        if y < EIS_Y:
            bild.setze(x + vx * p, y, TROPFEN)


def robbe_auf_eis(bild, f, s, start, rechts):
    """Eine Robbe an ihrem Loch: döst, schreckt hoch, springt kopfüber hinein. `rechts`: sie liegt
    rechts vom Loch und schaut nach links."""
    j = f - start
    if j >= 10:
        return
    x = (ROBBE_2 if rechts else ROBBE_1) - s
    if j < 0:
        zeilen = WACH if f >= SCHRECK else WEDELT if f % 17 < 3 else LIEGT
        bild.figur(x, EIS_Y - len(zeilen), zeilen, ROBBE_FARBEN, rechts)
    elif j < 2:
        bild.figur(x + (-1 if rechts else 1), 7, SPRUNG_AUF, ROBBE_FARBEN, rechts)
    elif j < 4:
        bild.figur(x + (-3 if rechts else 2), 6, SPRUNG_AB, ROBBE_FARBEN, rechts)
    elif j < 6:
        bild.figur(LOCH + 1 - s, 7, KOPFUEBER, ROBBE_FARBEN, rechts)
    elif j < 8:                                                       # nur der Schwanz schaut noch heraus
        bild.figur(LOCH + 1 - s, 10, KOPFUEBER[:2], ROBBE_FARBEN, rechts)
        bild.setze(LOCH - 1 - s, 10, TROPFEN)
        bild.setze(LOCH + 5 - s, 10, TROPFEN)
    else:
        bild.setze(LOCH - 2 - s, 9, TROPFEN)
        bild.setze(LOCH + 6 - s, 9, TROPFEN)
        bild.setze(LOCH + 2 - s, 10, TROPFEN)


def robbe_im_wasser(bild, f, start, x_kopf, ab, warten=0):
    """Unter dem Schiff durch nach links (ein Pixel je Bild), hinter dem Heck den Kopf heraus,
    dem Schiff nachschauen, bei `ab` wieder abtauchen. `warten`: so viele Bilder bleibt sie erst
    unter dem Loch (damit die zweite nicht an der ersten klebt)."""
    t = f - start
    if t < 0:
        return
    x = LOCH + 1 - weg(start) - max(0, t - warten)
    if x > x_kopf:
        bild.figur(x, 13 if t < 4 + warten else 14, SCHWIMMT, TIEF_FARBEN, True)
        return
    t = x_kopf - x                                                    # Bilder seit dem Auftauchen
    sinkt = max(0, 2 - t, f - ab + 1)
    farben = dict(ROBBE_FARBEN, a=ROBBE) if t % 34 >= 32 else ROBBE_FARBEN   # blinzelt
    for dy, zeile in enumerate(KOPF):
        if 10 + dy + sinkt <= 12:
            bild.figur(x_kopf, 10 + dy + sinkt, [zeile], farben)


def robben(bild, f, allein=False):
    """Die beiden Robben am Loch; `allein`: nur die linke (die dritte, zwei Takte später)."""
    s = weg(f)
    robbe_auf_eis(bild, f, s, SPRUNG_1, False)
    robbe_im_wasser(bild, f, SPRUNG_1 + 8, KOPF_3 if allein else KOPF_1, AB_1)
    if not allein:
        robbe_auf_eis(bild, f, s, SPRUNG_2, True)
        robbe_im_wasser(bild, f, SPRUNG_2 + 8, KOPF_2, AB_2, warten=5)


def bilder():
    liste = []
    for f in range(255):
        p = f % TAKT
        s = weg(f)
        bild = Bild(HIMMEL)
        for x, y, phase, periode in STERNE:                          # wenige Sterne, funkeln langsam
            bild.setze(x, y, dimmen(STERN, 1.0 if (f + phase) % periode < periode * 0.6 else 0.5))
        bild.kreis(57, 3, 2, MOND)
        for alter in (f % 17, f % 17 + 17):                          # Rauch zieht nach hinten weg
            if alter < 24:
                farbe = RAUCH if alter < 12 else dimmen(RAUCH, 0.65)
                bild.rechteck(X0 + 10 - alter // 2, 1 - alter // 12, 2, 1, farbe)
        bild.rechteck(0, EIS_Y + 1, B, 4, WASSER)
        k = kante(f)
        for x in range(B):                                           # die ganze Eisdecke vor dem Bug
            if x + s >= k and not im_loch(x + s):
                bild.setze(x, EIS_Y, KANTE)
                bild.setze(x, EIS_Y + 1, EIS)
        schiff(bild, neigung(p))
        if 3 <= p <= 31 and (f // 3) % 2:                            # Schraubenwasser am Heck
            bild.setze(X0 - 1, EIS_Y + 1, WELLE)
        schollen(bild, f, s)
        robben(bild, f)
        robben(bild, f - SPAETER, allein=True)                       # die dritte Robbe, über das
        robben(bild, f - SPAETER + 255, allein=True)                 # Ende der Runde hinweg
        if p < 9:                                                    # Krachen: Gischt am Bug
            gischt(bild, p, X0 + 23, ((0.9, 1.3), (0.3, 1.7), (-0.5, 1.2), (1.5, 0.9), (-1.0, 0.7)))
        elif 13 <= p < 18:                                           # die dritte Scholle reißt ab
            gischt(bild, p - 13, X0 + 27, ((0.6, 1.0), (-0.3, 0.8)))
        liste.append(bild)
    return liste
