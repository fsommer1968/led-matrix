"""Der kleine Bär zieht auf dem Schlitten einen Christbaum heim, doch der Weg ist weit, und er wird so müde, dass er sich hinsetzt und einschläft. Da macht der Baum die Augen auf und hüpft vom Schlitten. Nun liegt der Bär darauf und schläft, und der Baum zieht ihn nach Hause zur Maus."""
from szene import szene
from _form import mal
from _gestalten import huepft, maus
from _klimperkasten import SCHLITTEN
from _kramkiste import schlafz5, winternacht
from _krimskrams import baersitzt, wegpunkt
from _raffen import gerafft
from _schatulle import sparblende
from _setzkasten import herzchen, tanne
from _spielkiste import baeumchen
from _wunderkammer import schaubaer

NAME = "baum_zieht_baer"
TITEL = "Wer zieht hier wen nach Hause?"
MODELL = "Opus 5.6"

GELB, WAND, WEISS, FERN = (255, 224, 120), (206, 74, 90), (246, 249, 255), (34, 74, 120)
SCHLAEFT, WACH, RUNTER, SCHIEBT, VORN, ZIEHT, DA, ENDE = 70, 100, 116, 128, 152, 164, 224, 290
SF = {"r": (240, 60, 70), "g": (255, 214, 60), "y": (255, 190, 80)}


def hinten(bild, f, leer):
    winternacht(bild, leer, ((9, 2), (22, 4), (38, 1), (51, 3)))


def extra(bild, f, leer):
    cam = wegpunkt(f, ((0, 0), (SCHLAEFT, 46), (ZIEHT, 46), (DA, 117)))
    for x in (4, 27, 52, 79, 101, 124, 149):            # Tannen am Weg
        tanne(bild, round(x - cam * 0.75), 13, FERN, False)
    hx = 168 - round(cam)                               # zu Hause
    if hx < 70:
        bild.rechteck(hx, 4, 22, 10, WAND)
        for k in range(4):
            bild.rechteck(hx - 2 + 2 * k, 3 - k, 40, 1, WEISS)
        bild.rechteck(hx + 4, 6, 7, 8, GELB)
    # der Schlitten, darauf erst der Baum und dann der Bär
    sx = wegpunkt(f, ((SCHIEBT, 14), (VORN - 4, 34), (ZIEHT, 34), (ZIEHT + 14, 13)))
    faehrt = f < SCHLAEFT - 6 or ZIEHT + 6 <= f < DA - 4
    ruck = 1 if faehrt and (f // 5) % 3 == 0 else 0
    # der Baum
    if f < RUNTER:
        baeumchen(bild, sx - 1, 9 - ruck, f, augen=f >= WACH)
        tx = 0
    else:
        p = min(1, (f - RUNTER) / 10)
        tx = wegpunkt(f, ((RUNTER, 13), (RUNTER + 10, 5), (SCHIEBT, 5), (VORN - 4, 24), (ZIEHT - 6, 46), (ZIEHT + 14, 38), (ENDE, 38)))
        y = 9 + 4 * p - 3 * 4 * p * (1 - p) * 0.3
        if p == 1 and f < DA:
            y = 13 - (f // 3) % 2 if f < VORN + 6 or faehrt else 13
        if f >= DA:
            y = 13 - huepft(f, 1, 9)
        if f < ZIEHT - 6:                               # er geht hinter dem Schlitten vorbei nach vorn
            baeumchen(bild, tx, y, f, augen=True)
    # der Bär
    muede = f > 30
    if f < SCHIEBT + 8:
        schlaeft = f >= SCHLAEFT + 4
        if schlaeft:
            baersitzt(bild, 34, 13, f, zu_=True)
        else:
            schaubaer(bild, 34, 13 - ((f // 4) % 2 if f < SCHLAEFT - 4 else 0), f, blick=1, zu_=muede and (f // 7) % 3 == 0, staunt=SCHLAEFT - 22 < f < SCHLAEFT - 8)
    wach = f >= DA + 10
    mal(bild, sx, 13, SCHLITTEN, SF)
    if f >= SCHIEBT + 8:
        q = min(1, (f - SCHIEBT - 8) / 8)
        bx, by = 34 + (sx - 1 - 34) * q if q < 1 else sx - 1, 13 - 4 * q - ruck
        if wach:
            schaubaer(bild, bx, by - huepft(f, 2, 9), f, blick=1, froh=f > DA + 30)
        else:
            baersitzt(bild, bx, by, f, zu_=True)
    # das Seil
    if f < SCHLAEFT - 2:
        bild.rechteck(round(sx) + 6, 11 - ruck, 31 - round(sx) - 6, 1, (255, 236, 160))
    elif f >= ZIEHT - 2:
        bild.rechteck(round(sx) + 6, 11, round(tx) - 3 - round(sx) - 6, 1, (255, 236, 160))
    if f >= ZIEHT - 6:
        baeumchen(bild, tx, y, f, augen=True, licht=f >= DA, froh=f >= DA)
    if SCHLAEFT + 8 <= f < WACH + 4:
        schlafz5(bild, f, 40, 4)
    elif ZIEHT + 14 <= f < DA - 6:
        schlafz5(bild, f, round(sx) + 6, 3)
    # die Maus wartet vor der Tür
    if hx < 70:
        maus(bild, hx - 5, 13 - (huepft(f, 2, 9) if f > DA - 24 else 0), f, links=True, schal=(90, 210, 255))
    if f >= DA + 14:
        herzchen(bild, 25, 1 + (f // 10) % 2)


bilder = sparblende(gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 216))
