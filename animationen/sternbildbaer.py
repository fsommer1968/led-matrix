"""Der kleine Bär sitzt in der Silvesternacht allein im Schnee, da verbinden sich über ihm die Sterne zu einem großen Sternenbären. Der steigt vom Himmel, tanzt mit ihm durch den Schnee und klettert nach dem letzten Funken wieder hinauf und winkt."""
import math

from szene import eff, szene
from _buehne import draussen, rakete, weich
from _form import mal, strich
from _stell import zu

NAME = "sternbildbaer"
TITEL = "Der Sternenbär"
MODELL = "Opus 5.6"

HIMMEL = (12, 18, 76)
LINIE, STERN, FUELLE = (110, 160, 255), (255, 246, 180), (30, 48, 150)
PETZ = [".b...b.", "bobbbob", ".bbbbb.", ".kbbbk.", ".bnnnb.", "..nkn..", ".bbbbb.", "bboooob", "bboooob", ".bb.bb."]
PC = {"b": (186, 110, 50), "o": (240, 185, 115), "n": (250, 215, 160), "k": (20, 12, 20)}
# der Umriss des Sternenbären, von vorn, um die Mitte seiner Füße
UMRISS = [(-6, -11), (-5, -13), (-3, -12), (3, -12), (5, -13), (6, -11), (5, -8), (8, -5), (7, -3), (5, -4), (5, 0), (1, 0), (0, -2), (-1, 0), (-5, 0), (-5, -4), (-7, -3), (-8, -5), (-5, -8)]
VERBINDET, FERTIG, STEIGT, UNTEN, TANZ, LETZTE, HINAUF, OBEN, ENDE = 30, 78, 90, 112, 118, 186, 198, 218, 250
KLEIN = 0.72                                            # so weit weg wirkt er am Himmel


def hinten(bild, f, leer):
    draussen(bild, leer, himmel=HIMMEL)
    for t, x, y, c in ((TANZ - 2, 6, 4, (255, 90, 130)), (TANZ + 16, 59, 4, (90, 220, 255)), (TANZ + 34, 6, 4, (255, 215, 80)), (TANZ + 52, 59, 4, (120, 240, 130))):
        rakete(bild, f, t - 12, x, y, c, 4)


def lage(f):
    """(Mitte, Fußzeile, Größe, Schwung) des Sternenbären."""
    if f < STEIGT:
        return 47, 10, KLEIN, 0
    if f < HINAUF:
        p = weich(f, STEIGT, UNTEN)
        u = f - TANZ
        if 0 <= u < LETZTE - TANZ:
            a = 1 - weich(f, LETZTE - 14, LETZTE)       # am Ende klingt der Tanz aus
            return 39 + 4 * a * math.sin(u * 0.12), 13 - 1.6 * a * abs(math.sin(u * math.pi / 14)), 1, a * math.sin(u * math.pi / 14)
        return 47 - 8 * p, 10 + 3 * p, KLEIN + (1 - KLEIN) * p, math.sin(f * 0.5) if f < UNTEN else 0
    p = weich(f, HINAUF, OBEN)
    return 39 + 8 * p, 13 - 3 * p, 1 - (1 - KLEIN) * p, math.sin(f * 0.5) if f < OBEN else 0


def punkte(f):
    x, y, g, schwung = lage(f)
    liste = []
    for n, (dx, dy) in enumerate(UMRISS):
        if n in (10, 11) and schwung > 0.3 or n in (13, 14) and schwung < -0.3:
            dy -= 1.5                                   # er hebt ein Bein
        if n in (7, 8):                                 # der freie Arm
            if f >= OBEN and (f // 8) % 2 or TANZ <= f < LETZTE and schwung > 0:
                dy -= 3
        liste.append((x + dx * g, max(0, y + dy * g)))
    return liste


def sternenbaer(bild, f):
    ps = punkte(f)
    n = len(ps) * weich(f, VERBINDET, FERTIG)
    if f >= FERTIG:                                     # innen schimmert er blau
        for y in range(16):
            xs = []
            for (x0, y0), (x1, y1) in zip(ps, ps[1:] + ps[:1]):
                if (y0 <= y + 0.01) != (y1 <= y + 0.01):
                    xs.append(x0 + (x1 - x0) * (y + 0.01 - y0) / (y1 - y0))
            xs.sort()
            for a, b in zip(xs[::2], xs[1::2]):
                bild.rechteck(round(a), y, max(0, round(b) - round(a)) + 1, 1, FUELLE)
    for k, (a, b) in enumerate(zip(ps, ps[1:] + ps[:1])):
        q = min(1, max(0, n - k))
        if q > 0:
            strich(bild, [a, (a[0] + (b[0] - a[0]) * q, a[1] + (b[1] - a[1]) * q)], LINIE)
    for k, (x, y) in enumerate(ps):
        if f < VERBINDET and (f // 8 + k) % 6 == 0:
            bild.setze(x, y, (130, 130, 170))
        elif k % 2 == 0 or f < FERTIG:
            bild.setze(x, y, STERN)
    x, y, g, _ = lage(f)                                # Augen und Nase sind auch Sterne
    if not (f >= FERTIG and zu(f, 44)):
        bild.setze(x - 2.4 * g, y - 9 * g, STERN)
        bild.setze(x + 2.4 * g, y - 9 * g, STERN)
    if f >= FERTIG - 8:
        bild.rechteck(round(x) - (1 if g > 0.9 else 0), round(y - 6.6 * g), 3 if g > 0.9 else 1, 1, STERN)


def petz(bild, f):
    x, hoch = 11, 0
    z = list(PETZ)
    if TANZ <= f < LETZTE:                              # sie tanzen Tatze an Tatze
        u = f - TANZ
        a = 1 - weich(f, LETZTE - 14, LETZTE)
        x = 23 + 4 * a * math.sin(u * 0.12)
        hoch = 2 * a * abs(math.sin(u * math.pi / 14))
    elif FERTIG <= f < TANZ:
        x = 11 + 12 * weich(f, UNTEN - 10, TANZ)
        hoch = 1.6 * abs(math.sin(f * 0.3)) if f < STEIGT + 6 else 0
    elif f >= LETZTE:
        x = 23 - 8 * weich(f, HINAUF, OBEN)
        if f >= OBEN and (f // 9) % 2:                  # er winkt zurück
            z[6], z[5] = ".bbbbbb", "..nkn.b"
    if f < VERBINDET and f % 40 > 24:
        z[3] = ".bbbbb."                                # er seufzt mit geschlossenen Augen
    elif zu(f, 50, 40) or TANZ <= f < LETZTE and (f // 14) % 2:
        z[3] = z[3].replace("k", "n")
    mal(bild, x, 13 - hoch, z, PC)


def extra(bild, f, leer):
    sternenbaer(bild, f)
    petz(bild, f)


bilder = szene("kammer", [], [eff("ausruf", FERTIG - 6, 14, 20, 2), eff("herz", TANZ + 14, 26, 30, 3), eff("herz", OBEN + 2, 24, 28, 5)], ende=ENDE, hinten=hinten, extra=extra)
