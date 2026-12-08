"""Dachlawine im verschneiten Dorf: Links steht ein Holzhaus mit zwei warmen Fenstern, von der Seite
gesehen – das Dach fällt nach rechts zur Traufe ab, darauf liegt ein dickes Schneebrett, dessen Nase
über die Kante hängt. Ein Passant (rote Mütze, gelber Schal, blaue Jacke) stapft von rechts an der
Laterne und der Tanne vorbei heran. Krümel rieseln von der Traufe, einer landet auf seiner Mütze, er bleibt stehen
und schaut hinauf – da rutscht das ganze Brett das Dach hinunter und begräbt ihn (Arme hoch!). Stille,
nur die Mützenspitze schaut aus dem Haufen; ein Nachzügler plumpst obendrauf. Im Haufen gehen zwei
Augen auf, es wackelt, der Schnee sackt ab: Da steht ein Schneemann mit Mütze, Schal und Möhrennase,
schaut sich um und hüpft am Haus entlang davon. Oben kriecht neuer Schnee an die Traufe nach, der
Resthaufen sinkt zusammen – die Runde geht ohne Sprung in sich über – 255 Bilder.

Sparsam gezeichnet: Wand und Dach in wenigen Flächen mit gleichen Nachbarspalten, das Dach in drei
Stufen, drei Sterne, kein Schneefall. Die Bytes gehen in die Lawine und in die Figur.
"""
from basis import B, GELB, HAUT, NACHTBLAU, ORANGE, ROT, SCHWARZ, WEISS, Bild, dimmen

NAME = "dachlawine"
TITEL = "Dachlawine trifft Passanten"
MODELL = "Fable xhigh"

KANTE = (215, 225, 250)                        # Oberkante von Schnee (hell)
SCHNEE = (130, 142, 190)                       # Schnee darunter (bläulich, damit der Schneemann weißer ist)
BODEN = (105, 118, 165)
WAND = (49, 19, 0)                             # Holzwand, auf den LEDs dunkles Braun
ZIEGEL = (150, 0, 20)
FENSTER = (255, 190, 50)
MAST = (60, 60, 80)
LICHT = (255, 200, 70)
STERN = (255, 240, 200)
JACKE = (0, 90, 255)
HOSE = (70, 70, 110)
AUGE = (50, 25, 10)
STERNE = [(40, 1, 0, 51), (46, 3, 30, 85), (55, 0, 20, 51)]          # x, y, Phase, Periode (Teiler von 255)
TANNE = (0, 95, 35)
TANNE_X = 60

RUNDE = 255
BODEN_Y = 15
TRAUFE, WAND_BIS = 31, 29                      # letzte Ziegelspalte, letzte Wandspalte
FENSTER_X = (5, 17)
LATERNE_X = 52
MITTE = 34                                     # hier steht der Passant unter der Traufe

# Zeitplan (Bildnummern)
ANKUNFT = 50                                   # Passant steht unter der Traufe
SCHAUT_AUF = 52
VORSCHUB = 54                                  # die Nase des Bretts schiebt sich vor
RUTSCH, RUTSCH_ENDE = 58, 82                   # das Brett rutscht ab
BEDECKT = 81                                   # Haufen fertig
PLUMPS = 90                                    # Nachzügler fällt auf die Mütze
AUGEN_AUF = 98
WACKELN = 106
SACKEN = 114                                   # Haufen sackt ab (7 Zeilen zu je 2 Bildern)
FREI = 128                                     # Schneemann steht frei
LOS = 152                                      # hüpft davon
NACH_VON, NACH_BIS = 150, 244                  # neuer Schnee kriecht an die Traufe
SCHWUND = 176                                  # Resthaufen sinkt zusammen
KRUEMEL = [(14, 33), (30, 32)]                 # Start, Spalte (der dritte landet auf der Mütze)

