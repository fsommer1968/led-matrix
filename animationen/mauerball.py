"""Links von der bunten Mauer sitzt die Maus an Silvester ganz allein, und rechts davon sitzt der Bär ganz allein, sie spielt mit ihrem Ball gegen die Wand, und mit jedem Wurf fällt ein Stein heraus. Da fliegt der Ball durch das Loch und kommt von drüben wieder zurück, und sie feiern zusammen."""
from szene import szene
from _beiwerk import ausruf, herz, tropfen
from _buehne import draussen, huepft, weich
from _figurinen import bogen
from _form import mal
from _gestalten import maus
from _raffen import gerafft
from _stell import platzer, zu
from _strahlen import strahlen

NAME = "mauerball"
TITEL = "Der Ball in der Mauer"
MODELL = "Opus 5.6"

NACHT = (22, 28, 96)
FARBEN = ((240, 70, 80), (255, 180, 50), (70, 190, 110), (70, 150, 255), (200, 90, 240), (255, 120, 60), (60, 200, 210), (255, 110, 180))
BAER = [".bb....bb.", "bbbbbbbbbb", "bbkbbbbkbb", "bbbbnnbbbb", ".bbnkknbb.", ".bbbnnbbb.", "bbbbbbbbbb", "bbboooobbb", "bbboooobbb", ".bboooobb.", ".bbb..bbb."]
BF = {"b": (190, 114, 54), "o": (235, 180, 115), "n": (245, 208, 155), "k": (24, 14, 34)}
MX, BX, W0 = 9, 55, 27                                  # Maus, Bär, linke Kante der Mauer
WURF1, TRIFFT1, WURF2, TRIFFT2, WURF3, FAENGT, ZURUECK, LOCH2, DA, FAELLT, FEST, ENDE = 22, 36, 60, 74, 96, 120, 142, 154, 166, 176, 206, 254
# Reihenfolge, in der die Steine fallen: (Spalte, Reihe von oben) -> Bild
STEINE = {(0, 2): TRIFFT1, (1, 2): TRIFFT2, (0, 0): FAELLT, (1, 0): FAELLT + 5, (1, 1): FAELLT + 10, (0, 1): FAELLT + 15, (0, 3): FAELLT + 20, (1, 3): FAELLT + 25}


def hinten(bild, f, leer):
    draussen(bild, leer, NACHT)
    for b in (bild, leer):
        for x, y in ((3, 3), (20, 2), (44, 3), (61, 1)):
            b.setze(x, y, (180, 190, 240))
    for t, x, y, c, r in ((FEST, 7, 5, 0, 5), (FEST + 14, 57, 5, 3, 5), (FEST + 24, 7, 6, 2, 5), (FEST + 32, 57, 6, 4, 5)):
        strahlen(bild, f, t, x, y, ((255, 250, 210), FARBEN[c]), r, NACHT, 26)


def stein(b, s, r, dx=0, dy=0):
    x, y = W0 + 6 * s + dx, 2 + 3 * r + dy
    c = FARBEN[(r * 2 + s) % 8]
    b.rechteck(x, y, 5, 3, c)
    b.rechteck(x, y + 2, 5, 1, tuple(v * 2 // 3 for v in c))


def hut(b, x, y, farbe):
    x, y = round(x), round(y)
    b.rechteck(x - 1, y, 3, 1, farbe)
    b.setze(x, y - 1, farbe)
    b.setze(x, y - 2, (255, 255, 255))


def extra(bild, f, leer):
    froh = f >= FEST
    # die Mauer
    for (s, r), t in STEINE.items():
        if f < t:
            stein(bild, s, r)
            continue
        u = f - t
        richtung = -1 if s == 0 else 1
        if u < 12:                                      # er purzelt heraus und zerspringt in Funken
            stein(bild, s, r, round(richtung * u * 0.6), min(11 - 3 * r, round(-1.2 * u + 0.28 * u * u)))
        platzer(bild, f, t + 12, W0 + 6 * s + 2 + richtung * 7, 11, FARBEN[(r * 2 + s) % 8], 4, 10)
    # die Maus
    x, y = MX, 13
    if froh:
        x = MX + 14 * weich(f, FEST, FEST + 16)
        y -= huepft(f, 2, 8)
    wirft = any(-3 <= f - t < 3 for t in (WURF1, WURF2, WURF3))
    maus(bild, x + (1 if wirft else 0), y, f, zu_=froh and (f // 9) % 2 == 1)
    hut(bild, x - 1, y - 5, (255, 200, 50))
    if 4 < f < WURF1 - 6:
        tropfen(bild, f, MX + 5, 8)
    # der Bär
    z = list(BAER)
    if zu(f, 48, 12) or froh and (f // 9) % 2 or f < WURF3 and (f // 26) % 3 == 1:
        z[2] = "bbnbbbbnbb"
    if froh:
        z[5] = ".bbbkkbbb."
    bx, by = BX, 13
    if froh:
        bx = BX - 13 * weich(f, FEST, FEST + 16)
        by -= huepft(f + 4, 1, 8)
    elif ZURUECK - 3 <= f < ZURUECK + 3 or FAENGT <= f < FAENGT + 3:
        bx -= 1
    mal(bild, bx, by, z, BF)
    hut(bild, bx - 1, by - 10, (90, 230, 255))
    if FAENGT <= f < ZURUECK - 6:
        ausruf(bild, 46, 1)
    if DA + 2 <= f < DA + 20:
        ausruf(bild, 17, 3)
    # der Ball
    a, w = (MX + 5, 11), (W0 - 2, 9)
    if f < WURF1:
        bx_, by_ = a
    elif f < TRIFFT1:
        bx_, by_ = bogen((f - WURF1) / (TRIFFT1 - WURF1), *a, *w, 2)
    elif f < WURF2 - 8:
        bx_, by_ = bogen((f - TRIFFT1) / 14, *w, *a, 2)
    elif f < TRIFFT2:
        bx_, by_ = bogen((f - WURF2) / (TRIFFT2 - WURF2), *a, W0 + 4, 9, 2)
    elif f < WURF3 - 4:
        bx_, by_ = bogen((f - TRIFFT2) / 14, W0 + 4, 9, *a, 2)
    elif f < FAENGT:                                    # hindurch!
        bx_, by_ = bogen((f - WURF3) / (FAENGT - WURF3), *a, BX - 7, 10, 1)
    elif f < ZURUECK:
        bx_, by_ = BX - 7, 10 + round(weich(f, FAENGT, FAENGT + 6))
    elif f < DA:
        bx_, by_ = bogen((f - ZURUECK) / (DA - ZURUECK), BX - 7, 10, *a, 1)
    else:
        bx_, by_ = a if not froh else (32, 11 - 6 * abs(((f - FEST) / 18) % 2 - 1) if f > FEST + 16 else 11)
        if froh and f <= FEST + 16:
            bx_ = a[0] + (32 - a[0]) * (f - FEST) / 16
    bx_, by_ = round(bx_), round(by_)
    bild.rechteck(bx_ - 1, by_ - 1, 3, 3, (255, 60, 90))
    bild.rechteck(bx_ - 1, by_, 3, 1, (255, 255, 255))
    if LOCH2 + 4 <= f < FAELLT + 6:
        herz(bild, 45, 0 + (f // 10) % 2)
    if FEST + 20 <= f:
        herz(bild, 32, 1 + (f // 10) % 2) if (f // 18) % 2 == 0 else None


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 220)
