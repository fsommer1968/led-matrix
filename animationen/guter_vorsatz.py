"""Der Kater nimmt sich vor, keinen einzigen Keks mehr zu naschen, dreht dem Teller den Rücken zu, macht die Augen zu und sitzt stolz und brav da. Doch hinter ihm schleicht sich sein eigener Schwanz zum Teller, holt einen Keks nach dem anderen und steckt sie ihm ins Maul, bis die Maus den leeren Teller sieht und lacht."""
from szene import szene
from _form import mal, oval
from _raffen import gerafft
from _schatulle import sparblende
from _stell import zu

NAME = "guter_vorsatz"
TITEL = "Der gute Vorsatz und der Schwanz"
MODELL = "Opus 5.6"

WAND, BODEN, BODEN_D = (44, 40, 120), (150, 84, 60), (96, 50, 50)
DUNKEL, WEISS, ROT = (24, 14, 36), (255, 255, 255), (255, 40, 60)
KATER = ["o.......o......", "oo.....oo......", "oooodoooo......", "oggoooggo......", "ogkoookgo......", "oowwnwwoo......", ".owwwwwoooo....", ".oowwwoodoodo..", ".oowwooodoodoo.", ".ow.w.oooooooo."]
KF = {"o": (255, 146, 50), "d": (206, 92, 24), "g": (190, 255, 150), "k": DUNKEL, "w": (255, 246, 230), "n": (255, 90, 130), "m": (150, 20, 60), "r": (255, 120, 130)}
KEKS = [".cc.", "cdcc", "ccdc", ".cc."]
CF = {"c": (246, 186, 96), "d": (120, 56, 30)}
CF2 = {"c": (255, 214, 140), "d": (150, 76, 40)}
MAUS = ["...bb......", "..baab.b...", "..baabbbb..", "...bbbbbbb.", "...bbbbbbbn", "..gggggg...", "a.gggggg...", "a.gggggg...", ".aabb.bb..."]
MF = {"a": (255, 130, 170), "b": (214, 218, 240), "n": (255, 80, 130), "g": (0, 170, 110), "d": (70, 60, 110)}
KX = 18                                                  # Mitte des Katers
TX, TY = 39, 9                                           # Mitte des Tischs, Zeile des Tellers
TELLER = ((37, 1), (35, 5), (40, 5))                     # hier liegen die Kekse (linke obere Ecke), in dieser Reihenfolge kommen sie weg
BLASE, KREUZ, DREHT, LOS = 14, 28, 44, 58
DAUER = (40, 34, 30)
KOMMT = LOS + sum(DAUER) - 14
SIEHT, ENDE = KOMMT + 18, 246


def kater(b, f, rechts=False, augen="auf", maul="zu", backe=False, rot=False, hoch=0):
    """Sitzender Kater, 15 breit und 10 hoch, das Gesicht links, der Rücken rechts."""
    z = list(KATER)
    if augen == "zu" or augen == "auf" and zu(f, 50, 40):
        z[3], z[4] = "ooooooooo......", "okkoookko......"
    elif augen == "weit":
        z[3], z[4] = "owwooowwo......", "owkooowko......"
    elif augen == "links":
        z[4] = "okgookggo......"
    if maul == "auf":
        z[6], z[7] = ".owmmmwoooo....", ".oomrmoodoodo.."
    elif maul == "froh":
        z[6] = ".owmmmwoooo...."
    if backe:
        z[5], z[6] = "owwwnwwwo......", "owwwwwwwooo...."
    if rot:
        z[5] = "orrwnwrro......"
    mal(b, KX + 0.5, 13 - hoch, z, KF, rechts)


def bezier(p, a, m1, m2, z):
    q = 1 - p
    return tuple(q ** 3 * a[i] + 3 * q * q * p * m1[i] + 3 * q * p * p * m2[i] + p ** 3 * z[i] for i in (0, 1))


# Haltungen des Schwanzes: zwei Hilfspunkte und die Spitze; die Wurzel sitzt hinten am Rücken
RUHT = ((28, 13), (29, 12), (30, 11))
HORCHT = ((31, 14), (32, 9), (27, 6))
HOCH = ((40, 10), (32, -3), (18, 1))
AM_MAUL = ((42, 8), (-2, -11), (8, 10))


def greift(k):
    x, y = TELLER[k]
    return ((28, 14), (28, y + 2), (x - 1, y + 1))


def zwischen(a, z, p):
    p = min(1, max(0, p))
    p = p * p * (3 - 2 * p)
    return tuple(tuple(u + (v - u) * p for u, v in zip(i, j)) for i, j in zip(a, z))


def schwanz(b, form):
    """Dicker geringelter Schwanz mit heller Spitze; liefert den Ort der Spitze."""
    n = 60
    for i in range(n + 1):
        x, y = bezier(i / n, (25, 12), *form)
        c = KF["w"] if i > n - 6 else KF["d"] if i % 15 in (11, 12, 13) else KF["o"]
        b.rechteck(round(x), round(y), 2, 2, c)
    return round(form[2][0]), round(form[2][1])


def tisch(b):
    b.rechteck(TX - 5, TY, 11, 1, (235, 240, 255))
    b.rechteck(TX - 7, TY + 1, 15, 1, (255, 90, 110))
    b.rechteck(TX - 6, TY + 2, 2, 2, (200, 60, 90))
    b.rechteck(TX + 5, TY + 2, 2, 2, (200, 60, 90))


