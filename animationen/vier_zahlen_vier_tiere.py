"""Im Schnee leuchten eine 3, eine 2, eine 1 und eine 0. Da macht die 3 ein Auge auf und ist eine grüne Schlange, die 2 ist ein rosa Flamingo, und die 1 ist eine Giraffe. Zuletzt bekommt auch die Null zwei Ohren und einen Schwanz, denn sie ist ein Kater, der sich im Schlaf eingerollt hat, und nun tanzen alle vier."""
from szene import szene
from _form import mal
from _gestalten import huepft
from _kramkiste import winternacht
from _raffen import gerafft
from _requisiten import KATER, KATERF
from _stell import zu
from _truhe import SITZT
from _wunderbeutel import BUNT

NAME = "vier_zahlen_vier_tiere"
TITEL = "Vier Zahlen sind vier Tiere"
MODELL = "Opus 5.6"

HIMMEL = (16, 26, 96)
GOLD, GOLD_H = (255, 206, 60), (255, 240, 160)
DREI = [".######.", "########", ".....###", "......##", "..#####.", "..#####.", "......##", ".....###", "########", ".######."]
ZWEI = ["..####..", ".######.", "##...###", "......##", ".....##.", "....##..", "...##...", "..##....", "########", "########"]
EINS = ["...##.", "..###.", ".####.", "##.##.", "...##.", "...##.", "...##.", "...##.", "######", "######"]
NULL = ["..#####..", ".#######.", "###...###", "##.....##", "##.....##", "##.....##", "##.....##", "###...###", ".#######.", "..#####.."]
#        dieselben Formen als Tiere (Zeilen und Spalten wie oben, mit Kopf, Beinen und Farben)
SCHLANGE = ["dggdgg..", "gggdggd.", ".....ggd", "......gg", "..dggdg.", "..dggdg.", "......gg", ".....ggd", "ggdggdgg", ".gdggdg."]
FLAMINGO = ["..pppp..", ".pppppp.", "pp...ppp", "......pp", ".....pp.", "....pp..", "..pppp..", ".ppppppp", "ppllllpp", ".pppppp.", "...b.b..", "...b.b..", "..bb.bb."]
GIRAFFE = ["..h.h.", ".yyyyy", "ykyyyy", "mmyyo.", "mm.yy.", "...oy.", "...yy.", "...yo.", "...yy.", ".yyyyyyy", ".oyyoyyo", ".yy..yy.", ".oo..oo."]
F = {"l": (255, 190, 215), "g": (110, 230, 110), "d": (30, 160, 80), "p": (255, 130, 180), "b": (255, 100, 120), "y": (255, 214, 80), "o": (214, 124, 44), "h": (180, 100, 56), "k": (24, 14, 34), "m": (255, 238, 184), "w": (255, 255, 255), "c": (255, 140, 40), "e": (214, 96, 24)}
XE = (9, 25, 40, 55)
WACH = (56, 92, 128, 164)
STECKT, TANZT, ENDE = 196, 214, 304


def funkeln(b, x, u):
    """Wenn eine Zahl erwacht, sprühen ein paar Funken nach oben."""
    if 0 <= u < 10:
        for k in range(5):
            b.setze(x + (k - 2) * (1.5 + 0.35 * u), 3 - u * 0.3 + abs(k - 2), GOLD_H)


def extra(bild, f, leer):
    winternacht(bild, leer, ((17, 1), (33, 2), (47, 0), (62, 3)), HIMMEL)
    tanzt = f >= TANZT
    for k, (x, zahl) in enumerate(zip(XE, (DREI, ZWEI, EINS, NULL))):
        wach = f >= WACH[k]
        hop = huepft(f + 5 * k, 1, 9) if tanzt else 0
        zittert = 1 if WACH[k] - 14 <= f < WACH[k] and (f // 2) % 2 else 0
        blinzelt = zu(f, 50, 9 * k + 6) or tanzt and ((f + 5 * k) // 11) % 2
        if not wach:                                    # goldene Leuchtzahl
            hell = (f // 12) % 5 == k
            mal(bild, x + zittert + 0.5 * (len(zahl[0]) % 2), 13, zahl, {"#": GOLD_H if hell else GOLD})
        elif k == 0:
            y = 13 - hop
            mal(bild, x, y, SCHLANGE, F)
            x0 = x - 4
            bild.rechteck(x0 - 2, y - 11, 5, 4, F["g"])     # Kopf oben links
            bild.rechteck(x0 - 1, y - 12, 3, 1, F["g"])
            if blinzelt:
                bild.rechteck(x0 - 1, y - 10, 2, 1, F["d"])
            else:
                bild.rechteck(x0 - 1, y - 11, 2, 2, F["w"])
                bild.rechteck(x0 - 1, y - 11, 1, 2, F["k"])
            if (f // 6) % 3 == 0:
                bild.rechteck(x0 - 4, y - 9, 2, 1, (255, 80, 110))
        elif k == 1:
            y = 13 - min(hop, 0 if not tanzt else 1)
            mal(bild, x, y, FLAMINGO, F)
            x0 = x - 4
            bild.rechteck(x0 - 0, y - 12, 3, 3, F["p"])     # Kopf
            bild.setze(x0 + 1, y - 11, (206, 84, 136) if blinzelt else F["k"])
            bild.rechteck(x0 - 2, y - 10, 2, 1, F["m"])
            bild.setze(x0 - 2, y - 9, F["k"])
        elif k == 2:
            y = 13 - hop
            z = list(GIRAFFE)
            if blinzelt:
                z[2] = z[2].replace("k", "o")
            mal(bild, x + 0, y, z, F)
        else:
            if f < STECKT:                              # die Null mit Ohren, Gesicht und Schwanz
                mal(bild, x + 0.5, 13, [r.replace("#", "c") for r in NULL], F)
                for dx, dy in ((-4, 8), (-4, 10), (3, 8), (3, 10), (-1, 12), (1, 12)):
                    bild.rechteck(x + dx, dy, 2, 1, F["e"])
                bild.rechteck(x - 2, 7, 5, 5, (255, 226, 180))   # weicher Bauch, sonst sähe das Loch aus wie ein Maul
                bild.rechteck(x - 1, 12, 3, 1, F["c"])
                g = list(KATER)
                if blinzelt:
                    g[3] = "okkokko"
                mal(bild, x + 0.5, 8, g, KATERF)
                w = (f // 6) % 2
                bild.rechteck(x + 5, 10 - w, 2, 2, F["c"])
                bild.rechteck(x + 6, 8 - w, 1, 2, (255, 245, 230))
            else:
                mal(bild, x + 0.5, 13 - hop, SITZT, KATERF)
                g = list(KATER)
                if blinzelt:
                    g[3] = "okkokko"
                mal(bild, x + 0.5, 9 - hop, g, KATERF)
                bild.rechteck(x + 4, 13 - hop, 2, 1, F["c"])
                bild.setze(x + 6, 12 - hop - (f // 6) % 2, F["c"])
        funkeln(bild, x, f - WACH[k])
    if tanzt:                                           # Konfetti in den Lücken zwischen den Tieren
        for k in range(14):
            sx = (1, 17, 32, 47, 62)[k % 5] + (k // 5) % 2
            sy = ((f - TANZT) * 0.35 + k * 5.1) % 17 - 3
            if (f - TANZT) * 0.35 > sy and sy < 13:
                bild.setze(sx, sy, BUNT[k % 6])


bilder = gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 196)
