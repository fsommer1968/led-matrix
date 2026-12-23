"""Zwei Kinder knabbern von beiden Seiten am Lebkuchenhaus, und drinnen rennt der Bäckerwichtel hin und her und stellt eine neue Wand nach der anderen auf, bis er schwitzt. Doch das Haus wird immer schmaler, bis er zwischen den letzten beiden Wänden feststeckt, da knurrt ihm der Bauch, und er beißt selbst hinein, und das Dach fällt ihm als Hut auf den Kopf."""
import math

from szene import szene
from _beiwerk import tropfen
from _buehne import draussen, huepft, weich
from _figurinen import kind, wichtel
from _manege import herzen
from _raffen import gerafft
from _truhe import LAMPEN

NAME = "knusperhaus"
TITEL = "Das Knusperhaus wird schmaler"
MODELL = "Opus 5.6"

HIMMEL = (64, 116, 214)
LEB, LEB_D, GUSS = (226, 130, 60), (160, 76, 40), (255, 250, 245)
INNEN = (120, 40, 70)
LINKS, RECHTS = (13, 18, 23, 28), (50, 45, 40, 35)      # wo die Wände nacheinander stehen (linke Spalte; 3 breit)
FL, FR = (22, 56, 90), (38, 72, 106)                    # ab wann die Kinder sie auffressen
FRESS = 16
KNURRT, BEISST, WEG, DACH, ENDE = 142, 164, 194, 206, 254


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL)


def wand(b, x, rest, seite):
    """Lebkuchenwand, 3 breit, Zeilen 5 bis 13; rest = 1 (heil) bis 0 (aufgegessen); seite = von wo gebissen wird."""
    n = round((1 - rest) * 9)
    for y in range(5, 14):
        for k in range(3):
            q = k if seite < 0 else 2 - k               # die äußere Spalte zuerst
            r = (y * 5 + 3) % 9 // 3 + 3 * q
            if r >= n:
                b.setze(x + k, y, GUSS if (y - 5) % 4 == 0 and k == 1 else LEB if q < 2 else LEB_D)


def dach(b, x0, x1, y):
    """Dach aus Zuckerguss von Spalte x0 bis x1, unterste Zeile y."""
    y, halb = round(y), (x1 - x0) / 2
    m = (x0 + x1) / 2
    for k in range(4):
        w = halb + 1 - k * (halb + 1) / 4.2
        a, e = math.ceil(m - w), math.floor(m + w)
        b.rechteck(a, y - k, e - a + 1, 1, GUSS if k else LEB_D)
    for n, xx in enumerate(range(round(x0) + 1, round(x1), 3)):
        b.setze(xx, y - 1, LAMPEN[n % 5])


def kruemel(b, f, x, y):
    for k in range(3):
        u = (f + 4 * k) % 12
        b.setze(x + (k - 1) * (1 + u * 0.2), y + u * 0.3, LEB)


