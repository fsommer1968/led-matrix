"""Die grüne Schlange kriecht durch den Schnee und verschluckt eine rote Kerze nach der anderen, und jedes Mal macht es plopp, sie wird ein Stück länger, und die Kerze steht brennend auf ihrem Rücken. Da schnappt sie noch nach etwas Grünem, doch es ist ihr eigener Schwanz, und nun liegt sie da wie ein Adventskranz, um den die Mäuse tanzen."""
import math

from szene import szene
from _beiwerk import ausruf, herz
from _buehne import huepft, scheibe, weich
from _form import mal
from _gestalten import maus
from _raffen import gerafft
from _stell import zu

NAME = "kranzschlange"
TITEL = "Die Schlange im Kerzenschein"
MODELL = "Opus 5.6"

FELD, FELD_H = (74, 92, 176), (150, 170, 235)
GRUEN, GRUEN_D, KOPF = (30, 170, 70), (0, 116, 52), (90, 220, 90)
CX, CY, RX, RY = 32, 9.4, 18, 3.6
ANLAUF = 40                                             # so weit kriecht sie, bis der Kreis beginnt
TEMPO = 0.92
BISS, ENDE = 142, 254


def _weg():
    """Punkte im Abstand 1: von links herein, dann immer im Kreis herum (gegen den Uhrzeigersinn gesehen von unten)."""
    fein = [(CX - ANLAUF + 0.25 * k, CY + RY + 0.8 * math.sin(k * 0.1) * (1 - k / (4 * ANLAUF))) for k in range(4 * ANLAUF)]
    fein += [(CX + RX * math.sin(w * 0.005), CY + RY * math.cos(w * 0.005)) for w in range(4 * 1257)]
    punkte, rest = [fein[0]], 0
    for a, b in zip(fein, fein[1:]):
        rest += math.hypot(b[0] - a[0], b[1] - a[1])
        if rest >= 1:
            punkte.append(b)
            rest -= 1
    return punkte


WEG = _weg()
UMFANG = round(sum(math.hypot(RX * (math.sin((w + 1) * 0.01) - math.sin(w * 0.01)), RY * (math.cos((w + 1) * 0.01) - math.cos(w * 0.01))) for w in range(628)))
START = 17
WUCHS = (UMFANG - START - 5) / 4                        # so viel wächst sie je Kerze
KERZEN = (24, ANLAUF + 9, ANLAUF + 34, ANLAUF + 55)     # an diesen Stellen des Weges stehen sie


def ort(s):
    if s < 0:
        return WEG[0][0] + s, WEG[0][1]
    return WEG[min(len(WEG) - 1, int(s))]


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, FELD)
        for x, y in ((5, 3), (14, 7), (59, 6), (50, 1), (24, 1), (3, 11), (61, 12)):
            b.rechteck(x, y, 2, 1, FELD_H)


def kerze(b, x, y, f, k, h=3):
    """Rote Kerze, 2 breit; y = unterste Zeile."""
    x, y = round(x), round(y)
    b.rechteck(x, y - h + 1, 2, h, (240, 40, 50))
    b.setze(x, y - h + 1, (255, 150, 140))
    b.rechteck(x, y - h, 2, 1, (255, 150, 30))
    b.setze(x + (f // 6 + k) % 2, y - h, (255, 235, 120))
    b.setze(x + (f // 6 + k) % 2, y - h - 1, (255, 225, 90))


def extra(bild, f, leer):
    s = TEMPO * f if f < BISS else TEMPO * BISS
    # Kerzen, die noch im Schnee stehen
    hinter = []
    lang = START
    dranne = []
    for k, sk in enumerate(KERZEN):
        gefressen = sk / TEMPO + 1
        if f < gefressen:
            hinter.append((ort(sk), k))
        else:
            p = weich(f, gefressen, gefressen + 14)
            lang += WUCHS * p
            dranne.append([k, 7, gefressen])
            for d in dranne[:-1]:
                d[1] += WUCHS * p
    for (x, y), k in sorted(hinter, key=lambda q: q[0][1]):
        kerze(bild, x, y - 0.6, f, k)
    if f >= BISS - 8:                                   # das letzte Stück: sie erwischt den Schwanz
        lang += 5 * weich(f, BISS - 8, BISS)
    # der Leib, hinten zuerst
    teile = []
    for n in range(int(lang), -1, -1):
        x, y = ort(s - n)
        teile.append((y, x, n))
    teile.sort(key=lambda q: q[0])
    for y, x, n in teile:
        duenn = lang - n < 4 and f < BISS
        q = int(s - n) if f < BISS else n
        c = GRUEN if (n // 3) % 2 else GRUEN_D
        if duenn:
            bild.rechteck(round(x), round(y), 1, 1 + (lang - n > 2), c)
        else:
            scheibe(bild, round(x), round(y), 1, c)
            if q % 4 == 0:                              # Tannennadeln
                bild.setze(round(x) - 1, round(y) - 1, GRUEN)
                bild.setze(round(x) + 1, round(y) + 1, GRUEN)
    # die Kerzen auf dem Rücken
    for k, d, t in sorted(dranne, key=lambda q: ort(s - q[1])[1]):
        u = f - t
        if u < 5:
            continue
        x, y = ort(s - d)
        h = 1 if u < 7 else 2 if u < 9 else 3
        kerze(bild, round(x), round(y) - 1 - (1 if 7 <= u < 10 else 0), f, k, h)
    # der Kopf
    x, y = ort(s)
    dx = ort(s + 2)[0] - ort(s - 2)[0]
    links = dx < 0
    nah = any(0 < sk - s < 9 for sk in KERZEN) or BISS - 14 < f < BISS + 4
    z = [".hhh.", "hhwkh", "hhhhh", ".hhr."] if not nah else [".hhh.", "hhwkh", "hhrr.", ".hhhh"]
    if zu(f, 46, 20) or f > BISS + 6 and (f // 12) % 3 == 0:
        z[1] = "hhhhh"
    mal(bild, round(x) + 0.5, round(y) + 1, z, {"h": KOPF, "w": (255, 255, 255), "k": (10, 20, 30), "r": (240, 50, 80)}, links)
    if not nah and f < BISS and (f // 6) % 3 == 0:
        bild.setze(round(x) + (-3 if links else 3), round(y) + 1, (255, 60, 90))
    if BISS - 2 <= f < BISS + 16:
        ausruf(bild, round(x) + (-6 if links else 6), max(0, round(y) - 5))
    # eine rote Schleife vorn, und die Mäuse tanzen
    if f >= BISS + 18:
        y = 13
        for dx, dy in ((-2, -1), (-2, 0), (-2, 1), (-1, 0), (1, 0), (2, -1), (2, 0), (2, 1)):
            bild.setze(CX + dx, y + dy, (240, 40, 60))
        bild.setze(CX, y, (255, 215, 80))
    if f >= BISS + 8:
        for k, (von, nach) in enumerate(((-6, 6), (70, 58))):
            q = weich(f, BISS + 8 + 4 * k, BISS + 30 + 4 * k)
            maus(bild, von + (nach - von) * q, 14 - huepft(f + 5 * k, 2, 8), f, links=k == 1, versatz=8 * k)
    if f >= BISS + 34:
        herz(bild, CX, 8 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
