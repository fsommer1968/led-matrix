"""Draußen schneit es, und drinnen ziehen Bär und Maus abwechselnd ganz vorsichtig einen Klotz nach dem anderen aus dem hohen Turm, und der wackelt und wackelt, doch er bleibt stehen. Beim letzten halten beide die Luft an, es klappt, und der Bär macht vor Freude einen so großen Luftsprung, dass vom Plumps der ganze Turm zusammenfällt, da müssen beide lachen."""
import math

from szene import szene
from _form import mal, strich
from _gesellen import BAERF, baer
from _neubau import DUNKEL, WEISS
from _raffen import gerafft
from _schatulle import sparblende
from _stell import zimmer, zu

NAME = "wackelturm"
TITEL = "Der Wackelturm"
MODELL = "Opus 5.6"

WAND = (34, 70, 120)
ARM, PFOTE = (170, 98, 42), BAERF["p"]
MAUS = ["...aa......", "..aaaa.b...", "..aaaabbb..", "...aabbkbb.", "...bbbbbbba", "..bbbbbbb..", "a.bbbbbb...", "a.bbbbbb...", ".aabb.bb..."]
MF = {"a": (255, 130, 170), "b": (204, 208, 232), "k": DUNKEL, "d": (110, 100, 150)}
BUNT = ((240, 56, 64), (255, 206, 50), (60, 190, 90), (70, 150, 255), (255, 140, 40), (190, 100, 255))
MUSTER = ((0, 1, 3), (2, 4, 0), (1, 3, 5), (4, 2, 1), (3, 0, 4), (5, 1, 2))      # Farben je Lage, von unten nach oben
TX, BX, MX = 26, 18, 45                                  # linke Kante des Turms, Bär und Maus
# wer zieht wann welchen Klotz (Lage, Platz): erst greifen, dann herausziehen, umdrehen, hinlegen
ZUEGE = ((12, "m", 3, 2, 8), (42, "b", 3, 0, 8), (72, "m", 1, 2, 8), (106, "b", 1, 0, 18))
STILL, SPRUNG, PLUMPS, KIPPT, LACHT, ENDE = 158, 170, 183, 197, 224, 266


def klotz(b, x, y, farbe):
    """Ein Klotz, 4 breit und 2 hoch, oben links bei (x, y)."""
    b.rechteck(round(x), round(y), 4, 2, BUNT[farbe])


def phasen(zug):
    """Die Zeitpunkte eines Zuges: greift, zieht, ist heraus, dreht sich, legt ab, fertig."""
    t, _, _, _, lang = zug
    return t, t + 6, t + 6 + lang, t + 9 + lang, t + 15 + lang, t + 18 + lang


def schwankt(f):
    """Wie weit der Turm oben gerade ausschlägt."""
    for k, z in enumerate(ZUEGE):
        _, zieht, heraus, _, _, _ = phasen(z)
        u = f - zieht - 3
        if 0 <= u < 34 and f < STILL:
            weit = (1.2, 1.5, 1.8, 2.6)[k]
            dauer = 26 if k < 3 else 34
            return weit * max(0, 1 - u / dauer) ** 0.6 * math.sin(u * 2 * math.pi / 13) if u < dauer else 0
    if PLUMPS <= f < KIPPT:                              # vom Plumps schaukelt er sich auf
        u = f - PLUMPS
        return (1 + 3 * u / (KIPPT - PLUMPS)) * math.sin(u * 2 * math.pi / 9)
    return 0


# wo jeder Klotz, der noch im Turm steckt, im Haufen landet: (Lage, Platz) -> linke Kante, Schicht
HAUFEN = {(0, 0): (28, 0), (0, 1): (32, 0), (0, 2): (37, 0), (1, 1): (24, 0), (2, 0): (26, 1), (2, 1): (30, 1), (2, 2): (41, 0), (3, 1): (20, 0), (4, 0): (22, 1), (4, 1): (37, 2), (4, 2): (39, 1), (5, 0): (24, 2), (5, 1): (32, 2), (5, 2): (35, 1)}


