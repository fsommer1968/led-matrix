"""Der große zottige Yeti steigt klatschnass und ganz dünn aus dem Bad, der Wichtel föhnt ihn trocken. Das Fell bauscht sich immer weiter auf, bis der Yeti eine riesige Kugel ist und der Wichtel mitten im Fell verschwindet."""
from basis import mischen
from szene import eff, szene
from _buehne import weich
from _stell import stell, zimmer, zu

NAME = "yetifoehn"
TITEL = "Der Yeti wird geföhnt"
MODELL = "Opus 5.6"

WAND = (20, 110, 120)
FELL, NASS, FELL_D, GESICHT, AUGE, HORN = (255, 255, 255), (150, 185, 225), (205, 220, 245), (120, 170, 215), (12, 16, 36), (255, 190, 60)
WANNE, WANNE_D, WASSER, FOEHN, FOEHN_D = (255, 190, 90), (200, 130, 40), (120, 210, 255), (250, 60, 120), (170, 20, 80)
RAUS, STEHT, KOMMT, DA, BLAEST, STUFE, WEG, SUCHT, KOPF, FREUT, ENDE = 14, 34, 36, 54, 62, 22, 150, 160, 182, 192, 236
WX = 55                                                 # Platz des Wichtels


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, (230, 225, 210), (150, 150, 160))
    wanne(leer, 0)


def wanne(b, f):
    b.rechteck(1, 8, 14, 1, (255, 225, 160))
    b.rechteck(2, 9, 12, 3, WANNE)
    b.rechteck(3, 12, 10, 1, WANNE_D)
    b.rechteck(3, 13, 2, 1, WANNE_D)
    b.rechteck(11, 13, 2, 1, WANNE_D)
    b.rechteck(3, 7, 10, 1, WASSER)
    for x, y in ((4, 6), (7, 6), (10, 6), (8, 5)):      # Schaum
        b.setze(x, y, FELL)


