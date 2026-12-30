"""Der Bär rollt die große Kugel auf die Kegel, doch statt umzufallen hüpfen sie einer nach dem anderen hinauf in den Himmel und werden zu bunten Blumen, nur bis zum letzten reicht der Schwung nicht mehr. Da rollt die Maus ihre winzige Kugel dagegen, und ausgerechnet er wird die allergrößte."""
import math

from szene import szene
from _form import mal
from _kabinett import BSF, baerseit
from _krimskrams import wegpunkt
from _neubau import DUNKEL, SCHATTEN, SCHNEE, WEISS
from _raffen import gerafft
from _schatulle import sparblende
from _setzkasten import herzchen
from _stell import zu

NAME = "himmelskegel"
TITEL = "Die Kegel fliegen in den Himmel"
MODELL = "Opus 5.6"

HIMMEL = (14, 24, 92)
BLAU, GELB = (60, 130, 255), (255, 222, 60)
KEGEL = [".www.", ".www.", ".rrr.", "..w..", ".rrr.", "wwwww", "wwwww", "wwwww", ".www."]
KF = {"w": WEISS, "r": (236, 40, 60)}
MAUS = ["..bb....", ".baabb..", ".baabkb.", "..bbbbbn", "abbbbb..", "a.b..b.."]
MF = {"a": (255, 130, 170), "b": (210, 214, 238), "k": DUNKEL, "n": (255, 80, 130), "d": (120, 110, 160)}
STERNE = [(5, 2), (20, 1), (44, 2), (71, 3), (9, -6), (27, -9), (44, -5), (62, -8), (74, -4), (3, -14), (18, -17), (36, -15), (55, -17), (70, -13), (49, -12), (12, -11)]
PLATZ = (28, 35, 42, 50)                                 # hier stehen die vier Kegel
ROLLT, STEHT = 22, 68  
TREFFER = (31, 41, 51)
PLATZT = (76, 84, 92)
OBEN = ((13, -10, (255, 90, 120), (255, 214, 220)), (33, -12, (70, 200, 255), (214, 244, 255)), (53, -9, (90, 235, 120), (226, 255, 214)))
RUNTER1, UNTEN1 = 118, 134                               # der Blick kommt zurück und rückt dabei 14 Spalten nach rechts
FRAGT, MAUS_K, STUPS, TRIFFT, HEBT_AB, GROSS = 144, 150, 168, 178, 192, 214
RUNTER2, UNTEN2, ENDE = 266, 280, 314


def kegel(b, x, y, kippt=0):
    """Kegel, 5 breit und 9 hoch, unterste Zeile y; kippt = -1, 0, 1 neigt ihn."""
    x, y = round(x), round(y)
    for k, z in enumerate(KEGEL):
        dx = kippt * (2 if k < 3 else 1 if k < 6 else 0)
        for q, c in enumerate(z):
            if c != ".":
                b.setze(x - 2 + q + dx, y - 8 + k, KF[c])


def kugel(b, x, y, weg):
    """Große blaue Kugel mit drei Grifflöchern, 7 breit; weg = gerollte Strecke, danach drehen sich die Löcher."""
    x, y = round(x), round(y)
    for k, h in enumerate((2, 3, 3, 3, 3, 3, 2)):
        b.rechteck(x - h, y - 6 + k, 2 * h + 1, 1, BLAU)
    w0 = weg * 2 * math.pi / 25 - 0.35                   # genau eine Umdrehung, am Schluss liegen die Löcher wieder an der Seite
    for a, r in ((-0.5, 2.2), (0.5, 2.2), (0, 0.4)):
        b.setze(x + r * math.cos(w0 + a), y - 3 + r * math.sin(w0 + a), DUNKEL)
    b.setze(x - 1, y - 6, (190, 220, 255))
    b.setze(x - 2, y - 5, (190, 220, 255))


