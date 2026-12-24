"""Der Christbaum ist so verschneit, dass er ganz weiß ist, und Maus und Bär schauen zu ihm hinauf. Da schüttelt er sich wie ein nasser Hund, und nun ist er grün, und die beiden sind weiß wie zwei Schneemänner. Sie schauen verdutzt, schütteln sich auch, und schon ist der Baum wieder weiß."""
from szene import szene
from _beiwerk import ausruf
from _form import tannenbaum
from _gestalten import huepft, maus
from _kramkiste import winternacht
from _raffen import gerafft
from _rumpelkammer import brocken, lampen, maus_verschneit
from _stell import zu
from _wunderkammer import schaubaer

NAME = "baum_schuettelt_sich"
TITEL = "Der Baum, der sich wie ein Hund schüttelt"
MODELL = "Opus 5.6"

WEISS, HELLBLAU, GRUEN, HELL, DUNKEL = (246, 249, 255), (176, 196, 244), (0, 125, 50), (40, 180, 86), (24, 16, 44)
KRIBBELT, S1, GRUEN_AB, DA1, S2, WEISS_AB, DA2, ENDE = 34, 46, 58, 70, 118, 130, 144, 214
X, MX, BX = 32, 9, 55
LAMPEN = ((30, 3), (34, 4), (28, 10), (36, 10), (25, 11), (32, 12), (39, 12), (23, 12))
WEISSBAER = {"b": (246, 249, 255)}


def hinten(bild, f, leer):
    winternacht(bild, leer, ((2, 5), (62, 6)))


def extra(bild, f, leer):
    gruen = GRUEN_AB <= f < DA2 - 4
    # der Baum schüttelt sich: jede zweite Zeile schwingt zur anderen Seite
    wild = S1 <= f < S1 + 22
    dx = (1 if (f // 2) % 2 else -1) if wild else ((f // 3) % 2 if KRIBBELT <= f < S1 else 0)
    tannenbaum(bild, X + dx, 1, 12, GRUEN if gruen else WEISS, HELL if gruen else HELLBLAU)
    if not gruen:                                       # Schatten unter den verschneiten Zweigen
        for y, halb in ((5, 1), (9, 3), (12, 7)):
            bild.rechteck(X + dx - halb, y, 2 * halb + 1, 1, HELLBLAU)
    if gruen and f > DA1 or f >= DA2:
        lampen(bild, [(x + dx, y) for x, y in LAMPEN], f)
    # sein Gesicht
    kneift = wild or DA2 - 10 <= f < DA2 + 14 or zu(f, 48, 20)
    froh = f >= DA2 + 14
    for s in (-1, 1):
        x = X + dx + 2 * s
        if kneift or froh and (f // 9) % 2:
            bild.rechteck(x - (s < 0), 7, 2, 1, DUNKEL)
        else:
            bild.rechteck(x, 6, 1, 2, DUNKEL)
    bild.rechteck(X + dx - 1, 9, 3, 1, (220, 40, 80))
    # Schnee fliegt hin und später zurück
    if S1 + 4 <= f < DA1 + 12:
        u = f - S1 - 4
        brocken(bild, u, 14, ((26, 6), (24, 9), (27, 4), (22, 11), (25, 8), (28, 3), (23, 10), (26, 7)), (MX, 9, 3), 5)
        brocken(bild, u, 14, ((38, 6), (40, 9), (37, 4), (42, 11), (39, 8), (36, 3), (41, 10), (38, 7)), (BX, 8, 3), 5)
    if S2 + 4 <= f < DA2 + 12:
        u = f - S2 - 4
        brocken(bild, u, 14, ((9, 9), (11, 10), (8, 10), (12, 9), (10, 11), (9, 8), (12, 11), (8, 9)), (28, 7, 4), 5)
        brocken(bild, u, 14, ((55, 8), (53, 9), (57, 8), (52, 10), (56, 11), (54, 7), (53, 10), (57, 9)), (36, 7, 4), 5)
    # Maus und Bär
    voll = DA1 - 4 <= f < S2 + 12
    zappelt = (1 if (f // 2) % 2 else -1) if S2 <= f < S2 + 18 else 0
    hop = (lambda v: huepft(f + v, 2, 9)) if froh else (lambda v: 0)
    if voll:
        maus_verschneit(bild, MX + zappelt, 13, f)
        schaubaer(bild, BX + zappelt, 13, f, blick=-1, farben=WEISSBAER)
    else:
        maus(bild, MX + zappelt, 13 - hop(0), f, schal=(90, 210, 255))
        schaubaer(bild, BX + zappelt, 13 - hop(5), f, blick=-1, froh=froh)
    if DA1 + 6 <= f < DA1 + 30:
        ausruf(bild, MX, 2)
        ausruf(bild, BX, 0)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 190)
