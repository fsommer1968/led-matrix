"""Ein kleiner Funke tanzt durch die dunkle Nacht und zieht einen leuchtenden Strich hinter sich her, und die Maus rätselt, was es werden soll. Zwei spitze Ohren, ein runder Rücken, ein langer Schwanz, und fertig ist ein Kater aus Licht. Er macht die Augen auf, schaut den Funken an, und der hüpft ihm mitten ins Herz, und nun leuchtet er von innen."""
import math

from szene import szene
from _beiwerk import ausruf, frage
from _buehne import weich
from _gestalten import huepft, maus
from _naehkaestchen import funkelstern
from _raffen import gerafft
from _setzkasten import herzchen, nacht

NAME = "leuchtkater"
TITEL = "Ein Kater aus Licht"
MODELL = "Opus 5.6"

STERNE = ((3, 2), (61, 9))
STRICH, WARM = (255, 224, 90), (214, 96, 24)
# der Umriss in einem Zug: Kinn, Gesicht, linkes Ohr, rechtes Ohr, Rücken, Schwanz hin und her, Hinterbein, Bauch, Vorderbein
KOPF = [(30, 10), (22, 10), (19, 8), (19, 5), (20, 1), (23, 3), (29, 3), (32, 1), (33, 5)]
RUECKEN = [(36, 5), (40, 4), (46, 4), (50, 6), (52, 9)]
SCHWANZ = [(55, 8), (57, 5), (56, 2)]
UNTEN = [(52, 9), (52, 13), (48, 13), (47, 11), (38, 11), (37, 13), (33, 13), (33, 9), (30, 10)]
HX, HY = 42, 8                                          # hier sitzt sein Herz
BEGINN, FERTIG, AUGEN, SCHAUT, SCHNAPP, VOLL, ENDE = 14, 122, 134, 150, 182, 196, 262


def hinten(bild, f, leer):
    nacht(bild, leer, STERNE)


def schwanz(f):
    """Der Schwanz wedelt, sobald der Kater lebt."""
    w = math.sin((f - AUGEN) * 0.16) if f >= AUGEN else 0
    return [(x + w * d, y) for (x, y), d in zip(SCHWANZ, (0.4, 1.2, 2.4))]


def punkte(f):
    """Alle Bildpunkte des Umrisses der Reihe nach."""
    s = schwanz(f)
    weg = KOPF + RUECKEN + s + s[::-1] + UNTEN
    p = []
    for (x0, y0), (x1, y1) in zip(weg, weg[1:]):
        n = max(1, math.ceil(max(abs(x1 - x0), abs(y1 - y0))))
        for k in range(n):
            q = (round(x0 + (x1 - x0) * k / n), round(y0 + (y1 - y0) * k / n))
            if not p or p[-1] != q:
                p.append(q)
    return p + [KOPF[0]]


def innen(p):
    """Bildpunkte im Inneren des Umrisses."""
    rand, offen, aussen = set(p), [(0, 0)], {(0, 0)}
    while offen:
        x, y = offen.pop()
        for q in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
            if 0 <= q[0] < 64 and 0 <= q[1] < 15 and q not in aussen and q not in rand:
                aussen.add(q)
                offen.append(q)
    return [(x, y) for y in range(14) for x in range(64) if (x, y) not in aussen and (x, y) not in rand]


def extra(bild, f, leer):
    p = punkte(f)
    voll = weich(f, SCHNAPP + 2, VOLL)
    if voll > 0:                                        # das Licht breitet sich vom Maul her aus
        for x, y in innen(p):
            if math.hypot(x - HX, y - HY) <= 26 * voll:
                bild.setze(x, y, WARM)
    n = round(len(p) * weich(f, BEGINN, FERTIG)) if f < FERTIG else len(p)
    for x, y in p[:n]:
        bild.setze(x, y, STRICH)
    # sein Gesicht
    if f >= AUGEN:
        froh = f >= VOLL + 8
        zu_ = f < AUGEN + 6 or AUGEN + 10 <= f < AUGEN + 14 or froh and (f // 14) % 3 == 2
        for x in (22, 28):
            if zu_:
                bild.rechteck(x, 6, 3, 1, (120, 255, 140))
            else:
                bild.rechteck(x, 5, 3, 3, (120, 255, 140))
                bild.setze(x + 1, 6, (10, 14, 50))
        bild.rechteck(25, 8, 2, 1, (255, 110, 160))
    if f >= SCHNAPP:                                    # sein Herz klopft
        herzchen(bild, HX, HY - 2, (255, 230, 120) if f < VOLL else (255, 70, 120) if (f // 9) % 3 else (255, 160, 190))
    # der Funke
    if f < SCHNAPP:
        if f < BEGINN:
            x, y = KOPF[0]
            x, y = x - 10 * (1 - f / BEGINN), y - 6 * (1 - f / BEGINN)
        elif f < FERTIG:
            x, y = p[min(n, len(p) - 1)]
        elif f < SCHAUT:
            q = weich(f, FERTIG, FERTIG + 18)
            x, y = 30 + (13 - 30) * q, 10 - 6 * q + 3 * math.sin(math.pi * q)
        elif f < SCHNAPP - 16:
            x, y = 13 + 1.5 * math.sin(f * 0.3), 4 + 2 * math.sin(f * 0.22)
        else:                                           # in hohem Bogen über den Kopf ins Herz
            q = (f - SCHNAPP + 16) / 16
            x, y = 13 + (HX - 13) * q, 4 + (HY - 4) * q ** 3 - 4 * math.sin(math.pi * q)
        funkelstern(bild, x, y, (255, 190, 60) if (f // 2) % 2 else (255, 240, 160), (255, 255, 255))
        if (f // 2) % 2:
            for dx, dy in ((-2, -2), (2, 2), (2, -2), (-2, 2)):
                bild.setze(x + dx, y + dy, (255, 150, 60))
    # die Maus schaut zu
    froh = f >= VOLL + 4
    hop = huepft(f, 3, 9) if AUGEN <= f < AUGEN + 12 else huepft(f, 2, 9) if froh else 0
    maus(bild, 6, 13 - hop, f, schal=(255, 110, 170))
    if 40 <= f < 100 and (f // 30) % 2 == 1:
        frage(bild, 5, 2)
    if AUGEN + 2 <= f < AUGEN + 14:
        ausruf(bild, 6, 1)
    if f >= VOLL + 14:
        herzchen(bild, 11, 1 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 210)
