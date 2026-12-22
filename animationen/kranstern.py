"""Der kleine Kran soll den großen Stern auf den Christbaum setzen, doch sein Arm ist zu kurz. Er streckt sich und streckt sich, da verbeugt sich der Baum höflich und lässt sich den Stern aufsetzen."""
import math

from szene import eff, szene
from _buehne import draussen, huepft, weich
from _figurinen import stern
from _form import STUFEN, TANNE, TANNE_H, glanz, strich
from _stell import zu

NAME = "kranstern"
TITEL = "Der kleine Kran"
MODELL = "Opus 5.6"

HIMMEL = (18, 30, 104)
GELB, GELB_D, SCHWARZ = (255, 200, 30), (215, 140, 10), (24, 24, 44)
TX, OBEN, UNTEN = 50, 5, 12                             # der Baum
HEBT, STRECKT, MUEDE, NOCH, BEUGT, UNTEN_T, SITZT, HOCH, ENDE = 14, 46, 78, 92, 122, 142, 150, 170, 232


def hinten(bild, f, leer):
    draussen(bild, leer, himmel=HIMMEL)


def beugung(f):
    b = weich(f, BEUGT, UNTEN_T) - weich(f, SITZT + 4, HOCH)
    if f >= HOCH:                                       # er federt noch ein wenig nach
        b = 0.16 * math.sin((f - HOCH) * 0.5) * max(0, 1 - (f - HOCH) / 26)
    return b


def baum(bild, f):
    """Der Baum in Scheiben: je weiter oben, desto weiter neigt er sich nach links. Liefert den Ort der Spitze."""
    b = beugung(f)
    n = UNTEN - OBEN + 1
    bild.rechteck(TX - 1, 13, 3, 1, (150, 90, 45))
    spitze = (TX, OBEN)
    for k in range(n - 1, -1, -1):
        h = (n - 1 - k) / (n - 1)
        x, y = round(TX - 9 * b * h ** 1.5), round(OBEN + k + 2.4 * abs(b) * h ** 2)
        halb = STUFEN[k]
        bild.rechteck(x - halb, y, 2 * halb + 1, 1, TANNE)
        if k and halb > STUFEN[k + 1] or k == n - 1:
            bild.setze(x + halb, y, TANNE_H)
        if k == 3:
            auge = (x, y)
        if k == 6:
            unten = (x, y)
        if k == 0:
            spitze = (x, y)
    ax, ay = auge
    schaut = -1 if f < HOCH else 0
    for s in (-1, 1):                                   # sein Gesicht
        bild.rechteck(ax + s * 2 - (s > 0), ay, 2, 2, (255, 255, 255))
        if zu(f, 50, 34) or f > HOCH + 20 and (f // 12) % 2:
            bild.rechteck(ax + s * 2 - (s > 0), ay, 2, 1, TANNE)
        bild.setze(ax + s * 2 - (s > 0) + (0 if schaut or s > 0 else 1), ay + 1, (10, 30, 20))
    bild.rechteck(ax - 1, ay + 3, 3, 1, (240, 70, 80))
    for dx, c in ((-5, (255, 190, 60)), (4, (90, 190, 255))):
        bild.rechteck(unten[0] + dx, unten[1], 2, 2, c)
    return spitze


def kran(bild, f):
    """Kleiner Autokran mit Gesicht; liefert das Ende des Arms."""
    mueht = STRECKT + 12 <= f < MUEDE or NOCH + 10 <= f < BEUGT
    hoch = huepft(f, 2, 9) if f > HOCH + 12 else 0
    y = 13 - hoch
    x0, y0 = 10, y - 6
    x1, y1 = 22 + 8 * weich(f, HEBT, STRECKT), 6 - 3 * weich(f, HEBT, STRECKT)
    lang = weich(f, STRECKT, STRECKT + 14) - 0.7 * weich(f, MUEDE, MUEDE + 10) + 0.7 * weich(f, NOCH, NOCH + 14)
    x1, y1 = x1 + 7 * lang, y1 - 2 * lang - (0.6 if mueht and (f // 2) % 2 else 0)
    if f >= SITZT:                                      # geschafft: der Arm fährt wieder ein
        q = weich(f, SITZT + 6, HOCH + 10)
        x1, y1 = x1 - 15 * q, y1 + 5 * q
    y1 -= hoch if f > HOCH + 12 else 0
    strich(bild, [(x0, y0), (x1, y1)], GELB_D, 2)
    strich(bild, [(x0, y0), (x0 + (x1 - x0) * 0.6, y0 + (y1 - y0) * 0.6)], GELB, 2)
    # Fahrgestell, Räder, Kabine mit Gesicht
    bild.rechteck(2, y - 4, 17, 3, GELB)
    bild.rechteck(2, y - 2, 17, 1, GELB_D)
    bild.rechteck(11, y - 8, 8, 5, GELB)
    for s, ax in ((0, 13), (1, 16)):
        bild.rechteck(ax, y - 7, 2, 2, (255, 255, 255))
        bild.setze(ax + 1, y - 7 + (0 if f < HOCH else 1), SCHWARZ)
        if mueht or zu(f, 44, 6) or f > HOCH + 12 and (f // 10) % 2:
            bild.rechteck(ax, y - 7, 2, 1, GELB)
            bild.rechteck(ax, y - 6, 2, 1, SCHWARZ)
    bild.rechteck(14, y - 4, 3, 1, (220, 60, 50) if f > HOCH else SCHWARZ)
    for x in (4, 14):
        bild.rechteck(x, y - 1, 4, 2, SCHWARZ)
        bild.rechteck(x + 1, y - 1, 2, 1, (170, 175, 200))
    if mueht and (f // 5) % 2:                          # Schweißtropfen
        bild.setze(20, y - 9, (140, 210, 255))
        bild.setze(9, y - 9, (140, 210, 255))
    return round(x1), round(y1)


def extra(bild, f, leer):
    sx, sy = baum(bild, f)
    x, y = kran(bild, f)
    if f < SITZT:                                       # der Stern am Haken
        q = weich(f, UNTEN_T - 4, SITZT)
        ox, oy = x + 1, y + 4
        ox, oy = ox + (sx - ox) * q, oy + (sy - 2 - oy) * q
        bild.linie(x + 1, y + 1, round(ox), round(oy) - 2, (190, 195, 220))
        stern(bild, ox, oy)
    else:
        bild.linie(x + 1, y + 2, x + 1, y + 3, (190, 195, 220))
        stern(bild, sx, sy - 2)
        if f > HOCH + 6:
            for n in range(3):
                glanz(bild, f + 8 * n, TX + (0, -4, 4)[n], (2, 10, 9)[n])


bilder = szene("kammer", [], [eff("frage", MUEDE, 14, 7, 2), eff("herz", HOCH + 22, 26, 33, 4)], ende=ENDE, hinten=hinten, extra=extra)
