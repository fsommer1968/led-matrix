"""Der Wichtel sticht aus dem Teig Stern und Herz aus, da legt sich der Kater mitten auf den weichen Teig und schläft. Als er weiterläuft, bleibt ein Loch in Katzenform, und der Kater staunt über sein Ebenbild aus Keks."""
from szene import eff, gestalt, schnarchen, szene
from _buehne import weich
from _form import zeichen
from _stell import platzer, stell, zu

NAME = "katzenkeks"
TITEL = "Der Katzenkeks"
MODELL = "Opus 5.6"

TISCH, TISCH_H = (34, 60, 120), (52, 84, 156)
TEIG, TEIG_H, LOCH = (215, 185, 130), (240, 218, 170), (20, 38, 84)
KEKS, GUSS = (190, 105, 30), (255, 255, 255)
STERN = ["...x...", "..xxx..", "xxxxxxx", ".xxxxx.", ".xxxxx.", ".x...x."]
HERZ = [".xx.xx.", "xxxxxxx", "xxxxxxx", ".xxxxx.", "..xxx..", "...x..."]
KX = 48                                                 # hier liegt der Kater (Mitte)
FORM = gestalt("tiger")[0]
STICHT1, STICHT2, KOMMT, LIEGT, WACH, GEHT, HEBT, STEHT, SCHAUT, FREUT, ENDE = 12, 36, 58, 82, 128, 136, 162, 188, 196, 212, 246


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, TISCH)
        b.rechteck(0, 15, 64, 1, TISCH_H)
        b.rechteck(12, 1, 51, 13, TEIG)
        b.rechteck(13, 0, 49, 15, TEIG)
        b.rechteck(13, 0, 49, 1, TEIG_H)


def form(bild, x, y, zeilen, farbe, farbe2=None):
    for dy, z in enumerate(zeilen):
        for dx, c in enumerate(z):
            if c != ".":
                rand = farbe2 and (dy == 0 or zeilen[dy - 1][dx] == ".")
                bild.setze(x + dx, y + dy, farbe2 if rand else farbe)


def ausstecher(bild, f):
    """Stern und Herz: die Form senkt sich, das Loch bleibt, der Keks wandert zum Blech."""
    for t, x, y, z in ((STICHT1, 14, 1, STERN), (STICHT2, 14, 8, HERZ)):
        u = f - t
        if u >= 8:
            form(bild, x, y, z, LOCH)
        if 0 <= u < 8:                                  # die silberne Form drückt zu
            form(bild, x, y - (1 if u < 4 else 0), z, (170, 180, 205), (255, 255, 255))
        elif 8 <= u < 24:
            p = (u - 8) / 15
            form(bild, round(x - (x + 10) * p), round(y - (y + 4) * p), z, KEKS, GUSS)


def kater(bild, f):
    if f < KOMMT:
        return
    if f < LIEGT:
        x = 74 - (74 - KX) * weich(f, KOMMT, LIEGT - 4)
        stell(bild, "tiger", x, 12, "geht", f // 5, True)
    elif f < GEHT:                                      # von oben gesehen liegt er auf der Seite
        stell(bild, "tiger", KX, 12, "steht", 0, True)
        if f < WACH:                                    # Augen zu
            augen(bild, KX, (255, 105, 0))
            schnarchen(bild, f, 32, 4, (90, 70, 190))
    elif f < HEBT - 6:
        x = KX + 26 * weich(f, GEHT, HEBT - 6)
        stell(bild, "tiger", x, 12, "geht", f // 5, False)
    elif f >= SCHAUT - 14:
        x = 76 - (76 - KX) * weich(f, SCHAUT - 14, SCHAUT + 4)
        hoch = 0                                        # er passt genau in sein Loch
        stell(bild, "tiger", x, 12 - hoch, "geht" if f < SCHAUT + 4 else "steht", f // 5, True)
        if zu(f, 40):
            augen(bild, x, (255, 105, 0), hoch)


def augen(bild, x, farbe, hoch=0):
    z, c = gestalt("tiger")
    for dy, r in enumerate(z):
        for dx, k in enumerate(r):
            if k != "." and c[k][1] > c[k][0] and c[k][1] > 150:      # die grünen Augen
                bild.setze(round(x - 8.5) + 16 - dx, 3 + dy - hoch, farbe)


def keks(bild, f):
    if f < GEHT:
        return
    z = [r[::-1] for r in FORM]
    x0 = round(KX - 8.5)
    if f < HEBT:                                        # der Abdruck im weichen Teig
        form(bild, x0, 3, z, (165, 130, 80), (120, 90, 55))
        return
    form(bild, x0, 3, z, LOCH)
    p = weich(f, HEBT, STEHT)
    x, y = x0 - (x0 - 21) * p, 3 - 12 * p * (1 - p)
    x, y = round(x), round(y)
    zz = FORM if p > 0.5 else z                         # er dreht sich zum Kater um
    form(bild, x, y, zz, KEKS, GUSS)
    if p >= 1:
        ax = x + 13
        for k, dx in enumerate((-1, 2)):                # Schokoladenaugen, eines zwinkert
            if not (k and f >= FREUT and (f // 12) % 3 == 0):
                bild.rechteck(ax + dx, y + 2, 1, 2, (60, 15, 5))
        bild.setze(ax + 1, y + 4, (255, 120, 170))
        for dx in (4, 7, 10):                           # Zuckergussstreifen
            bild.rechteck(x + dx, y + 4, 1, 3, (255, 120, 170))


def wichtel(bild, f):
    x, h = 6, "steht"
    if STICHT1 - 4 <= f < STICHT1 + 8 or STICHT2 - 4 <= f < STICHT2 + 8 or HEBT - 4 <= f < STEHT:
        h = "jubelt"
    if f >= FREUT:
        h = "jubelt"
    stell(bild, "wichtel", x, 13, h, f // 6)


def extra(bild, f, leer):
    ausstecher(bild, f)
    keks(bild, f)
    kater(bild, f)
    if LIEGT - 2 <= f < LIEGT + 8:                      # es staubt Mehl
        platzer(bild, f, LIEGT - 2, KX, 8, (255, 255, 255), 11, 10)
    wichtel(bild, f)
    zeichen(bild, f, "frage", SCHAUT + 4, 12, 46, 0, (150, 20, 60))


bilder = szene("kammer", [], [eff("ausruf", GEHT + 8, 16, 10, 2), eff("herz", FREUT + 2, 28, 39, 3)], ende=ENDE, hinten=hinten, extra=extra)
