"""Der Christbaum im Schnee hat kein einziges Licht und schaut traurig. Da fallen Sterne vom Himmel, und die Maus läuft hin und her und fängt einen nach dem anderen mit ihrer roten Mütze auf. Als sie voll ist, wirft sie einen nach dem anderen hinüber, und der Baum funkelt von oben bis unten und lacht."""
from szene import szene
from _figurinen import stern
from _form import mal
from _gestalten import huepft, maus, wurf
from _kramkiste import winternacht
from _krimskrams import wegpunkt
from _raffen import gerafft
from _rappelkiste import gesichtsbaum

NAME = "muetze_voller_sterne"
TITEL = "Die Mütze voller Sterne"
MODELL = "Opus 5.6"

HIMMEL = (24, 38, 116)
GOLD, HELL, ROT, WEISS = (255, 214, 60), (255, 246, 190), (236, 40, 62), (255, 255, 255)
BX = 50
#        Spalte, in der ein Stern fällt, und wann sie ihn fängt
FAENGE = ((8, 62), (28, 96), (14, 130), (32, 162))
WIRFT, AN, ENDE = 188, 226, 292
ZIELE = ((BX, 2), (BX - 2, 6), (BX + 5, 10), (BX - 5, 10), (BX + 2, 6), (BX, 5), (BX - 6, 12), (BX + 6, 12))
FLUG, ABSTAND = 13, 3                                   # so lange fliegt ein Stern, so dicht folgen sie aufeinander
HUT = ["wwwwwww", ".rrrrr.", ".rrrr..", "..rr.ww"]
AUF = [".....ww", "..rrr..", ".rrrr..", "wwwwww."]


def sternlein(b, x, y, c=GOLD):
    x, y = round(x), round(y)
    b.rechteck(x - 1, y, 3, 1, c)
    b.rechteck(x, y - 1, 1, 3, c)
    b.setze(x, y, HELL)


def extra(bild, f, leer):
    winternacht(bild, leer, (), HIMMEL)
    an = f >= AN
    gesichtsbaum(bild, BX, 3, 12, f, mund="froh" if f >= WIRFT + FLUG + 6 else "traurig", ab=-1, blick=0 if f < 30 or f >= WIRFT + FLUG else -1)
    for k, (x, y) in enumerate(ZIELE):                  # wo ein Stern landet, geht ein Licht an
        if f >= WIRFT + ABSTAND * k + FLUG:
            if k == 0:
                stern(bild, BX, 2)
            elif f < WIRFT + ABSTAND * k + FLUG + 8:
                sternlein(bild, x, y)
            else:
                bild.setze(x, y, HELL if (f // 8 + k) % 3 == 0 else (GOLD, (255, 110, 120), (120, 210, 255))[k % 3])
    if an:
        for k, (dx, y) in enumerate(((-7, 5), (7, 6), (-10, 9), (10, 8), (-5, 2), (5, 3))):
            if (f // 7 + k) % 3 == 0:                   # ringsum glitzert es
                bild.setze(BX + dx, y, HELL)
    n = sum(f >= t for _, t in FAENGE)
    # die Maus läuft mit der umgedrehten Mütze unter jeden Stern
    wege = [(24, 20)]
    for (x, t), vor in zip(FAENGE, (30, 70, 104, 138)):
        wege += [(vor, wege[-1][1]), (t - 8, x)]
    wege += [(168, 32), (182, 34)]
    x = wegpunkt(f, wege)
    geht = abs(wegpunkt(f + 1, wege) - x) > 0.15
    links = wegpunkt(f + 2, wege) < x - 0.1
    wirft = WIRFT <= f < WIRFT + 8 * ABSTAND and (f // 3) % 2
    h = (f // 3) % 2 if geht else 1 if wirft else huepft(f, 2, 11) if an else 0
    maus(bild, x, 13 - h, f, links=links, schal=(110, 220, 255))
    voll = n if f < WIRFT else max(0, 4 - (f - WIRFT) // (2 * ABSTAND))
    if f < 26 or f >= AN + 8:                           # sie trägt die Mütze auf dem Kopf
        mal(bild, x + 0.5, 9 - h, AUF, {"w": WEISS, "r": ROT}, links)
    else:                                               # umgedreht wird sie zum Netz
        mal(bild, x + 0.5, 9 - h, HUT, {"w": WEISS, "r": ROT})
    if voll:                                            # es leuchtet darin
        for k in range(voll):                           # von jedem Stern schaut die Spitze heraus
            dx, hoch = ((0, 2), (-2, 1), (2, 1), (-1, 2))[k]
            bild.rechteck(round(x) + dx - (hoch == 2), 5 - h, 1 + 2 * (hoch == 2), 1, GOLD)
            bild.rechteck(round(x) + dx, 6 - h - hoch, 1, hoch, HELL if (f // 6 + k) % 3 == 0 else GOLD)
    for sx, t in FAENGE:
        if t - 32 <= f < t:
            u = (f - t + 32) / 32
            y = -3 + 6 * u
            stern(bild, sx, y)
    for k, (zx, zy) in enumerate(ZIELE):                # einer nach dem anderen fliegt hinüber
        u = f - WIRFT - ABSTAND * k
        if 0 <= u < FLUG:
            px, py = wurf(u / FLUG, x + 2, 4, zx, zy, 1.2)
            sternlein(bild, px, max(1, py))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 206)
