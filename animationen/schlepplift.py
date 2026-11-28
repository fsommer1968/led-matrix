"""Schlepplift: verschneiter Hang im Schwarzwald an einem klaren Wintertag. Das Seil läuft von der
Talstation links über eine Stütze den Hang hinauf, daran hängen gelbe Bügel. Skifahrer gleiten von
links heran, greifen den Bügel, die Stange spannt sich und zieht sie hinauf; oben lassen sie los und
fahren davon. Der Rote kommt ins Wackeln, fällt aus dem Bügel, plumpst in den Schnee und rutscht auf
dem Hosenboden zurück ins Tal (Schnee stiebt, der leere Bügel schnellt hoch); dort sitzt er benommen,
rappelt sich auf, schafft es mit dem übernächsten Bügel doch noch und reißt oben die Arme hoch –
255 Bilder.

Die Bügel laufen im festen Takt (alle 51 Bilder einer, fünf je Runde), jeder Fahrer hat seinen Platz
im Umlauf, die Bergstation liegt rechts außerhalb des Bildes; darum geht die Runde ohne Sprung in
sich über.

Sparsam gezeichnet (28.11.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum steigt der Hang in nur fünf Stufen, das Seil läuft gleich
gestuft darüber, Stütze und Talstation sind schlanke Masten in der Farbe des Seils, die Tannen sind
schlank und gleich geformt (die beiden oben stehen auf derselben Stufe, die zweite ist eine Kopie der
ersten), die Figuren haben gleiche Nachbarspalten, kein Schneefall.
"""
from basis import B, GELB, HAUT, LILA, PINK, ROT, TUERKIS, WEISS, Bild

NAME = "schlepplift"
TITEL = "Schlepplift, einer fällt aus dem Bügel"

RUNDE = 255
HIMMEL = (22, 72, 145)                         # klarer Wintertag, gedämpft (große Fläche)
SONNE = (255, 225, 120)
KANTE = (215, 225, 250)                        # Oberkante des Hangs
HANG = (105, 118, 165)                         # darunter gedämpft (große Fläche)
STAHL = (110, 115, 140)                        # Seil und Masten
SCHEIBE = (180, 0, 0)                          # Umlenkscheibe der Talstation, von der Seite
BUEGEL = GELB
SKI = (255, 90, 0)
AUGE = (50, 25, 10)
TANNE = (0, 115, 45)
STAMM = (33, 18, 7)

STUFE, X_HANG = 9, 12                          # ab Spalte 12 steigt der Hang alle neun Spalten um eine Zeile
SEIL_UEBER = 9                                 # das Seil läuft so viele Zeilen über der Hangkante
X_TAL = 3                                      # Mast der Talstation: hier kommen die Bügel hervor
STUETZEN = [33]
TANNEN = [16, 41, 46]                          # Mitte x; gleich geformt, gleich auf ihrer Stufe
TANNE_FORM = [".k.", ".t.", "ktk", ".t.", "ttt", "ttt", ".s."]       # k Schnee, t Grün, s Stamm
TANNE_FARBEN = {"k": KANTE, "t": TANNE, "s": STAMM}
TAKT = 51                                      # alle 51 Bilder ein Bügel (fünf je Runde)
X_EIN = 4                                      # hier steigen die Fahrer ein (linke Spalte der Figur)
GRIFF = 9                                      # so weit läuft die Klemme am Seil dem Fahrer voraus
SPANNT = 8                                     # Bilder vom Greifen, bis die Stange gespannt ist
X_LOS = 47                                     # oben: hier lassen sie los
T_LOS = (X_LOS - X_EIN) * 2 + SPANNT           # Bilder vom Greifen bis zum Loslassen
ANLAUF = 20                                    # so viele Bilder vor dem Greifen kommt ein Fahrer ins Bild
# der Rote: wackelt, verliert den Bügel und kippt, plumpst, rutscht, sitzt benommen, kniet, steht –
# und greift dann Bügel 2
T_WACKELT, T_FAELLT, T_PLUMPST, T_RUTSCHT, T_SITZT, T_KNIET, T_STEHT = 40, 52, 56, 59, 85, 93, 97
ZWEITER = 2 * TAKT

# Fahrer: Mütze, Jacke, Hose, Platz im Umlauf (Bügelnummer); der Rote fährt auf Platz 0 und 2
ROTER = (WEISS, ROT, GELB)
FAHRER = [(PINK, (0, 220, 70), LILA, 3), (TUERKIS, LILA, PINK, 4)]

# Skifahrer (Blick nach rechts), 7 breit: m Mütze, h Gesicht, a Auge, j Jacke, g Arm an der Stange,
# b Hose; die Ski kommen beim Zeichnen darunter und folgen dem Hang
STEHT = [".mmm...", ".hha...", ".jjj...", ".jjj...", ".bbb..."]
ZIEHT = [".mmm...", ".hha...", ".jjjg..", ".jjj...", ".bbb..."]
WACKELT = [["mmm....", "hha....", ".jjjg..", ".jjj...", ".bbb..."],          # Rücklage
           ["..mmm..", "..hha..", ".jjjg..", ".jjj...", ".bbb..."]]          # Vorlage
