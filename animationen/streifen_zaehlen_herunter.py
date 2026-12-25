"""Das große Zebra schüttelt sich, und seine schwarzen Streifen rutschen durcheinander und werden zu einer 3. Es schüttelt sich noch einmal, und da steht eine 2 auf seinem Bauch und dann eine 1. Bei der Null leuchten alle Streifen auf einmal bunt auf, und die Maus tanzt mit dem Regenbogenzebra unter dem Feuerwerk."""
from szene import szene
from _brotdose import himmelsfeuer
from _gestalten import huepft, maus
from _kramkiste import winternacht
from _raffen import gerafft
from _stell import zu

NAME = "streifen_zaehlen_herunter"
TITEL = "Die Streifen zählen herunter"
MODELL = "Opus 5.6"

HIMMEL = (34, 60, 160)
WEISS, S, K = (252, 253, 255), (22, 16, 54), (22, 16, 54)
T3, T2, T1, T0, KNALL, ENDE = 36, 82, 128, 174, 202, 304
WUSCHEL = 14                                            # so lange schüttelt es sich vor jeder Ziffer
BUNT = ((255, 70, 90), (255, 160, 40), (250, 200, 0), (90, 220, 110), (90, 180, 255), (220, 120, 255))
ZIFFERN = {"3": ["####.", "...##", "...##", ".###.", "...##", "...##", "####."], "2": [".###.", "##.##", "...##", "..##.", ".##..", "##...", "#####"],
           "1": ["..##.", ".###.", "..##.", "..##.", "..##.", "..##.", ".####"], "0": [".###.", "##.##", "##.##", "##.##", "##.##", "##.##", ".###."]}
X0, X1 = 13, 42                                         # Leib von Spalte zu Spalte
ZX = 25                                                 # hier steht die Ziffer auf dem Bauch


def leib(x, y):
    """Gehört der Punkt zum runden Leib (Zeilen 3 bis 11)?"""
    if not (X0 <= x <= X1 and 3 <= y <= 11):
        return False
    rand = min(x - X0, X1 - x)
    return not (rand == 0 and y in (3, 4, 10, 11) or rand == 1 and y in (3, 11))


def zebra(b, f, ziffer, wuschelt, bunt, hop):
    w = (0, 1, 0, -1)[(f // 2) % 4] if wuschelt else 0
    y0 = -hop
    farbe = (lambda x: BUNT[(x // 4 + f // 6) % 6]) if bunt else (lambda x: S)
    for x in (16, 21, 34, 39):                          # Beine mit Ringeln
        b.rechteck(x, 11 + y0, 3, 3, WEISS)
        b.rechteck(x, 12 + y0, 3, 1, farbe(x))
        b.rechteck(x, 13 + y0, 3, 1, (150, 130, 200))
    b.rechteck(X0 - 2 + w, 5 + y0, 2, 1, WEISS)         # Schwanz
    b.rechteck(X0 - 3 + w, 6 + y0, 1, 3, WEISS)
    b.rechteck(X0 - 3 + w, 9 + y0, 1, 2, farbe(0))
    for y in range(3, 12):
        for x in range(X0, X1 + 1):
            if not leib(x, y):
                continue
            c = WEISS
            if wuschelt:                                # die Streifen rutschen durcheinander
                if (x * 5 + (f // 2) * 7 + (y // 3) * 3) % 11 < 4:
                    c = S
            elif ziffer:
                r, s = y - 4, x - ZX
                if 0 <= r < 7 and 0 <= s < 5:
                    if ZIFFERN[ziffer][r][s] == "#":
                        c = farbe(x)
                elif not ZX - 2 <= x < ZX + 7 and (x + 2) % 4 < 2:
                    c = farbe(x)
            elif (x + 2) % 4 < 2:
                c = farbe(x)
            b.setze(x + w, y + y0, c)
    # Hals und Kopf nach rechts oben
    for k in range(6):
        b.rechteck(38 + k + w, 6 - k + y0, 6, 2, WEISS if k % 2 else farbe(4 * k))
    b.rechteck(43 + w, 1 + y0, 8, 5, WEISS)
    b.rechteck(50 + w, 2 + y0, 4, 4, (176, 156, 220))
    b.setze(52 + w, 3 + y0, S)
    for k in range(4):                                  # Mähne
        b.rechteck(42 - 2 * k + w, 0 + k + y0, 2, 2, farbe(4 * k + 2))
    b.rechteck(44 + w, 0 + y0, 2, 1, WEISS)
    if wuschelt or zu(f, 54, 20) or bunt and (f // 9) % 2:
        b.rechteck(47 + w, 3 + y0, 2, 1, K)
    else:
        b.rechteck(47 + w, 2 + y0, 2, 2, K)
        b.setze(48 + w, 2 + y0, WEISS)


def extra(bild, f, leer):
    winternacht(bild, leer, ((3, 1), (24, 0), (7, 6)), HIMMEL)
    ziffer, wuschelt = None, False
    for z, t in (("3", T3), ("2", T2), ("1", T1), ("0", T0)):
        if f >= t:
            ziffer = z
        if t - WUSCHEL <= f < t:
            wuschelt = True
    bunt = f >= KNALL
    if f >= KNALL + 22:                                 # die Null löst sich auf: lauter bunte Streifen
        ziffer = None
    zebra(bild, f, ziffer, wuschelt, bunt, 0)
    hop = 0
    for t in (T3, T2, T1, T0):
        if t <= f < t + 12:
            hop = huepft(f - t, 3, 12)
    if bunt:
        hop = huepft(f, 1, 10)
    maus(bild, 58, 13 - hop, f, links=True, schal=(255, 90, 110))
    if bunt:
        himmelsfeuer(bild, f, ((KNALL, 59, 3, 3, (255, 90, 120)), (KNALL + 28, 59, 3, 3, (255, 214, 60)), (KNALL + 56, 59, 3, 3, (110, 220, 255))), HIMMEL)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 206)
