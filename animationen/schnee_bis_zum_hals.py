"""Die winzige Maus möchte der Giraffe in die Augen schauen, doch sie hüpft und hüpft und kommt nicht einmal bis zu ihrem Knie. Da fängt es an zu schneien, und der Schnee wird höher und höher, und die Maus steigt mit ihm hinauf. Als der Giraffe der Schnee bis zum Hals steht, sitzt die Maus genau vor ihrer Nase, und sie geben sich einen Kuss."""
from szene import szene
from _form import mal
from _gestalten import huepft, maus
from _krimskrams import wegpunkt
from _raffen import gerafft
from _setzkasten import herzchen
from _stell import zu

NAME = "schnee_bis_zum_hals"
TITEL = "Endlich auf Augenhöhe"
MODELL = "Opus 5.6"

HIMMEL, SCHNEE, SCHNEE_D = (48, 76, 160), (232, 239, 255), (172, 192, 242)
#        Giraffe von der Seite, 17 breit und 15 hoch, schaut nach links
GIRAFFE = ["..h.h............", "..yyy............", "yykyyy...........", "mmyyyo...........", "mm..yyo..........", "....oyy..........", "....yyo..........", "....oyy..........", "....yyoyoyyyoy...", "....oyyyyoyyyyy..", ".....yoyyyyoyyoy.", ".....yyyoyyyyyy.y", ".....yy......yy..", ".....yy......yy..", ".....oo......oo.."]
GF = {"y": (255, 206, 70), "o": (206, 116, 40), "h": (206, 116, 60), "k": (24, 14, 34), "m": (255, 232, 170)}
GX = 42
HUEPFT, MUEDE, SCHNEIT, HOCH, KUSS, ENDE = 14, 66, 74, 194, 212, 280


def extra(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 15, HIMMEL)
        b.rechteck(0, 15, 64, 1, SCHNEE)
    z = list(GIRAFFE)
    kuss = f >= KUSS
    if zu(f, 52, 18) or kuss and (f // 12) % 3 != 0:
        z[2] = z[2].replace("k", "o")
    mal(bild, GX, 14, z, GF)
    # der Schnee steigt
    h = round(9 * wegpunkt(f, ((SCHNEIT + 10, 0), (HOCH, 1))))
    if h:
        bild.rechteck(0, 15 - h, 64, h + 1, SCHNEE)
        for x in (2, 13, 47, 57):
            bild.rechteck(x, 15 - h, 5, 1, SCHNEE_D)
    if SCHNEIT <= f < HOCH + 4:
        for k in range(15):
            y = (f * 0.42 + 5.1 * k) % 17 - 1
            x = (k * 23 + 5 * (k % 3)) % 64 + (f // 11 + k) % 2
            if y < 15 - h:
                bild.setze(x, y, (255, 255, 255))
    # die Maus steht immer obenauf
    mx = wegpunkt(f, ((HOCH, 25), (KUSS, 30)))
    hop = 0
    if HUEPFT <= f < MUEDE:
        hop = huepft(f - HUEPFT, 4, 13)
    elif SCHNEIT + 10 <= f < HOCH:
        hop = huepft(f, 1, 7)
    maus(bild, mx, 14 - h - hop, f, schal=(255, 60, 90), zu_=kuss and (f // 12) % 3 != 0)
    if f >= KUSS + 6:
        herzchen(bild, 22, (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 208)
