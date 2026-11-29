"""Po-Rutscher: An einem sonnigen Wintertag sausen drei Kinder nacheinander auf bunten Plastiktellern
den schrägen Hang hinab. Sie drehen sich dabei immer schneller um sich selbst (mal sieht man das
Gesicht, mal den Rücken), hinter dem Teller stiebt eine Schneefahne. Das erste Kind rollt unten aus
und winkt – da kracht das zweite hinein, beide kugeln durcheinander, die erste Mütze fliegt. Dann
rast das dritte in das Knäuel: Wumms, Schnee spritzt, zwei Mützen fliegen in hohem Bogen, und alle
drei liegen als Haufen aus Armen, Beinen und Tellern im Schnee, strampeln und lachen. Einer nach dem
anderen rappelt sich auf, klemmt den Teller unter den Arm, hebt im Vorbeigehen seine Mütze auf und
stapft nach rechts davon. Am Ende ist der Hang leer wie am Anfang – 255 Bilder.

3–40     Kind 1 (rote Mütze, gelber Teller) saust hinab, dreht sich, rollt aus, winkt
40–76    Kind 2 (gelbe Mütze, türkiser Teller) saust hinab und kracht in Kind 1, Mütze 1 fliegt
84–120   Kind 3 (lila Mütze, pinker Teller) rast ins Knäuel, Mützen 2 und 3 fliegen
120–168  Knäuel: Beine strampeln, Arme rudern, alle lachen
168–242  sie stehen nacheinander auf, holen ihre Mützen und gehen nach rechts aus dem Bild

Anders als rodeln.py, nachtrodeln.py und bobfahren.py: heller Tag mit Sonne, runde Plastikteller
statt Schlitten, die Kinder drehen sich, und statt zu bremsen landen sie alle auf einem Haufen.

Sparsam gezeichnet (29.11.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum fällt der Hang in Stufen von vier Spalten, Himmel und
Schnee sind einfarbig, nur zwei Tannen (Kopien), kein Schneefall; die Schneefahne hat vier Flocken.
"""
import math

from basis import B, HAUT, HELLBRAUN, WEISS, Bild, dimmen

NAME = "po_rutscher"
TITEL = "Po-Rutscher-Knäuel"
MODELL = "Opus 5.5 hoch"

RUNDE = 255

# ── Farben ─────────────────────────────────────────────────────────
HIMMEL = (20, 46, 110)                         # Tageshimmel, gedämpft (große Fläche)
SONNE = (255, 215, 90)
KANTE = (215, 225, 250)                        # Oberkante des Hangs
HANG = (105, 115, 160)                         # Schnee darunter, gedämpft
TANNE = (0, 85, 30)
STAMM = HELLBRAUN
MUND = (170, 0, 30)
AUGE = (40, 20, 10)
HAAR = HELLBRAUN
FLOCKE = WEISS

# Kinder: Mütze (Schneehose in derselben Farbe, damit die Beine vor dem Himmel zu sehen sind), Jacke, Teller
KINDER = [((255, 0, 0), (0, 80, 255), (255, 210, 0)),
          ((255, 200, 0), (230, 0, 150), (0, 230, 200)),
          ((170, 0, 255), (0, 200, 40), (255, 60, 140))]
START = [3, 40, 84]                            # Abfahrt der drei Kinder
ABFAHRT = 34                                   # so lange dauert der Weg über den Hang
X_START, X_FUSS = -7, 38                       # vom linken Rand bis zum Fuß des Hangs
X_HALT = 48                                    # hier bleibt Kind 1 stehen
HAUFEN_X = 43                                  # linke Kante des Knäuels
AUFSTEHEN = [192, 178, 168]                    # wann Kind 1, 2, 3 aufsteht
AUF_X = [44, 46, 49]                           # und wo es dann steht
MUETZE_ZIEL = [61, 58, 54]                     # wo die Mützen landen
GEHEN = 0.4                                    # Schritttempo nach dem Aufstehen

# ── Figuren ────────────────────────────────────────────────────────
# auf dem Teller, 6 breit: m Mütze, h Haut, a Auge, j Jacke, b Hose, t Teller
RECHTS = [".mmm..", ".hha..", "jjjj..", ".jjbbb", "tttttt"]
VORN = ["..mmm.", "..hhh.", ".jjjjj", "..bbb.", "tttttt"]
LINKS = ["..mmm.", "..ahh.", "..jjjj", "bbbjj.", "tttttt"]
HINTEN = ["..mmm.", "..mmm.", ".jjjjj", "..jjj.", "tttttt"]
DREHUNG = [RECHTS, VORN, LINKS, HINTEN]
WINKEN = [["j.mmm.j", "j.hhh.j", ".jjjjj.", "..bbb..", ".tttttt"],
          [".jmmmj.", "..hhh..", ".jjjjj.", "..bbb..", ".tttttt"]]

