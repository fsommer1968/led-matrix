"""Bobfahren: Eiskanal bei Nacht, dahinter verschneite Tannen, eine Laterne, ein Schneemann, Mond.
Zwei Kinder schieben ihren roten Zweierbob an (der Steuermann läuft hinter dem Bob mit, der Bremser
schiebt am Heck), springen hinein und sausen los; der Blick fährt mit, Tannen und Laternen fliegen
vorbei, der Schal des Bremsers flattert, Eis stäubt hinter den Kufen. In der Steilkurve steigt die
Eiswand hoch auf, der Bob legt sich hinein (man sieht ihn von oben) und zieht weit oben durch die
Wand. Im Ziel schwenkt ein Kind die karierte Zielflagge, zwei Zuschauer hüpfen, der Bob bremst (Eis
spritzt auf), die beiden stehen auf, reißen die Arme hoch und gleiten jubelnd hinaus. Am Ende steht
der Blick wieder vor dem Schneemann und die Bahn ist leer wie am Anfang, darum geht die Runde ohne
Sprung in sich über – 255 Bilder.

Sparsam gezeichnet (28.11.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum ist die Bahn waagerecht (alle Spalten gleich), der Wald
ein durchgehender dunkler Saum, die drei Tannen sind Kopien voneinander, die Eiswand der Steilkurve
hat nur waagerechte Streifen und alle 16 Spalten eine Fuge, im Eis liegt nur alle 64 Spalten eine
Schliere, drei Sterne, kein Schneefall.
"""
from basis import B, GELB, HAUT, HELLGRUEN, NACHTBLAU, ORANGE, PINK, ROT, WEISS, Bild, dimmen

NAME = "bobfahren"
TITEL = "Zweierbob im Eiskanal"

RUNDE = 255
STRECKE = 448                                  # so weit wandert der Blick je Runde (Kulisse wiederholt sich alle 64)

KANTE = (215, 225, 250)                        # Schneerand der Bahn
EIS = (60, 105, 160)                           # Eisrinne (große Fläche, gedämpft)
VORN = (140, 150, 190)                         # vorderer Rand
WAND = [(52, 92, 140), (40, 70, 107), (28, 49, 74)]              # Eiswand der Steilkurve: unten heller, oben dunkler
FUGE_WAND = (20, 35, 53)
WALD = (0, 52, 26)
TANNE = (0, 95, 35)
MOND = (240, 230, 170)
STERN = (255, 240, 200)
STERNE = [(12, 1, 0, 51), (27, 2, 40, 85), (39, 0, 30, 85)]      # x, y, Phase, Periode (teilt 255)
HOSE = (41, 27, 15)                            # dunkel: nur vor dem hellen Eis
JEANS = (0, 40, 130)                           # blau, damit die Beine vor dem dunklen Wald zu sehen sind
FAHRTWIND = (130, 170, 220)
SCHLIERE = (85, 135, 195)
PFAHL = (90, 90, 100)
KUFE = (140, 140, 165)
BLAU = (0, 110, 255)
LILA = (200, 40, 255)
GRUEN = (0, 190, 70)

RAND_Y = 11                                    # Schneerand hinter der Rinne; Rinne 12–14, vorderer Rand 15
WALD_OBEN = 7
TANNEN = (5, 23, 41)                           # Tannen hinter der Bahn, alle 64 Spalten dieselben drei
LATERNE = 14                                   # eine Laterne an der Bahn, alle 64 Spalten
SCHNEEMANN = 50                                # linke Spalte des Schneemanns im ersten Bild
SCHLIERE_VON = 30                              # alle 64 Spalten eine helle Schliere im Eis
FUGE = 16                                      # alle 16 Spalten eine Fuge im Schneerand (zeigt das Tempo)

