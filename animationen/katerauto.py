"""Das Kind lenkt sein neues ferngesteuertes Auto um den Christbaum, da springt der Kater auf und fährt Runde um Runde mit wie ein Rennfahrer. Doch das Auto wird immer schneller und kracht in den Geschenkestapel, der Kater fliegt in hohem Bogen darüber hinweg und plumpst in den leeren Karton, und als das Kind erschrocken angelaufen kommt, schaut er heraus und strahlt."""
import math

from szene import szene
from _form import mal, zeichen
from _gestalten import wurf
from _krimskrams import wegpunkt
from _neubau import HAUT, WEISS, kind
from _raffen import gerafft
from _schatulle import sparblende
from _setzkasten import herzchen
from _stell import zimmer

NAME = "katerauto"
TITEL = "Der Kater am Steuer"
MODELL = "Opus 5.6"

WAND = (30, 62, 118)
ROT, GELB, GRUEN, LILA, BLAU = (236, 40, 60), (255, 214, 50), (60, 210, 120), (170, 90, 240), (60, 170, 250)
AUTO = ["rr...........", "rrrrrrrrrrrr.", "yrrrrrrrrrrry", ".kkkrrrrkkk.r", ".kgk....kgk.."]
AUTO_V = [".........", ".rrrrrrr.", "yyrrrrryy", "rrrkkkrrr", "kk.....kk"]
AF = {"r": ROT, "y": GELB, "k": (24, 18, 40), "g": (190, 200, 226)}
KOPF = ["o.......o", "oo.....oo", "ooooooooo", "ogkooogko", "ogkooogko", "oowwnwwoo", ".owwwwwo."]
SITZT = ["o.......o..", "oo.....oo..", "ooooooooo..", "ogkooogko..", "ogkooogko..", "oowwnwwoo..", ".owwwwwo..o", ".oowwwoo..o", ".oowwwoo.oo", ".ow.w.wooo."]
FLIEGT = ["...........o.....o", "oo.........oo...oo", ".oo........ooooooo", "..oo.oooooookokoko", "..ooooooooooowwnwo", ".oooooooooooowwwwo", "ooo.oowwww..ooooo.", "..........ooo....."]
KF = {"o": (255, 146, 40), "g": (190, 255, 150), "k": (24, 14, 36), "w": (255, 246, 230), "n": (255, 90, 130), "d": (150, 70, 20)}
KIND = {"m": (60, 200, 120), "w": GELB, "s": (255, 120, 180), "j": LILA, "p": (60, 120, 230), "b": (190, 110, 70)}
KARTON, KARTON_D, KARTON_I = (206, 150, 90), (160, 108, 60), (110, 70, 44)
BAUM, STAPEL, KISTE = 32, 85, 98                         # Orte in der Stube, 104 Spalten breit
LI, RE = 21, 44                                          # hier wendet das Auto
ABSCHNITTE = ((0, 16, LI, RE), (19, 33, RE, LI), (36, 50, LI, RE), (62, 75, RE, LI), (78, 90, LI, RE), (93, 104, RE, LI), (107, 130, LI, STAPEL - 11))
AUFSPRUNG, DRAUF, KRACHT, PLUMPS, KOMMT, SCHAUT, ENDE = 48, 56, 130, 150, 164, 172, 236


def auto_ort(f):
    """(x, y, links, hinten, vorn_zu_sehen): das Auto fährt vorn nach rechts und hinter dem Baum nach links."""
    letzte = (LI, 13, False, False, False)
    for t0, t1, a, z in ABSCHNITTE:
        links = z < a
        if f < t0:
            return letzte[0], 13, links, letzte[3] or links, t0 - f < 4
        if f < t1:
            p = (f - t0) / (t1 - t0)
            return a + (z - a) * p, 13, links, links, False
        letzte = (z, 13, links, links, False)
    return letzte


def baum(b, x):
    """Christbaum mit Stern, Kugeln und Stamm; unter den Zweigen ist Platz für das Auto."""
    halb = (1, 2, 3, 2, 4, 5, 3, 5, 7)
    for k, h in enumerate(halb):
        b.rechteck(x - h, 3 + k, 2 * h + 1, 1, (0, 130, 60))
        if k + 1 == len(halb) or h > halb[k + 1]:
            b.setze(x - h, 3 + k, (60, 190, 100))
            b.setze(x + h, 3 + k, (60, 190, 100))
    b.rechteck(x - 1, 12, 3, 2, (150, 90, 50))
    b.figur(x - 2, 0, ["..y..", "yyyyy", ".yyy."], {"y": GELB})
    for dx, y, c in ((1, 5, ROT), (-3, 7, BLAU), (3, 8, (255, 130, 200)), (-1, 9, GELB), (-5, 11, ROT), (4, 11, BLAU)):
        b.rechteck(x + dx, y, 2, 1, c)


