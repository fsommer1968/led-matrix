"""Schwarzwälder Holzschnitzer: An der Werkbank sitzt der Schnitzer (grüner Hut, weißer Bart, rote
Weste) und schnitzt aus einem Holzklotz Span um Span einen Kuckuck; die Späne fliegen im Bogen und
wachsen auf der Bank zu einem Häufchen. Er legt das Messer weg und pustet den Staub ab – da
glitzert es, der hölzerne Vogel bekommt von unten nach oben Farbe, blinzelt und ruft zweimal
Kuckuck (der Schnitzer erschrickt, der Hut hüpft). Dann schlägt er mit den Flügeln, der Wind fegt
die Späne von der Bank, und er fliegt durchs offene Fenster hinaus in die verschneite Nacht. Der
Schnitzer hebt den nächsten Klotz auf die Bank und nimmt das Messer wieder auf. Die Runde geht
ohne Sprung in sich über – 255 Bilder.

Sparsam gezeichnet (28.11.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum schwarze Stube ohne Boden, eine Bank aus gleichen
Spalten, ein Werkzeugbrett mit vier gleichen Eisen, ein Fenster ohne Sprossen mit einer Flocke,
Späne, die zu einem geschlossenen Häufchen landen, und Holz in wenigen sehr dunklen Brauntönen
(Braun leuchtet auf den LEDs sonst orange).
"""
import math

from basis import GELB, GOLD, HAUT, ORANGE, WEISS, Bild

NAME = "holzschnitzer"
TITEL = "Der Holzschnitzer"
MODELL = "Opus 5.5 hoch"

RUNDE = 255

# ── Farben ─────────────────────────────────────────────────────────
HOLZ = (49, 19, 0)                             # Klotz und geschnitzter Vogel (wie HELLBRAUN)
KERBE = (33, 11, 0)                            # Flügel und Auge im Holz (wie BRAUN)
SPAN = (74, 40, 10)                            # frische Späne, etwas heller
BANK = (58, 30, 8)                             # Oberkante der Werkbank und Werkzeugbrett
BANK_DUNKEL = (33, 15, 3)                      # Zarge, Beine, Schemel
RAHMEN = (49, 26, 9)
HIMMEL = (0, 0, 45)
SCHNEE = (150, 160, 200)
FLOCKE = (170, 180, 215)
MOND = (240, 225, 150)
EISEN = (110, 110, 125)
HUT = (0, 110, 40)
BART = (200, 200, 210)
WESTE = (200, 0, 20)
AERMEL = (190, 190, 200)
HOSE = (40, 40, 70)
AUGE = (50, 25, 10)
KLINGE = (170, 175, 190)
PUSTE = (110, 110, 120)

# der lebendige Kuckuck
KOERPER = (40, 110, 255)
FLUEGEL = (0, 45, 170)
BAUCH = (200, 210, 255)

# ── Lage ───────────────────────────────────────────────────────────
KLOTZ_X, KLOTZ_Y = 22, 4                       # linke obere Ecke des Klotzes (8 × 7)
BANK_Y, BANK_L, BANK_R = 11, 20, 47
SCHULTER = (15, 8)
FENSTER_L, FENSTER_R = 50, 61
RUHE = (21, 9)                                 # Messerspitze, wenn er nicht schnitzt
LIEGT = [(20, 10), (21, 10)]                   # Messer auf der Bank, Hand daneben
HAND_LIEGT = (19, 10)

# Kuckuck auf der Bank (Blick nach rechts): k Körper, t Schwanz, f Flügel, w Bauch, a Auge,
# s Schnabel, b Füße. '.' fällt beim Schnitzen weg.
STEHT = [".....kk.",
         "....kkas",
         "t...kkw.",
         "ttkkkkw.",
         ".tffffw.",
         "...kww..",
         "...b.b.."]
RUFT = [".....kks",                                # Schnabel auf
        "....kka.",
        "t...kkws",
        "ttkkkkw.",
        ".tffffw.",
        "...kww..",
        "...b.b.."]
FLUEGEL_HOCH = ["..ff....",
                "...ff.kk",
                "ttkkkkas",
                "..kwww.."]
FLUEGEL_TIEF = ["......kk",
                "ttkkkkas",
                "..fffw..",
                "...ff..."]