# Tempo des Bobs und des Blicks in Spalten je Bild: (Bild, Tempo), dazwischen gleichmäßig.
# Vor dem Ziel eilt der Blick voraus und hält an der Ziellinie; der Bob bremst und gleitet hinaus.
BOB_TEMPO = [(0, 0.8), (20, 1.2), (44, 1.9), (95, 3.15), (172, 3.15), (180, 3.0), (190, 1.25), (255, 1.25)]
BLICK_TEMPO = [(0, 0), (14, 0), (44, 1.9), (95, 3.15), (154, 3.15), (158, 3.85), (170, 3.85), (179, 0.6),
               (247, 0.6), (255, 0)]
BOB_START = -15                                # linke Spalte des Bobs im ersten Bild

REIN_1, REIN_2 = 28, 38                        # der Steuermann sitzt auf, der Bremser ist hineingesprungen
KURVE_AB, KURVE_ENDE = 100, 156                # in diesen Bildern fährt der Bob in die Steilkurve und heraus
WAND_HOCH = 9                                  # so viele Zeilen steigt der Rand in der Kurve
HUB = 6                                        # so hoch zieht der Bob in die Wand
FLOTT = 70                                     # ab hier in voller Fahrt (Fahrtwind hinter dem Bob)
ZIEL = 180                                     # in diesem Bild fährt der Bob über die Ziellinie

# Bob von der Seite (Blick nach rechts): n Bremser, m Steuermann, h Gesicht, r Rumpf, w Streifen, k Kufen
BOB = ["..nnn..mmm....",
       "..nnh..mmhrr..",
       "rrrrrrrrrrrrr.",
       "rwwwwwwwwwwwrr",
       ".rrrrrrrrrrrr.",
       "..kkkkkkkkkk.."]
BOB_HALB = ["..nnn..mmm....",                 # legt sich in die Kurve: die Kufen verschwinden …
            "rrnnnrrmmmrrr.",
            "rrrrrrrrrrrrrr",
            "rwwwwwwwwwwwr.",
            ".rrrrrrrrrrr..",
            ".............."]
BOB_OBEN = [".rrrrrrrrrrr..",                 # … und in der Wand sieht man ihn von oben
            "rrnnnrrmmmrrr.",
            "rrnnnrrmmmrrrr",
            "rrnnnrrmmmrrr.",
            ".wwwwwwwwwww..",
            ".............."]
BOB_STUECK = [0.5, 0.5, 3.5, 3.5, 3.5, 3.5, 7.5, 7.5, 7.5, 7.5, 11.5, 11.5, 11.5, 11.5]   # Mitte des Stücks je Spalte
# Jubel: die beiden stehen auf und reißen die Arme hoch (a, b = Ärmel), dann wieder sitzend
BOB_JUBEL = [[".a...ab...b...",
              ".annnabmmmb...",
              "..nnh..mmh....",
              "..aaa..bbbrr..",
              "rrrrrrrrrrrrr.",
              "rwwwwwwwwwwwrr",
              ".rrrrrrrrrrrr.",
              "..kkkkkkkkkk.."],
             ["..............",
              "..............",
              ".annnabmmmb...",
              "..nnh..mmhrr..",
              "rrrrrrrrrrrrr.",
              "rwwwwwwwwwwwrr",
              ".rrrrrrrrrrrr.",
              "..kkkkkkkkkk.."]]
# Kinder beim Anschieben (Blick nach rechts): m Helm, h Gesicht, j Jacke, b Hose
LAUF = [[".mmm.", ".mmh.", "sjjjj", ".jjj.", ".jjj.", ".bbb.", ".b.b."],
        [".mmm.", ".mmh.", "sjjjj", ".jjj.", ".jjj.", ".bbb.", "..bb."]]
