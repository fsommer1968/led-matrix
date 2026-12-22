"""Der Fuchs lädt den Storch zur heißen Suppe ein, doch aus dem flachen Teller kann der mit seinem langen Schnabel nichts trinken, dann gießt der Storch die Suppe in eine hohe schmale Vase, und nun kommt der Fuchs nicht hinein. Beide sitzen hungrig da, da bringt die Maus zwei Strohhalme."""
from szene import szene
from _beiwerk import ausruf, frage
from _buehne import draussen, huepft, weich
from _form import mal
from _gestalten import maus
from _manege import FUCHSF, herzen
from _raffen import gerafft
from _stell import zu

NAME = "flacher_teller"
TITEL = "Fuchs und Storch bei der Suppe"
MODELL = "Opus 5.6"

HIMMEL = (46, 92, 196)
HOLZ, HOLZ_H, SUPPE, GLAS, TELLER = (170, 104, 70), (214, 146, 100), (255, 170, 50), (150, 225, 245), (246, 250, 255)
FUCHS = [".......f..f..", ".......ffff..", "......ffkfff.", "......fffffnn", "t......ffww..", "tt....ffww...", "ttt..fffww...", "wtfffffff....", ".wffff.ff...."]
LECKT = [".............", "......f..f...", "......ffffff.", "......ffkffff", "t.....ffffwwn", "tt....ffww...", "ttt..fffww...", "wtfffffff....", ".wffff.ff...."]
FF = {**FUCHSF, "z": (255, 110, 150)}
SF = {"w": (255, 255, 255), "k": (20, 22, 44), "s": (255, 90, 50), "b": (40, 40, 80)}
FX, TX, SX = 13, 32, 50                                 # Fuchs, Tisch, Storch
TELLER_AB, GIESST, VASE, TRINKT_S, SATT, MAUS_, HALME, TRINKEN, ENDE = 72, 82, 98, 104, 142, 150, 172, 186, 254


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL)
    for b in (bild, leer):
        b.rechteck(TX - 6, 12, 13, 1, HOLZ_H)           # ein niedriger Baumstumpf als Tisch
        b.rechteck(TX - 5, 13, 11, 1, HOLZ)
        b.rechteck(43, 1, 9, 2, (120, 160, 236))


def storch(b, x, y, f, kopf=(0, 0), zu_=False, froh=False):
    """Storch, schaut nach links; kopf = Verschiebung des Kopfes gegenüber dem Leib."""
    x, y = round(x), round(y)
    b.rechteck(x + 1, y - 2, 1, 3, SF["s"])             # lange rote Beine
    b.rechteck(x + 4, y - 2, 1, 3, SF["s"])
    for dy, (a, w) in enumerate(((0, 6), (-1, 9), (-1, 9), (0, 7))):
        b.rechteck(x + a, y - 6 + dy, w, 1, SF["w"])
    b.rechteck(x + 6, y - 5, 4, 1, SF["b"])
    b.rechteck(x + 5, y - 4, 5, 1, SF["b"])
    kx, ky = x - 2 + kopf[0], y - 11 + kopf[1]
    n = max(1, y - 6 - ky - 1)
    for k in range(n + 1):                              # der Hals
        b.rechteck(round(kx + (x - kx) * k / n), ky + 1 + k, 2, 1, SF["w"])
    b.rechteck(kx - 1, ky, 3, 3, SF["w"])
    if not zu_:
        b.setze(kx, ky + 1, SF["k"])
    b.rechteck(kx - 7, ky + 2, 6, 1, SF["s"])           # der lange Schnabel
    return kx - 7, ky + 2


def vase(b, voll):
    b.rechteck(TX - 2, 4, 1, 7, GLAS)
    b.rechteck(TX + 2, 4, 1, 7, GLAS)
    b.rechteck(TX - 3, 3, 1, 1, GLAS)
    b.rechteck(TX + 3, 3, 1, 1, GLAS)
    b.rechteck(TX - 2, 11, 5, 1, GLAS)
    n = round(7 * voll)
    b.rechteck(TX - 1, 11 - n, 3, n, SUPPE)


