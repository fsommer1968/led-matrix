"""Der Wichtel schiebt ein schweres Geschenk in der Schubkarre durch den Schnee, bis er vor Müdigkeit umfällt. Da wachsen dem Geschenk zwei Beine, und ein kleiner Bär schaut oben heraus, er hüpft herunter, setzt den Wichtel in die Karre und schiebt nun ihn."""
from szene import szene
from _beiwerk import herz, tropfen
from _buehne import draussen, weich
from _figurinen import bogen, wichtel
from _flohmarkt import strecke, tanne
from _form import mal, strich
from _raffen import gerafft
from _sammelsurium import BAERCHEN, BCF
from _werkbank import wichtelsitzt
from _zutaten import zett

NAME = "schubkarre"
TITEL = "Wer schiebt hier wen?"
MODELL = "Opus 5.6"

MUEDE, STEHT, SITZT, SCHAUT, SPRINGT, KOPF, DREHT, SCHIEBT, HOPST, LOS, ENDE = 40, 70, 84, 96, 114, 132, 146, 158, 164, 184, 254
KARRE, KARRE_H, RAD, GRIFF = (60, 140, 250), (150, 200, 255), (255, 200, 80), (214, 150, 90)
ROSA, BAND = (255, 90, 150), (255, 226, 110)
WX = 17                                                 # der Wichtel an den Griffen


def hinten(bild, f, leer):
    draussen(bild, leer)


def fahrt(f):
    """Gefahrene Spalten: erst hin, dann langsamer, zum Schluss zurück."""
    if f < STEHT:
        return 0.55 * min(f, MUEDE) + 0.27 * max(0, f - MUEDE)
    if f < LOS:
        return fahrt(STEHT - 1)
    return fahrt(STEHT - 1) - 0.7 * (f - LOS)


def karre(b, x, y, breit=1.0, links=False):
    """Schubkarre: Wanne 12 breit ab Spalte x, Boden y; links = das Rad ist links, die Griffe rechts."""
    s = -1 if links else 1
    m = x + 5.5
    for dy, (a, e) in enumerate(((-5.5, 5.5), (-4.5, 4.5), (-3.5, 3.5))):
        a, e = a * breit, e * breit
        b.rechteck(round(m + a), y - 4 + dy, round(e - a) + 1, 1, KARRE_H if dy == 0 else KARRE)
    rx = round(m + s * 5.5 * breit)
    b.rechteck(rx - 1, y - 2, 3, 3, RAD)
    b.setze(rx, y - 1, (120, 60, 40))
    b.rechteck(round(m - s * 3 * breit), y - 1, 1, 2, GRIFF)
    if breit > 0.9:
        strich(b, [(round(m - s * 6), y - 4), (round(m - s * 9), y - 5)], GRIFF)


def paket(b, x, y, augen=None, beine=0, schritt=0, kopf=0.0, f=0):
    """Das Geschenk, 8 breit und 7 hoch, unterste Zeile y; augen = ein Spalt mit Augen, kopf = der Bär schaut heraus."""
    x, y = round(x), round(y)
    if beine:
        for k, dx in enumerate((-3, 1)):
            b.rechteck(x + dx + (schritt if k else -schritt), y + 1, 2, beine, BCF["b"])
    n = round(4 * kopf)
    if n:
        z = list(BAERCHEN)[:4]
        if f % 40 in (5, 6, 7):
            z[2] = "bbbbbbb"
        mal(b, x + 0.5, y - 7 + len(z[:n]) - n, z[:n], BCF)
    b.rechteck(x - 4, y - 6, 8, 7, ROSA)
    b.rechteck(x - 1, y - 6, 2, 7, BAND)
    if not n:
        if augen is not None:
            b.rechteck(x - 4, y - 7, 8, 1, ROSA)
            b.rechteck(x - 4, y - 6, 8, 2, (40, 20, 60))
            b.rechteck(x - 2 + augen, y - 6, 1, 2, (255, 255, 255))
            b.rechteck(x + 1 + augen, y - 6, 1, 2, (255, 255, 255))
            b.rechteck(x - 1, y - 8, 2, 1, BAND)
        else:
            b.setze(x - 2, y - 7, BAND)
            b.setze(x + 1, y - 7, BAND)


def extra(bild, f, leer):
    s = fahrt(f)
    baum = lambda b, x: tanne(b, x, 13, (24, 104, 110), (90, 70, 110))
    strecke(bild, s, [(k * 23 - 60, baum) for k in range(8)])
    if f < DREHT:                                       # der Wichtel schiebt nach rechts
        karre(bild, 24, 13)
        muede = f >= MUEDE
        if f < SITZT:
            wichtel(bild, WX, 13, f if not muede else f // 2, geht=f < STEHT)
            if muede:
                tropfen(bild, f, WX - 4, 5, weit=-1)
    elif f < SCHIEBT:                                   # die Karre dreht sich um
        p = (f - DREHT) / (SCHIEBT - DREHT)
        karre(bild, 24, 13, breit=max(0.15, abs(1 - 2 * p)), links=p > 0.5)
    if f < SPRINGT:
        augen = None
        if f >= SCHAUT:
            augen = -1 if (f - SCHAUT) // 6 % 3 == 0 else 0 if (f - SCHAUT) // 6 % 3 == 1 else 1
        paket(bild, 30, 8, augen=augen)
    elif f < SCHIEBT:
        x, y = bogen((f - SPRINGT) / 14, 30, 8, 47, 11, 1.2)
        paket(bild, x, max(8, y) if f < KOPF else 11, augen=0, beine=2, kopf=weich(f, KOPF, KOPF + 8), f=f)
    # nun schiebt der Bär
    if f >= SCHIEBT:
        v = 9 * weich(f, SCHIEBT, HOPST + 4) - 8 * weich(f, LOS, LOS + 30)
        x = round(24 - v)
        karre(bild, x, 13, links=True)
        strich(bild, [(x + 15, 8), (x + 19, 8)], BCF["b"], 1)
        paket(bild, x + 23, 11, beine=2, schritt=(f // 4) % 2 if f >= LOS or f < HOPST else 0, kopf=1, f=f)
        if f >= HOPST:
            px, py = bogen((f - HOPST) / 12, 10, 13, x + 5, 8, 1.5)
            wichtelsitzt(bild, px, max(8, py) if f < HOPST + 12 else 8, f, links=True, froh=f >= LOS, schreck=f < HOPST + 14)
        if f >= LOS + 10:
            herz(bild, x + 14, 2 - (f // 10) % 2)
    if SITZT <= f < HOPST:
        wichtelsitzt(bild, WX - 7 * weich(f, SITZT, SITZT + 9), 13, 9)
        if f > SITZT + 10:
            zett(bild, f, 13, 4)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)