KLEIN_HOCH = ["f.f", "kks"]                    # draußen vor dem Fenster, schon weit weg
KLEIN_TIEF = ["kks", "f.f"]
NOTE = [".nn", ".n.", "nn."]
HOLZFARBEN = {"k": HOLZ, "t": HOLZ, "w": HOLZ, "s": HOLZ, "b": HOLZ, "f": KERBE, "a": KERBE}
LEBEND = {"k": KOERPER, "t": FLUEGEL, "f": FLUEGEL, "w": BAUCH, "a": WEISS, "s": GOLD, "b": ORANGE}

# ── Zeitplan (Bild in der Runde) ───────────────────────────────────
SCHNITT0, HIEB = 10, 4                         # ab hier alle vier Bilder ein Span (28 Späne)
STOSS = [(-2, -1), (-1, 0), (0, 0), (1, 1)]    # Messerspitze je Bild eines Hiebs, im dritten fällt der Span
AUSHOLEN = 6                                   # so lange hebt er vorher das Messer zum ersten Schnitt
PUSTEN = 134                                   # Messer weg, Staub abpusten
ZAUBER = 146                                   # Glitzern, Farbe steigt von unten auf (4 Bilder je Zeile)
BLINZELN = 174
RUFE = (180, 194)                              # zwei Rufe, Schnabel je 7 Bilder offen
FLATTERN, ABFLUG, DRAUSSEN = 208, 216, 236     # flattert auf der Bank, fliegt los, ist fort
HEBEN, DA = 238, 249                           # nächster Klotz kommt von unten auf die Bank
GREIFT = 251                                   # nimmt das Messer wieder auf

# Späne: in dieser Reihenfolge fällt das Holz weg (von oben nach unten, Zeile um Zeile hin und her)
WEG = []
for _r, _zeile in enumerate(STEHT):
    _spalten = [c for c, z in enumerate(_zeile) if z == "."]
    WEG += [(c, _r) for c in (_spalten if _r % 2 == 0 else _spalten[::-1])]
SCHNITT1 = SCHNITT0 + len(WEG) * HIEB

# Häufchen auf der Bank: die Späne landen der Reihe nach auf diesen Plätzen (wächst von der Mitte)
_plaetze = [(x, y) for y in (8, 9, 10) for x in range(30, 45) if abs(x - 37) + 2.2 * (10 - y) < 8]
HAUFEN = sorted(_plaetze, key=lambda p: (abs(p[0] - 36.5) + 2.2 * (10 - p[1]), p[0]))[:len(WEG)]
FLUGZEIT, SCHWERE = 8, 0.4
# je Span: Abflug (Bild), Start, Landeplatz
SPAENE = [(SCHNITT0 + i * HIEB + 2, (KLOTZ_X + c, KLOTZ_Y + r), HAUFEN[i]) for i, (c, r) in enumerate(WEG)]

EISEN_X = (2, 4, 6, 8)                         # Werkzeugbrett links: vier gleiche Eisen
FLOCKEN = [(53, 5, 1.0)]                       # im Fenster: Spalte, Durchläufe je Runde, Anfangshöhe
GLITZER = [(21, 3, 0), (31, 2, 2), (31, 8, 4), (20, 6, 1), (26, 1, 3)]   # x, y, Phase


def _span(bild, f, abflug, start, platz):
    """Fliegt im Bogen aufs Häufchen, liegt dort, bis der Flügelwind ihn von der Bank fegt."""
    k = f - abflug
    if k < 0:
        return
    (x0, y0), (x1, y1) = start, platz
    if k < FLUGZEIT:
        vy = (y0 - y1 + SCHWERE * FLUGZEIT ** 2 / 2) / FLUGZEIT
        bild.setze(x0 + (x1 - x0) * k / FLUGZEIT, y0 - vy * k + SCHWERE * k * k / 2, SPAN)
    elif f < FLATTERN:
        bild.setze(x1, y1, SPAN)
    else:
        x = x1 + 2 * (f - FLATTERN)                                  # weggefegt, über die Kante hinab
        y = y1 + max(0, x - BANK_R) * 0.7
        if y < 16:
            bild.setze(x, y, SPAN)