# Passant (Blick nach links), 9 hoch; m Mütze, h Haut, a Auge, s Schal, j Jacke, b Bein, g Handschuh
GEHT = [[".mmm..", "mmmmm.", ".hah..", "hhhh..", ".sssss", "jjjjj.", "jjjjj.", ".b.b..", ".b.b.."],
        [".mmm..", "mmmmm.", ".hah..", "hhhh..", ".ssss.", "jjjjjs", "jjjjj.", ".b.b..", "b...b."]]
HINAUF = ["..mmm.", ".mmmmm", ".ahh..", "hhhh..", ".ssss.", "jjjjj.", "jjjjj.", ".b.b..", ".b.b.."]
SCHRECK = ["..mmm..", "gmmmmmg", "j.aha.j", "j.hhh.j", ".jsssj.", "..jjj..", "..jjj..", "..b.b..", "..b.b.."]
PASSANT_FARBEN = {"m": ROT, "h": HAUT, "a": AUGE, "s": GELB, "j": JACKE, "b": HOSE, "g": GELB}
MANN_FARBEN = {"m": ROT, "w": WEISS, "a": SCHWARZ, "k": SCHWARZ, "o": ORANGE, "s": GELB, "j": JACKE,
               "b": HOSE}
KOPF = {None: (".wwwww.", ".wwoww."), -1: (".awaww.", ".wowww."), 0: (".wawaw.", ".wwoww."),
        1: (".wwawa.", ".wwwow.")}
# Haufen: halbe Breite je Zeile, von Zeile 7 (oben) bis 14
HAUFEN = [3, 5, 6, 7, 7, 8, 8, 9]
HAUFEN_OBEN = 7


def dach_y(x):
    """Ziegelzeile des Dachs in Spalte x (drei Stufen); jenseits der Traufe fällt die Bahn steil ab."""
    if x > TRAUFE:
        return 4 + (x - TRAUFE)
    return 4 if x >= 22 else 3 if x >= 11 else 2


def hintergrund(bild, f):
    for x, y, phase, periode in STERNE:                              # wenige Sterne, funkeln langsam
        bild.setze(x, y, dimmen(STERN, 1.0 if (f + phase) % periode < periode * 0.6 else 0.5))
    bild.rechteck(LATERNE_X, 8, 1, 7, MAST)                          # Laterne mit Schneehaube
    bild.rechteck(LATERNE_X - 1, 6, 3, 2, LICHT)
    bild.rechteck(LATERNE_X - 1, 5, 3, 1, KANTE)
    for k, halb in enumerate((0, 1, 1, 2, 2, 3, 3, 3)):              # verschneite Tanne am Rand
        bild.rechteck(TANNE_X - halb, 6 + k, 2 * halb + 1, 1, TANNE)
        if k % 2:                                                    # Schnee auf den Astspitzen links
            bild.setze(TANNE_X - halb, 6 + k, KANTE)
    bild.setze(TANNE_X, 5, KANTE)
    bild.setze(TANNE_X, 14, WAND)
    bild.rechteck(0, BODEN_Y, B, 1, BODEN)
    for x in range(TRAUFE + 1):                                      # Haus: Ziegel, darunter die Wand
        y = dach_y(x)
        bild.setze(x, y, ZIEGEL)
        if x <= WAND_BIS:
            bild.rechteck(x, y + 1, 1, BODEN_Y - y - 1, WAND)
    for x0 in FENSTER_X:                                             # Fenster mit Kreuz
        for dy in range(5):
            for dx in range(5):
                if dx != 2 and dy != 2:
                    bild.setze(x0 + dx, 7 + dy, FENSTER)


def brett(bild, hinten, vorn, wulst=False):
    """Schneebrett auf dem Dach von Spalte hinten bis vorn, zwei Zeilen dick; hinter der Traufe
    folgt es der steilen Bahn bis auf die Mütze. Im Rutschen staut es sich vorn zum Wulst (drei Zeilen)."""
    for x in range(max(0, hinten), min(vorn, 33) + 1):
        y = dach_y(x)
        dick = 3 if wulst and x >= 24 and x >= hinten + 2 else 2
        bild.rechteck(x, y - dick + 1, 1, dick - 1, SCHNEE)
        bild.setze(x, y - dick, KANTE)


