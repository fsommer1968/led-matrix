"""Ein kleiner Tropfen schaukelt auf dem Meer, da scheint ihn die Sonne an, und er schwebt als Wölkchen hinauf. Oben ist es so kalt, dass er zur Schneeflocke wird, und er tanzt hinunter auf den Berg. Als die Sonne wiederkommt, schmilzt er, rutscht den Hang hinunter und platscht zurück ins Meer, genau dorthin, wo er losgezogen ist."""
import math

from szene import szene
from _buehne import weich
from _form import mal
from _krimskrams import himmelsfarbe, puffchen, sonnengesicht, wegpunkt
from _raffen import gerafft
from _setzkasten import herzchen
from _wunderkiste import spritzer

NAME = "tropfenreise"
TITEL = "Der Tropfen macht eine Reise"
MODELL = "Opus 5.6"

TAG, KALT = (44, 104, 214), (16, 24, 88)
MEER, WELLE, HANG, SCHNEE = (16, 52, 150), (90, 160, 240), (140, 160, 224), (244, 248, 255)
TROPFEN = ["..b..", ".bbb.", "bwbbb", "bkbkb", "bbbbb", ".bbb."]
WOLKE = ["...www...", ".wwwwwww.", "wwwkwkwww", "wwwwmwwww", ".wwwwwww."]
FLOCKE = ["...w...", ".w.w.w.", "..www..", "wwkwkww", "..www..", ".w.w.w.", "...w..."]
FB = {"b": (130, 220, 255), "w": (255, 255, 255), "k": (24, 20, 80), "l": (176, 196, 240), "m": (255, 110, 150)}
MX = 10                                                 # hier schaukelt er im Meer
SONNE, STEIGT, ZIEHT, KALT0, WIRD, FAELLT, LIEGT, MORGEN, SCHMILZT, RUTSCHT, PLATSCH, DAHEIM, ENDE = 16, 44, 62, 78, 112, 118, 152, 172, 194, 202, 230, 244, 278


def hoehe(x):
    """Oberste Zeile des Hangs in Spalte x: links das Meer, rechts der Berg."""
    return 13 - 5.4 * weich(x, 24, 47)


def tag(f):
    return 1 - weich(f, KALT0, KALT0 + 22) + weich(f, MORGEN, MORGEN + 20)


def grund(b, f, farbe):
    b.rechteck(0, 0, 64, 16, farbe)
    for x in range(22, 64):
        y = round(hoehe(x))
        b.rechteck(x, y, 1, 16 - y, HANG)
        b.rechteck(x, y, 1, 2 if x > 43 else 1, SCHNEE)
    b.rechteck(0, 12, 22, 4, MEER)
    for k in range(3):
        x = (3 + 8 * k + f // 7) % 20
        b.rechteck(x, 12 + (k * 2) % 3, 3, 1, WELLE)


def hinten(bild, f, leer):
    grund(leer, 0, TAG)
    p = tag(f)
    farbe = himmelsfarbe((KALT, TAG), p)
    grund(bild, f, farbe)
    if p < 0.5:
        for x, y in ((7, 3), (18, 7), (29, 2), (44, 1), (58, 4), (36, 6)):
            bild.setze(x, y, (200, 210, 255))


def figur(b, x, y, z, f, zu_=False):
    if zu_ or f % 46 in (8, 9, 10):
        z = [q.replace("k", "l") for q in z]
    mal(b, x + 0.5, y, z, FB)


def extra(bild, f, leer):
    # die Sonne: über dem Meer, geht unter, kommt am Morgen über dem Berg wieder
    if f < KALT0 + 20:
        sx, sy = 27, wegpunkt(f, ((SONNE, -8), (SONNE + 16, 6), (KALT0, 6), (KALT0 + 18, -9)))
    else:
        sx = wegpunkt(f, ((SCHMILZT, 40), (RUTSCHT + 8, 26)))
        sy = wegpunkt(f, ((MORGEN, -8), (MORGEN + 18, 3)))
    if sy > -7:
        sonnengesicht(bild, sx, sy, f)
    schaukel = round(math.sin(f * 0.22))
    if f < STEIGT:
        figur(bild, MX, 12 + (schaukel > 0), TROPFEN, f)
        bild.rechteck(MX - 3, 13, 7, 1, WELLE)
        if f > SONNE + 14:                              # es wird warm, er dampft
            for k in range(3):
                u = (f + 5 * k) % 15
                if u < 9:
                    bild.setze(MX - 2 + 2 * k, 5 - u // 2, (220, 240, 255))
    elif f < WIRD:
        puffchen(bild, MX, 9, f - STEIGT)
        x = wegpunkt(f, ((STEIGT, MX), (ZIEHT, 13), (WIRD - 6, 34)))
        y = wegpunkt(f, ((STEIGT, 10), (ZIEHT, 6), (WIRD - 6, 6)))
        if f > KALT0 + 20:
            x += (f // 2) % 2                           # ihm ist kalt
        figur(bild, x, y, WOLKE, f)
    elif f < SCHMILZT:
        puffchen(bild, 34, 5, f - WIRD)
        p = min(1, max(0, (f - FAELLT) / (LIEGT - FAELLT)))
        x = 34 + 19 * p + 2.5 * math.sin(p * 4 * math.pi) * (1 - p)
        y = 6 + p - 0.8 * math.sin(p * 3 * math.pi) * (1 - p)
        figur(bild, x, y, FLOCKE, f, zu_=LIEGT + 4 < f < MORGEN + 8)
    elif f < PLATSCH:
        q = (f - RUTSCHT) / (PLATSCH - RUTSCHT) if f >= RUTSCHT else 0
        x = 53 - 34 * q ** 1.6
        y = hoehe(x) - 1 if x > 22 else 12
        if f < RUTSCHT:                                 # er schmilzt
            puffchen(bild, 53, 5, f - SCHMILZT)
        figur(bild, x, round(y), TROPFEN, f)
        for k in range(1, 4):                           # nasse Spur
            if x + 3 * k + 2 < 53:
                bild.rechteck(round(x) + 2 + 3 * k, round(hoehe(x + 3 * k)), 2, 1, (120, 200, 255))
    else:
        spritzer(bild, 16, 12, f - PLATSCH, (200, 236, 255), 9, 2.8, 20)
        if f >= PLATSCH + 7:
            x = wegpunkt(f, ((PLATSCH + 7, 15), (DAHEIM, MX)))
            froh = f >= DAHEIM
            figur(bild, x, 12 + (schaukel > 0), TROPFEN, f, zu_=froh and (f // 10) % 2 == 0)
            bild.rechteck(round(x) - 3, 13, 7, 1, WELLE)
        if f >= DAHEIM + 4:
            herzchen(bild, MX + 8, 3 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