KIPPT = [["g...g..", "mmm....", "hha....", ".jjj...", "..bbb.."],             # Bügel weg, Arme hoch
         ["g......", "mmm.g..", "hha....", ".jjj...", "..bbb.."]]
KNIET = [".......", ".mmm...", ".hha...", ".jjj...", ".jbbb.."]
JUBELT = [["gmmmg..", ".hha...", ".jjj...", ".jjj...", ".bbb..."],            # geschafft: Arme hoch
          [".mmm...", "ghhag..", ".jjj...", ".jjj...", ".bbb..."]]
# auf dem Hosenboden (rutscht rückwärts nach links), Ski in der Luft, die Arme rudern; s Ski
SITZT = [[".mmm....", ".hha...s", ".jjjg.s.", ".jjbbs.."],
         ["gmmm....", ".hha...s", ".jjj..s.", ".jjbbs.."]]


def hang_y(x):
    """Oberkante des Hangs: links das Tal, dann in fünf Stufen hinauf, rechts die Kuppe."""
    return 14 - max(0, min(5, (x - X_HANG) // STUFE + 1))


def seil_y(x):
    return hang_y(x) - SEIL_UEBER


def klemme_x(nummer, f):
    """Spalte der Klemme von Bügel nummer im Bild f; bei f = nummer·TAKT hängt er vor dem Fahrer."""
    return X_EIN + 5 + (f - nummer * TAKT) // 2


def buegel_frei(bild, x, laenge=1):
    """Leerer Bügel: kurze Stange unter dem Seil, unten der Querbügel."""
    y = seil_y(x)
    bild.rechteck(x, y + 1, 1, laenge, BUEGEL)
    bild.rechteck(x - 1, y + 1 + laenge, 3, 1, BUEGEL)


def stange(bild, x0, xk):
    """Gespannte Stange von der Hand des Fahrers (linke Spalte x0) hinauf zur Klemme in Spalte xk."""
    bild.linie(x0 + 5, hang_y(x0 + 3) - 5, xk, seil_y(xk), BUEGEL)


def fahrer(bild, x0, zeilen, farben):
    """Stehender Fahrer: der Körper steht auf der Stufe unter seiner vorderen Spalte, die Ski folgen
    dem Hang, das hintere Bein reicht bis zum Ski hinunter."""
    s = hang_y(x0 + 3)
    bild.figur(x0, s - 6, zeilen, farben)
    for dx in range(7):
        y = hang_y(x0 + dx) - 1
        if 1 <= dx <= 3:
            bild.rechteck(x0 + dx, s - 1, 1, y - (s - 1), farben["b"])
        bild.setze(x0 + dx, y, SKI)


def sitzer(bild, x0, zeilen, farben):
    bild.figur(x0, hang_y(x0 + 1) - len(zeilen), zeilen, farben)


def fall_x():
    """Hier verliert der Rote den Bügel."""
    return X_EIN + (T_FAELLT - SPANNT) // 2


def rutsch_x(r):
    """Spalte des Gestürzten r Bilder nach dem Losrutschen: wird schneller, läuft im Tal aus."""
    if r < 10:
        weg = 0.06 * r * r
    elif r < 20:
        weg = 6 + 1.2 * (r - 10)
    else:
        k = min(7, r - 20)
        weg = 18 + 1.2 * k - 0.6 * k * k / 7
    return round(fall_x() - weg * (fall_x() - X_EIN) / 22.2)


def grund():
    """Himmel mit Sonne, schlanke Tannen, Hang, Seil, Talstation und Stütze."""
    bild = Bild(HIMMEL)
    bild.rechteck(9, 1, 4, 2, SONNE)                                 # Wintersonne
    bild.rechteck(10, 0, 2, 4, SONNE)
    for x in TANNEN:                                                 # Tannen hinter der Spur
        fuss = hang_y(x)
        for k, zeile in enumerate(TANNE_FORM):
            bild.figur(x - 1, fuss - len(TANNE_FORM) + k, [zeile], TANNE_FARBEN)
    for x in range(B):                                               # Hang und Seil
        y0 = hang_y(x)
        bild.setze(x, y0, KANTE)
        for y in range(y0 + 1, 16):
            bild.setze(x, y, HANG)
        if x >= X_TAL:
            bild.setze(x, y0 - SEIL_UEBER, STAHL)
    for x in STUETZEN + [X_TAL]:                                     # Stütze und Talstation: schlanke Masten
        bild.rechteck(x, seil_y(x), 1, SEIL_UEBER, STAHL)
    bild.rechteck(X_TAL - 2, seil_y(X_TAL), 5, 1, SCHEIBE)           # Umlenkscheibe
    return bild


def der_rote(bild, u):
    """Der Rote im Bild u der Runde: erster Versuch mit Sturz, zweiter Versuch, oben davon, kommt wieder."""
    farben = {"m": ROTER[0], "h": HAUT, "a": AUGE, "j": ROTER[1], "g": ROTER[1], "b": ROTER[2], "s": SKI}
    if u < T_WACKELT:                                                # greift und wird gezogen
        fahrer(bild, X_EIN + max(0, u - SPANNT) // 2, ZIEHT, farben)
    elif u < T_FAELLT:                                               # kommt ins Wackeln
        fahrer(bild, X_EIN + (u - SPANNT) // 2, WACKELT[(u // 3) % 2], farben)
    elif u < T_PLUMPST:                                              # verliert den Bügel
        fahrer(bild, fall_x(), KIPPT[(u // 2) % 2], farben)
    elif u < T_RUTSCHT:                                              # plumpst in den Schnee
        x0 = fall_x()
        sitzer(bild, x0, SITZT[1], farben)
        for dx, dy in ((-1, 1), (0, 2 + u % 2), (5, 1), (6 + u % 2, 2)):
            bild.setze(x0 + dx, hang_y(x0 + 1) - dy, WEISS)
    elif u < T_SITZT:                                                # rutscht zurück ins Tal
        r = u - T_RUTSCHT
        x0 = rutsch_x(r)
        sitzer(bild, x0, SITZT[(u // 2) % 2], farben)
        if 3 < r < 24:                                               # Schnee stiebt hinter dem Rücken
            for k in range(2):
                bild.setze(x0 - 1 - k - (u % 2), hang_y(x0 - 1) - 1 - (k + u) % 2, WEISS)
    elif u < T_KNIET:                                                # sitzt benommen: ein Sternchen kreist
        sitzer(bild, X_EIN, SITZT[0], farben)
        dx, dy = [(0, 5), (2, 6), (4, 5), (2, 6)][(u // 2) % 4]
        bild.setze(X_EIN + dx, hang_y(X_EIN) - dy, GELB)
    elif u < T_STEHT:
        fahrer(bild, X_EIN, KNIET, farben)
    elif u < ZWEITER - 3:
        fahrer(bild, X_EIN, STEHT, farben)
    elif u < ZWEITER + T_LOS:                                        # zweiter Versuch: hinauf
        fahrer(bild, X_EIN + max(0, u - ZWEITER - SPANNT) // 2, ZIEHT, farben)
    elif u < RUNDE - ANLAUF:                                         # oben: lässt los, jubelt und fährt davon
        r = u - ZWEITER - T_LOS
        fahrer(bild, X_LOS + round(0.5 * r + 0.03 * r * r), JUBELT[(u // 3) % 2], farben)
    else:                                                            # kommt von links wieder heran
        p = (RUNDE - u) / ANLAUF
        fahrer(bild, X_EIN - round(11 * p * p), ZIEHT if u >= RUNDE - 3 else STEHT, farben)


def bilder():
    liste = []
    for f in range(RUNDE):
        bild = grund()

        # Bügel am Seil: frei oder von einem Fahrer gehalten
        for nummer in range(-4, 9):
            u = f - nummer * TAKT
            xk = klemme_x(nummer, f)
            if not X_TAL <= xk < B:
                continue
            platz = nummer % 5
            ende = T_FAELLT if platz == 0 else T_LOS if platz in (2, 3, 4) else -1
            if 0 <= u < ende:                                        # gehalten: Stange zur Hand
                stange(bild, max(X_EIN, xk - GRIFF), xk)
            elif 0 < ende <= u < ende + 4:                           # eben losgelassen: schnellt hoch
                buegel_frei(bild, xk, 3 - (u - ende) // 2)
            elif ende > 0 and -2 <= u < 0:                           # der Fahrer zieht ihn herunter
                buegel_frei(bild, xk, 2)
            else:
                buegel_frei(bild, xk)

        der_rote(bild, f)
        for muetze, jacke, hose, platz in FAHRER:                    # die anderen
            farben = {"m": muetze, "h": HAUT, "a": AUGE, "j": jacke, "g": jacke, "b": hose, "s": SKI}
            u = (f - platz * TAKT + ANLAUF) % RUNDE - ANLAUF
            if u < 0:                                                # gleitet von links heran
                p = -u / ANLAUF
                fahrer(bild, X_EIN - round(11 * p * p), ZIEHT if u >= -3 else STEHT, farben)
            elif u < T_LOS:                                          # greift und wird gezogen
                fahrer(bild, X_EIN + max(0, u - SPANNT) // 2, ZIEHT, farben)
            else:                                                    # oben: lässt los und fährt davon
                r = u - T_LOS
                x0 = X_LOS + round(0.5 * r + 0.03 * r * r)
                if x0 < B:
                    fahrer(bild, x0, STEHT, farben)
        liste.append(bild)
    return liste