def _stube(bild, f):
    bild.rechteck(1, 3, 9, 1, BANK)                                  # Werkzeugbrett mit Eisen
    for x in EISEN_X:
        bild.setze(x, 4, BANK_DUNKEL)
        bild.rechteck(x, 5, 1, 3, EISEN)
    bild.rechteck(FENSTER_L, 1, FENSTER_R - FENSTER_L + 1, 11, RAHMEN)   # offenes Fenster
    bild.rechteck(FENSTER_L + 1, 2, FENSTER_R - FENSTER_L - 1, 7, HIMMEL)
    bild.rechteck(FENSTER_L + 1, 9, FENSTER_R - FENSTER_L - 1, 2, SCHNEE)
    bild.rechteck(57, 3, 2, 2, MOND)
    for x, runden, hoehe in FLOCKEN:
        y = 2 + int(hoehe + f * runden * 7 / RUNDE) % 7
        if bild.hole(x, y) == HIMMEL:
            bild.setze(x, y, FLOCKE)
    bild.rechteck(BANK_L, BANK_Y, BANK_R - BANK_L + 1, 1, BANK)      # Werkbank
    bild.rechteck(BANK_L, BANK_Y + 1, BANK_R - BANK_L + 1, 1, BANK_DUNKEL)
    for x in (BANK_L + 1, BANK_R - 1):
        bild.rechteck(x, BANK_Y + 2, 1, 3, BANK_DUNKEL)


def _schnitzer(bild, hut_hoch=0):
    """Sitzt links auf dem Schemel an der Bank, Blick nach rechts."""
    bild.rechteck(10, 13, 5, 1, BANK_DUNKEL)
    bild.rechteck(10, 14, 1, 2, BANK_DUNKEL)
    bild.rechteck(14, 14, 1, 2, BANK_DUNKEL)
    y = 2 - hut_hoch
    bild.rechteck(13, y, 3, 1, HUT)
    bild.rechteck(12, y + 1, 5, 1, HUT)
    bild.rechteck(13, 4, 3, 2, HAUT)
    bild.setze(15, 4, AUGE)
    bild.setze(16, 5, HAUT)                                          # Nase
    bild.rechteck(13, 6, 3, 1, BART)
    bild.rechteck(12, 7, 4, 5, WESTE)
    bild.rechteck(12, 12, 7, 1, HOSE)                                # Oberschenkel unter die Bank
    bild.rechteck(17, 13, 2, 3, HOSE)


def _arm(bild, hand):
    bild.linie(SCHULTER[0], SCHULTER[1], hand[0] - 1, hand[1], AERMEL)
    bild.setze(hand[0], hand[1], HAUT)


def _messer(bild, spitze):
    """Hand mit Messer, die Klinge zwei Pixel nach rechts bis zur Spitze."""
    _arm(bild, (spitze[0] - 2, spitze[1]))
    bild.rechteck(spitze[0] - 1, spitze[1], 2, 1, KLINGE)


