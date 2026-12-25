"""Am Neujahrsmorgen liegt bunter Kuchenstreusel im Schnee, und der graue Spatz pickt ihn auf. Er schluckt einen roten, und sein Bauch wird rot, dann einen blauen, und seine Flügel werden blau, und zuletzt einen gelben. Nun sieht er aus wie ein Papagei, und zwei kleine graue Spatzen kommen geflogen und picken auch, und da werden sie ebenfalls bunt."""
from szene import szene
from _form import mal
from _gestalten import huepft, wurf
from _krimskrams import wegpunkt
from _raffen import gerafft
from _stell import mischen, zu

NAME = "spatz_frisst_konfetti"
TITEL = "Der Spatz und der bunte Streusel"
MODELL = "Opus 5.6"

HIMMEL, SCHNEE, SCHATTEN, WEISS, K = (96, 160, 236), (244, 248, 255), (176, 196, 244), (255, 255, 255), (24, 16, 40)
GRAU, GRAU_H, GRAU_D, ORANGE = (150, 134, 150), (206, 194, 204), (112, 96, 122), (255, 160, 40)
ROT, BLAU, GELB, GRUEN = (240, 50, 70), (40, 110, 240), (255, 214, 50), (40, 200, 90)
#        Streusel: Spalte, Farbe, wann er pickt
STREUSEL = ((29, ROT, 60), (38, BLAU, 116), (47, GELB, 172))
STAUNEN, ENDE = 214, 312
#        die beiden kleinen: Platz, ihr Streusel, dessen Farbe, wann sie picken
KLEINE = ((54, 50, ROT, 254), (61, 57, BLAU, 268))
RUMPF = ["......bbbbb..", "wwwwwwwbbbbb.", ".wwwwwwwbbbbb", "..wwwwwwbbbbb", "...wwwwbbbbb.", "....bbbbbbb.."]
KOPF = ["...hhhh...", "..hhhhhh..", ".hhhWkhho.", ".hhhkkhhoo", ".hhhhhhh..", "..hhhhh..."]


def vogel(b, x, y, f, pickt, farben, hop=0):
    """Dicker Vogel von der Seite, 15 breit und 13 hoch, schaut nach rechts; pickt 0 bis 1 senkt den Kopf bis zum Boden."""
    x, y = round(x), round(y) - hop
    bauch, fluegel, kopf, schwanz = farben
    for s in (0, 1, 2, 3):                              # Schwanz
        b.rechteck(x - 9 + s, y - 6 + s // 2, 3, 1, schwanz)
        b.rechteck(x - 10 + s, y - 5 + s // 2, 3, 1, schwanz)
    for dx in (0, 3):                                   # Beine
        b.rechteck(x + dx, y - 1, 1, 2, ORANGE)
        b.setze(x + dx + 1, y, ORANGE)
    b.figur(x - 6, y - 7, RUMPF, {"b": bauch, "w": fluegel})
    kx, ky = x + 1 + round(3 * pickt), y - 12 + round(7 * pickt)
    z = list(KOPF)
    if pickt > 0.6:                                     # der Schnabel reicht bis zum Boden
        z[2:] = [".hhhWkhh..", ".hhhkkhho.", ".hhhhhhhoo", "..hhhhh.o."]
    if zu(f, 50, 14):
        z[2], z[3] = ".hhhhhhho.", ".hhhkkhhoo"
    b.figur(kx, ky, z, {"h": kopf, "W": WEISS, "k": K, "o": ORANGE})


KLEIN = [("..www.", ".wwkwo", "wwwbb.", "dwwbb.", "d.oo.."), ("..www.", "wwwkwo", "dddbb.", ".wwbb.", "......")]


def spaetzchen(b, x, y, f, fliegt, versatz, farbe=GRAU, hell=GRAU_H):
    """Kleiner Spatz, 6 breit und 5 hoch, schaut nach links."""
    z = list(KLEIN[1 if fliegt and (f // 3) % 2 else 0])
    if zu(f, 46, 8 + versatz):
        z[1] = z[1].replace("k", "w")
    mal(b, x, y, z, {"w": farbe, "b": hell, "d": mischen(farbe, K, 0.3), "k": K, "o": ORANGE}, True)


def extra(bild, f, leer):
    for e in (bild, leer):
        e.rechteck(0, 0, 64, 14, HIMMEL)
        e.rechteck(0, 14, 64, 1, SCHNEE)
        e.rechteck(0, 15, 64, 1, SCHATTEN)

    def farbe(alt, neu, t):
        """So bunt ist er nach dem Schlucken schon."""
        p = min(1, max(0, (f - t - 14) / 12))
        return mischen(alt, neu, round(p * 4) / 4)

    farben = (farbe(GRAU_H, ROT, STREUSEL[0][2]), farbe(GRAU, BLAU, STREUSEL[1][2]), farbe(GRAU, GELB, STREUSEL[2][2]), farbe(GRAU_D, GRUEN, STREUSEL[2][2]))
    for x, c, t in STREUSEL + tuple((x, c, t) for _, x, c, t in KLEINE):    # Streusel im Schnee
        if f < t:
            bild.rechteck(x, 12, 2, 2, c)
            bild.setze(x, 12, mischen(c, WEISS, 0.6))
    x = wegpunkt(f, ((10, -12), (44, 17), (STREUSEL[0][2] + 34, 17), (STREUSEL[1][2] - 10, 26), (STREUSEL[1][2] + 34, 26), (STREUSEL[2][2] - 10, 35), (ENDE, 35)))
    geht = 10 <= f < 44 or any(t + 34 <= f < n - 10 for (_, _, t), (_, _, n) in zip(STREUSEL, STREUSEL[1:]))
    pickt = 0
    for _, _, t in STREUSEL:
        if t - 10 <= f < t + 8:
            pickt = 1 - abs(f - t) / 10 if f < t else 1 - (f - t) / 8
            pickt = min(1, max(0, pickt * 1.2))
    froh = f >= STAUNEN
    hop = huepft(f, 2, 7) if geht else 0
    schluck = any(t + 14 <= f < t + 26 and (f // 3) % 2 for _, _, t in STREUSEL)
    vogel(bild, x, 13, f, pickt, farben, max(0, min(1, hop + schluck)) if not froh else huepft(f, 1, 12))
    # zwei graue Spatzen kommen dazu und staunen
    if f >= STAUNEN - 10:
        for k, (ziel, _, c, pickt_t) in enumerate(KLEINE):
            t = STAUNEN - 10 + 6 * (1 - k)
            p = min(1, (f - t) / 20)
            if p < 0:
                continue
            px, py = wurf(p, 70, 5, ziel, 13, 0.4)
            bunt = min(1, max(0, (f - pickt_t - 4) / 8))
            hop = 0 if p < 1 or pickt_t - 4 <= f < pickt_t + 4 else huepft(f + 4 * k, 2, 10)
            spaetzchen(bild, px, py - hop + (1 if pickt_t - 4 <= f < pickt_t + 4 else 0), f, p < 1, 7 * k, mischen(GRAU, c, round(bunt * 3) / 3), mischen(GRAU_H, GELB, round(bunt * 3) / 3))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 206)