def glitzer(b, x, y, f, lang):
    """Bunter Sternenstaub unter dem Kegel, der hinaufschwebt."""
    x, y = round(x), round(y)
    for k in range(lang):
        if k % 2 == 0:
            for q in (-2, 1) if k % 4 else (0,):
                b.setze(x + q + (f // 2 + k) % 2, y + 1 + k, ((255, 226, 90), (255, 130, 200), (120, 226, 255), WEISS)[(k // 2 + f // 3) % 4])


def feuerblume(b, x, y, u, r, innen, aussen, strahlen=8, dauer=34, dreh=0.0, ab=0):
    """Runde Blume aus Strahlen mit hellen Spitzen; wächst, steht, und verglüht von innen nach außen."""
    if not 0 <= u < dauer:
        return
    p = min(1, u / 12)
    rad = r * (1 - (1 - p) ** 2)
    leer = max(ab, 0 if u < dauer * 0.62 else r * (u - dauer * 0.62) / (dauer * 0.38))
    for k in range(strahlen):
        w = k * 2 * math.pi / strahlen + dreh
        for q in range(round(rad) + 1):
            if q < leer:
                continue
            c = innen if q < rad - 1.5 else aussen
            b.setze(x + q * math.cos(w), y + q * math.sin(w), c)
    if u < dauer * 0.5 and not ab:
        b.rechteck(round(x) - 1, round(y) - 1, 3, 3, (255, 250, 214))


def riesenblume(b, x, y, u):
    """Die allergrößte: drei Kränze nacheinander, bis der ganze Himmel voll ist, dann goldener Regen."""
    feuerblume(b, x, y, u - 18, 30, (80, 190, 255), (220, 244, 255), 16, 40, math.pi / 16, 13)
    feuerblume(b, x, y, u - 9, 17, (255, 80, 150), (255, 214, 230), 16, 48, 0, 8)
    feuerblume(b, x, y, u, 8, (255, 190, 40), (255, 248, 190), 8, 56, math.pi / 8)
    if u >= 24:                                          # Funken rieseln herab
        for k in range(14):
            q = u - 24 - k % 5
            if 0 <= q < 26:
                b.setze(x - 29 + k * 4.4, y - 8 + (k * 5) % 9 + q * 0.5, GELB if k % 2 else (255, 150, 190))


def extra(bild, f, leer):
    s = round(wegpunkt(f, ((56, 0), (72, 18), (RUNTER1, 18), (UNTEN1, 0), (HEBT_AB + 2, 0), (HEBT_AB + 18, 20), (RUNTER2, 20), (UNTEN2, 0))))
    sx = 0 if f < RUNTER1 - 10 else 14
    for e in (bild, leer):
        v, h = (s, sx) if e is bild else (0, 0 if f < 80 else 14)
        e.rechteck(0, 0, 64, 16, HIMMEL)
        for x, y in STERNE:
            e.setze(x - h, y + v, (196, 206, 255))
        e.rechteck(0, 14 + v, 64, 1, SCHNEE)
        e.rechteck(0, 15 + v, 64, 1, SCHATTEN)
    b = bild
    boden = 13 + s
    # die große Kugel
    kx = 16 if f < ROLLT - 8 else wegpunkt(f, ((ROLLT - 8, 16), (ROLLT - 3, 15), (ROLLT, 16))) if f < ROLLT else (16 + (f - ROLLT) * 0.7 if f < 51 else 41 - 4.7 * (1 - min(1, (f - 51) / (STEHT - 51))) ** 2)
    # die Kegel, die abheben
    for k in range(3):
        u = f - TREFFER[k]
        zx, zy, innen, aussen = OBEN[k]
        if u < 0:
            kegel(b, PLATZ[k] - sx, boden)
        elif f < PLATZT[k]:
            q = max(0, u - 8) / (PLATZT[k] - TREFFER[k] - 8)      # erst hinaus wie der Blitz, dann oben zwischen den Sternen langsamer
            x, y = PLATZ[k] + (zx - PLATZ[k]) * q, 13 - 2.2 * u if u < 8 else -4.6 + (zy + 8.6) * q
            glitzer(b, x - sx, y + s, f, min(7, 2 * u) if u < 8 or f > 66 else 4)
            kegel(b, x - sx, y + s)
        feuerblume(b, zx - sx, zy + s, f - PLATZT[k], 6.4, innen, aussen, 8, 40, 0 if k != 1 else math.pi / 8)
    # der letzte
    lx, ly = PLATZ[3], 13
    kippt = 0
    if TRIFFT <= f < HEBT_AB:
        kippt = (1, 0, -1, 0)[(f - TRIFFT) // 2 % 4] if f < TRIFFT + 6 else 0
        ly = 13 - (0, 1, 2, 1)[(f - TRIFFT) // 2 % 4] * (f >= TRIFFT + 8)      # erst wackelt er, dann hüpft er
    if f < GROSS:
        if f >= HEBT_AB:
            p = (f - HEBT_AB) / (GROSS - HEBT_AB)
            q = 2 * p * p if p < 0.5 else p * p * (3 - 2 * p)
            lx, ly = 50 - 4 * q, 13 - 20 * q
            glitzer(b, lx - sx, ly + s, f, min(9, f - HEBT_AB + 1))
        kegel(b, lx - sx, ly + s, kippt)
    kugel(b, kx - sx, boden, kx - 16)
    # der Bär
    bx = wegpunkt(f, ((ROLLT - 8, 6), (ROLLT - 3, 5), (ROLLT, 8), (ROLLT + 8, 7))) if f < 90 else wegpunkt(f, ((122, 8), (FRAGT - 2, 28)))
    froh = UNTEN2 - 8 <= f
    hop = (f // 5) % 2 * 2 if froh else 0
    baerseit(b, bx - sx, boden - hop, f, geht=122 <= f < FRAGT - 2, froh=froh, farben={"o": BSF["b"]})
    if f < ROLLT + 10:                                   # die Tatzen an der Kugel
        b.rechteck(round(bx - sx) + 3, boden - 4, 3, 2, (222, 146, 80))
    # die Maus mit ihrer winzigen Kugel
    if f >= MAUS_K:
        mx = wegpunkt(f, ((MAUS_K, 86), (STUPS - 4, 71), (STUPS, 72), (STUPS + 3, 70)))
        k2 = mx - 7 if f < STUPS - 4 else 64 if f < STUPS else max(54, 64 - (f - STUPS) * 10 / (TRIFFT - STUPS))
        hop2 = (f // 5 + 1) % 2 * 2 if froh else 0
        z = list(MAUS)
        if zu(f, 50, 20) or froh and (f // 9) % 2:
            z[2] = ".baabdb."
        if f < STUPS - 4 and (f // 3) % 2:
            z[5] = "a..bb..."
        mal(b, round(mx - sx) + 0.5, boden - hop2, z, MF, True)
        x0 = round(k2 - sx)
        b.figur(x0 - 1, boden - 3, [".rr.", "rrrr", "rrrr", ".rr."], {"r": (240, 50, 60)})
        dreh = round(k2) % 4 if k2 != 54 else 0          # der helle Tupfer wandert beim Rollen
        b.setze(x0 + (0, 0, 1, 1)[dreh], boden - (2, 1, 1, 2)[dreh], (255, 214, 200))
    riesenblume(b, 32, -11 + s, f - GROSS)
    if froh:
        herzchen(b, 45, 1 + (f // 9) % 2)


bilder = gerafft(sparblende(szene("kammer", [], [], ende=ENDE, extra=extra)), 250)