SPRUNG = [".mmm", ".mmh", "sjjj", ".jjj", ".bb."]
SPRUNG_WEG = [(-4, 7), (-2, 6), (0, 6), (1, 7)]                  # Bremser springt hinein: (dx, Zeile) je Bild
OBERTEIL = ["mmm", "mmh", "jjj", "jjj"]         # der Steuermann läuft hinter dem Bob mit
# Zielflagge (kariert), das Kind, das sie schwenkt, und Zuschauer
FLAGGE = ["wwsswwss", "wwsswwss", "sswwssww", "sswwssww"]          # s = dunkles Feld (deckt, was dahinter steht)
FLAGGE_SCHMAL = ["wwss", "wwss", "ssww", "ssww"]                  # im Schwung von der Seite
FAHNENKIND = [".m.", "mmm", "hhh", "jjj", "jjj", "bbb"]
RUHIG = [".mmm.", ".hhh.", ".jjj.", ".jjj.", ".bbb."]
HUEPFT = ["jmmmj", ".hhh.", ".jjj.", ".jjj.", ".b.b."]             # eine Zeile höher gezeichnet
ZUSCHAUER = [(-16, GELB, LILA), (-11, PINK, BLAU)]                   # Abstand zur Ziellinie, Mütze, Jacke
SCHNEEMANN_FIGUR = [".ttt.", ".www.", ".wow.", "wwwww", "wwwww", "wwwww"]
# Eis spritzt beim Bremsen hinter dem Bob auf, je zwei Bilder eine Stufe: (dx, dy)
SPRITZER = [[(-1, 0), (-2, -1)], [(-1, 0), (-2, -1), (-3, -2), (-1, -2)],
            [(-1, 0), (-2, -1), (-3, -2), (-4, -3), (-2, -3), (-4, -1)],
            [(-1, 0), (-3, -1), (-4, -3), (-5, -2), (-5, -4), (-2, -2)],
            [(-2, 0), (-4, -2), (-5, -3), (-6, -1)], [(-1, 0), (-3, -1)]]


def _stueck(punkte, f):
    for (f0, w0), (f1, w1) in zip(punkte, punkte[1:]):
        if f0 <= f <= f1:
            return w0 + (w1 - w0) * (f - f0) / (f1 - f0)
    return punkte[-1][1]


def _weg(tempo):
    """Zurückgelegter Weg zu Beginn jedes Bildes (Bild 0 … RUNDE)."""
    weg, summe = [], 0.0
    for f in range(RUNDE + 1):
        weg.append(summe)
        summe += _stueck(tempo, f + 0.5)
    return weg


_BLICK_ROH = _weg(BLICK_TEMPO)
_MASS = STRECKE / _BLICK_ROH[-1]               # gleicht den Weg des Blicks genau auf STRECKE ab
BLICK = [round(w * _MASS) for w in _BLICK_ROH]                       # linke Spalte des Bildes in der Welt
BOB_WELT = [BOB_START + w * _MASS for w in _weg(BOB_TEMPO)]         # linke Spalte des Bobs in der Welt
# linke Spalte des Bobs im Bild: aus den ungerundeten Wegen, damit er beim Mitfahren nicht zittert
BOB_BILD = [round(b - w * _MASS) for b, w in zip(BOB_WELT, _BLICK_ROH)]

KURVE_VON = round(BOB_WELT[KURVE_AB]) + 14
KURVE_BIS = round(BOB_WELT[KURVE_ENDE])
ZIEL_X = round(BOB_WELT[ZIEL]) + 14


def _weich(t):
    t = max(0.0, min(1.0, t))
    return t * t * (3 - 2 * t)


def wand(wx):
    """Um wie viele Zeilen der Schneerand an der Weltspalte wx zur Steilkurve ansteigt."""
    return round(WAND_HOCH * _weich(min(wx - KURVE_VON, KURVE_BIS - wx) / 14))


def hub(wx):
    """Wie hoch der Bob an der Weltspalte wx in der Wand fährt."""
    return HUB * _weich(min(wx - KURVE_VON - 10, KURVE_BIS - 10 - wx) / 44)


