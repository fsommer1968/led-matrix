"""Im Mondschein steht ein weißes Pferd und gähnt, und auf der Leine hängt etwas mit schwarzen Streifen. Es zieht es herunter und schlüpft hinein, erst vorn und dann hinten, und auf einmal ist es ein Zebra. Denn die Streifen sind sein Schlafanzug, und nun setzt es noch die Schlafmütze auf und schläft zufrieden ein."""
from szene import szene
from _kramkiste import winternacht
from _krimskrams import wegpunkt
from _raffen import gerafft
from _sammelsurium import hut
from _stell import zu
from _zettelkasten import kleiner_mond, schlafz

NAME = "schimmel_im_schlafanzug"
TITEL = "Der gestreifte Schlafanzug"
MODELL = "Opus 5.6"

HIMMEL = (40, 74, 170)
#        Pferd, 17 breit und 11 hoch, schaut nach links; s = hier sitzen die Streifen
PFERD = ["..w.w............", "..wwwm...........", ".wkwwwm..........", "wwwwwwwm.........", "nwwswwswm........", "...wswwswwswwsw..", "...wswwswwswwswm.", "...wswwswwswwswm.", "...wswwswwswwswm.", "...ws.ws..ws.sw..", "...hh.hh..hh.hh.."]
PF = {"w": (250, 252, 255), "m": (170, 184, 230), "n": (255, 190, 200), "k": (24, 16, 44), "h": (120, 110, 160), "s": (250, 252, 255)}
STREIF = (24, 18, 56)
LEINE = 4
GAEHNT, GEHT, DA, ZIEHT, UEBER, AN, MUETZE, SCHLAEFT, ENDE = 20, 52, 82, 92, 104, 146, 168, 190, 300
PX = 50


def leine(b):
    for x in (6, 28):
        b.rechteck(x, 3, 1, 11, (190, 130, 80))
    b.rechteck(6, LEINE - 1, 23, 1, (230, 220, 200))


def schlafanzug(b, x, y, f):
    """Gestreifter Schlafanzug an der Leine: 12 breit und 8 hoch, vier Beine."""
    for dx in range(13):
        lang = 8 if dx in (0, 1, 3, 4, 8, 9, 11, 12) else 5
        for dy in range(lang):
            b.setze(x + dx, y + dy, STREIF if dx % 3 == 1 else (250, 252, 255))
    b.setze(x + 1, y - 1, (255, 90, 110))
    b.setze(x + 11, y - 1, (255, 90, 110))


def pferd(b, x, y, f, an, augen, maul, geht):
    """an = so weit (0 bis 1, von vorn nach hinten) steckt es schon im Schlafanzug."""
    z = list(PFERD)
    if geht and (f // 5) % 2:
        z[9], z[10] = "..ws...ws.ws...sw", "..hh...hh.hh...hh"
    x0, grenze = round(x - 8.5), round(2 + 15 * an)
    for r, zeile in enumerate(z):
        for c, q in enumerate(zeile):
            if q == ".":
                continue
            farbe = PF[q]
            if q == "s" and c < grenze and an > 0:
                farbe = STREIF
            if q == "k" and augen == "zu":
                farbe = PF["m"]
            b.setze(x0 + c, y - 10 + r, farbe)
    if augen == "zu":
        b.rechteck(x0 + 2, y - 8, 2, 1, (70, 60, 120))
    if maul:                                            # es gähnt
        b.rechteck(x0, y - 6, 2, 2, (200, 60, 100))
        b.rechteck(x0, y - 4, 3, 1, PF["w"])


def extra(bild, f, leer):
    winternacht(bild, leer, ((14, 1), (34, 2), (43, 1), (36, 9)), HIMMEL)
    kleiner_mond(bild, 58, 4, f, augen="zu" if f >= SCHLAEFT else "auf")
    leine(bild)
    leine(leer)
    x = wegpunkt(f, ((GEHT, PX), (DA, 39)))
    geht = GEHT <= f < DA
    an = min(1, max(0, (f - UEBER) / (AN - UEBER))) if f >= UEBER else 0
    if f < ZIEHT:
        schlafanzug(bild, 11, LEINE, f)
    elif f < UEBER:                                     # es zieht ihn von der Leine
        p = (f - ZIEHT) / (UEBER - ZIEHT)
        schlafanzug(bild, round(11 + 15 * p), round(LEINE + 1.5 * p), f)
    gaehnt = GAEHNT <= f < GAEHNT + 24 or MUETZE + 4 <= f < SCHLAEFT - 2
    schlaeft = f >= SCHLAEFT
    wackelt = (f // 3) % 2 if UEBER <= f < AN else 0
    pferd(bild, x + wackelt, 13, f, an, "zu" if schlaeft or gaehnt or zu(f, 54, 12) else "auf", gaehnt, geht)
    if f >= MUETZE:
        y = round(wegpunkt(f, ((MUETZE, -2), (MUETZE + 10, 4))))
        hut(bild, round(x) - 6, y, "schlaf")
    if f >= SCHLAEFT + 8:
        schlafz(bild, f, 21, 8)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 206)