def extra(bild, f, leer):
    # welche Wand steht wo?
    nl, nr = sum(f >= t + FRESS for t in FL), sum(f >= t + FRESS for t in FR)
    lx, rx = LINKS[nl], RECHTS[nr]
    # das Dach rückt nach
    def rutscht(orte, zeiten):
        x = orte[0]
        for k, t in enumerate(zeiten):
            x += (orte[k + 1] - orte[k]) * weich(f, t + FRESS - 2, t + FRESS + 6)
        return x
    dl, dr = rutscht(LINKS, FL), rutscht(RECHTS, FR) + 2
    if f < BEISST:
        bild.rechteck(lx + 3, 5, rx - lx - 3, 9, INNEN)
    elif f < WEG:
        bild.rechteck(lx + 3, 5, rx - lx - 3, 9, INNEN)
    # die Wände: außen wird gefressen, innen steht schon die nächste
    for orte, zeiten, n, s in ((LINKS, FL, nl, -1), (RECHTS, FR, nr, 1)):
        rest = 1
        if n < 3 and f >= zeiten[n]:
            rest = 1 - (f - zeiten[n]) / FRESS
        if n == 3 and s > 0 and f >= BEISST:            # der Wichtel frisst die letzte rechte Wand selbst
            rest = 1 - (f - BEISST) / (WEG - BEISST)
            s = -1
        if n == 3 and s < 0 and orte is LINKS and f >= BEISST + 6:
            rest = 1 - (f - BEISST - 6) / (WEG - BEISST)
        if rest > 0:
            wand(bild, orte[n], rest, s)
        if n < 3 and f >= zeiten[n] + 6:
            wand(bild, orte[n + 1], 1, s)
    # der Wichtel rennt hin und her und trägt die nächste Wand
    halte = []
    for n in range(3):
        halte += [(FL[n] + 6, LINKS[n + 1] + 6), (FR[n] + 6, RECHTS[n + 1] - 4)]
    x, geht, links = 32, False, False
    voriger = (6, 32)
    for t, ziel in halte:
        if f >= t:
            x, voriger = ziel, (t, ziel)
        elif f >= voriger[0]:
            t0 = max(voriger[0] + 2, t - 14)
            x = voriger[1] + (ziel - voriger[1]) * weich(f, t0, t)
            geht, links = t0 <= f < t, ziel < voriger[1]
            if geht:                                    # die Platte unter dem Arm
                bild.rechteck(round(x) + (-5 if links else 3), 6, 2, 7, LEB)
            break
    if f >= FR[2] + 6:
        x = RECHTS[3] - 4 + (32 - RECHTS[3] + 4 + 0.5) * weich(f, FR[2] + 12, FR[2] + 22)
    knurrt = KNURRT <= f < BEISST
    beisst = BEISST <= f < WEG
    wy = 13 - (1 if beisst and (f // 4) % 2 else 0)
    # Dach: am Ende ein Hut
    fall = weich(f, WEG, WEG + 8)
    wichtel(bild, x, wy if f < DACH else 13, f, links=links and geht, geht=geht, froh=f >= DACH)
    if fall < 1:
        dach(bild, dl, dr, 4 + fall)
    else:
        dach(bild, dl, dr, 5)
    if FL[1] <= f < KNURRT and not geht:
        tropfen(bild, f, x + 3, 6, (190, 235, 255))
    if knurrt and (f // 4) % 2:                         # der Bauch knurrt
        for k, dy in enumerate((0, 1, 0)):
            bild.setze(x - 1 + k, 11 + dy, (255, 235, 90))
    # die Kinder
    for s, zeiten, w, farben in ((-1, FL, lx, None), (1, FR, rx + 2, {"r": (60, 200, 110), "b": (240, 90, 170)})):
        ziel = [o + (2 if s > 0 else 0) for o in (LINKS if s < 0 else RECHTS)]
        kx = ziel[0]
        for k, t in enumerate(zeiten):
            kx += (ziel[k + 1] - ziel[k]) * weich(f, t + FRESS, t + FRESS + 10)
        kx += s * 4 + s * 24 * (1 - weich(f, 0, 18))
        frisst = any(t <= f < t + FRESS for t in zeiten)
        lacht = f >= WEG
        if lacht:
            kx += s * 3 * weich(f, WEG, WEG + 10)
        geht_k = f < 18 or any(t + FRESS <= f < t + FRESS + 10 for t in zeiten)
        hoch = huepft(f + (0 if s < 0 else 5), 2, 9) if DACH <= f < 246 else (1 if frisst and (f // 3) % 2 else 0)
        kind(bild, kx, 13 - hoch, f, links=s > 0, geht=geht_k, froh=lacht, versatz=9 if s > 0 else 0, farben=farben)
        if frisst:
            kruemel(bild, f, kx - s * 3, 9)
    if beisst:
        kruemel(bild, f, 35, 9)
    if f >= DACH:
        herzen(bild, f, DACH, ((11, 4), (51, 4)), farbe=(255, 90, 130))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)
