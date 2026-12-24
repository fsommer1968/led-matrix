"""Drinnen feiern der kleine Bär und die Maus unter dem Christbaum, und draußen steht der Schneemann ganz allein in der Nacht und schaut traurig herüber. Sie machen ihm die Tür auf, doch in der Wärme fängt er gleich an zu tropfen. Da schieben die beiden den ganzen Baum zur Tür hinaus und feiern draußen bei ihm."""
from szene import szene
from _beiwerk import ausruf
from _gestalten import huepft, maus
from _kramkiste import winternacht
from _krimskrams import wegpunkt
from _manege import schneemann
from _raffen import gerafft
from _schatulle import sparblende
from _setzkasten import herzchen
from _spielkiste import baeumchen
from _wunderkammer import schaubaer
from _zettelkasten import tropfen_rollt

NAME = "fest_nach_draussen"
TITEL = "Ein Christbaum für den Schneemann"
MODELL = "Opus 5.6"

WAND, STEIN, TUER, BODEN, BODEN_D = (186, 70, 88), (232, 170, 126), (120, 66, 70), (206, 128, 76), (134, 80, 60)
TROPFT, AUF, NEIN, HIN, SCHIEBT, DA, ENDE = 30, 56, 92, 112, 130, 184, 262


def extra(bild, f, leer):
    cam = round(wegpunkt(f, ((SCHIEBT + 6, 0), (DA, 24))))
    offen = f >= AUF
    # die Stube links, die Wand mit der hohen Tür
    bild.rechteck(0, 0, max(0, 38 - cam), 14, WAND)
    bild.rechteck(0, 14, max(0, 38 - cam), 1, BODEN)
    bild.rechteck(0, 15, max(0, 38 - cam), 1, BODEN_D)
    w = 38 - cam
    bild.rechteck(w, 0, 4, 15, STEIN)
    bild.rechteck(w, 2, 4, 12, TUER if not offen else (14, 22, 84))
    if not offen:
        bild.rechteck(w + 1, 4, 2, 3, (255, 230, 140))
        bild.setze(w + 2, 9, (255, 214, 60))
    else:                                               # der Türflügel steht offen in der Stube, das Licht fällt hinaus
        bild.rechteck(w - 2, 2, 2, 12, TUER)
        bild.setze(w - 1, 9, (255, 214, 60))
        bild.rechteck(w, 14, 9, 1, (255, 230, 170))
    # der Schneemann
    froh = f >= DA
    sx = wegpunkt(f, ((AUF + 10, 55), (AUF + 20, 50), (NEIN, 50), (NEIN + 10, 55), (SCHIEBT + 14, 55), (DA - 8, 76)))
    hop = huepft(f, 1, 10) if froh else 0
    schneemann(bild, sx - cam, 13 - hop, f, traurig=not froh and f < SCHIEBT + 10, froh=froh)
    if TROPFT - 14 <= f < TROPFT + 14:
        tropfen_rollt(bild, 52, 6, f - TROPFT + 14)
    if AUF + 22 <= f < NEIN:                            # in der warmen Tür tropft er
        for k, x in enumerate((47, 50, 53)):
            u = (f - AUF - 22 + 5 * k) % 12
            bild.rechteck(x, 6 + u * 2 // 3, 1, 2, (90, 190, 255))
    # Bär und Maus, der Baum
    bx = wegpunkt(f, ((NEIN, 21), (NEIN + 8, 21), (HIN + 12, 3), (SCHIEBT, 3), (DA, 47)))
    tx = wegpunkt(f, ((SCHIEBT, 11), (DA, 56)))
    mx = wegpunkt(f, ((TROPFT + 6, 30), (AUF, 34), (NEIN + 4, 34), (HIN, 25), (SCHIEBT, 20), (DA, 65)))
    feiert = f < TROPFT or froh
    schaubaer(bild, bx - cam, 13 - (huepft(f, 2, 10) if feiert else 0), f, blick=1 if not froh else 0, froh=feiert)
    baeumchen(bild, tx - cam, 13, f, licht=True)
    links = NEIN + 4 <= f < SCHIEBT
    maus(bild, mx - cam, 13 - (huepft(f + 5, 2, 10) if feiert else 0), f, links=links, schal=(90, 210, 255))
    if AUF + 4 <= f < AUF + 18:
        ausruf(bild, 32, 3)
    if HIN - 6 <= f < SCHIEBT:
        ausruf(bild, round(mx) + 2, 2)
    if froh and f >= DA + 8:
        herzchen(bild, 43, 1 + (f // 10) % 2)


def hinten(bild, f, leer):
    winternacht(bild, leer, ((45, 2), (62, 3), (57, 1), (36, 3), (22, 1)))


bilder = sparblende(gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 190))