def dachschnee(bild, f):
    if f < VORSCHUB or f > NACH_BIS:
        brett(bild, 0, TRAUFE + 1)                                   # liegt, die Nase hängt über
    elif f < RUTSCH:
        brett(bild, 0, TRAUFE + 2)                                   # schiebt sich vor
    elif f <= RUTSCH_ENDE:
        u = (f - RUTSCH) / (RUTSCH_ENDE - RUTSCH)
        hinten = round(-1 + 35 * u ** 1.7)
        brett(bild, hinten, TRAUFE + 2, wulst=True)
        if hinten <= 33:                                             # prasselt auf die Mütze
            bild.setze(MITTE + f % 2, 5, KANTE)
    elif f >= NACH_VON:
        u = (f - NACH_VON) / (NACH_BIS - NACH_VON)
        brett(bild, 0, round(-1 + 33 * (1 - (1 - u) ** 2)))
    if RUTSCH_ENDE < f < PLUMPS + 6:                                 # Nachzügler: bleibt an der Traufe hängen …
        k = max(0, (f - PLUMPS + 2) // 2)                            # … und plumpst dann auf die Mütze
        x, y = min(TRAUFE - 1 + k, MITTE - 1), min(3 + k, 5)
        bild.rechteck(x, y, 2, 1, KANTE)


def haufen(bild, oben, versatz=0, dx=0):
    """Schneehaufen von Zeile oben bis zum Boden; versatz schiebt die Form nach unten (Wachsen),
    dx rückt die oberen Zeilen zur Seite (Wackeln)."""
    for y in range(oben, BODEN_Y):
        halb = HAUFEN[y - versatz - HAUFEN_OBEN]
        darueber = HAUFEN[y - versatz - HAUFEN_OBEN - 1] if y > oben else -1
        d = dx if y <= 10 else 0
        for x in range(-halb, halb + 1):
            bild.setze(MITTE + x + d, y, SCHNEE if abs(x) <= darueber else KANTE)


def resthaufen(bild, f):
    """Was vom Haufen liegen bleibt (Zeilen 13 und 14), sinkt ab SCHWUND langsam zusammen."""
    n = max(0, (f - SCHWUND) // 3)
    oben, unten = 8 - n, 9 - max(0, n - 6)
    for x in range(-unten, unten + 1):
        bild.setze(MITTE + x, 14, SCHNEE if abs(x) <= oben else KANTE)
    if oben >= 1:
        bild.rechteck(MITTE - oben, 13, 2 * oben + 1, 1, KANTE)


def augen(f):
    """Blick des Schneemanns: None = zu, sonst −1 links, 0 geradeaus, 1 rechts."""
    if f < AUGEN_AUF or f in (103, 104, 134, 135):
        return None
    if 138 <= f < 144 or f >= LOS:
        return -1
    return 1 if 144 <= f < 150 else 0


def schneemann(bild, x0, f, hoch=False, klecks=False):
    """Schneemann von vorn, 7 breit; hoch = mitten im Hüpfer (Ärmel oben, Stiefel sichtbar)."""
    kopf = KOPF[augen(f)]
    if hoch:
        zeilen = ["..mmm..", ".mmmmm.", *kopf, "jsssssj", "wwwwsww", "wwwkwww", ".wwwww.", "..b.b.."]
        bild.figur(x0, 5, zeilen, MANN_FARBEN)
    else:
        zeilen = ["..mmm..", ".mmmmm.", *kopf, ".sssss.", "jwwwswj", "wwwkwww", "wwwwwww", ".wwwww."]
        bild.figur(x0, 6, zeilen, MANN_FARBEN)
    if klecks:
        bild.setze(x0 + 3, 5, KANTE)


def bilder():
    liste = []
    for f in range(RUNDE):
        bild = Bild(NACHTBLAU)
        hintergrund(bild, f)
        dachschnee(bild, f)
        for start, x in KRUEMEL:                                     # Krümel rieseln von der Traufe
            y = 5 + (f - start) * 0.6
            if f >= start and y < BODEN_Y:
                bild.setze(x, y, KANTE)

        if f < ANKUNFT:                                              # stapft von rechts heran
            x0 = 63 - round(f * 0.62)
            bild.figur(x0, 6, GEHT[(f // 4) % 2], PASSANT_FARBEN)
            if f >= 47:
                bild.setze(x0 + 2, 4 + (f - 47) // 2, KANTE)         # der dritte Krümel fällt ihm entgegen
        elif f < RUTSCH:                                             # bleibt stehen, schaut hinauf
            bild.figur(MITTE - 2, 6, GEHT[0] if f < SCHAUT_AUF else HINAUF, PASSANT_FARBEN)
            bild.setze(MITTE if f < SCHAUT_AUF else MITTE + 1, 5, KANTE)
        elif f < BEDECKT:                                            # Arme hoch, der Schnee kommt
            bild.figur(MITTE - 3, 6, SCHRECK, PASSANT_FARBEN)
            g = min(1.0, max(0.0, (f - RUTSCH - 3) / 20))
            oben = BODEN_Y - round(8 * g)
            if f >= RUTSCH + 3:
                for y in range(7, oben):                             # Schnee läuft an beiden Seiten herunter
                    if (y - f) % 3:                                  # Brocken, die nach unten laufen
                        bild.setze(MITTE - 4, y, KANTE)
                        bild.setze(MITTE + 4, y, KANTE)
            if oben < BODEN_Y:
                haufen(bild, oben, versatz=oben - HAUFEN_OBEN)
            for k in range(5):                                       # Schnee stiebt zur Seite
                t = f - (RUTSCH + 5 + 4 * k)
                if 0 <= t < 11:
                    seite = 1 if k % 2 == 0 else -1
                    bild.setze(MITTE + seite * (4 + t * 0.8), 8 - 1.1 * t + 0.13 * t * t, KANTE)
        elif f < FREI:                                               # im Haufen: Augen auf, wackeln, absacken
            dx = (-1, -1, 1, 1, -1, -1, 1, 0)[f - WACKELN] if WACKELN <= f < SACKEN else 0
            oben = HAUFEN_OBEN + max(0, (f - SACKEN) // 2)
            if oben >= 13:
                resthaufen(bild, f)
            schneemann(bild, MITTE - 3 + dx, f, klecks=f >= PLUMPS + 6)
            if oben < 13:
                haufen(bild, oben, dx=dx)
                if oben <= 8 and augen(f) is not None:               # zwei Augen im Haufen
                    bild.setze(MITTE - 1 + dx, 8, SCHWARZ)
                    bild.setze(MITTE + 1 + dx, 8, SCHWARZ)
            for k in range(4):                                       # beim Absacken fliegen Brocken zur Seite
                t = f - (SACKEN + 3 * k)
                if 0 <= t < 9:
                    seite = 1 if k % 2 == 0 else -1
                    bild.setze(MITTE + seite * (5 + t * 0.7), 9 - 0.8 * t + 0.14 * t * t, KANTE)
        else:
            resthaufen(bild, f)
            if f < LOS:                                              # steht da, schaut sich um
                schneemann(bild, MITTE - 3, f, klecks=True)
            else:                                                    # hüpft am Haus entlang davon
                h, p = divmod(f - LOS, 6)
                x0 = MITTE - 3 - 3 * h - min(p + 1, 3)
                schneemann(bild, x0, f, hoch=p < 3)
                if p == 3:                                           # Schnee stäubt bei der Landung
                    bild.setze(x0 - 1, 14, KANTE)
                    bild.setze(x0 + 7, 14, KANTE)
                if f - LOS < 8:                                      # der Klecks fällt von der Mütze
                    bild.setze(MITTE, 5 + (f - LOS), KANTE)
        liste.append(bild)
    return liste
