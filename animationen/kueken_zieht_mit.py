"""In der Silvesternacht zieht der Bär am Seil der großen Glocke, doch sie rührt sich nicht, und auch als der Hase und die Maus mitziehen, hängt sie still da. Da kommt das winzige Küken und zieht die Maus am Schwanz, und auf einmal schwingt die Glocke weit hin und her und läutet, und am Himmel platzt das Feuerwerk."""
import functools
import math

from szene import szene
from _form import strich
from _gesellen import BAER, BAERF, TRAURIG, baer as jubelbaer
from _krimskrams import wegpunkt
from _neubau import DUNKEL, SCHATTEN, SCHNEE, WEISS
from _raffen import gerafft
from _schatulle import sparblende
from _stell import zu

NAME = "kueken_zieht_mit"
TITEL = "Das Küken zieht mit"
MODELL = "Opus 5.6"

HIMMEL = (14, 24, 92)
GOLD, GLANZ, GOLD_D = (255, 200, 50), (255, 246, 190), (226, 140, 30)
BALKEN, SEIL, TROPFEN, KLANG = (170, 104, 60), (240, 214, 160), (150, 220, 255), (255, 240, 130)
HASE = ["....w.w...", "....p.p...", "....p.p...", "...wwwww..", "...wwkwww.", "...wwwwwp.", "..wwwwww..", ".wwwwwwww.", "wwwwwww...", ".www.www.."]
HF = {"w": (246, 246, 255), "p": (255, 140, 176), "k": DUNKEL, "d": (130, 120, 170)}
MAUS = ["...bb....", "..baabb..", "..baabkb.", "...bbbbbn", "a.bbbbb..", ".a.b..b.."]
MF = {"a": (255, 130, 170), "b": (184, 190, 222), "k": DUNKEL, "n": (255, 80, 130), "d": (100, 90, 150)}
KUEKEN = [".yyy.", ".yyky", ".yyyo", "yyyy.", ".o.o."]
KF = {"y": (255, 226, 50), "k": DUNKEL, "o": (255, 130, 30), "d": (190, 140, 20)}
STERNE = [(26, 0), (41, 1), (48, 1), (6, -7), (20, -11), (33, -6), (46, -12), (59, -8), (12, -15), (52, -4)]
PROFIL = (1.6, 3.2, 3.6, 3.8, 4, 4, 4.2, 5, 6.2, 6.6)  # halbe Breite der Glocke je Zeile
GX, GY = 11, 2                                           # hier hängt sie
HIMMELSBLUMEN = ((32, -10, 7, (255, 80, 130), (255, 220, 230)), (12, -9, 6, (80, 200, 255), (220, 246, 255)), (52, -10, 6, (110, 240, 130), (230, 255, 220)))
MUEDER = TRAURIG[:7] + ["..bppdppb..", "bbbbdpdbbbb"] + TRAURIG[9:]     # die Mundwinkel hängen herunter
BAER_X, HASE_X, MAUS_X, KUEKEN_X = 28, 39, 48, 56
BAER_DA, ZIEHT1, HASE_K, HASE_DA, ZIEHT2, MAUS_K, MAUS_DA, ZIEHT3 = 16, 20, 42, 56, 58, 80, 94, 96
MUEDE, KUEKEN_K, KUEKEN_DA, ZIEHT4, LAEUTET, JUBELN = 123, 137, 164, 172, 184, 198
HOCH, OBEN, RUNTER, UNTEN, ENDE = 226, 238, 272, 284, 312


def metall(u, v):
    """Farbe der hängenden Glocke an der Stelle (u, v), v = Zeilen unter dem Balken; None = daneben."""
    k = math.floor(v + 0.5)
    if not 0 <= k < len(PROFIL) or abs(u) > PROFIL[k]:
        return None
    return GOLD_D if k >= 9 or u > PROFIL[k] - 1.8 else GLANZ if 1.6 < v < 7 and -2.9 < u < -1.1 else GOLD