def stapel(b, x, u):
    """Zwei Geschenke übereinander; u = Bilder seit dem Krach: dann wackelt das obere."""
    def paket(q, y, breit, hoch, farbe, band):
        b.rechteck(q, y - hoch + 1, breit, hoch, farbe)
        b.rechteck(q + breit // 2, y - hoch + 1, 1, hoch, band)
    w = (0, 1, 0, -1)[u // 2 % 4] if 0 <= u < 12 else 0
    paket(x - 4, 13, 9, 4, BLAU, GELB)
    paket(x - 3 + w, 9, 7, 2, GRUEN, ROT)
    b.rechteck(x - 1 + w, 7, 1, 1, ROT)                  # die Schleife
    b.rechteck(x + 1 + w, 7, 1, 1, ROT)


def karton(b, x, u, vorn):
    """Offener Karton, 12 breit und 7 hoch; vorn = nur die Vorderwand (verdeckt, was drin ist)."""
    w = (0, 1, 0, -1)[u // 2 % 4] if 0 <= u < 8 else 0
    x += w
    if not vorn:
        b.rechteck(x - 5, 7, 11, 2, KARTON_I)
        return
    b.rechteck(x - 5, 8, 11, 6, KARTON)
    b.rechteck(x - 5, 13, 11, 1, KARTON_D)
    b.rechteck(x - 1, 8, 3, 6, KARTON_D)
    b.rechteck(x - 7, 9, 2, 1, KARTON)                   # die offenen Klappen
    b.rechteck(x - 6, 8, 1, 1, KARTON)
    b.rechteck(x + 6, 8, 1, 1, KARTON)
    b.rechteck(x + 6, 9, 2, 1, KARTON)


def katerkopf(b, x, y, f, augen="auf", mund="zu"):
    z = list(KOPF)
    if augen in ("froh", "auf") and f % 40 in (30, 31, 32):
        z[3], z[4] = "ooooooooo", "oddoooddo"
    elif augen == "weit":
        z[3], z[4] = "oggoooggo", "okgoookgo"
    elif augen == "links":
        z[3], z[4] = "okgookgoo", "okgookgoo"
    if mund == "lacht":
        z[6] = ".owrrrwo."
    elif mund == "o":
        z[6] = ".owwrwwo."
    mal(b, x + 0.5, y, z, {**KF, "r": (214, 54, 90)})


def extra(bild, f, leer):
    zimmer(bild, leer, WAND)
    b = bild
    s = round(wegpunkt(f, ((112, 0), (136, 43))))        # die Kamera fährt mit dem Auto zum Geschenkestapel
    # das Kind mit der Fernsteuerung
    if 5 - s > -14:
        kind(b, 5 - s, 13, f, farben=KIND, mund="lacht" if DRAUF <= f else "", froh=DRAUF + 6 <= f < 104)
        fernsteuerung(b, 5 - s, f, f < 126 and auto_ort(f)[0] > 27)
    x, y, links, hinten, wendet = auto_ort(f)
    x = round(x) - s
    faehrt_mit = DRAUF <= f < KRACHT
    if f >= KRACHT:
        x, links, hinten, wendet = STAPEL - 11 - s - (1 if f < KRACHT + 6 else 2), False, False, False

    def auto():
        ruck = (f // 3) % 2 if f < KRACHT and not wendet else 0
        if faehrt_mit:
            katerkopf(b, x - (0 if wendet else (-1 if links else 1)), 8 - ruck, f, "auf", "zu" if wendet else "lacht" if f < 112 else "o")
            hx = x - (0 if wendet else (-1 if links else 1))
            b.rechteck(hx - 3, 9 - ruck, 7, 2, KF["o"])   # sein Bauch, damit er richtig im Auto sitzt
        z = AUTO_V if wendet else list(AUTO)
        if not wendet and (f // 2) % 2 and f < KRACHT:
            z[4] = ".kkk....kkk.."
        mal(b, x + 0.5, 13, z, AF, links)
        if faehrt_mit:                                   # die Pfoten liegen auf der Tür
            for q in (-3, 2):
                b.rechteck(hx + q, 10 if not wendet else 9, 2, 1, KF["w"])
    if hinten:
        auto()
        baum(b, BAUM - s)
    else:
        if BAUM - s > -9:
            baum(b, BAUM - s)
    u = f - KRACHT
    kx = KISTE - s
    if kx < 80:
        karton(b, kx, f - PLUMPS, False)
        stapel(b, STAPEL - s, u)
    # der Kater: lauert, springt auf, fährt mit, fliegt, plumpst in den Karton
    if f < AUFSPRUNG:
        z = list(SITZT)
        ax = auto_ort(f)[0]
        if f % 40 in (10, 11):
            z[3], z[4] = "ooooooooo..", "oddoooddo.."
        elif ax < 34:                                    # er schaut dem Auto nach
            z[3], z[4] = "okgookgoo..", "okgookgoo.."
        duckt = f >= AUFSPRUNG - 8
        mal(b, 57.5 + ((f // 2) % 2 if duckt else 0), 13, z, KF)
        zeichen(b, f, "ausruf", AUFSPRUNG - 12, 10, 49, 1, GELB)
    if not hinten:
        auto()
    if AUFSPRUNG <= f < DRAUF:
        p = (f - AUFSPRUNG) / (DRAUF - AUFSPRUNG)
        kx_, ky_ = wurf(p, 54, 12, x + 2, 8, 2.5)
        mal(b, round(kx_), round(ky_), FLIEGT, KF, True)
    if KRACHT <= f < PLUMPS - 5:
        p = (f - KRACHT) / (PLUMPS - 5 - KRACHT)
        kx_, ky_ = wurf(p, x + 3, 8, kx - 3, 7, 0.8)
        mal(b, round(kx_), round(ky_), FLIEGT, KF)
    elif PLUMPS - 5 <= f < PLUMPS + 2:               # kopfüber hinein, der Schwanz schaut noch heraus
        tief = f - PLUMPS + 5
        z = ["..o...", ".oo...", ".o....", "oo..oo", "oo..oo", ".oooo.", ".oooo.", ".oooo.", ".oooo."]
        mal(b, kx + 0.5, 7 + 2 * tief, z, KF)
    elif f >= SCHAUT:
        hoch = min(6, (f - SCHAUT) // 2) if f < SCHAUT + 20 else 6
        hoch = min(hoch, 3) if f < SCHAUT + 16 else hoch
        froh = f >= SCHAUT + 18
        hop = 1 if froh and (f // 6) % 2 else 0
        katerkopf(b, kx, 14 - hoch - hop, f, "froh" if f >= SCHAUT + 30 else "links" if f >= SCHAUT + 8 else "weit", "lacht" if froh else "zu")
    if kx < 80:
        karton(b, kx, f - PLUMPS, True)
    b.rechteck(0, 14, 64, 1, (120, 60, 14))              # der Fußboden deckt zu, was im Karton noch tiefer liegt
    b.rechteck(0, 15, 64, 1, (70, 32, 6))
    krach(b, u, STAPEL - 5 - s)
    if f >= KOMMT:
        x = wegpunkt(f, ((KOMMT, -8), (KOMMT + 22, 10)))
        lacht = f >= SCHAUT + 18
        kind(b, x, 13, f, geht=f < KOMMT + 22, farben=KIND, mund="lacht" if lacht else "o", froh=f >= SCHAUT + 24)
        fernsteuerung(b, round(x), f, False)
        if f >= SCHAUT + 26:
            herzchen(b, 47, 0 + (f // 10) % 2)


def fernsteuerung(b, x, f, sendet):
    """Hellgrauer Kasten mit zwei Knöpfen und Antenne in den Händen; beim Lenken gehen helle Funkwellen davon aus."""
    x = round(x)
    b.rechteck(x + 3, 9, 3, 1, KIND["j"])
    b.rechteck(x + 5, 8, 5, 3, (176, 186, 220))
    b.setze(x + 6, 9, ROT)
    b.setze(x + 8, 9, (20, 120, 70))
    b.rechteck(x + 4, 10, 2, 1, HAUT)
    b.rechteck(x + 9, 5, 1, 3, (206, 214, 240))
    if sendet:                                           # Funkwellen, erst die kleine, dann die große
        k = (f // 4) % 4
        for q, r in ((2, -1), (3, 0), (2, 1)) if k == 1 else ((4, -2), (5, -1), (5, 0), (5, 1), (4, 2)) if k == 2 else ():
            b.setze(x + 9 + q, 4 + r, (190, 226, 255))


def krach(b, u, x):
    """Rumms: ein gelber Zackenstern blitzt auf."""
    if 0 <= u < 7:
        for k in range(8):
            w = k * math.pi / 4
            for q in range(2, 3 + min(u, 3)):
                b.setze(x + q * math.cos(w), 9 + q * math.sin(w), GELB if q < 4 else WEISS)


bilder = gerafft(sparblende(szene("kammer", [], [], ende=ENDE, extra=extra)), 206)
