"""Die Maus findet einen Pinguin, der mitten in einem großen Eisblock steckt, und will ihn retten. Sie klopft und klopft, bis der ganze Block zerspringt. Da schaut der Pinguin sie empört an, läuft davon, schiebt sich einen neuen Eisblock heran, steigt hinein und schläft weiter, denn das ist sein Bett."""
from szene import szene
from _beiwerk import ausruf, frage
from _form import mal
from _gestalten import huepft, maus
from _krimskrams import wegpunkt
from _kramkiste import schlafz5, winternacht
from _raffen import gerafft
from _setzkasten import pingu
from _stell import mischen, platzer

NAME = "pinguin_wohnt_im_eis"
TITEL = "Der gerettete Pinguin"
MODELL = "Opus 5.6"

EIS, KANTE, GLANZ = (150, 224, 255), (226, 248, 255), (255, 255, 255)
HIMMEL, EIS2 = (14, 22, 84), (56, 124, 206)
SIEHT, KLOPFT, BRICHT, BOESE, HOLT, DRIN, SCHLAEFT, ENDE = 26, 44, 100, 112, 134, 186, 202, 262
PX = 36
MUETZE = ["ww....", "wbbb..", ".bbbb.", "wwwwww"]


def hinten(bild, f, leer):
    winternacht(bild, leer, ())


def block(b, x, risse=0):
    """Durchsichtiger Eisblock, 17 breit und 13 hoch, Mitte bei x: färbt alles darin eisig."""
    x0 = round(x) - 8
    for y in range(1, 14):
        for px in range(x0, x0 + 17):
            c = b.hole(px, y)
            if c is not None:
                b.setze(px, y, EIS2 if c == HIMMEL else mischen(c, EIS, 0.22))
    b.rechteck(x0, 1, 17, 1, KANTE)
    b.rechteck(x0, 1, 1, 13, KANTE)
    b.rechteck(x0 + 16, 1, 1, 13, (178, 228, 255))
    for k in range(3):                                  # Glanzstreifen
        b.setze(x0 + 3 + k, 5 - k, GLANZ)
    wege = (((0, 7), (2, 6), (3, 9), (2, 11)), ((14, 1), (13, 4), (15, 6), (13, 8)), ((3, 1), (2, 3), (3, 5), (1, 6)), ((16, 12), (14, 10), (15, 8), (13, 7)))
    for n in range(risse):
        for (ax, ay), (bx, by) in zip(wege[n], wege[n][1:]):
            b.linie(x0 + ax, ay, x0 + bx, by, GLANZ)


def pinguin(b, x, y, f, wach=False, links=False):
    """Pinguin mit roter Schlafmütze."""
    pingu(b, x, y, f, links=links, staunt=wach)
    if not wach:                                        # geschlossene Augen
        b.rechteck(round(x) - 4 + 3, round(y) - 5, 3, 1, (255, 255, 255))
        b.rechteck(round(x) - 1, round(y) - 5, 2, 1, (120, 120, 170))
    mal(b, x + (0.5 if links else -0.5), y - 7, MUETZE, {"b": (240, 40, 90), "w": (255, 255, 255)}, links)


def extra(bild, f, leer):
    x = PX
    # der Pinguin
    if f < BRICHT:
        pinguin(bild, x, 13, f)
        n = 0 if f < KLOPFT + 16 else 1 if f < KLOPFT + 28 else 2 if f < KLOPFT + 40 else 4
        block(bild, x + (1 if KLOPFT + 40 <= f and (f // 2) % 2 else 0), n)
    elif f < HOLT + 26:                                 # er schimpft, dann läuft er hinaus
        hop = huepft(f - BRICHT, 2, 8) if f < BRICHT + 8 else huepft(f, 1, 4) if f < HOLT else (f // 3) % 2
        px = x + wegpunkt(f, ((HOLT, 0), (HOLT + 24, 36)))
        pinguin(bild, px, 13 - hop, f, wach=True, links=f < HOLT)
        if (f - BRICHT) < 18:
            for k, (dx, dy) in enumerate(((-6, 4), (6, 4), (-7, 10), (7, 10), (0, 2))):
                platzer(bild, f, BRICHT + k % 2, x + dx, dy, (214, 240, 255), 5, 14)
        if BOESE <= f < HOLT:                           # zwei dicke rote Ausrufezeichen
            for dx in (28, 30):
                ausruf(bild, dx, 2 + (f // 4) % 2, (255, 60, 70))
    else:                                               # von rechts schiebt er einen neuen Block herein und schlüpft hinein
        p = wegpunkt(f, ((HOLT + 26, 74), (DRIN, x)))
        rein = wegpunkt(f, ((DRIN + 2, 12), (DRIN + 14, 0)))
        fertig = f >= DRIN + 14
        pinguin(bild, p + rein, 13 - ((f // 3) % 2 if f < DRIN else 0), f, wach=not fertig, links=not fertig)
        block(bild, p)
    if SCHLAEFT + 6 <= f or 8 < f < KLOPFT:
        schlafz5(bild, f, 47, 3, (255, 255, 255))
    # die Maus klopft
    if f < BRICHT:
        mx = wegpunkt(f, ((0, -8), (SIEHT, 14), (KLOPFT - 6, 14), (KLOPFT, 23)))
        klopft = KLOPFT <= f and (f - KLOPFT) % 12 < 6
        maus(bild, mx + (1 if klopft else 0), 13 - ((f // 3) % 2 if f < SIEHT else huepft(f, 3, 8) if f < KLOPFT - 6 else 0), f, schal=(255, 206, 50))
        if klopft:                                      # Schlagstriche am Eis, über dem Kopf der Maus
            for x0, y0, x1, y1 in ((26, 7, 25, 6), (26, 5, 24, 5), (26, 3, 25, 4)):
                bild.linie(x0, y0, x1, y1, (255, 236, 160))
        if SIEHT <= f < KLOPFT - 4:
            ausruf(bild, 15, 1, (255, 214, 0))
    else:
        mx = wegpunkt(f, ((BRICHT, 23), (BOESE, 23), (BOESE + 12, 16)))
        hop = huepft(f, 3, 8) if f < BOESE else 0
        maus(bild, mx, 13 - hop, f, schal=(255, 206, 50))
        if DRIN + 4 <= f < SCHLAEFT + 30:
            frage(bild, 14, 2, (255, 214, 0))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 204)