def turm(b, f):
    gezogen = {(z[2], z[3]) for z in ZUEGE if f >= phasen(z)[1]}
    s = schwankt(f)
    if f < KIPPT:
        hoch = 1 if PLUMPS <= f < PLUMPS + 2 else 0
        for lage in range(6):
            dx = round(s * lage / 5)
            for platz in range(3):
                if (lage, platz) not in gezogen:
                    klotz(b, TX + 4 * platz + dx, 12 - 2 * lage - (hoch if lage else 0), MUSTER[lage][platz])
        return
    for (lage, platz), (zx, schicht) in HAUFEN.items():  # er bricht zusammen: alles fällt, nichts fliegt nach oben
        u = max(0, f - KIPPT - (5 - lage) * 0.5)
        x0, y0, zy = TX + 4 * platz + 3 * lage / 5, 12 - 2 * lage, 12 - 2 * schicht
        y = min(zy, y0 + 0.05 * u * u)
        p = (y - y0) / (zy - y0) if zy > y0 else min(1, u / 8)
        klotz(b, x0 + (zx - x0) * p, y, MUSTER[lage][platz])


def maus(b, x, y, f, links=True, augen="auf", backen=False, lacht=False, geht=False, hoch=False):
    z = list(MAUS)
    if augen == "zu" or augen == "auf" and zu(f, 46, 12) or augen == "froh" and (f // 9) % 2:
        z[3] = "...aabbdbb."
    elif augen == "weit":
        z[3] = "...aabwkbb."
    if geht and (f // 3) % 2:
        z[8] = ".aa.bbb...."
    if backen:
        z[4] = "...bbbccbba"
        z[5] = "..bbbbccb.."
    if lacht:
        z[5], z[6] = "..bbbbbmm..", "a.bbbbbbbb."          # offener Mund zwischen Schnauze und Kinn
    mal(b, x + 0.5, y, z, {**MF, "w": WEISS, "c": (255, 160, 176), "m": (150, 20, 60)}, links)
    if hoch:
        s = -1 if links else 1
        for k in range(3):
            b.setze(round(x) + s * (3 + k), round(y) - 3 - k, MF["b"])


def arm(b, wer, x0, x1, y):
    """Arm von der Schulter (x0, 10) schräg zur Pfote (x1, y), 2 Zeilen dick."""
    c, p = (ARM, PFOTE) if wer == "b" else ((170, 174, 206), MF["a"])
    strich(b, [(round(x0), 10), (round(x1), round(y))], c)
    strich(b, [(round(x0), 11), (round(x1), round(y) + 1)], c)
    b.rechteck(round(x1), round(y), 1, 2, p)


def fenster(b, f):
    """Fenster links oben, draußen fallen dicke Flocken."""
    b.rechteck(0, 0, 9, 7, (240, 230, 210))
    b.rechteck(1, 0, 7, 6, (14, 24, 74))
    for x, v in ((2, 0), (5, 3)):
        y = (f * 42 // ENDE + v) % 7                     # sechs ganze Runden, damit der Schluss an den Anfang passt
        if y < 6:
            b.rechteck(x, y, 2, 1, WEISS)


def extra(bild, f, leer):
    zimmer(bild, leer, WAND, (150, 84, 56), (150, 84, 56))
    b = bild
    fenster(b, f)
    fenster(leer, f)
    turm(b, f)
    # wer gerade zieht, und die Klötze, die schon daneben liegen
    stapel = {"b": 0, "m": 0}
    zieht = None
    for z in ZUEGE:
        t, wer, lage, platz, lang = z
        t0, t1, t2, t3, t4, t5 = phasen(z)
        if f >= t5:
            klotz(b, 1 if wer == "b" else 59, 12 - 2 * stapel[wer], MUSTER[lage][platz])
            stapel[wer] += 1
        elif f >= t0:
            zieht = z
    gang, greift = 0, None
    bx, by, bl, baugen, bbacken, blacht, bsprung = BX, 13, False, "auf", False, False, False
    mx, my, ml, maugen, mbacken, mlacht, mhoch, mgeht = MX, 13, True, "auf", False, False, False, False
    letzter = ZUEGE[-1]
    if zieht:
        t, wer, lage, platz, lang = zieht
        t0, t1, t2, t3, t4, t5 = phasen(zieht)
        yk = 12 - 2 * lage
        s = 1 if wer == "b" else -1
        kante = TX + 4 * platz if wer == "b" else TX + 4 * platz
        p = min(1, max(0, (f - t1) / (t2 - t1)))
        if f < t3:                                       # greifen, dann langsam herausziehen und dabei zurückweichen
            gang = 2.4 * p
            kx = kante - s * 5 * p
            spitze = kx - 1 if wer == "b" else kx + 4
            schulter = BX - gang + 4 if wer == "b" else MX + gang - 3
            vor = min(1, (f - t0) / 5)
            if wer == "b":
                bx = BX - gang
            else:
                mx = MX + gang
            if f >= t1:
                klotz(b, kx, yk, MUSTER[lage][platz])
            greift = (wer, schulter, schulter + (spitze - schulter) * vor, 10 + (yk - 10) * vor)
        else:                                            # umdrehen, einen Schritt gehen und behutsam hinlegen
            gang = 2.4 + 1.6 * min(1, (f - t3) / (t4 - t3)) if f < t4 else 4 * (1 - (f - t4) / (t5 - t4))
            kx = max(1, BX - gang - 11) if wer == "b" else min(59, MX + gang + 7)
            if wer == "b":
                bx, bl = BX - gang, f < t4
            else:
                mx, ml, mgeht = MX + gang, f >= t4, True
            unten = 12 - 2 * stapel[wer]
            y = min(unten, yk + (unten - yk) * max(0, (f - t3) / (t4 - t3)))
            if f < t4:
                greift = (wer, bx - 4 if wer == "b" else mx + 3, kx + 4 if wer == "b" else kx - 1, y)
            klotz(b, kx if f < t4 else 1 if wer == "b" else 59, y, MUSTER[lage][platz])
        if wer == "b" and t0 <= f < t3:
            maugen = "weit"
        elif t0 <= f < t3:
            baugen = "weit"
    if letzter[0] <= f < STILL:                          # beim letzten halten beide die Luft an
        bbacken = mbacken = True
        baugen = maugen = "weit"
        for x, v in ((BX - 6, 0), (MX - 5, 7)):          # Schweißtropfen gleich neben dem Kopf
            u = (f + v) % 14
            if u < 9 and bx == BX:
                b.rechteck(x, 3 + u // 3, 1, 2, (150, 220, 255))
    elif STILL <= f < SPRUNG:
        blacht = mlacht = True
        baugen = maugen = "froh"
        by -= (f // 3) % 2
        mhoch = True
    elif SPRUNG <= f < PLUMPS:                           # der große Luftsprung
        p = (f - SPRUNG) / (PLUMPS - SPRUNG)
        by = 13 - round(3 * min(1, 4.6 * p * (1 - p)))
        bsprung, blacht, mlacht, mhoch = by < 12, True, True, True
        baugen = "froh"
    elif PLUMPS <= f < KIPPT:
        baugen = maugen = "weit"
        u = f - PLUMPS
        my -= 1 if u in (0, 1) else 0
        mx = MX + (51 - MX) * min(1, max(0, (u - 6) / 8))
        bx = BX - 4 * min(1, max(0, (u - 6) / 8))
        mgeht = u > 6
    elif f >= KIPPT:
        mx, bx = 51, BX - 4
        baugen = maugen = "weit"
        if f >= LACHT:
            baugen = maugen = "froh"
            blacht = mlacht = True
            by -= (f // 5) % 2
            my -= (f // 5 + 1) % 2
    baer(b, bx, by, f, -1 if bl else 1, baugen, bbacken, blacht, bool(gang) and bx != BX or PLUMPS + 6 < f < KIPPT, bsprung)
    maus(b, mx, my, f, ml, maugen, mbacken, mlacht, mgeht, mhoch and (f // 4) % 2)
    if greift:
        arm(b, *greift)
    if PLUMPS <= f < PLUMPS + 9:                         # rums: Staub und Wellen am Boden
        u = f - PLUMPS
        for s in (-1, 1):
            x = BX + s * min(6 + u, 6 if s > 0 else 9)   # nicht über den Turm hinweg
            b.rechteck(round(x) - (s < 0), 12 - (u in (2, 3, 4)), 2, 2 if u < 4 else 1, (250, 240, 220))
            b.rechteck(round(x) + s * (3 if s < 0 else 1), 10 - (u in (2, 3, 4)), 1, 1, (250, 240, 220))


bilder = gerafft(sparblende(szene("kammer", [], [], ende=ENDE, extra=extra)), 196)
