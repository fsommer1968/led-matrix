"""Der Bär steht vor einem riesigen Eisblock und will ein Kunstwerk daraus machen. Er klopft und klopft, die Splitter fliegen, und der Block wird kleiner und kleiner, bis nur noch ein winziger Würfel übrig ist. Traurig schaut er ihn an, da kommt die Maus mit ihrem Glas, der Würfel plumpst hinein, und sie prostet ihm zu."""
from szene import szene
from _beiwerk import ausruf, baer
from _buehne import weich
from _figurinen import bogen
from _gestalten import huepft, maus
from _krimskrams import wegpunkt
from _manege import blase
from _raffen import gerafft
from _setzkasten import grosser_stern, herzchen, nacht
from _wunderkiste import spritzer

NAME = "eiswuerfel"
TITEL = "Der große Künstler"
MODELL = "Opus 5.6"

STERNE = ((3, 3), (45, 2), (60, 4))
EIS, EIS_H, EIS_D = (130, 205, 255), (225, 245, 255), (74, 150, 230)
DENKT, KOMMT, HACKT, ENDE = 34, 36, 62, 262
SCHLAEGE = (66, 78, 90, 102, 114, 126, 138)             # jeder Schlag macht den Block kleiner
MASSE = ((20, 13), (18, 11), (15, 10), (13, 8), (10, 7), (7, 5), (5, 4), (3, 3))
LINKS = 25                                              # die linke Kante bleibt beim Bären
SCHAU, GLAS, STEHT, PLUMPS, PROST = 146, 168, 190, 204, 216


def hinten(bild, f, leer):
    nacht(bild, leer, STERNE)


def block(b, x, y, breit, hoch):
    """Eisblock, linke Spalte x, unterste Zeile y, mit heller Kante und Glanz."""
    x, y = round(x), round(y)
    b.rechteck(x, y - hoch + 1, breit, hoch, EIS)
    b.rechteck(x, y - hoch + 1, breit, 1, EIS_H)
    b.rechteck(x + breit - 1, y - hoch + 2, 1, hoch - 1, EIS_D)
    if breit > 6:
        for k in range(min(breit, hoch) // 3):
            b.setze(x + 2 + k, y - hoch + 5 + min(breit, hoch) // 3 - k - 2, (255, 255, 255))


def hammer(b, x, y, schlag):
    """Kleiner Holzhammer: ausgeholt steil über der Tatze oder auf dem Eis."""
    stiel, kopf = (230, 170, 100), (190, 200, 226)
    if schlag:
        b.linie(x, y, x + 3, y - 1, stiel)
        b.rechteck(x + 4, y - 3, 2, 5, kopf)
    else:
        b.linie(x, y, x + 1, y - 4, stiel)
        b.rechteck(x - 1, y - 6, 5, 2, kopf)


def glas(b, x, y):
    """Glas mit grüner Limonade und geringeltem Strohhalm, 5 breit und 6 hoch."""
    x, y = round(x), round(y)
    b.rechteck(x - 2, y - 5, 5, 6, (214, 228, 255))
    b.rechteck(x - 1, y - 5, 3, 1, (14, 22, 84))
    b.rechteck(x - 1, y - 4, 3, 4, (110, 225, 110))
    for k in range(5):
        b.setze(x + 1, y - 5 - k, (255, 90, 110) if k % 2 else (255, 255, 255))


def extra(bild, f, leer):
    # was ist vom Block noch übrig?
    n = sum(1 for t in SCHLAEGE if f >= t + 4)
    breit, hoch = MASSE[n]
    if KOMMT <= f:
        x = LINKS + 40 * (1 - weich(f, KOMMT, KOMMT + 22))
        if f < PLUMPS - 10:
            block(bild, x, 13, breit, hoch)
    for k, t in enumerate(SCHLAEGE):                    # Splitter
        spritzer(bild, LINKS + 6 - k // 2, 13 - MASSE[k][1] + 2, f - t - 3, EIS_H, 7, 2.2, 14)
        spritzer(bild, LINKS + MASSE[k][0] - 2, 9, f - t - 3, EIS, 4, 1.8, 14)
    # der Bär mit dem Hammer
    traurig = SCHAU <= f < PLUMPS
    froh = f >= PROST
    baer(bild, 13, 13 - (huepft(f, 1, 9) if froh else 0), f, froh=froh, schreck=SCHAU - 4 <= f < SCHAU + 10)
    if HACKT - 8 <= f < SCHAU:
        schlag = any(t <= f < t + 6 for t in SCHLAEGE)
        hy = 8 if n < 5 else 10
        bild.rechteck(17, hy, 3, 2, (190, 114, 54))     # die Tatze hält den Stiel
        hammer(bild, 19, hy, schlag)
    elif SCHAU <= f < GLAS + 6:                         # weggelegt
        bild.rechteck(1, 12, 2, 2, (190, 200, 226))
        bild.rechteck(3, 13, 4, 1, (230, 170, 100))
    if traurig and f > SCHAU + 10:
        bild.setze(10, 7 + (f // 4) % 4, (150, 210, 255))
    if 8 <= f < DENKT:                                  # so soll es werden
        blase(bild, 32, 5, 7, 4.3, nach=(20, 6))
        grosser_stern(bild, 32, 5, (60, 140, 250))
    # die Maus mit dem Glas
    if f >= GLAS:
        gx = wegpunkt(f, ((GLAS, 62), (STEHT, 40)))
        glas(bild, gx, 13)
        maus(bild, gx + 7, 13 - (huepft(f, 2, 9) if froh else 0), f, links=True, schal=(90, 230, 140), zu_=froh and (f // 9) % 2 == 0)
    if PLUMPS - 10 <= f < PLUMPS:                       # der letzte Würfel hüpft hinein
        x, y = bogen((f - PLUMPS + 10) / 10, LINKS + 1, 13, 40, 9, 2.4)
        block(bild, x - 1, y, 3, 3)
    if f >= PLUMPS:
        spritzer(bild, 40, 7, f - PLUMPS, (150, 240, 150), 5, 1.6, 12)
        bild.rechteck(39, 9, 3, 2, EIS_H)
        bild.rechteck(39, 9, 2, 1, (255, 255, 255))
    if STEHT <= f < PLUMPS - 10:
        ausruf(bild, 47, 3)
    if froh:
        herzchen(bild, 27, 3 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 205)