def kulisse(bild, f):
    """Himmel, Wald, Tannen, Eisrinne und die Eiswand der Steilkurve."""
    blick = BLICK[f]
    for x, y, phase, periode in STERNE:
        bild.setze(x, y, dimmen(STERN, 1.0 if (f + phase) % periode < periode * 0.6 else 0.5))
    bild.kreis(57, 3, 2.2, MOND)
    bild.rechteck(0, WALD_OBEN, B, RAND_Y - WALD_OBEN, WALD)
    for x in range(-3, B + 3):                                       # Tannen hinter der Bahn
        if (x + blick) % 64 in TANNEN and not -32 < x + blick - ZIEL_X < 7:
            for k in range(8):
                halb = min(2, (k + 1) // 3)
                bild.rechteck(x - halb, RAND_Y - 8 + k, 2 * halb + 1, 1, TANNE)
                if k in (2, 5):                                      # Schnee auf den Astspitzen
                    bild.setze(x - halb, RAND_Y - 8 + k, KANTE)
                    bild.setze(x + halb, RAND_Y - 8 + k, KANTE)
            bild.setze(x, RAND_Y - 9, KANTE)
    for x in range(-1, B):                                           # Laterne am Bahnrand
        if (x + blick) % 64 == LATERNE and not -32 < x + blick - ZIEL_X < 7:
            bild.rechteck(x, 5, 1, RAND_Y - 5, PFAHL)
            bild.rechteck(x, 4, 2, 1, GELB)
    sx = SCHNEEMANN - blick % STRECKE                                # Schneemann am Start (und wieder hinter dem Ziel)
    if blick % STRECKE > STRECKE // 2:
        sx += STRECKE
    if -5 < sx < B:
        bild.figur(sx, RAND_Y - 6, SCHNEEMANN_FIGUR, {"t": ROT, "w": KANTE, "o": ORANGE})
    for x in range(B):
        wx = x + blick
        h = wand(wx)
        oben = RAND_Y - h
        fuge = wx % FUGE == 0
        for y in range(oben + 1, RAND_Y + 1):                        # Eiswand: waagerechte Streifen, Fugen
            bild.setze(x, y, FUGE_WAND if fuge else WAND[min(2, (RAND_Y - y) // 3)])
        bild.setze(x, oben, EIS if fuge and not h else KANTE)
        bild.rechteck(x, RAND_Y + 1, 1, 3, EIS)
        if SCHLIERE_VON <= wx % 64 < SCHLIERE_VON + 4:               # Schliere im Eis (zeigt das Tempo)
            bild.setze(x, 13, SCHLIERE)
        bild.setze(x, 15, VORN)


def bob_zeichnen(bild, x0, zeilen, farben, blick):
    """Bob in vier Stücken (Heck, Bremser, Steuermann, Nase): in der Steilkurve folgt jedes Stück der
    Wand (Nase hoch, dann Nase runter), die Helme bleiben dabei ganz."""
    for dx in range(len(zeilen[0])):
        dy = round(hub(x0 + blick + BOB_STUECK[dx]))
        for k, zeile in enumerate(zeilen):
            if zeile[dx] != ".":
                bild.setze(x0 + dx, 15 - len(zeilen) + k - dy, farben[zeile[dx]])


def ziel(bild, f, zx, jubel):
    """Ziellinie, Zuschauer und das Kind mit der Zielflagge (zx = Spalte der Ziellinie im Bild)."""
    bild.rechteck(zx, RAND_Y, 1, 5, ROT)
    for k, (dx, muetze, jacke) in enumerate(ZUSCHAUER):
        farben = {"m": muetze, "h": HAUT, "j": jacke, "b": JEANS}
        if jubel and (f // 4 + k) % 2:
            bild.figur(zx + dx - 1, RAND_Y - 6, HUEPFT, farben)
        else:
            bild.figur(zx + dx - 1, RAND_Y - 5, RUHIG, farben)
    kx = zx - 5
    bild.figur(kx, RAND_Y - 6, FAHNENKIND, {"m": ROT, "h": HAUT, "j": GRUEN, "b": JEANS})
    tuch = {"w": WEISS, "s": NACHTBLAU}
    schwung = (f // 2) % 6                                           # Flagge schwenkt: rechts, oben, links, oben
    if schwung < 2:
        bild.rechteck(kx + 4, 0, 1, 8, KUFE)
        bild.setze(kx + 3, 7, GRUEN)
        bild.figur(kx + 5, 0, FLAGGE, tuch)
    elif schwung == 2 or schwung == 5:
        bild.rechteck(kx + 1, 0, 1, 5, KUFE)
        bild.figur(kx + 2, 0, FLAGGE_SCHMAL, tuch)
    else:
        bild.rechteck(kx - 2, 0, 1, 8, KUFE)
        bild.setze(kx - 1, 7, GRUEN)
        bild.figur(kx - 10, 0, FLAGGE, tuch, spiegeln=True)


def bilder():
    liste = []
    for f in range(RUNDE):
        bild = Bild(NACHTBLAU)
        kulisse(bild, f)
        blick = BLICK[f]
        x = BOB_BILD[f]
        farben = {"n": HELLGRUEN, "m": GELB, "h": HAUT, "r": ROT, "w": WEISS, "k": KUFE,
                  "a": ORANGE, "b": BLAU}
        zx = ZIEL_X - blick
        if -12 < zx < B + 20:
            ziel(bild, f, zx, f >= ZIEL - 6)
        if x >= B:                                                   # der Bob ist hinausgeglitten
            liste.append(bild)
            continue

        steuermann = {"m": GELB, "h": HAUT, "j": BLAU}
        bremser = {"m": HELLGRUEN, "h": HAUT, "j": ORANGE, "b": HOSE, "s": LILA}
        if f < REIN_1:                                               # Steuermann läuft hinter dem Bob mit
            bild.figur(x + 7, 7 + (f // 2) % 2, OBERTEIL, steuermann)
        elif f < REIN_1 + 2:                                         # … und setzt sich
            bild.figur(x + 7, 8, OBERTEIL, steuermann)
        if f < REIN_2 - len(SPRUNG_WEG):                             # Bremser schiebt hinten
            bild.figur(x - 4, 8, LAUF[(f // 2) % 2], bremser)
        elif f < REIN_2:                                             # … und springt hinein
            dx, y = SPRUNG_WEG[f - REIN_2 + len(SPRUNG_WEG)]
            bild.figur(x + dx, y, SPRUNG, bremser)

        hoehe = hub(x + blick + 7)
        if f >= ZIEL:
            zeilen = BOB_JUBEL[(f // 4) % 2]
        elif hoehe >= 3.5:
            zeilen = BOB_OBEN
        elif hoehe >= 1:
            zeilen = BOB_HALB
        else:
            zeilen = [list(z) for z in BOB]
            if f < REIN_1 + 2:                                       # die Plätze sind noch leer
                for k in (0, 1):
                    zeilen[k][7:10] = "..."
            if f < REIN_2:
                for k in (0, 1):
                    zeilen[k][2:5] = "..."
            zeilen = ["".join(z) for z in zeilen]
        bob_zeichnen(bild, x, zeilen, farben, blick)

        dy = round(hub(x + blick))
        if REIN_2 <= f < ZIEL and hoehe < 1:                         # der Schal des Bremsers flattert
            bild.setze(x + 1, 10 - dy, LILA)
            bild.setze(x, 10 - dy - (f // 2) % 2, LILA)
        if ZIEL <= f < ZIEL + 2 * len(SPRITZER):                     # bremst: Eis spritzt auf
            for sx, sy in SPRITZER[(f - ZIEL) // 2]:
                bild.setze(x + sx, 14 + sy, WEISS if sy > -3 else dimmen(WEISS, 0.6))
        elif REIN_2 + 4 <= f < ZIEL:                                 # Eis stäubt hinter den Kufen
            bild.setze(x - 1 - f % 2, 14 - dy, WEISS)
            bild.setze(x - 3 - f % 2, 13 - dy - f % 2, dimmen(WEISS, 0.6))
            if f >= FLOTT:                                           # in voller Fahrt: Spur aus Fahrtwind,
                lang = 5 + (f // 2) % 2 * 2 + 2 * dy                 # in der Wand länger und der Bahn nach
                for k in range(lang):
                    sx = x - 3 - k
                    bild.setze(sx, 12 - round(hub(sx + blick + 3)), FAHRTWIND if k < 8 else dimmen(FAHRTWIND, 0.6))
        liste.append(bild)
    return liste