# Knäuel aus zwei Kindern (12 breit, 6 hoch): 1/2 Jacken, h Haut, o Mund (lacht), p/q Hosen,
# x/y Teller; Kind 2 liegt quer auf Kind 1 und strampelt, Kind 1 rudert mit dem Arm
KNAEUEL2 = [["......q..q..", ".......qq...", ".hh.22222..1", "1ho2222hh11.", ".1111111ho..", "pp.xxxx.yyyy"],
            [".....q....q.", "......q..q..", "1hh.22222...", ".ho2222hh111", ".1111111ho..", ".ppxxxx.yyyy"]]
# Knäuel aus dreien (13 breit, 8 hoch), 3/r/z = drittes Kind: liegt kopfüber obenauf, Beine in der Luft
KNAEUEL3 = [["...r......q..", "....r....q...", "3...r333.q..1", ".3.33hh33q2.1", "..hh3ho322211", "..ho22221hh..",
             "pp..yyy11ho..", "xxxx...zzzz.."],
            ["..r........q.", "...r.....q...", "....r333q...1", "33.33hh3322.1", "..hh3hh32221.", "..hh22221ho..",
             ".pp.yyy11hhpp", "xxxx...zzzz.."]]
# zu Fuß nach rechts, Teller unter dem Arm (4 breit)
LAUFEN = [[".mmm", ".hha", "tjjj", "tjjj", ".b.b"], [".mmm", ".hha", "tjjj", "tjjj", "..bb"]]


def hang_y(x):
    """Oberkante des Hangs: oben links eine Kuppe, dann alle vier Spalten eine Stufe tiefer, unten eben."""
    if x <= 2:
        return 4
    if x >= 38:
        return 13
    return 4 + (x - 2) // 4