@functools.lru_cache(maxsize=None)
def pose(w):
    """Alle Bildpunkte der um den Winkel w ausgeschwungenen Glocke; je Bildpunkt entscheidet die Mehrheit von 25 Proben."""
    c, s = math.cos(w), math.sin(w)
    punkte = []
    for y in range(-2, 13):
        for x in range(-12, 13):
            n = {}
            for a in range(5):
                for d in range(5):
                    px, py = x + a / 5 - 0.4, y + d / 5 - 0.4
                    f = metall(px * c - py * s, px * s + py * c)
                    n[f] = n.get(f, 0) + 1
            if n.get(None, 0) < 13:
                n.pop(None, None)
                punkte.append((x, y, max(n, key=n.get)))
    return punkte


def glocke(b, w, sy):
    """Große goldene Glocke, 13 breit und 10 hoch, um den Winkel w ausgeschwungen; liefert den Ort des Klöppels."""
    kw = w * 1.1
    kx, ky = GX + 10 * math.sin(kw), GY + sy + 10 * math.cos(kw)
    b.rechteck(round(kx) - 1, round(ky), 3, 1, (255, 110, 40))
    for x, y, f in pose(w):
        b.setze(GX + x, GY + sy + y, f)
    return kx, ky


def geneigt(b, x, y, zeilen, farben, neigt, links=True):
    """Figur mit der Mitte x und der untersten Zeile y, oben um neigt Spalten nach rechts gelehnt."""
    n, breit = len(zeilen), max(map(len, zeilen))
    x0 = round(x - breit / 2)
    for k, z in enumerate(zeilen):
        z = z.ljust(breit, ".")
        b.figur(x0 + round(neigt * (n - 1 - k) / (n - 1)), round(y) - n + 1 + k, [z[::-1] if links else z], farben)