def _tiefer(f):
    """So viele Zeilen steckt der neue Klotz noch unter der Bank."""
    return max(0, 7 - (f - HEBEN) * 7 // (DA - HEBEN))


def _figur(bild, x0, y0, zeilen, farben):
    for dy, zeile in enumerate(zeilen):
        for dx, c in enumerate(zeile):
            if c != ".":
                bild.setze(x0 + dx, y0 + dy, farben[c])


def _klotz(bild, weg, tiefer=0):
    """Klotz, aus dem schon `weg` Späne heraus sind; die Kerben kommen erst ganz zum Schluss.
    `tiefer`: noch so viele Zeilen unter der Bank (wird gerade heraufgehoben)."""
    fort = set(WEG[:weg])
    for r, zeile in enumerate(STEHT):
        for c, z in enumerate(zeile):
            y = KLOTZ_Y + r + tiefer
            if (c, r) not in fort and y < BANK_Y:
                kerbe = z in "fa" and weg == len(WEG)
                bild.setze(KLOTZ_X + c, y, KERBE if kerbe else HOLZ)


def _vogel_lebt(bild, f):
    """Der geschnitzte Vogel auf der Bank: Farbe steigt auf, er blinzelt und ruft."""
    ruft = any(r <= f < r + 7 for r in RUFE)
    zeilen = RUFT if ruft else STEHT
    farbig = max(0, (f - ZAUBER) // 4)                               # so viele Zeilen von unten
    for dy, zeile in enumerate(zeilen):
        farben = LEBEND if dy >= len(zeilen) - farbig else HOLZFARBEN
        for dx, c in enumerate(zeile):
            if c != ".":
                farbe = farben[c]
                if c == "a" and BLINZELN <= f < BLINZELN + 3:        # Lid zu
                    farbe = KOERPER
                bild.setze(KLOTZ_X + dx, KLOTZ_Y + dy, farbe)
    if f < BLINZELN:
        for x, y, phase in GLITZER:
            if (f + phase) % 5 < 2:
                bild.setze(x, y, GELB)
    for r in RUFE:                                                   # je Ruf zwei Noten
        for n in range(2):
            k = f - r - n * 5
            if 0 <= k < 10:
                _figur(bild, KLOTZ_X + 8 + k // 2, KLOTZ_Y - 2 - k // 3, NOTE, {"n": GELB})


def _vogel_fliegt(bild, f):
    hoch = (f // 2) % 2 == 0
    if f < ABFLUG:                                                   # flattert auf der Stelle, hebt ab
        x, y = KLOTZ_X, KLOTZ_Y + 3 - (f - FLATTERN) // 3
    else:
        a = (f - ABFLUG) / (DRAUSSEN - ABFLUG)
        x = round(KLOTZ_X + (54 - KLOTZ_X) * a)
        y = round(KLOTZ_Y + 1 - 3 * math.sin(math.pi * a) + a)
    if x < 46:
        _figur(bild, x, y, FLUEGEL_HOCH if hoch else FLUEGEL_TIEF, LEBEND)
    elif x < 53:
        _figur(bild, x + 2, y + 1, KLEIN_HOCH if hoch else KLEIN_TIEF, LEBEND)
    else:
        bild.setze(x + 2, y + 2, KOERPER)


def bilder():
    liste = []
    for f in range(RUNDE):
        bild = Bild()
        _stube(bild, f)
        _schnitzer(bild, 1 if RUFE[0] + 2 <= f < RUFE[0] + 8 else 0)
        for abflug, start, platz in SPAENE:
            _span(bild, f, abflug, start, platz)

        if f < SCHNITT0:                                             # Klotz liegt bereit, er holt aus
            _klotz(bild, 0)
            a = max(0, f - SCHNITT0 + AUSHOLEN) / AUSHOLEN
            c, r = WEG[0]
            ziel = (KLOTZ_X + c + STOSS[0][0], KLOTZ_Y + r + STOSS[0][1])
            _messer(bild, (round(RUHE[0] + (ziel[0] - RUHE[0]) * a), round(RUHE[1] + (ziel[1] - RUHE[1]) * a)))
        elif f < PUSTEN:                                             # schnitzen: je Hieb ein Span
            i, k = divmod(f - SCHNITT0, HIEB)
            if f < SCHNITT1:
                _klotz(bild, i + (k >= 2))
                c, r = WEG[i]
                dx, dy = STOSS[k]
                _messer(bild, (KLOTZ_X + c + dx, KLOTZ_Y + r + dy))
            else:
                _klotz(bild, len(WEG))
                _messer(bild, RUHE)
        else:
            if f < GREIFT:
                for x, y in LIEGT:
                    bild.setze(x, y, KLINGE)
                if HEBEN <= f < DA:                                  # greift unter die Bank nach dem Klotz
                    _arm(bild, (KLOTZ_X - 1, min(BANK_Y - 1, KLOTZ_Y + 3 + _tiefer(f))))
                else:
                    _arm(bild, HAND_LIEGT)
            if f < ZAUBER:                                           # Staub abpusten
                _klotz(bild, len(WEG))
                k = f - PUSTEN - 2
                if 0 <= k < 8:
                    for j in range(2):
                        bild.setze(17 + k + j * 2, 5 + (j + k // 3) % 2, PUSTE)
            elif f < FLATTERN:
                _vogel_lebt(bild, f)
            elif f < DRAUSSEN:
                _vogel_fliegt(bild, f)
            elif f >= HEBEN:                                         # neuer Klotz kommt von unten
                _klotz(bild, 0, _tiefer(f))
            if f >= GREIFT:
                _messer(bild, RUHE)
        liste.append(bild)
    return liste
