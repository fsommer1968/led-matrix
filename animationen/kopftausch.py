"""Ein großer und ein kleiner Schneemann verbeugen sich so tief voreinander, dass beiden der Kopf herunterkullert. Hastig greift sich jeder den falschen, nun trägt der große den winzigen und der kleine den riesigen Kopf, und beide zucken mit den Schultern."""
import math

from szene import eff, szene

NAME = "kopftausch"
TITEL = "Der Kopftausch"
MODELL = "Opus 5.6"

HIMMEL, STERN, BODEN, SCHATTEN = (14, 34, 104), (150, 160, 210), (170, 186, 228), (104, 122, 184)
F = {"w": (252, 253, 255), "k": (10, 10, 22), "o": (255, 110, 0), "z": (30, 26, 54), "r": (230, 20, 40), "b": (40, 90, 255), "y": (255, 210, 0), "g": (0, 170, 80)}
AST = (150, 78, 26)
# Köpfe von vorn: der große mit Zylinder, der kleine mit Bommelmütze; die Augen kommen einzeln dazu
GROSS = ["..zzzzz..", "..rrrrr..", "zzzzzzzzz", ".wwwwwww.", "wwwwwwwww", "wwwwoooww", "wwwwwwwww", ".wwwwwww."]
KLEIN = ["..y..", ".bbb.", "bbbbb", "wwwww", "wwoow", ".www."]
LEIB_G = ["...ggggggg...", "..wwwwwwwwg..", ".wwwwwkwwwgw.", "wwwwwwwwwwwww", "wwwwwwkwwwwww", "wwwwwwwwwwwww", ".wwwwwwwwwww."]
LEIB_K = [".yyyyy.", "wwwkwyw", "wwwwwww", "wwwkwww", ".wwwww."]
GX, KX = 14, 46                                         # Mitte der beiden
BEUGT, FAELLT, ROLLT, LIEGT, GREIFT, AUF, MERKT, ZUCKT, LACHT, ENDE = 20, 38, 48, 84, 97, 113, 128, 148, 196, 242
BODEN_Y = 13


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, HIMMEL)
        for x, y in ((4, 2), (59, 2)):
            b.setze(x, y, STERN)
        b.rechteck(0, 14, 64, 1, BODEN)
        b.rechteck(0, 15, 64, 1, SCHATTEN)


def drehen(zeilen, n):
    """Den Kopf n-mal um 90 Grad im Uhrzeigersinn kippen."""
    b = max(map(len, zeilen))
    z = [r.ljust(b, ".") for r in zeilen]
    for _ in range(n % 4):
        z = ["".join(z[len(z) - 1 - y][x] for y in range(len(z))) for x in range(len(z[0]))]
    return z


def mit_augen(gross, blick, zu=False, froh=False):
    """Kopf mit Augen und Mund; blick −1 links, 1 rechts, 0 geradeaus."""
    z = [list(r) for r in (GROSS if gross else KLEIN)]
    if gross:
        for x in (2, 6):
            if froh or zu:
                z[4][x + min(0, blick)] = z[4][x + 1 + min(0, blick)] = "k"
            else:
                z[3][x + blick if 0 < x + blick < 8 else x] = "k"
                z[4][x + blick] = "k"
        if froh:
            for x in (2, 3, 4, 5, 6):
                z[6][x] = "r"
        if blick < 0:
            z[5] = list("wwooowwww")
    else:
        for x in (1, 3):
            z[3][x + (blick if x + blick in (0, 1, 2, 3, 4) else 0)] = "k"
        if blick < 0:
            z[4] = list("wooww")
        if froh:
            z[5] = list(".rrr.")
    return ["".join(r) for r in z]


def arme(bild, x, y, breit, hoch):
    """Zweigarme; hoch: 0 hängen, 1 greifen nach oben, 2 Schultern zucken."""
    for s in (-1, 1):
        ax = x + s * breit
        if hoch == 0:
            bild.linie(ax, y, ax + 3 * s, y + 2, AST)
        elif hoch == 1:
            bild.linie(ax, y, ax + 2 * s, y - 4, AST)
        else:
            bild.linie(ax, y, ax + 3 * s, y, AST)
            bild.linie(ax + 3 * s, y, ax + 3 * s, y - 2, AST)
            bild.setze(ax + 4 * s, y - 2, AST)


