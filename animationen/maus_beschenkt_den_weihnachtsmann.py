"""Nach der langen Nacht liegt der Weihnachtsmann im Bett und schläft tief und fest. Da kommt auf Zehenspitzen eine kleine Maus mit roter Mütze und weißem Bart herein und zieht einen Schlitten mit einem Päckchen. Sie stellt es vor sein Kissen und huscht davon, und als er aufwacht, strahlt er über das ganze Gesicht."""
from szene import szene
from _form import mal
from _gesichter import KOPF, KOPFF, santa
from _krimskrams import wegpunkt
from _raffen import gerafft
from _rappelkiste import rodel, stube
from _setzkasten import herzchen
from _zettelkasten import paeckchen, schlafz

NAME = "maus_beschenkt_den_weihnachtsmann"
TITEL = "Die Maus beschenkt den Weihnachtsmann"
MODELL = "Opus 5.6"

WAND = (40, 60, 140)
KOMMT, DA, LEGT, GEHT, FORT, WACH, SIEHT, FREUT, ENDE = 34, 100, 116, 128, 166, 184, 198, 214, 304
WICHTELMAUS = ["...rrrw..", "..rrrrr..", "aawwwwwaa", "aabbbbbaa", "..bkbkb..", "..bbabb..", "..wwwww..", "..rwwwr..", ".rrrrrrr.", "..b...b.."]
WMF = {"r": (240, 40, 60), "w": (255, 255, 255), "a": (255, 120, 160), "b": (196, 200, 226), "k": (14, 10, 26)}


def bett(b, f, augen, blick):
    """Links das Kopfende, davor Kissen und Matratze, darin der große Kopf mit roter Schlafmütze."""
    b.rechteck(0, 4, 3, 12, (190, 116, 70))
    b.rechteck(3, 8, 23, 6, (222, 232, 255))
    b.rechteck(3, 14, 25, 2, (190, 116, 70))
    if blick and augen == "auf":                        # er schaut zum Päckchen
        z = list(KOPF)
        z[2], z[3] = "..hhhwwhhhhwwhh..", "..hhhwkhhhhwkhh.."
        mal(b, 13.5, 13, z, KOPFF)
    else:
        santa(b, 13, 4, f, augen=augen)
    b.rechteck(5, 2, 17, 2, (255, 255, 255))            # Schlafmütze mit Bommel
    b.rechteck(7, 0, 14, 2, (236, 40, 60))
    b.rechteck(20, 1, 5, 2, (236, 40, 60))
    b.rechteck(24, 3, 3, 3, (255, 255, 255))


def extra(bild, f, leer):
    stube(bild, leer, WAND)
    morgen = f >= WACH - 10
    for e, h in ((bild, morgen), (leer, False)):        # Fenster: Nacht oder Morgen
        e.rechteck(46, 1, 13, 7, (240, 244, 255))
        e.rechteck(47, 2, 11, 5, (255, 190, 110) if h else (12, 16, 60))
        if h:
            e.rechteck(54, 5, 4, 2, (255, 246, 150))
            e.rechteck(55, 4, 2, 1, (255, 246, 150))
        else:
            e.setze(49, 3, (255, 240, 170))
            e.setze(55, 5, (255, 240, 170))
        e.rechteck(52, 2, 1, 5, (240, 244, 255))
    augen = "zu" if f < WACH else "weit" if f < SIEHT else "auf" if f < FREUT or (f // 11) % 2 else "froh"
    bett(bild, f, augen, SIEHT <= f)
    if f < WACH - 6:
        schlafz(bild, f, 30, 2)
    if f >= LEGT:                                       # das Päckchen steht vor dem Kissen
        paeckchen(bild, 30, 13, 9, 6, (60, 200, 110), (255, 230, 90))
    if KOMMT <= f < FORT:                               # die Maus als Weihnachtsmann mit Schlitten
        geht = f < DA or f >= GEHT
        x = wegpunkt(f, ((KOMMT, 72), (DA, 45), (GEHT, 45), (FORT, 84)))
        hop = 1 if geht and (f // 5) % 2 else 0
        sx = x + 15 if f < GEHT else x + 15
        rodel(bild, sx, 13, 9, (255, 160, 60))
        if f < DA:
            paeckchen(bild, round(sx) - 5, 10, 9, 6, (60, 200, 110), (255, 230, 90))
        elif f < LEGT:                                  # sie hebt es über sich hinweg nach vorn
            p = (f - DA) / (LEGT - DA)
            paeckchen(bild, round(55 - 25 * p), round(10 + 3 * p - 16 * p * (1 - p) * 0.4), 9, 6, (60, 200, 110), (255, 230, 90))
        seil = round(x) + 4
        bild.rechteck(seil, 11, max(0, round(sx) - 4 - seil), 1, (240, 230, 200))
        mal(bild, x + 0.5, 13 - hop, WICHTELMAUS, WMF, links=f < GEHT)
    if f >= FREUT + 8:
        herzchen(bild, 36, 1 + (f // 12) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 206)