def baer(b, x, y, f, neigt=0, links=True, geht=False, augen="auf", seil=False, muede=False):
    """Der Bär von vorn, sein Blick geht zur Seite; seil = er hält es mit beiden Tatzen, muede = er lässt den Kopf hängen."""
    z = list(MUEDER if muede else BAER)
    if not muede:
        z[3] = ".bddbbbddb." if augen == "zu" or zu(f, 50, 24) else ".bkwbbbkwb." if links else ".bwkbbbwkb."
    if geht and (f // 3) % 2:
        z[-1] = "..bbb.bbb.."
    geneigt(b, x + 0.5, y, z, BAERF, neigt, False)
    if seil:
        b.rechteck(round(x) - 7 + round(neigt / 2), y - 4, 4, 2, (226, 150, 84))


def hase(b, x, y, f, neigt=0, links=True, geht=False, augen="auf", arme=False):
    z = list(HASE)
    if augen == "zu" or augen == "froh" and (f // 9) % 2 or augen == "auf" and zu(f, 52, 40):
        z[4] = "...wddwww."
    if geht and (f // 3) % 2:
        z[-1] = "..wwwww..."
    neigt = min(2, neigt)                                # sonst zerreißt es ihm die Ohren
    geneigt(b, x, y, z, HF, neigt, links)
    if arme:                                             # er hält den Bären am Rücken
        b.rechteck(round(x) - 7 + round(neigt / 2), y - 3, 5, 1, HF["w"])


def maus(b, x, y, f, neigt=0, links=True, geht=False, augen="auf"):
    z = list(MAUS)
    if augen == "zu" or augen == "froh" and (f // 9) % 2 or augen == "auf" and zu(f, 46, 12):
        z[2] = "..baabdb."
    if geht and (f // 3) % 2:
        z[5] = ".a..bb..."
    geneigt(b, x, y, z, MF, neigt, links)


def kueken(b, x, y, f, links=True, augen="auf", fluegel=False):
    z = list(KUEKEN)
    if augen == "zu" or augen == "froh" and (f // 9) % 2:
        z[1] = ".yydy"
    geneigt(b, x, y, z, KF, 0, links)
    if fluegel:
        s = 1 if links else -1
        b.setze(round(x) + 2 * s, y - 3, KF["y"])
        b.setze(round(x) + 3 * s, y - 4, KF["y"])


def note(b, x, y, farbe):
    b.figur(round(x), round(y), [".nn", ".n.", "nn.", "nn."], {"n": farbe})


def bluemchen(b, x, y, u, farbe):
    """Kleine Feuerwerksblume, höchstens 7 breit: acht Strahlen wachsen und lösen sich von innen her auf."""
    if 0 <= u < 22:
        r, leer = min(3, 1 + u // 3), max(0, (u - 13) // 3)
        for k in range(8):
            c, d = ((1, 0), (1, 1), (0, 1), (-1, 1), (-1, 0), (-1, -1), (0, -1), (1, -1))[k]
            for q in range(leer, r + 1 - (k % 2)):
                b.setze(x + q * c, y + q * d, farbe if q < 3 - k % 2 else WEISS)


def feuerblume(b, x, y, u, r, innen, aussen):
    """Große Feuerwerksblume mit acht geraden Strahlen und hellen Spitzen; wächst, steht und löst sich von innen her auf."""
    if 0 <= u < 34:
        rad, leer = r * min(1, (u + 2) / 9), max(0, (u - 20) / 14 * r)
        for k in range(8):
            c, d = math.cos(k * math.pi / 4), math.sin(k * math.pi / 4)
            for q in range(math.ceil(leer), round(rad) + 1):
                b.setze(x + q * c, y + q * d, innen if q < rad - 2 else aussen)


def ruck(f, t0, t1, takt=9):
    """Sie ziehen im Takt: 0 bis 2 Spalten nach hinten gelehnt."""
    if not t0 <= f < t1:
        return 0
    return (0, 1, 2, 2, 2, 2, 2, 1, 0)[(f - t0) % takt]


def schweiss(b, x, y, f):
    """Zwei Tropfen spritzen vom Kopf weg."""
    u = f % 9
    if 2 <= u < 8:
        b.rechteck(x + 2 + u // 4, y - u // 3, 1, 2, TROPFEN)
        b.rechteck(x + 4 + u // 4, y + 2 - u // 3, 1, 2, TROPFEN)


def extra(bild, f, leer):
    s = round(wegpunkt(f, ((HOCH, 0), (OBEN, 18), (RUNTER, 18), (UNTEN, 0))))
    for e, v in ((leer, 0), (bild, s)):
        e.rechteck(0, 0, 64, 16, HIMMEL)
        for x, y in STERNE:
            e.setze(x, y + v, (196, 206, 255))
        e.rechteck(0, 14 + v, 64, 1, SCHNEE)
        e.rechteck(0, 15 + v, 64, 1, SCHATTEN)
    b = bild
    y0 = 13 + s
    # Feuerwerk
    for k, (x, y, r, innen, aussen) in enumerate(HIMMELSBLUMEN):
        feuerblume(b, x, y + s, f - OBEN + 6 - 7 * k, r, innen, aussen)
    for t, x, c in ((LAEUTET + 17, 60, (255, 90, 140)), (UNTEN - 8, 53, (90, 210, 255)), (UNTEN + 4, 60, (255, 190, 60))):
        bluemchen(b, x, 3 + s, f - t, c)
    # die Glocke am Balken
    zieht = (ZIEHT1 <= f < HASE_K - 6) or (ZIEHT2 <= f < MAUS_K - 4) or (ZIEHT3 <= f < MUEDE)
    w = 0
    if f >= LAEUTET:
        u = f - LAEUTET
        w = (0, 0.2, 0.3, 0.3, 0.2, 0, -0.2, -0.3, -0.3, -0.2)[u // 2 % 10]
    kx, ky = glocke(b, w, s)
    if abs(w) == 0.3:                                    # bei jedem Schlag ein Schallbogen
        x, d = (22, -1) if w > 0 else (0, 1)
        b.rechteck(x, 5 + s, 1, 3, KLANG)
        b.setze(x + d, 4 + s, KLANG)
        b.setze(x + d, 8 + s, KLANG)
    b.rechteck(0, s, 23, 2, BALKEN)
    b.rechteck(GX - 1, 2 + s, 3, 1, GOLD_D)
    # wer zieht
    ende = JUBELN
    n = ruck(f, ZIEHT1, HASE_K - 6) or ruck(f, ZIEHT2, MAUS_K - 4) or ruck(f, ZIEHT3, MUEDE)
    if ZIEHT4 <= f < LAEUTET:
        n = (0, 1, 2, 2, 2, 2, 2, 2, 2, 2, 3, 3, 3, 3)[f - ZIEHT4]
    if LAEUTET <= f < ende:                              # auf einmal gibt es nach: noch ziehen alle, und schon schwingt sie
        n = 3 if f < JUBELN - 4 else 1
    if MUEDE <= f < KUEKEN_K + 8:                        # erschöpft hängen sie die Köpfe
        n = -1
    muede = MUEDE <= f < KUEKEN_K + 8
    schaut = KUEKEN_K + 8 <= f < KUEKEN_DA + 2
    froh = f >= JUBELN
    fest = BAER_DA <= f < JUBELN - 4 and not muede and not schaut
    augen = "froh" if froh else "zu" if n >= 2 and w == 0 or muede else "auf"

    def hop(k):
        return (0, 1, 2, 2, 1, 0)[(f + k) // 2 % 6] if froh else 0
    bx = wegpunkt(f, ((8, 58), (BAER_DA, BAER_X), (JUBELN - 4, BAER_X), (ende, BAER_X + 4)))
    if froh:                                             # Töne steigen neben der Glocke auf
        u = f - ende
        note(b, 22 + u // 4 % 2, y0 - 4 - u % 10, ((255, 226, 90), (130, 230, 255), (255, 130, 190))[u // 10 % 3])
    # das Seil
    if fest:
        px, py = bx - 7 + round(n / 2), y0 - 4
        strich(b, [(kx + 1, ky + 1), (px, py)], SEIL)
    else:
        strich(b, [(kx, ky + 1), (kx + 2, y0), (kx + 4, y0), (kx + 5, y0 - 1), (kx + 6, y0 - 1), (kx + 7, y0), (kx + 9, y0)], SEIL)
    if froh:
        jubelbaer(b, bx, y0 - hop(0), f, augen="froh", lacht=True, hoch=True)
    else:
        baer(b, bx, y0, f, 0 if muede else n, not schaut, f < BAER_DA, augen, fest, muede)
    if f >= HASE_K:
        hx = wegpunkt(f, ((HASE_K, 70), (HASE_DA, HASE_X), (JUBELN - 4, HASE_X), (ende, HASE_X + 5)))
        hase(b, hx, y0 - hop(4) - (abs(math.sin(f * 0.55)) * 2 if f < HASE_DA else 0), f, n, not schaut, f < HASE_DA, augen, fest and f >= HASE_DA)
    if f >= MAUS_K:
        mx = wegpunkt(f, ((MAUS_K, 70), (MAUS_DA, MAUS_X), (JUBELN - 4, MAUS_X), (ende, MAUS_X + 5)))
        maus(b, mx, y0 - min(1, hop(8)), f, min(1, n), not schaut, f < MAUS_DA, augen)
    if f >= KUEKEN_K:
        qx = wegpunkt(f, ((KUEKEN_K, 67), (KUEKEN_DA, KUEKEN_X + 1), (ZIEHT4, KUEKEN_X + 1), (ZIEHT4 + 3, KUEKEN_X + 2), (JUBELN - 4, KUEKEN_X + 3), (ende, KUEKEN_X + 4)))
        h = (0, 1, 2, 1)[(f // 2) % 4] if f < KUEKEN_DA else min(1, hop(3))
        if KUEKEN_DA + 2 <= f < JUBELN - 4:                     # es zieht die Maus am Schwanz
            strich(b, [(MAUS_X + 3, y0 - 1), (round(qx) - 3, y0 - 2)], MF["a"])
        kueken(b, qx, y0 - h, f, True, "zu" if ZIEHT4 + 2 <= f < LAEUTET else augen if froh else "auf", froh and (f // 3) % 2)
    if zieht and n >= 2:
        schweiss(b, round(bx) + 3, y0 - 11, f - (ZIEHT1 if f < HASE_K else ZIEHT2 if f < MAUS_K else ZIEHT3))


bilder = gerafft(sparblende(szene("kammer", [], [], ende=ENDE, extra=extra)), 196)
