"""Der Schneemann schaut den Silvesterraketen nach, nach links, nach rechts, und als die dritte ihn immer wieder umkreist, dreht sich sein Kopf ringsherum mit, bis das Gesicht hinten feststeckt. Der Hase streckt sich, schiebt die Möhrennase herum, und der Schneemann strahlt wieder nach vorn."""
import math

from szene import blume, eff, gestalt, szene
from _pfad import pfad

NAME = "kopfkreisel"
TITEL = "Der Kopfkreisel"
MODELL = "Opus 5.6"

HIMMEL, SCHNEE, SCHATTEN = (6, 10, 46), (225, 232, 250), (120, 136, 192)
WEISS, KUGEL, AUGE, MUND, MOEHRE = (252, 253, 255), (150, 166, 215), (10, 10, 22), (200, 20, 40), (255, 100, 0)
HUT, BAND, AST, SCHAL = (86, 60, 150), (255, 200, 0), (170, 92, 30), (0, 175, 80)
RAKETE, FUNKE, GLUT = (255, 60, 70), (255, 220, 120), (190, 110, 30)
MX, R = 32, 4.6                                         # Mitte des Schneemanns, Halbmesser des Kopfes
F = {"w": WEISS, "s": KUGEL, "k": AUGE, "g": SCHAL}
LEIB = ["..ggggggggg..", ".wwwwwwwwggw.", "wwwwwwkwwggww", "wwwwwwwwwwwww", ".wwwwwkwwwww."]
# Hase, Blick nach links: aufgerichtet, die Pfoten kommen einzeln dazu
HF = {"b": (214, 166, 112), "i": (255, 120, 150), "k": (10, 8, 16), "w": (255, 250, 240), "n": (255, 90, 120)}
HASE = ["..b..b.", "..ib.ib", "..ib.ib", "..bbbb.", ".bkbbb.", "nbbbbb.", ".wbbb..", "..bbbb.", ".wwbbb.", ".wwbbb.", ".wwbbbw", ".bbbbb."]
SPRUNG = [gestalt("hase", "geht", k)[0] for k in range(2)]
SF = {"a": HF["b"], "b": HF["b"], "c": HF["k"]}
R1, R2, R3, KREIST, OBEN, KNALL, KLEMMT, HASE_T, DA, SCHIEBT, VORN, ENDE = 10, 40, 68, 80, 136, 144, 162, 164, 184, 192, 210, 246
RUECK = 540                                             # nach anderthalb Runden schaut er nach hinten


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, HIMMEL)
        b.rechteck(0, 14, 64, 1, SCHNEE)
        b.rechteck(0, 15, 64, 1, SCHATTEN)
    blume(bild, f, R1 + 12, 9, 5, (255, 60, 90), 5)
    blume(bild, f, R2 + 12, 55, 5, (70, 190, 255), 5)
    for k, x in enumerate((22, 42)):                    # die letzte platzt genau hinter ihm
        blume(bild, f, KNALL, x, 4, (255, 210, 0) if k else (90, 255, 120), 5)
    blume(bild, f, VORN + 10, 10, 5, (255, 80, 220), 5)
    blume(bild, f, VORN + 14, 56, 4, (255, 210, 0), 4)


def kreis(f):
    """Winkel der dritten Rakete um den Schneemann: 0 vorn, 90 rechts, 180 hinten."""
    return 90 + (RUECK - 90) * (f - KREIST) / (OBEN - KREIST)


def blick(f):
    """Drehung des Kopfes in Grad."""
    if f < KREIST:
        return pfad(f, [(R1, 0, 0), (R1 + 12, -62, 0), (R1 + 22, -62, 0), (R2 + 2, -20, 0), (R2 + 12, 62, 0), (KREIST, 80, 0)])[0]
    if f < OBEN + 4:
        return max(80, kreis(f - 3)) if f < OBEN else pfad(f, [(OBEN, kreis(OBEN - 3), 0), (OBEN + 4, RUECK, 0)])[0]
    if f < KLEMMT:
        return RUECK
    if f < SCHIEBT:                                     # er will zurück, aber es klemmt
        u = (f - KLEMMT) % 15
        return RUECK - (52 if u > 3 else 14 * u) + (4 if u % 4 > 1 else 0)
    p = min(1, (f - SCHIEBT) / (VORN - SCHIEBT))
    if p < 1:
        return RUECK - 52 - (128 + 14) * p * p * (3 - 2 * p)
    schau = pfad(f, [(VORN, -14, 0), (VORN + 6, 0, 0), (VORN + 12, 0, 0), (VORN + 18, -34, 0), (VORN + 23, -34, 0), (VORN + 30, 0, 0)])[0]
    return RUECK - 180 + schau                          # den nächsten schaut er nur noch ein kleines Stück nach


def nase(bild, w):
    s = math.sin(math.radians(w))
    a, b = R * 0.7 * s, (R + 4.2) * s
    if abs(s) < 0.3:
        bild.rechteck(round(MX + b * 0.7) - 1, 5, 2, 2, MOEHRE)
        return
    x0, x1 = sorted((round(MX + a), round(MX + b)))
    bild.rechteck(x0, 6, x1 - x0 + 1, 1, MOEHRE)
    m = round(MX + (a + b) / 2)
    x0, x1 = sorted((round(MX + a), m))
    bild.rechteck(x0, 5, x1 - x0 + 1, 1, MOEHRE)