def kopf(bild, gross, x, y, zeilen=None, n=0):
    """Kopf mit Mitte x, unterste Zeile y."""
    z = drehen(zeilen or mit_augen(gross, 0), n)
    bild.figur(round(x) - len(z[0]) // 2, round(y) - len(z) + 1, z, F)


def extra(bild, f, leer):
    # Schultern: beim Zucken hüpfen sie
    zuckt = ZUCKT <= f < LACHT and (f - ZUCKT) % 24 < 12
    lacht = f >= LACHT
    nickt = (f // 6) % 2 if lacht else 1 if zuckt else 0    # der Kopf sinkt zwischen die Schultern
    beugt = min(1, max(0, (f - BEUGT) / 12)) if f < LIEGT else 0
    tastet = LIEGT - 14 <= f < GREIFT
    for gross, mx, leib, breit, oben in ((True, GX, LEIB_G, 7, 7), (False, KX, LEIB_K, 4, 9)):
        s = 1 if gross else -1
        haelt = 1 if GREIFT + 4 <= f < AUF + 6 or tastet and (f // 6) % 2 else 2 if zuckt or lacht and (f // 6) % 2 else 0
        arme(bild, mx, oben + 2, breit, haelt)
        neigt = round(beugt * 2) * s if f < FAELLT + 4 else 0
        for k, z in enumerate(leib):                    # die oberen Zeilen neigen sich
            d = neigt if k < 2 else round(neigt / 2) if k < len(leib) // 2 + 1 else 0
            bild.figur(mx - len(z) // 2 + d, oben + k, [z], F, spiegeln=not gross)
    # die Köpfe
    blinzelt = f % 57 < 3
    if f < FAELLT:
        k = beugt
        u = max(0, f - FAELLT + 6)
        kopf(bild, True, GX + 4 * k + u * 0.3, 7 + 1.2 * k, mit_augen(True, 1, blinzelt))
        kopf(bild, False, KX - 3 * k - u * 0.3, 9 + 1.2 * k, mit_augen(False, -1))
    elif f < ROLLT:                                     # plumps
        p = (f - FAELLT) / (ROLLT - FAELLT)
        kopf(bild, True, GX + 6 + 3 * p, 8 + 5 * p * p, mit_augen(True, 1), 1 if p > 0.4 else 0)
        kopf(bild, False, KX - 5 - 2 * p, 10 + 3 * p * p, mit_augen(False, -1), 3 if p > 0.4 else 0)
    elif f < LIEGT:                                     # sie kullern aneinander vorbei zum anderen hinüber
        p = (f - ROLLT) / (LIEGT - ROLLT)
        p = 1 - (1 - p) ** 1.6
        hopp = 8 * min(1, max(0, (p - 0.06) / 0.24), max(0, (1 - p) / 0.17))        # der kleine hüpft über den großen
        kopf(bild, True, 23 + 14 * p, BODEN_Y, mit_augen(True, 1), 1 + int(p * 4 + 0.5))
        kopf(bild, False, 39 - 14 * p, BODEN_Y - hopp, mit_augen(False, -1), 3 - int(p * 4 + 0.5))
    elif f < GREIFT:                                    # da liegen sie, jeder tastet nach seinem Kopf
        kopf(bild, True, 37, BODEN_Y, mit_augen(True, 0, blinzelt), 1)
        kopf(bild, False, 25, BODEN_Y, mit_augen(False, 0), 3)
    elif f < AUF:                                       # hastig hinauf mit dem erstbesten
        p = (f - GREIFT) / (AUF - GREIFT)
        q = 1 - (1 - p) ** 2
        kopf(bild, True, 37 + (KX - 37) * p, BODEN_Y + (8 - BODEN_Y) * q - 2 * math.sin(math.pi * p), mit_augen(True, 0), 1 if p < 0.4 else 0)
        kopf(bild, False, 25 + (GX - 25) * p, BODEN_Y + (6 - BODEN_Y) * q - 2 * math.sin(math.pi * p), mit_augen(False, 0), 3 if p < 0.4 else 0)
    else:
        blick_k = 1 if f >= MERKT else 0                # der kleine Kopf sitzt links, der große rechts
        unten = 1 if MERKT + 4 <= f < MERKT + 14 else 0
        wackelt = (0, 1, 0, -1)[(f // 8) % 4] if AUF <= f < ZUCKT else 0
        kopf(bild, True, KX + wackelt, 8 + max(unten, nickt), mit_augen(True, -blick_k, blinzelt, lacht))
        kopf(bild, False, GX, 6 + max(unten, nickt), mit_augen(False, blick_k, False, lacht))


bilder = szene("kammer", [], [eff("ausruf", LIEGT, 14, 14, 0), eff("ausruf", LIEGT + 4, 12, 50, 1), eff("frage", MERKT + 2, 20, 30, 3)], ende=ENDE, hinten=hinten, extra=extra)
