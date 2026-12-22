"""Das Kind bläst dem Mond mit der Papiertröte einen Silvestergruß hinauf, da holt der Mond seine eigene hervor. Die rollt sich aus, bei jedem Pusten ein Stück weiter, bis sie quer über den ganzen Himmel reicht und das Kind mit der Feder an der Nase kitzelt."""
import math

from szene import blume, eff, szene
from _pfad import pfad

NAME = "mondtroete"
TITEL = "Die Mondtröte"
MODELL = "Opus 5.6"

HIMMEL, SCHNEE, SCHATTEN = (8, 14, 60), (225, 232, 250), (120, 136, 192)
MOND, KRATER, AUGE, MUND, WANGE, WEISS = (255, 226, 120), (238, 190, 80), (30, 20, 40), (170, 30, 40), (255, 140, 100), (255, 255, 255)
KF = {"y": (255, 210, 0), "p": (255, 40, 140), "h": (120, 60, 20), "s": (238, 190, 156), "k": (15, 10, 20), "n": (255, 90, 80), "c": (255, 120, 110), "m": (190, 20, 40), "b": (0, 130, 220), "d": (0, 85, 160), "w": (255, 255, 255), "t": (90, 50, 30)}
# das Kind im Profil, Blick nach rechts; Nase in Spalte 7, Mund in Spalte 6
HUT = ["...y....", "...p....", "..ppp...", "..yyy...", ".ppppp.."]
KOPF = {"da": [".hhsss..", ".hsskss.", ".hsssss.", "..sssm.."],
        "pustet": [".hhsss..", ".hsskss.", ".hsccsss", "..sccm.."],
        "staunt": [".hhsks..", ".hsskss.", ".hsssss.", "..ssmm.."],
        "lacht": [".hhsss..", ".hsshhs.", ".hcssnn.", "..smmm.."]}
LEIB = [".bbbbb..", ".bbbbbb.", ".bbbbb..", ".ddddd..", "..t.t..."]
KX, MUNDX, MUNDY = 3, 10, 8                             # das Kind steht links, hier setzt es die Tröte an
MX, MY, LX, LY = 54, 6, 47, 8                           # Mitte des Mondes und sein Mund
HALB = (2, 4, 5, 5, 6, 6, 6, 5, 5, 4, 2)
KIND_T, MOND_T, FEDER = ((255, 60, 60), (255, 220, 0)), ((60, 220, 120), (250, 250, 255)), (255, 130, 210)
GRUSS1, GRUSS2, STAUNT, HOLT, PUST1, PUST2, ATMET, PUST3, KITZELT, ZURUECK, BEIDE, KNALL, ENDE = 12, 38, 58, 72, 84, 106, 128, 138, 162, 194, 206, 218, 250
WEIT = 35                                               # so lang ist die Mondtröte ausgerollt


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, HIMMEL)
        b.rechteck(0, 14, 64, 1, SCHNEE)
        b.rechteck(0, 15, 64, 1, SCHATTEN)