def tanne(bild, x, hoehe):
    fuss = hang_y(x)
    for k in range(hoehe - 1):
        halb = min(2, (k + 1) // 3)
        bild.rechteck(x - halb, fuss - hoehe + k, 2 * halb + 1, 1, TANNE)
    bild.setze(x, fuss - 1, STAMM)
    bild.setze(x, fuss - hoehe, KANTE)


def hintergrund(bild):
    bild.kreis(56, 3, 1.6, SONNE)
    tanne(bild, 23, 8)                                               # zwei Tannen am Hang (hinter der Bahn)
    tanne(bild, 29, 9)
    for x in range(B):
        y0 = hang_y(x)
        bild.setze(x, y0, KANTE)
        for y in range(y0 + 1, 16):
            bild.setze(x, y, HANG)


def farben_von(i, muetze=True):
    m, j, t = KINDER[i]
    return {"m": m if muetze else HAAR, "h": HAUT, "a": AUGE, "j": j, "b": m, "t": t, "o": MUND}


def setze_figur(bild, x0, zeilen, farben, boden=None):
    """Figur mit der untersten Zeile auf dem Hang (unter ihrer Mitte) bzw. auf `boden`."""
    if boden is None:
        boden = hang_y(x0 + len(zeilen[0]) // 2)
    bild.figur(x0, boden - len(zeilen), zeilen, farben)


def fahrt_x(t):
    """Position auf dem Hang t Bilder nach der Abfahrt (immer schneller), danach Tempo am Fuß."""
    if t <= ABFAHRT:
        return X_START + (X_FUSS - X_START) * (t / ABFAHRT) ** 1.6
    return X_FUSS + 1.6 * (X_FUSS - X_START) / ABFAHRT * (t - ABFAHRT)


def kind1_x(t):
    """Kind 1 rollt am Fuß des Hangs aus und bleibt bei X_HALT stehen."""
    if t <= ABFAHRT:
        return fahrt_x(t)
    v = 1.6 * (X_FUSS - X_START) / ABFAHRT
    dauer = 2 * (X_HALT - X_FUSS) / v
    s = min(t - ABFAHRT, dauer)
    return X_FUSS + v * s - v / (2 * dauer) * s * s


def drehung(x):
    """Wie weit sich das Kind gedreht hat (wächst mit dem Weg, oben noch keine Drehung)."""
    w = max(0.0, x - 4)
    return DREHUNG[int(w * w / 60) % 4]


def schneefahne(bild, x, f, staerke=1.0):
    """Vier Flocken hinter dem Teller, die aufsteigen und verblassen."""
    for k in range(4):
        sx = round(x) - 1 - k * 2 - (f % 2)
        sy = hang_y(sx) - 1 - (k + 1) // 2 - ((f + k) % 2) * (k > 1)
        bild.setze(sx, sy, dimmen(FLOCKE, staerke * (1 - k * 0.15)))


def wumms(bild, cx, cy, t, weit=1.0):
    """Schnee spritzt beim Aufprall nach allen Seiten (8 Bilder)."""
    if 0 <= t < 8:
        for k in range(6):
            w = math.pi * (0.15 + 0.7 * k / 5)
            r = (1.5 + t * 0.9) * weit
            bild.setze(cx + math.cos(w) * r * 1.4, cy - math.sin(w) * r + t * t * 0.06,
                       dimmen(WEISS, 1 - t / 16))


def flug(t, x0, y0, x1, y1, dauer, hoehe):
    """Wurfbahn von (x0, y0) nach (x1, y1) in `dauer` Bildern, Scheitel `hoehe` über dem Start."""
    s = min(1.0, t / dauer)
    return x0 + (x1 - x0) * s, y0 + (y1 - y0) * s - hoehe * 4 * s * (1 - s)


def bilder():
    s1, s2, s3 = START
    t_crash2 = s2 + next(t for t in range(200) if fahrt_x(t) + 5 >= X_HALT)
    t_crash3 = s3 + next(t for t in range(200) if fahrt_x(t) + 6 >= HAUFEN_X)
    liste = []
    for f in range(RUNDE):
        bild = Bild(HIMMEL)
        hintergrund(bild)
        stehen = [f >= a for a in AUFSTEHEN]

        # Mützen: fliegen beim Aufprall weg, liegen im Schnee, bis ihr Kind vorbeikommt
        muetze_auf = [f < t_crash2, f < t_crash3, f < t_crash3]
        flug_start = [t_crash2, t_crash3, t_crash3]
        flug_von = [(50, 7), (46, 7), (44, 7)]
        hoehen = [6, 7, 5]
        geh_x = [None, None, None]
        for i in range(3):
            if stehen[i]:
                geh_x[i] = AUF_X[i] + (f - AUFSTEHEN[i]) * GEHEN
        for i in range(3):
            if muetze_auf[i]:
                continue
            if geh_x[i] is not None and geh_x[i] + 1 >= MUETZE_ZIEL[i]:
                continue                                             # aufgehoben
            mx, my = flug(f - flug_start[i], *flug_von[i], MUETZE_ZIEL[i], 12, 10, hoehen[i])
            bild.rechteck(round(mx), round(my), 3, 1, KINDER[i][0])

        # das Knäuel (solange noch mindestens zwei darin liegen)
        im_haufen = [not s for s in stehen]
        wackeln = (f // 3) % 2
        if t_crash3 <= f and sum(im_haufen) >= 2:
            farben = {"1": KINDER[0][1], "2": KINDER[1][1], "3": KINDER[2][1], "h": HAUT,
                      "p": KINDER[0][0], "q": KINDER[1][0], "r": KINDER[2][0],
                      "o": MUND if (f // 4) % 2 else HAUT, "x": KINDER[0][2], "y": KINDER[1][2],
                      "z": KINDER[2][2]}
            if im_haufen[2]:
                setze_figur(bild, HAUFEN_X, KNAEUEL3[wackeln], farben, boden=13)
            else:
                setze_figur(bild, HAUFEN_X + 1, KNAEUEL2[wackeln], farben, boden=13)
            wumms(bild, HAUFEN_X + 1, 9, f - t_crash3, 1.3)
        elif t_crash2 <= f < t_crash3:
            farben = {"1": KINDER[0][1], "2": KINDER[1][1], "h": HAUT, "p": KINDER[0][0], "q": KINDER[1][0],
                      "o": MUND if (f // 4) % 2 else HAUT, "x": KINDER[0][2], "y": KINDER[1][2]}
            setze_figur(bild, HAUFEN_X + 1, KNAEUEL2[wackeln], farben, boden=13)
            wumms(bild, X_HALT, 10, f - t_crash2)
        elif t_crash3 <= f and sum(im_haufen) == 1:                  # nur noch eins liegt: steht gleich auf
            i = im_haufen.index(True)
            setze_figur(bild, AUF_X[i] - 1, VORN, farben_von(i, False), boden=13)

        # Kind 1 vor dem ersten Aufprall
        t = f - s1
        if 0 <= t and f < t_crash2:
            x = kind1_x(t)
            if t < ABFAHRT + 10:
                setze_figur(bild, round(x), drehung(x), farben_von(0))
                schneefahne(bild, x, f, 1.0 if t < ABFAHRT + 4 else 0.5)
            else:
                setze_figur(bild, X_HALT - 1, WINKEN[(f // 4) % 2], farben_von(0))
        # Kind 2 und 3 auf dem Weg hinab
        for i, ende in ((1, t_crash2), (2, t_crash3)):
            t = f - START[i]
            if 0 <= t and f < ende:
                x = fahrt_x(t)
                setze_figur(bild, round(x), drehung(x), farben_von(i))
                schneefahne(bild, x, f)

        # Aufgestandene gehen nach rechts davon
        for i in range(3):
            if geh_x[i] is None:
                continue
            x = round(geh_x[i])
            if x >= B:
                continue
            muetze = geh_x[i] + 1 >= MUETZE_ZIEL[i]
            schritt = int(geh_x[i] * 1.5) % 2
            setze_figur(bild, x, LAUFEN[schritt], farben_von(i, muetze), boden=13)
        liste.append(bild)
    return liste