def kopf(bild, f):
    w = blick(f)
    vorn = math.cos(math.radians(w)) > -0.05
    if not vorn:
        nase(bild, w)                                   # sie steckt hinter dem Kopf
    for y, h in ((3, 4), (4, 4), (5, 5), (6, 5), (7, 4), (8, 3)):
        bild.rechteck(MX - h, y, 2 * h + 1, 1, WEISS)
    froh = f >= VORN + 4

    def punkt(a, y, farbe, hoch=1):
        g = math.radians(w + a)
        if math.cos(g) > 0.12:
            bild.rechteck(round(MX + R * math.sin(g)), y, 1, hoch, farbe)

    for a in (-30, 30):
        punkt(a, 4, AUGE, 1 if froh and f % 40 < 26 or f % 53 < 3 else 2)
    breit = froh and abs((w + 180) % 360 - 180) < 12    # von vorn sieht man das ganze Lachen
    for a in ((-34, -14, 0, 14, 34) if breit else (-14, 0, 14)):
        punkt(a, 7 if abs(a) < 30 else 6, MUND)
    # der Hut dreht sich mit, das sieht man am Stern
    bild.rechteck(MX - 5, 2, 11, 1, HUT)
    bild.rechteck(MX - 3, 0, 7, 2, HUT)
    g = math.radians(w)
    if math.cos(g) > 0.1:
        x = round(MX + 3 * math.sin(g))
        bild.rechteck(x, 0, 1, 2, BAND)
        if abs(x - MX) < 3:
            bild.rechteck(x - 1, 1, 3, 1, BAND)
    if vorn:
        nase(bild, w)
    return w


def arme(bild, f):
    klemmt = KLEMMT - 4 <= f < SCHIEBT
    froh = f >= VORN + 4 and (f // 6) % 2
    for s in (-1, 1):
        x = MX + 6 * s
        if klemmt:                                      # er tastet nach seinem Gesicht
            bild.linie(x, 10, x + 2 * s, 8 - (f // 4) % 2, AST) if s < 0 else bild.linie(x, 11, x + 3, 12, AST)
        else:
            bild.linie(x, 10, x + 4 * s, 8 if not froh else 7, AST)
            bild.setze(x + 3 * s, 7 if not froh else 6, AST)


def rakete(bild, x, y, dx, dy, gross=True):
    """Ein kleiner Raketenkopf mit Funkenschweif; (dx, dy) ist die Flugrichtung."""
    n = math.hypot(dx, dy) or 1
    dx, dy, x, y = dx / n, dy / n, round(x), round(y)
    for k in range(5 if gross else 3, 0, -1):
        if y - dy * (k + 1) < 13.5:                     # der Schweif reicht nicht in den Schnee
            bild.setze(x - dx * (k + 1), y - dy * (k + 1), FUNKE if k < 3 else GLUT)
    if gross:
        for a, b in ((0, 0), (1, 0), (0, 1), (1, 1)):
            bild.setze(x + a, y + b, RAKETE)
        bild.setze(x + dx * 2, y + dy * 2, WEISS)
    else:
        bild.setze(x, y, RAKETE)
        bild.setze(x + dx, y + dy, RAKETE)


def ort(f):
    w = math.radians(kreis(f))
    return MX + 22 * math.sin(w), 6 + 3.6 * math.cos(w), math.cos(w)


def raketen(bild, f, davor):
    if not davor:
        for t, x in ((R1, 9), (R2, 55), (R3, 54)):
            u = f - t
            if 0 <= u < 12:
                rakete(bild, x, 13 - u * (0.65 if t != R3 else 0.6), 0, -1)
    if KREIST <= f < OBEN:                              # die dritte umkreist ihn
        x, y, c = ort(f)
        x2, y2, _ = ort(f + 0.5)
        if (c > 0) == davor:
            rakete(bild, x, y, x2 - x, y2 - y, c > -0.5)
    elif OBEN <= f < KNALL and not davor:
        rakete(bild, MX, 2 - (f - OBEN), 0, -1)


def hase(bild, f):
    if f < HASE_T:
        return
    if f < DA:                                          # er hoppelt von rechts heran
        p = (f - HASE_T) / (DA - HASE_T)
        x, y = 66 - 21 * p, 13 - 3 * abs(math.sin(p * 3 * math.pi))
        z = SPRUNG[0 if math.sin(p * 3 * math.pi) ** 2 > 0.3 else 1]
        bild.figur(round(x), round(y) - len(z) + 1, z, SF, spiegeln=True)
        return
    froh = f >= VORN + 6
    y = 2 - (round(2 * abs(math.sin((f - VORN) * 0.26))) if froh else 0)
    x = 44 if not SCHIEBT + 8 <= f < VORN + 4 else 43
    bild.figur(x, y, HASE, HF)
    if SCHIEBT - 5 <= f < VORN + 2:                     # die Pfote schiebt die Möhrennase herum
        s = math.sin(math.radians(blick(f)))
        nx = max(MX + 5, round(MX + (R + 4.2) * s) + 1) if f >= SCHIEBT else 40
        bild.linie(nx, 6, x + 1, y + 7, HF["b"])
        bild.setze(nx, 6, HF["w"])
    else:
        hoch = froh and (f // 5) % 2
        bild.linie(x, y + (6 if hoch else 8), x + 1, y + 7, HF["b"])


def extra(bild, f, leer):
    raketen(bild, f, False)
    arme(bild, f)
    bild.figur(MX - 6, 9, LEIB, F)
    kopf(bild, f)
    raketen(bild, f, True)
    hase(bild, f)


bilder = szene("kammer", [], [eff("frage", KNALL + 28, 18, 19, 3), eff("ausruf", DA, 9, 52, 1), eff("herz", VORN + 8, 26, 40, 3)], ende=ENDE, hinten=hinten, extra=extra)