def troete(bild, x0, y0, x1, y1, lang, farben, feder=False, f=0):
    """Papiertröte vom Mund (x0, y0) in Richtung (x1, y1), so weit ausgerollt; vorn der Rest als Kringel."""
    n = math.hypot(x1 - x0, y1 - y0)
    dx, dy = (x1 - x0) / n, (y1 - y0) / n
    s = 1 if dx > 0 else -1
    bild.rechteck(min(x0, x0 + s), y0, 2, 1, (255, 170, 0))         # das Mundstück
    ex, ey = x0 + s, y0
    for k in range(2, round(lang) + 2):
        ex, ey = round(x0 + dx * k), round(y0 + dy * k)
        bild.rechteck(ex, ey - 1, 1, 2, farben[(k // 4) % 2])
    voll = lang > n - 5
    if not voll:                                        # der eingerollte Kringel
        a = ex + 1 if s > 0 else ex - 4
        for yy, z in enumerate((".aa.", "abba", "ab.a", ".aa.") if lang < n * 0.6 else (".aa.", "a.ba", ".aa.")):
            for xx, c in enumerate(z if s > 0 else z[::-1]):
                if c != ".":
                    bild.setze(a + xx, ey - 3 + yy + (lang >= n * 0.6), farben[c == "b"])
        ex, ey = (a + 3 if s > 0 else a), ey - 1
    if feder:
        w = (f // 2) % 2 if voll else 0
        bild.setze(ex + s, ey, FEDER)
        bild.rechteck(ex + 2 * s, ey - 1 + w, 1, 2, FEDER)


def kindlaenge(f):
    return max(pfad(f, [(t, 0, 0), (t + 5, 12, 0), (t + 13, 12, 0), (t + 18, 0, 0)])[0] if t <= f < t + 18 else 0 for t in (GRUSS1, GRUSS2)) if f < BEIDE else pfad(f, [(BEIDE, 0, 0), (KNALL, 12, 0), (KNALL + 8, 12, 0), (KNALL + 16, 0, 0)])[0]


def mondlaenge(f):
    return pfad(f, [(PUST1, 0, 0), (PUST1 + 6, 9, 0), (PUST1 + 12, 9, 0), (PUST1 + 16, 2, 0), (PUST2, 2, 0), (PUST2 + 8, 20, 0), (PUST2 + 14, 20, 0), (PUST2 + 19, 6, 0), (PUST3, 6, 0), (KITZELT, WEIT, 0), (ZURUECK, WEIT, 0), (ZURUECK + 8, 0, 0), (BEIDE, 0, 0), (KNALL, 14, 0), (KNALL + 8, 14, 0), (KNALL + 16, 0, 0)])[0]


def kind(bild, f):
    lacht = KITZELT + 4 <= f < BEIDE or f >= KNALL + 14
    pustet = kindlaenge(f) > 1
    art = "lacht" if lacht else "pustet" if pustet else "staunt" if PUST3 + 10 <= f < KITZELT + 4 else "da"
    dx = -1 if KITZELT <= f < ZURUECK and (f // 3) % 2 else 0       # es windet sich vor Lachen
    hopp = 1 if lacht and (f // 5) % 2 else 0
    bild.figur(KX, 9, LEIB, KF)
    bild.figur(KX + dx, 0 + hopp, HUT + KOPF[art], KF)
    if f < STAUNT + 20 or f >= BEIDE and f < KNALL + 20:            # die Hand hält die Tröte
        troete(bild, MUNDX, MUNDY, 26, 6, kindlaenge(f), KIND_T)
        bild.linie(KX + 6, 10, MUNDX, MUNDY + 1, KF["d"])
        bild.setze(MUNDX, MUNDY + 1, KF["s"])
    else:
        bild.linie(KX + 6, 10, KX + 8, 12, KF["d"])
        if lacht:
            bild.rechteck(KX + 6, 10, 3, 1, KF["d"])


def mond(bild, f):
    for k, h in enumerate(HALB):
        bild.rechteck(MX - h, MY - 5 + k, 2 * h + 1, 1, MOND)
    for x, y, b in ((MX + 3, MY - 3, 2), (MX + 4, MY + 2, 1), (MX + 1, MY + 4, 2)):
        bild.rechteck(x, y, b, 1, KRATER)
    laenge = mondlaenge(f)
    pustet = any(t <= f < e for t, e in ((PUST1 - 3, PUST1 + 12), (PUST2 - 3, PUST2 + 14), (PUST3, KITZELT + 2), (BEIDE, KNALL + 8)))
    freut = KITZELT + 4 <= f < BEIDE or f >= KNALL + 10
    staunt = STAUNT <= f < HOLT or ATMET <= f < PUST3
    for x in (MX - 4, MX):
        if freut or f % 61 < 3 and not staunt:                         # lachende Augen
            bild.setze(x, MY - 2, AUGE)
            bild.setze(x + 1, MY - 3 if freut else MY - 2, AUGE)
            bild.setze(x + 2, MY - 2, AUGE)
        elif pustet:
            bild.rechteck(x, MY - 2, 2, 1, AUGE)
        else:
            bild.rechteck(x, MY - 3 - staunt, 2, 2 + staunt, AUGE)
            if staunt:
                bild.setze(x + 1, MY - 4, WEISS)
    if pustet or ATMET <= f < PUST3:                    # dicke Backen
        bild.rechteck(MX - 3, MY + 1, 3, 2, WANGE)
    else:
        bild.setze(MX - 2, MY + 1, WANGE)
    if f < HOLT:
        if f >= STAUNT:
            bild.rechteck(MX - 5, MY + 2, 2, 2, MUND)
        else:
            bild.rechteck(MX - 5, MY + 2, 3, 1, MUND)
    elif f < KNALL + 18:
        troete(bild, LX + 1, LY, 11, 8, laenge, MOND_T, True, f)
        if freut:
            bild.rechteck(MX - 5, MY + 3, 4, 1, MUND)
    else:
        bild.setze(MX - 5, MY + 1, MUND)
        bild.rechteck(MX - 4, MY + 2, 4, 1, MUND)


def extra(bild, f, leer):
    blume(bild, f, KNALL, 25, 6, (90, 210, 255), 5)     # wo sich beide Tröten treffen, sprüht es
    mond(bild, f)
    kind(bild, f)


bilder = szene("kammer", [], [eff("note", GRUSS1 + 6, 17, 31, 4), eff("note", GRUSS2 + 6, 17, 34, 4), eff("ausruf", STAUNT, 12, 44, 1), eff("herz", ZURUECK + 6, 14, 17, 3), eff("herz", KNALL + 18, 14, 42, 3)], ende=ENDE, hinten=hinten, extra=extra)