def maus(b, x, y, f, geht=False, lacht=False):
    """Maus im grünen Pulli, schaut nach links, 11 breit und 9 hoch."""
    z = list(MAUS)
    if geht and (f // 3) % 2:
        z[8] = ".aa.bbb...."
    x, y = round(x), round(y)
    mal(b, x + 0.5, y, z, MF, True)
    if lacht:                                            # sie zeigt auf ihn und kneift vor Lachen die Augen zu
        b.rechteck(x - 3, y - 5, 2, 1, MF["d"])
        b.rechteck(x - 5, y - 2, 3, 1, MF["g"])
        b.setze(x - 6, y - 2, MF["a"])
    else:
        b.rechteck(x - 2, y - 6, 1, 2, DUNKEL)


def blase(b, f):
    """Der gute Vorsatz: ein durchgestrichener Keks in der Denkblase."""
    oval(b, 6, 4, 5.6, 3.4, WEISS)
    b.rechteck(13, 5, 1, 2, WEISS)
    b.setze(15, 7, WEISS)
    b.figur(4, 2, [".ccc.", "cdccc", "cccdc", "cdccc", ".ccc."], CF)
    if f >= KREUZ:
        n = min(9, (f - KREUZ) * 2 + 1)
        for i in range(n):
            b.rechteck(2 + i, i, 2, 1, ROT)


def extra(bild, f, leer):
    for e in (bild, leer):
        e.rechteck(0, 0, 64, 14, WAND)
        e.rechteck(0, 14, 64, 1, BODEN)
        e.rechteck(0, 15, 64, 1, BODEN_D)
    b = bild
    tisch(b)
    k, u, d, t = None, 0, 1, LOS
    for i, dauer in enumerate(DAUER):
        if t <= f < t + dauer:
            k, u, d = i, (f - t) / dauer, dauer
        t += dauer
    if f >= t:
        k, u = 2, 1
    # u: 0–0,3 hinüber zum Teller, bis 0,4 greifen, bis 0,72 über den Kopf, bis 0,82 ins Maul, dann zurück
    genommen = sum(f >= LOS + sum(DAUER[:i]) + DAUER[i] * 0.36 for i in range(3))
    for i, (x, y) in enumerate(TELLER):
        if i >= genommen:
            b.figur(x, y, KEKS, CF if i else CF2)
    if genommen == 3:                                    # nur noch Krümel
        for x in (36, 39, 43):
            b.setze(x, TY - 1, CF["c"])
    if f < DREHT:                                        # er schaut zum Teller und leckt sich das Maul
        kater(b, f, True, maul="auf" if f < BLASE and (f // 4) % 2 else "zu", augen="auf" if f < DREHT - 3 else "zu", hoch=f >= DREHT - 2)
        b.rechteck(10, 12, 2, 2, KF["o"])
        b.rechteck(7, 12, 3, 2, KF["d"])
        b.rechteck(5, 12, 2, 2, KF["o"])
        b.rechteck(3, 11, 2, 2, KF["w"])
        if f >= BLASE:
            blase(b, f)
        return
    ertappt = f >= SIEHT + 8
    form, keks_da, maul, backe = RUHT, False, "zu", False
    if k is None:
        form = zwischen(RUHT, HORCHT, (f - LOS + 8) / 8) if f >= LOS - 8 else RUHT
    elif k == 2 and u >= 0.75:                           # der letzte Keks: da kommt die Maus
        form, keks_da = AM_MAUL, True
        if not ertappt:
            maul = "auf"
    elif u < 0.3:
        form = zwischen(HORCHT, greift(k), u / 0.3)
    elif u < 0.4:
        form, keks_da = greift(k), u >= 0.36
    elif u < 0.58:
        form, keks_da = zwischen(greift(k), HOCH, (u - 0.4) / 0.18), True
    elif u < 0.75:
        form, keks_da = zwischen(HOCH, AM_MAUL, (u - 0.58) / 0.17), True
        maul = "auf" if u > 0.66 else "zu"
    elif u < 0.82:
        form, maul = AM_MAUL, "zu"
        backe = True
    else:
        form = zwischen(zwischen(AM_MAUL, HOCH, (u - 0.82) / 0.09), HORCHT, (u - 0.9) / 0.1)
        backe = (f // 3) % 2 == 0
    if k and u < 0.35:
        backe = (f // 3) % 2 == 0                        # er kaut noch
    lacht = f >= SIEHT + 48                              # zuletzt muss er selbst mitlachen
    kater(b, f, False, "zu" if not ertappt or lacht and (f // 8) % 2 else "weit" if f < SIEHT + 30 else "links", "froh" if lacht else maul if not ertappt else "zu", backe, rot=ertappt, hoch=f < DREHT + 2)
    if DREHT + 4 <= f < LOS + 12:                        # so brav: ein kleiner Heiligenschein
        b.rechteck(12, 0, 7, 1, (255, 226, 90))
        b.rechteck(12, 3, 7, 1, (255, 226, 90))
        b.rechteck(10, 1, 2, 2, (255, 226, 90))
        b.rechteck(19, 1, 2, 2, (255, 226, 90))
    x, y = schwanz(b, form)
    if keks_da:
        if k is not None and 0.36 <= u < 0.42 and not f >= t:
            b.figur(TELLER[k][0], TELLER[k][1], KEKS, CF)
        else:
            b.figur(x + 1, y - 1, KEKS, CF2 if k == 0 else CF)
    # die Maus sieht den leeren Teller
    if f >= KOMMT:
        x = max(55, 72 - (f - KOMMT))
        lacht = f >= SIEHT + 14
        y = 13 - (2 if lacht and (f // 4) % 2 else 0)
        maus(b, x, y, f, geht=x > 55, lacht=lacht)
        if SIEHT <= f < SIEHT + 14:
            b.rechteck(50, 1, 2, 4, (255, 220, 60))
            b.rechteck(50, 6, 2, 1, (255, 220, 60))


bilder = gerafft(sparblende(szene("kammer", [], [], ende=ENDE, extra=extra)), 219)
