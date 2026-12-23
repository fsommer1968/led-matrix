"""Der Nussknacker muss niesen, da flattert ihm der Schnurrbart davon wie ein kleiner Vogel und setzt sich erst dem Kind ins Gesicht, dann dem Schneemann und dann der Maus. Zuletzt landet er in seinem Nest, dort warten drei winzige Schnurrbärtchen, und am Ende trägt jeder eines im Gesicht."""
import math

from szene import szene
from _beiwerk import ausruf, frage
from _buehne import draussen, huepft, weich
from _figurinen import kind
from _form import mal
from _kabinett import nussknacker
from _manege import funkeln, herzen, schneemann
from _raffen import gerafft
from _truhe import mausvorn

NAME = "bartvogel"
TITEL = "Der flatternde Schnurrbart"
MODELL = "Opus 5.6"

HIMMEL = (150, 206, 255)
BART = (60, 26, 60)
RUHT = [".kk.kk.", "k..k..k"]
AUF = ["k.....k", "kk...kk", ".kkkkk."]
AB = ["..kkk..", ".kk.kk.", "k.....k"]
KLEIN = {"ruht": ["kk.kk"], "auf": ["k...k", ".kkk."], "ab": [".kkk.", "k...k"]}
NX, KX, SX, MX = 5, 16, 29, 42                          # Nussknacker, Kind, Schneemann, Maus
NIEST, ZU_KIND, WEITER1, ZU_SCHNEE, WEITER2, ZU_MAUS, WEITER3, NEST, FLIEGEN, SITZEN, ENDE = 22, 42, 66, 80, 104, 118, 142, 156, 178, 200, 254
NESTX = 55
MAUSFARBE = {"b": (134, 138, 184)}


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL)
    for b in (bild, leer):                              # kahler Baum mit Nest
        b.rechteck(60, 0, 3, 14, (170, 104, 66))
        b.rechteck(50, 8, 10, 1, (170, 104, 66))
        b.rechteck(51, 7, 8, 1, (214, 150, 70))         # das Nest
        b.rechteck(50, 6, 10, 1, (240, 190, 100))
        b.rechteck(49, 5, 2, 1, (240, 190, 100))
        b.rechteck(59, 5, 1, 1, (240, 190, 100))