def dampf(b, f, x, y):
    for k in range(2):
        u = (f + 12 * k) % 24
        if u < 18:
            b.setze(x - 1 + 3 * k + (u // 4) % 2, y - u // 4, (190, 214, 255))


def extra(bild, f, leer):
    teller = f < VASE
    # das Geschirr
    if teller:
        voll = f < GIESST + 10
        bild.rechteck(TX - 5, 11, 11, 1, TELLER)
        bild.rechteck(TX - 6, 10, 13, 1, TELLER)
        if voll:
            bild.rechteck(TX - 4, 10, 9, 1, SUPPE)
            dampf(bild, f, TX, 8)
    else:
        v = 1 if f < TRINKT_S else 1 - 0.35 * weich(f, TRINKT_S, SATT) if f < TRINKEN else 0.65 - 0.6 * weich(f, TRINKEN + 6, ENDE - 20)
        vase(bild, v)
    # der Fuchs
    z, fx, fy = list(FUCHS), FX, 13
    if f < TELLER_AB:                                   # er schleckt genüsslich
        fx = FX + 7
        if (f // 6) % 2 or f < 10:
            z = list(LECKT)
            if f > 10:
                bild.rechteck(TX - 6, 9, 2, 1, FF["z"])
        if (f // 12) % 2:
            z = [r.replace("k", "f") for r in z]
    elif TRINKT_S <= f < SATT:                          # vergeblich: die Schnauze passt nicht hinein
        fx = FX + 8 + (f // 6) % 2
        if (f // 6) % 2:
            fy = 12
    elif f >= TRINKEN:
        fx = FX + 4
        if (f // 10) % 2:
            z = [r.replace("k", "f") for r in z]
    if zu(f, 50, 16):
        z = [r.replace("k", "f") for r in z]
    mal(bild, fx, fy, z, FF)
    # der Storch
    kopf, zu_ = (0, 0), zu(f, 52, 24)
    if 12 <= f < TELLER_AB:                             # sein Schnabel klappert nur auf dem Teller
        kopf = (0, 5) if (f // 7) % 2 else (0, 3)
    elif TRINKT_S <= f < SATT:                          # der Schnabel steckt in der Vase
        kopf, zu_ = (-3, 0), (f // 10) % 2
    elif f >= TRINKEN:
        zu_ = (f // 10) % 2
    if TRINKT_S <= f < SATT:                            # von oben hinein
        x = SX - 5
        bild.rechteck(x + 1, 11, 1, 3, SF["s"])
        bild.rechteck(x + 4, 11, 1, 3, SF["s"])
        for dy, (a, w) in enumerate(((0, 6), (-1, 9), (-1, 9), (0, 7))):
            bild.rechteck(x + a, 7 + dy, w, 1, SF["w"])
        bild.rechteck(x + 6, 8, 4, 1, SF["b"])
        bild.rechteck(x + 5, 9, 5, 1, SF["b"])
        for hx, hy in ((45, 6), (44, 5), (43, 4), (42, 3), (41, 2), (39, 1), (37, 1), (36, 1)):
            bild.rechteck(hx, hy, 2, 2, SF["w"])          # der Hals im Bogen
        bild.rechteck(33, 0, 4, 3, SF["w"])
        if not zu_:
            bild.setze(34, 1, SF["k"])
        tief = 4 + (f // 8) % 2
        bild.rechteck(TX, 1, 2, 1, SF["s"])
        bild.rechteck(TX, 2, 1, tief + 1, SF["s"])
    elif GIESST <= f < TRINKT_S:                        # die Suppe wird umgefüllt
        storch(bild, SX, 13, f, (0, 0), zu_)
    else:
        storch(bild, SX - (6 if 12 <= f < TELLER_AB else 0), 13, f, kopf, zu_)
    if 26 <= f < TELLER_AB:
        frage(bild, 47, 0)
    if TRINKT_S + 10 <= f < SATT:
        frage(bild, 25, 0)
    # die Maus bringt zwei Strohhalme
    if f >= MAUS_:
        mx = 66 - (66 - TX) * weich(f, MAUS_, HALME) if f < HALME else TX
        if f < HALME:
            maus(bild, mx, 13 - (f // 4) % 2, f, links=True)
            bild.linie(round(mx) - 3, 6, round(mx) + 3, 3, (255, 120, 180))
            bild.linie(round(mx) - 3, 8, round(mx) + 3, 5, (130, 240, 150))
        else:
            maus(bild, TX + 7, 13 - (huepft(f, 2, 7) if f > TRINKEN else 0), f, links=True)
            # links der rosa Halm für den Fuchs, rechts der grüne für den Storch
            bild.linie(TX, 7, TX - 2, 1, (255, 120, 180))
            bild.linie(TX - 2, 1, TX - 8, 7, (255, 120, 180))
            bild.linie(TX + 1, 7, TX + 2, 2, (130, 240, 150))
            bild.linie(TX + 2, 2, TX + 8, 4, (130, 240, 150))
            if HALME <= f < HALME + 12:
                ausruf(bild, 12, 0)
                ausruf(bild, 56, 0)
    if f > TRINKEN + 10:
        herzen(bild, f, TRINKEN + 10, ((9, 3), (57, 5)))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
