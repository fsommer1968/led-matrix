"""Das Fenster ist ganz zugefroren, und die Maus kann nicht hinausschauen. Da drückt sich draußen eine schwarze Nase an die Scheibe, und eine rosa Zunge leckt einen Streifen nach dem anderen frei, und dahinter ist nur die dunkle Nacht. Als alles blank ist, taucht auf einmal der riesige Hund auf und lacht, und sie gibt ihm durch die Scheibe einen Kuss."""
import math

from szene import szene
from _beiwerk import ausruf, frage
from _buehne import weich
from _figurinen import zittern
from _form import oval
from _gestalten import huepft
from _krimskrams import wegpunkt
from _raffen import gerafft
from _schatulle import DUNKEL, dunkle_maus
from _setzkasten import herzchen
from _wunderkammer import SCHNAUZE, hundekopf

NAME = "freigeleckt"
TITEL = "Wer leckt da am Fenster?"
MODELL = "Opus 5.6"

HOLZ, BANK = (206, 130, 76), (150, 88, 56)
EIS, EIS_H, HIMMEL = (184, 214, 250), (232, 244, 255), (20, 40, 116)
X0, X1 = 3, 60                                          # die Scheibe
HX = 40                                                 # hier taucht der Hund auf
# (Bild, linke und rechte Spalte): vier Mal fährt die Schnauze hinauf und wieder hinunter
STREIFEN = ((38, 3, 17), (70, 18, 32), (100, 33, 46), (130, 47, 60))
HINAUF, HERUNTER = 15, 9
BLANK, TAUCHT, DA, KUSS, ENDE = 154, 168, 184, 208, 266


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, HOLZ)
        b.rechteck(X0, 0, X1 - X0 + 1, 14, EIS)
        b.rechteck(0, 14, 64, 1, HOLZ)
        b.rechteck(0, 15, 64, 1, BANK)


def rauhreif(x, y):
    """Eisblumen: ein paar hellere Büschel, immer an derselben Stelle."""
    for cx, cy, r in ((10, 3, 3), (24, 9, 4), (36, 2, 3), (47, 10, 4), (56, 4, 3)):
        if abs(x - cx) == abs(y - cy) and abs(x - cx) <= r or (x == cx or y == cy) and abs(x - cx) + abs(y - cy) <= r:
            return EIS_H
    return EIS


def schnauze(b, x, y, f):
    """Die Hundeschnauze, platt an der Scheibe: helle Lefzen, schwarze Nase und darunter die leckende Zunge; y = Mitte der Zunge."""
    x, y = round(x), round(y)
    oval(b, x, y - 3, 7, 4, SCHNAUZE)
    oval(b, x, y - 6, 3, 1.6, DUNKEL)
    b.rechteck(x - 2, y - 7, 2, 1, (150, 140, 180))
    b.rechteck(x, y - 4, 1, 2, DUNKEL)
    b.rechteck(x - 5, y - 2, 11, 1, (150, 20, 60))      # der offene Mund
    oval(b, x, y, 4.4, 2.4, (255, 120, 156))
    b.rechteck(x, y - 1, 1, 3, (232, 74, 122))


def extra(bild, f, leer):
    # draußen: die Nacht und zuletzt der Hund
    bild.rechteck(X0, 0, X1 - X0 + 1, 14, HIMMEL)
    for x, y in ((8, 2), (22, 5), (29, 1), (52, 3), (57, 9)):
        bild.setze(x, y, (190, 206, 255))
    if f >= TAUCHT:
        hundekopf(bild, HX, 24 - 18 * weich(f, TAUCHT, DA), augen="froh" if f >= KUSS + 6 and (f // 14) % 3 else "auf", mund="lacht" if f >= DA else "zu", blick=-1 if DA <= f < KUSS + 6 else 0)
    # Eis, wo die Zunge noch nicht war
    leckt = None
    for t, a, e in STREIFEN:
        zy = 22 - 23 * weich(f, t, t + HINAUF)          # Mitte der Zunge
        for y in range(14):
            if y < zy:
                for x in range(a, e + 1):
                    bild.setze(x, y, rauhreif(x, y))
        if t <= f < t + HINAUF + HERUNTER:
            mitte = (a + e) / 2 + (2 * math.sin((f - t) * 1.1) if f < t + HINAUF else 0)
            leckt = (mitte, zy if f < t + HINAUF else -1 + 24 * weich(f, t + HINAUF, t + HINAUF + HERUNTER))
    if leckt:
        schnauze(bild, *leckt, f)
    for x in (0, 1, 2, 61, 62, 63):
        bild.rechteck(x, 0, 1, 14, HOLZ)
    bild.rechteck(0, 14, 64, 1, HOLZ)
    bild.rechteck(0, 15, 64, 1, BANK)
    # die Maus auf der Fensterbank läuft ein Stück zur Seite und kommt zurück
    erster, zweiter = STREIFEN[0][0], STREIFEN[1][0]
    x = wegpunkt(f, ((erster + 4, 10), (erster + 12, 24), (zweiter - 6, 24), (zweiter + 2, 8), (DA + 8, 8), (KUSS, 21)))
    hop = 2 if erster + 2 <= f < erster + 8 or DA - 6 <= f < DA else huepft(f, 2, 8) if 14 <= f < 32 else huepft(f, 1, 10) if f >= KUSS + 8 else 0
    hell = f > zweiter - 2
    dunkle_maus(bild, x + (zittern(f) if erster + 12 <= f < zweiter - 6 else 0), 13 - hop, f, links=erster + 12 <= f < zweiter - 6, schal=(255, 70, 90),
                fell=(190, 194, 222) if hell else (112, 114, 158))
    if 14 <= f < 34:
        frage(bild, 14, 2, (30, 60, 160))
    if erster + 14 <= f < zweiter - 8:
        ausruf(bild, 25, 1, (230, 40, 70))
    if BLANK + 2 <= f < TAUCHT:
        frage(bild, 13, 2)
    if DA - 6 <= f < DA + 10:
        ausruf(bild, 14, 1)
    if f >= KUSS:
        herzchen(bild, 20, 1 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)
