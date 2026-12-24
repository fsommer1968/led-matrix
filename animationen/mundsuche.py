"""Der große Kater hat keinen Mund und kann nicht einmal miauen, da probieren ihm die Ziffern vom Türchen eine nach der anderen. Mit der 1 schaut er streng und mit der 0 erschrocken. Dann kippt die 3 um, und die passt genau unter seine Nase, und er schnurrt und lacht."""
import math

from basis import SCHRIFT
from szene import szene
from _beiwerk import frage, herz
from _buehne import weich
from _figurinen import zittern
from _form import oval, strich
from _gestalten import huepft, maus
from _krimskrams import dreh
from _raffen import gerafft
from _schatulle import DUNKEL
from _setzkasten import herzchen, nacht
from _stell import zu

NAME = "mundsuche"
TITEL = "Der Kater sucht einen Mund"
MODELL = "Opus 5.6"

FELL, STREIF, CREME, ROSA = (255, 140, 40), (206, 92, 24), (255, 245, 230), (255, 90, 130)
FARBE = {"1": (120, 10, 56), "k": (120, 10, 56), "z": (255, 120, 150)}
KX, MY = 16, 12                                         # Mitte des Kopfs und Höhe des Mundes
TX = 45                                                 # Mitte des Türchens
MUSTER = {"1": ["..1..", ".11..", "1.1..", "..1..", "..1..", "..1..", "..1.."],
          "0": [".111.", "1...1", "1...1", "1...1", "1...1", "1...1", ".111."], "3": [q.replace("0", ".") for q in SCHRIFT["3"]]}
AUF = (("1", 32, 48, 78, 92), ("0", 102, 118, 148, 162), ("3", 174, 196, 999, 1010))   # springt los, sitzt, geht, ist daheim
ENDE = 262


def hinten(bild, f, leer):
    nacht(bild, leer, ((62, 2),))


def gesicht(b, f, lage):
    x = KX + (zittern(f) if 14 <= f < 28 else 0)
    for s in (-1, 1):
        for k in range(6):
            b.rechteck(x + s * 9 - (3 - k // 2) + s * (2 - k // 2), 5 - k, 7 - 2 * (k // 2) - (k == 5), 1, FELL)
        for k in range(3):
            b.rechteck(x + s * 10 - 1, 4 - k, 3 - (k == 2), 1, (255, 150, 160))
    oval(b, x, 8.5, 13, 7.4, FELL)
    for dx in (-3, 0, 3):
        b.rechteck(x + dx, 1, 1, 3 if dx == 0 else 2, STREIF)
    oval(b, x, 12, 6.4, 3.4, CREME)
    for s in (-1, 1):
        for k in (0, 1):
            strich(b, [(x + s * 9, 10 + k), (x + s * 15, 9 + 3 * k)], CREME)
        ex = x + s * 6
        if lage == "froh" and (f // 14) % 3 != 2 or zu(f, 60, 4):
            b.rechteck(ex - 1, 5, 3, 1, DUNKEL)
            if lage == "froh":
                b.setze(ex - 2, 6, DUNKEL)
                b.setze(ex + 2, 6, DUNKEL)
            continue
        weit = lage == "schreck"
        oval(b, ex, 6, 3 if weit else 2.6, 3 if weit else 2.2, (190, 255, 150))
        b.rechteck(ex - (s > 0), 5, 2, 2 if weit else 3, DUNKEL)
        if lage == "streng":                            # finstere Lider
            b.rechteck(ex - 3, 3, 7, 2, STREIF)
            b.rechteck(ex - 3 if s > 0 else ex + 1, 5, 3, 1, STREIF)
    b.rechteck(x - 1, 8, 3, 1, ROSA)
    b.setze(x, 9, ROSA)


def extra(bild, f, leer):
    lage = "ohne"
    for z, ab, an, los, heim in AUF:
        if an <= f < los:
            lage = {"1": "streng", "0": "schreck", "3": "froh"}[z]
    gesicht(bild, f, lage)
    # ein helles Türchen, das zwischen zwei Ziffern umklappt
    n = 0 if f < AUF[0][4] + 6 else 1 if f < AUF[1][4] + 6 else 2
    if lage == "ohne" and (10 <= f < 32 and (f // 5) % 2):      # hier fehlt etwas
        for x in (KX - 3, KX - 2, KX, KX + 2, KX + 3):
            bild.setze(x, MY + (0 if x != KX else 1), (200, 90, 120))
    halb = 7
    for k in (0, 1):
        u = f - AUF[k][4] - 1
        if 0 <= u < 11:
            halb = round(7 * abs(math.cos(math.pi * u / 10)))
    bild.rechteck(TX - halb, 1, 2 * halb + 1, 13, (255, 160, 60))
    if halb > 1:
        bild.rechteck(TX - halb + 1, 2, 2 * halb - 1, 12, (255, 224, 130))
    if f >= AUF[2][2] + 12:
        herz(bild, TX, 5, (240, 40, 90), gross=True)
    z, ab, an, los, heim = AUF[n]
    p = weich(f, ab, an) - weich(f, los, heim)
    muster = MUSTER[z]
    if halb >= 5:
        x = TX + (KX - TX) * p + (zittern(f) if ab - 10 <= f < ab else 0)
        y = 7 + (MY + 0.5 * (z == "1") - 7) * min(1, 1.6 * p)     # erst hinunter, dann unter den Augen hinüber
        w = 0 if z == "0" else math.pi / 2 * min(1, 1.5 * p)
        if z == "0" and p > 0.6:                        # der runde Mund ist ein wenig kleiner
            muster = [".111.", "1kkk1", "1kkk1", "1zzz1", ".111."]
        if z == "1" and p > 0.98:                       # ein strenger Strich
            bild.rechteck(KX - 3, MY, 7, 1, FARBE["1"])
        elif w > 0.02:
            dreh(bild, round(x), min(12, round(y)), muster, FARBE, w)
        else:
            bild.figur(round(x) - 2, round(y) - len(muster) // 2, muster, FARBE)
    # die Maus schubst jede Ziffer an
    froh = f >= AUF[2][2]
    hop = 2 if any(ab - 2 <= f < ab + 6 or heim <= f < heim + 6 for _, ab, _, _, heim in AUF) else huepft(f, 2, 9) if froh else 0
    maus(bild, 58, 13 - hop, f, links=True, schal=(90, 210, 255))
    if 12 <= f < 28:
        frage(bild, 32, 1)
    if froh and f >= AUF[2][2] + 8:
        herzchen(bild, 57, 2 - (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 205)
