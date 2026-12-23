"""Die Maus hängt ihre Zuckerstange in die Lichterkette ein und saust daran wie mit einer Seilbahn über den Kater hinweg bis zum Keksteller. Das will der Kater auch, doch unter ihm sackt die Lichterkette durch bis auf den Boden, und er bleibt auf halbem Weg sitzen, da bringt ihm die Maus den Keks."""
from szene import szene
from _beiwerk import ausruf, herz
from _buehne import weich
from _figurinen import stern
from _fundgrube import katerliegt, kleinkeks
from _gestalten import huepft, maus
from _raffen import gerafft
from _stell import zimmer
from _truhe import LAMPEN, baumlicht

NAME = "zuckerseilbahn"
TITEL = "Die Zuckerseilbahn"
MODELL = "Opus 5.6"

WAND = (44, 40, 104)
TX, HX, KX = 8, 62, 27                                  # Christbaum, Haken an der Wand, Platz des Katers
SAUST, LOS, HOLT, HAENGT, SITZT, BRINGT, DA, ENDE = 24, 62, 84, 100, 138, 160, 188, 254


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, (150, 92, 70), (92, 52, 60))
    baumlicht(bild, TX, 3, 12, f, voll=True)


def seil(x, cx, sack):
    """Zeile der Lichterkette in Spalte x; bei cx hängt etwas daran, das sie um sack Zeilen herunterzieht."""
    y = 1 + 2.4 * (x - TX) / (HX - TX)
    return y + sack * ((x - TX) / (cx - TX) if x < cx else (HX - x) / (HX - cx))


def stange(b, x, y, hoch=3):
    """Zuckerstange mit Haken, eingehängt bei (x, y)."""
    b.rechteck(round(x) - 1, round(y) - 1, 2, 1, (255, 255, 255))
    for k in range(hoch):
        b.setze(x, round(y) + k, (255, 60, 80) if k % 2 == 0 else (255, 255, 255))


def extra(bild, f, leer):
    # wo hängt wer?
    mx = 16 + 34 * weich(f, SAUST, LOS) ** 1.2
    kx = KX + 9 * weich(f, HAENGT, SITZT)
    sack = 0
    cx = mx
    if f >= HAENGT:
        cx, sack = kx + 4, 4.4 * weich(f, HAENGT, SITZT)
    for x in range(TX, HX + 1):
        y = seil(x, cx, sack)
        bild.setze(x, y, (70, 150, 110))
        if x % 5 == 2:
            c = LAMPEN[(x // 5) % 5]
            bild.setze(x, y, c)
    stern(bild, TX, 2)
    bild.rechteck(HX, 2, 1, 3, (214, 224, 248))
    # der Teller mit den Keksen
    bild.rechteck(54, 13, 9, 1, (255, 255, 255))
    bild.rechteck(55, 12, 7, 1, (190, 210, 255))
    kleinkeks(bild, 57, 10)
    if f < HOLT + 4:
        kleinkeks(bild, 60, 10)
    # der Kater
    if f < HAENGT:
        katerliegt(bild, KX, 13, f, wach=not (f % 52 in (40, 41, 42)), rechts=True)
        if HOLT - 6 <= f:                               # er hat auch eine Zuckerstange
            stange(bild, KX + 4, 6 - 2 * weich(f, HOLT, HAENGT - 2), 3 + round(2 * weich(f, HOLT, HAENGT - 2)))
    else:
        hebt = 2 * weich(f, HAENGT, HAENGT + 8) - 2 * weich(f, SITZT - 14, SITZT)
        y = seil(kx + 4, cx, sack)
        stange(bild, kx + 4, y, max(2, round(10 - hebt - y)))
        kaut = DA + 4 <= f < DA + 30
        katerliegt(bild, kx, 13 - hebt, f, wach=not (kaut and (f // 5) % 2 or f > DA + 30 and (f // 12) % 2), rechts=True)
        if SITZT - 2 <= f < SITZT + 10:                 # plumps
            for k in (-1, 1):
                bild.setze(kx + k * (6 + (f - SITZT) // 4), 12, (200, 200, 235))
    if SITZT + 4 <= f < BRINGT + 4:
        ausruf(bild, 20, 6)
    # die Maus
    if f < LOS:
        y = seil(mx, cx, sack)
        stange(bild, mx + 1, y, 1)
        maus(bild, mx, round(y) + 5, f)
    elif f < LOS + 8:
        p = (f - LOS) / 8
        maus(bild, 50 - 2 * p, 8 + 5 * p, f)
    else:
        qx = 48 + 2 * weich(f, HOLT - 6, HOLT) - 1 * weich(f, BRINGT, DA)
        lacht = SITZT <= f < BRINGT
        links = f >= HOLT + 4
        hebt = huepft(f, 2, 8) if lacht else 0
        maus(bild, qx, 13 - hebt, f, links=links, zu_=lacht and (f // 8) % 2)
        if HOLT + 4 <= f < DA + 10:                     # den Keks trägt sie vor sich her
            kleinkeks(bild, qx - 5, 12 - hebt)
        elif DA + 10 <= f < DA + 22:                    # der Kater hat schon abgebissen
            bild.rechteck(44, 11, 1, 3, (240, 176, 90))
    if f >= DA + 14:
        herz(bild, 25, 8 - (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 180)
