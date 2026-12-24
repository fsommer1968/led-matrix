"""Die Maus hat Hunger und knabbert ein Loch in das große weiße Blatt vom Bären, Reihe für Reihe, bis sie satt ist, und traurig steht er davor. Da schiebt er ein grünes Blatt dahinter, und auf einmal ist das Loch ein Christbaum, und die bunten Lichter gehen an."""
import math

from szene import szene
from _beiwerk import ausruf
from _buehne import weich
from _form import STUFEN
from _fundstuecke import hoch_dann_rueber
from _gestalten import huepft
from _krimskrams import wegpunkt
from _raffen import gerafft
from _schatulle import dunkle_maus
from _setzkasten import herzchen
from _stell import zimmer
from _wunderkammer import schaubaer

NAME = "knabberbaum"
TITEL = "Ein Loch wird Christbaum"
MODELL = "Opus 5.6"

WAND = (34, 48, 130)
BLATT, KANTE, GRUEN = (240, 244, 255), (176, 188, 226), (0, 156, 70)
MX, X0, X1 = 29, 12, 46                                 # Mitte des Lochs, linker und rechter Rand des Blatts
HALB = [STUFEN[k] for k in range(11)] + [1, 1]          # halbe Breite des Lochs je Zeile, ab Zeile 1
LICHTER = ((0, 4, 0), (-2, 6, 1), (2, 7, 2), (-3, 9, 3), (1, 9, 1), (4, 10, 0), (-5, 11, 2), (0, 11, 3))
FARBEN = ((255, 76, 90), (255, 220, 70), (120, 205, 255), (255, 130, 225))
HOCH, FRISST, SATT, UNTEN, BAER, DA, HOLT, SCHIEBT, STEHT, AN, ENDE = 10, 26, 118, 132, 126, 142, 164, 178, 204, 212, 272


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, (150, 90, 60), (100, 56, 50))
    for b in (bild, leer):                              # gestreifte Tapete: man sieht sie auch durch das Loch
        for x in range(1, 64, 4):
            b.rechteck(x, 0, 2, 14, (52, 72, 172))


def nager(b, x, y, f, links=False):
    """Die Maus, ein wenig dunkler: so sieht man sie vor dem weißen Blatt und vor der Wand."""
    dunkle_maus(b, x, y, f, links=links, schal=(255, 60, 130), fell=(150, 154, 200))


def extra(bild, f, leer):
    p = min(1, max(0, (f - FRISST) / (SATT - FRISST)))
    zeile = p * len(HALB)                               # so viele Reihen sind schon weg
    # hinter dem Blatt: Wand oder das grüne Blatt
    if f >= SCHIEBT:
        gx = round(wegpunkt(f, ((SCHIEBT, 68), (STEHT, MX - 10))))
        for x in range(max(0, gx), min(64, gx + 21)):
            if X0 <= x <= X1:
                for k, h in enumerate(HALB):
                    if abs(x - MX) <= h:
                        bild.setze(x, k + 1, GRUEN)
            else:
                bild.rechteck(x, 1, 1, 13, GRUEN)
    # das weiße Blatt mit dem Loch
    for y in range(0, 14):
        k = y - 1
        for x in range(X0, X1 + 1):
            weg = False
            if 0 <= k < len(HALB) and abs(x - MX) <= HALB[k]:
                if k < int(zeile):
                    weg = True
                elif k == int(zeile):                   # diese Reihe frisst sie gerade, hin oder her
                    q = (x - MX + HALB[k] + 0.5) / (2 * HALB[k] + 1)
                    weg = (q if k % 2 == 0 else 1 - q) < zeile - k
            if not weg:
                bild.setze(x, y, KANTE if x in (X0, X1) else BLATT)
    # die Maus knabbert sich von oben nach unten
    froh = f >= AN + 4
    if f < HOCH:
        nager(bild, 5, 13, f)
    elif f < FRISST:
        x, y = hoch_dann_rueber((f - HOCH) / (FRISST - HOCH), 5, 13, MX, 5)
        nager(bild, x, y, f)
    elif f < SATT:
        k = min(len(HALB) - 1, int(zeile))
        q = zeile - k
        weit = max(0, HALB[k] - 1)
        x = MX + (2 * q - 1) * weit * (1 if k % 2 == 0 else -1)
        nager(bild, x, min(13, max(4, k + 3)), f, links=k % 2 == 1)
        for n in range(3):                              # Schnipsel rieseln
            u = (f + 5 * n) % 15
            bild.setze(x + (n - 1) * 3 + (1 if n == 2 else -1) * (u // 5), min(13, k + 1 + u * 0.8), (120, 140, 214))
    elif f < UNTEN:
        x, y = MX + (5 - MX) * weich(f, SATT, UNTEN), 13 - 3 * math.sin(math.pi * (f - SATT) / (UNTEN - SATT))
        nager(bild, x, y, f, links=True)
    else:
        nager(bild, 5, 13 - (huepft(f, 2, 9) if froh else 0), f)
    # der Bär kommt, ist traurig und holt das grüne Blatt
    if f >= BAER:
        x = wegpunkt(f, ((BAER, 70), (DA, 55), (HOLT, 55), (SCHIEBT - 2, 74), (SCHIEBT, 90), (SCHIEBT + 1, 82), (STEHT, 55)))
        if f < STEHT and f >= SCHIEBT:
            x = max(55, gx + 25)
        traurig = DA <= f < HOLT
        schaubaer(bild, x, 13 - (huepft(f, 1, 9) if froh else 0), f, blick=-1, staunt=DA <= f < DA + 8, froh=froh)
        if DA + 6 <= f < HOLT:
            u = (f - DA) % 12
            bild.rechteck(51, 10 + u // 4, 1, 1, (130, 220, 255))
        if traurig and f < DA + 10:
            ausruf(bild, 55, 1)
    if f >= AN:                                         # die Lichter und der Stern
        for k, (dx, y, c) in enumerate(LICHTER):
            if f >= AN + 2 * k:
                bild.setze(MX + dx, y, FARBEN[c] if (f // 8 + k) % 3 else tuple(v * 3 // 5 for v in FARBEN[c]))
        for dx, dy in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)):
            bild.setze(MX + dx, 1 + dy, (255, 200, 40))
    if froh:
        herzchen(bild, 55, 0 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 205)