def bart(b, x, y, f, art="flug", klein=False, links=False):
    """Der Schnurrbart: Mitte bei x, unterste Zeile y; art = ruht oder flug."""
    if art == "ruht":
        z = KLEIN["ruht"] if klein else RUHT
    elif klein:
        z = KLEIN["auf" if (f // 3) % 2 else "ab"]
    else:
        z = AUF if (f // 4) % 2 else AB
    mal(b, x + 0.5, y, z, {"k": BART})


def flug(f, t0, t1, a, c, hoch=5):
    p = weich(f, t0, t1)
    return a[0] + (c[0] - a[0]) * p, a[1] + (c[1] - a[1]) * p - hoch * math.sin(math.pi * p) + (1 if (f // 4) % 2 else 0)


def kleine(bild, f, hinter):
    """Die drei Kleinen: im Nest, auf dem Heimflug (hinter den Figuren) und im Gesicht."""
    ziele = ((KX, 10, 0), (SX, 7, 1), (MX, 13, 2))
    for q, (zx, zy, v) in enumerate(ziele):
        ab = FLIEGEN + 4 + 3 * q
        an = SITZEN + 3 * q
        if f < NEST - 6:
            if (f // 12 + q) % 3 == 0 and f > NIEST:    # ab und zu schaut eines heraus
                bild.rechteck(52 + 2 * q, 5, 2, 1, BART)
        elif f < ab:                                    # sie sperren die Schnäbel auf
            hx = 52 + 3 * q
            bild.setze(hx - 1, 4 - (f // 4 + q) % 2, BART)
            bild.setze(hx + 1, 4 - (f // 4 + q) % 2, BART)
            bild.setze(hx, 5, BART)
            bild.setze(hx, 4, (255, 120, 20))
        elif f < an:
            if hinter:                                  # sie fliegen hinter den Figuren vorbei
                bart(bild, *flug(f, ab, an, (52 + 3 * q, 5), (zx, zy), 2), f + 2 * q, klein=True)
        elif not hinter:
            h = huepft(f, 2, 9) if q == 0 else huepft(f + 5, 2, 9) if q == 2 else 0
            bart(bild, zx, zy - h, f, "ruht", klein=True)


def extra(bild, f, leer):
    froh = f >= SITZEN
    kleine(bild, f, True)
    if FLIEGEN <= f < SITZEN - 6:
        bart(bild, *flug(f, FLIEGEN, SITZEN - 2, (NESTX - 1, 3), (NX, 8), 1), f)
    # die Figuren
    ha = NIEST - 14 <= f < NIEST
    nussknacker(bild, NX, 13 - ((f - NIEST + 14) // 7 if ha else 0), f, offen=NIEST <= f < NIEST + 12 or ha and (f // 4) % 2 == 0, zu_=NIEST - 8 <= f < NIEST + 10)
    kind(bild, KX, 13 - (huepft(f, 2, 9) if froh else 0), f, froh=froh)
    schneemann(bild, SX, 13, f, froh=froh, links=False)
    mausvorn(bild, MX, 13 - (huepft(f + 5, 2, 9) if froh else 0), f, froh=froh, farben=MAUSFARBE)
    if NIEST <= f < NIEST + 10:                         # hatschi
        for k in range(6):
            bild.setze(NX + 5 + (f - NIEST) * 0.7 + k % 3, 5 + k, (255, 255, 255))
    if NIEST + 14 <= f < NIEST + 40:
        ausruf(bild, NX + 5, 0, (230, 40, 60))
    # der große Schnurrbart
    n, k, s, m = (NX, 8), (KX, 11), (SX, 7), (MX, 13)
    if f < NIEST:
        bart(bild, NX, 8 - ((f - NIEST + 14) // 7 if ha else 0), f, "ruht")
    elif f < ZU_KIND:
        bart(bild, *flug(f, NIEST, ZU_KIND, n, k, 7), f)
    elif f < WEITER1:
        bart(bild, KX, 11, f, "ruht")
    elif f < ZU_SCHNEE:
        bart(bild, *flug(f, WEITER1, ZU_SCHNEE, k, s, 5), f)
    elif f < WEITER2:
        bart(bild, SX, 7, f, "ruht")
    elif f < ZU_MAUS:
        bart(bild, *flug(f, WEITER2, ZU_MAUS, s, m, 5), f)
    elif f < WEITER3:
        bart(bild, MX, 13, f, "ruht")
    elif f < NEST:
        bart(bild, *flug(f, WEITER3, NEST, m, (NESTX, 3), 3), f)
    elif f < FLIEGEN:
        bart(bild, NESTX - 1, 2 + (f // 8) % 2, f)
    elif f < SITZEN - 6:
        pass
    elif f < SITZEN - 2:
        bart(bild, *flug(f, FLIEGEN, SITZEN - 2, (NESTX - 1, 3), n, 1), f)
    else:
        bart(bild, NX, 8, f, "ruht")
        if f < SITZEN + 24:
            funkeln(bild, f, NX, 7, (255, 255, 255), 6)
    kleine(bild, f, False)
    if ZU_KIND + 4 <= f < WEITER1:
        frage(bild, KX + 5, 0, (40, 60, 180))
    if ZU_MAUS + 4 <= f < WEITER3:
        frage(bild, MX - 5, 2, (40, 60, 180))
    if f >= SITZEN + 8:
        herzen(bild, f, SITZEN + 8, ((9, 3), (38, 4)), farbe=(240, 40, 100))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 190)