def umfang(f):
    """(halbe Breite, Höhe, wie trocken 0 bis 1)."""
    if f < BLAEST:
        return 3.6, 13, 0
    n = min(4, (f - BLAEST) // STUFE)
    masse = [3.6, 7.5, 11, 16, 22]
    u = (f - BLAEST) % STUFE if n < 4 else 0
    a, b = masse[n], masse[min(4, n + 1)]
    q = weich(u, 4, 12) if n < 4 else 0
    return a + (b - a) * q, 13 + min(3, 0.7 * (n + q)), min(1, (n + q) / 2)


def yeti(bild, x, unten, f):
    halb, hoch, trocken = umfang(f)
    fell = mischen(NASS, FELL, round(trocken * 4) / 4)
    zittert = (f // 2) % 2 if f < BLAEST and f >= STEHT else 0
    x = round(x) + zittert
    oben = unten - round(hoch) + 1
    if halb < 5:                                        # nass und dünn, das Fell klebt
        bild.rechteck(x - 2, oben, 5, 1, fell)
        bild.rechteck(x - 3, oben + 1, 7, 6, fell)
        bild.rechteck(x - 2, oben + 7, 5, 4, fell)
        bild.rechteck(x - 2, unten - 1, 2, 2, fell)
        bild.rechteck(x + 1, unten - 1, 2, 2, fell)
        for dx in (-4, 4):                              # hängende Arme
            bild.rechteck(x + dx, oben + 6, 1, 5, fell)
        if f < BLAEST:
            for k in range(3):                          # es tropft
                bild.setze(x - 5 + 5 * k, oben + 7 + (f // 2 + 3 * k) % 6, WASSER)
    else:                                               # eine immer größere Kugel mit zottigem Rand
        mitte = oben + hoch / 2
        for y in range(oben, unten + 1):
            v = (y - mitte + 0.5) / (hoch / 2)
            w = halb * (1 - abs(v) ** 2.6) ** 0.5 if abs(v) < 1 else halb * 0.3
            w = max(w, halb * 0.45)
            zotte = (y * 7 + (f // 5) % 2 * (1 if halb > 6 else 0)) % 3 - 1
            bild.rechteck(round(x - w - zotte), y, round(2 * w + 1), 1, fell)
        if halb > 8:
            for k in range(int(halb) // 2):             # einzelne Zotteln
                zx, zy = x - halb + 3 + 4 * k + (k % 2), 4 + (k * 5) % 9
                if abs(zx - x) > 5:
                    bild.rechteck(round(zx), zy, 1, 2, FELL_D)
    # Gesicht, Hörner
    gy = oben + 2 if halb < 5 else 4
    if halb < 5:
        bild.rechteck(x - 2, gy, 5, 4, GESICHT)
    else:
        bild.rechteck(x - 4, gy - 1, 9, 5, GESICHT)
        bild.rechteck(x - 3, gy + 4, 7, 1, GESICHT)
    if halb < 12:
        for dx in (-3, 3):
            bild.rechteck(x + dx, oben, 1, 2, HORN)
    else:
        for dx in (-5, 5):
            bild.rechteck(x + dx, 1, 1, 3, HORN)
    if zu(f, 50) or f >= FREUT and (f // 9) % 2:
        bild.rechteck(x - 2, gy + 1, 2, 1, AUGE)
        bild.rechteck(x + 1, gy + 1, 2, 1, AUGE)
    else:
        schaut = 1 if KOMMT <= f < SUCHT else 0
        for dx in (-2, 1):
            bild.rechteck(x + dx, gy, 2, 2, (255, 255, 255))
            bild.setze(x + dx + schaut, gy + 1, AUGE)
    if halb < 5 and f < BLAEST:
        bild.rechteck(x - 1, gy + 3, 3, 1, AUGE)
    else:
        bild.rechteck(x - 1, gy + 2, 3, 2 if f >= FREUT else 1, (170, 30, 70))


def foehn(bild, x, y, f, an):
    bild.rechteck(x - 2, y, 5, 3, FOEHN)
    bild.rechteck(x - 3, y, 1, 3, FOEHN_D)
    bild.rechteck(x + 1, y + 3, 2, 2, FOEHN_D)
    if an:
        halb = umfang(f)[0]
        for k in range(3):
            lang = max(0, x - 5 - round(27 + halb))
            for j in range(3):
                sx = x - 5 - (f + 3 * j + 2 * k) % max(4, lang + 1)
                bild.rechteck(sx, y + k, 2, 1, (255, 235, 150))


def extra(bild, f, leer):
    wanne(bild, f)
    blaest = BLAEST <= f < WEG - 4 and (f - BLAEST) % STUFE < 16
    # der Wichtel kommt und föhnt
    if KOMMT <= f < WEG + 2:
        x = 68 - (68 - WX) * weich(f, KOMMT, DA)
        stell(bild, "wichtel", x, 13, "geht" if f < DA else "steht", f // 4, True)
        foehn(bild, round(x) - 6, 7, f, blaest)
    if f < RAUS:                                        # noch in der Wanne, nur der Kopf schaut heraus
        bild.rechteck(5, 2, 7, 5, NASS)
        bild.rechteck(6, 1, 5, 1, NASS)
        bild.rechteck(6, 3, 5, 3, GESICHT)
        bild.setze(5, 1, HORN)
        bild.setze(11, 1, HORN)
        for dx in (6, 9):
            bild.rechteck(dx, 3, 2, 2, (255, 255, 255))
            bild.setze(dx + 1, 4, AUGE)
        return
    if f < STEHT:                                       # platsch, heraus
        p = (f - RAUS) / (STEHT - RAUS)
        yeti(bild, 8 + 19 * p, round(13 - 4 * p * (1 - p)), f)
        return
    yeti(bild, 27, 13 if f < BLAEST else 14 if umfang(f)[1] < 15 else 15, f)
    if f >= KOPF:                                       # da ist er ja: mitten im Fell
        hy = 11 - round(3 * weich(f, KOPF, KOPF + 6)) - (1 if f >= FREUT and (f // 6) % 2 else 0)
        stell(bild, "wichtel", 44, hy + 3, "steht", 0, True, oben=5)
    elif f >= SUCHT and (f // 5) % 2:                   # es wackelt im Fell
        bild.rechteck(43, 9, 3, 2, FELL_D)


bilder = szene("kammer", [], [eff("ausruf", WEG + 2, 14, 58, 1), eff("frage", SUCHT + 4, 16, 58, 1), eff("herz", FREUT + 4, 28, 57, 4)], ende=ENDE, hinten=hinten, extra=extra)
