"""Die Sonne scheint, und auf der grünen Wiese blühen schon die Blumen, nur der dicke Schneemann schmilzt einfach nicht. Die Maus wundert sich und kitzelt ihn. Da kichert er und fällt auseinander, und aus seinen drei Kugeln werden drei Schafe, und das kleinste läuft mit dem Hut davon."""
from szene import szene
from _form import zeichen
from _gestalten import huepft, maus, wurf
from _krimskrams import wegpunkt
from _raffen import gerafft
from _rappelkiste import lachsonne
from _stell import zu

NAME = "schneemann_schmilzt_nicht"
TITEL = "Der Schneemann schmilzt einfach nicht"
MODELL = "Opus 5.6"

HIMMEL, WIESE, WIESE_D = (70, 140, 226), (80, 196, 84), (40, 148, 70)
WOLLE, WOLLE_D, GESICHT, WEISS, K = (252, 253, 255), (196, 210, 246), (120, 104, 180), (255, 255, 255), (24, 16, 44)
SX = 26
FRAGT, HIN, KITZELT, FAELLT, LAUFEN, ENDE = 40, 72, 100, 134, 188, 312
BLUMEN = ((4, (255, 120, 180)), (13, (255, 220, 70)), (41, (255, 110, 110)), (52, (255, 220, 70)), (61, (230, 130, 255)))
#        Breite, Höhe, Ort im Schneemann, Ort danach
KUGELN = ((11, 4, 13, 26, 13), (9, 3, 9, 9, 13), (7, 4, 6, 42, 13))
HUT = ((-2, -1, 5), (-2, 0, 5), (-3, 1, 7))


def kugel(b, x, y, breit, hoch, schaf, f, geht, versatz, links):
    """Weiße Kugel; als Schaf bekommt sie Kopf und Beine; y = unterste Zeile."""
    x, y, h = round(x), round(y), breit // 2
    s = -1 if links else 1
    unten = y - (2 if schaf else 0)
    if schaf:
        for k, dx in enumerate((-h + 2, h - 2)):
            v = (f // 3 + k) % 2 if geht else 0
            b.rechteck(x + dx + v, unten + 1, 1, 2, GESICHT)
    for k in range(hoch):
        rand = 1 if k in (0, hoch - 1) else 0
        b.rechteck(x - h + rand, unten - k, breit - 2 * rand, 1, WOLLE)
    b.rechteck(x - h + 2, unten, breit - 4, 1, WOLLE_D)
    if schaf:                                           # Kopf an der Seite, zur Maus oder in Laufrichtung
        kx, ky = x + s * (h + 1), unten - hoch + 2
        b.rechteck(min(kx - s, kx + s), ky, 3, 3, GESICHT)
        b.setze(kx - s, ky, (170, 150, 220))
        if zu(f, 44, versatz):
            b.setze(kx, ky + 1, (80, 64, 130))
        else:
            b.setze(kx, ky + 1, WEISS)


def gesicht(b, x, y, f, lacht):
    """Augen, Möhre und Mund auf der obersten Kugel, y = ihre unterste Zeile."""
    for s in (-1, 1):
        b.setze(x + 2 * s, y - 2, WOLLE_D if lacht and (f // 5) % 2 or zu(f, 56, 14) else K)
    b.rechteck(x, y - 1, 3, 1, (255, 130, 30))
    if lacht:
        b.rechteck(x - 1, y, 3, 1, (226, 70, 90))


def extra(bild, f, leer):
    for e in (bild, leer):
        e.rechteck(0, 0, 64, 14, HIMMEL)
        e.rechteck(0, 14, 64, 1, WIESE)
        e.rechteck(0, 15, 64, 1, WIESE_D)
        for x, c in BLUMEN:                             # Blumen auf der Wiese
            e.rechteck(x, 12, 1, 2, WIESE_D)
            e.rechteck(x - 1, 11, 3, 1, c)
            e.setze(x, 10, c)
            e.setze(x, 11, (255, 250, 220))
    lachsonne(bild, 58, 3, f)
    lacht = KITZELT <= f < FAELLT
    ruck = (0, 1, 0, -1)[(f // 2) % 4] if lacht else 0
    x_hut = y_hut = 0
    for k, (breit, hoch, y, nx, ny) in enumerate(KUGELN):
        t = FAELLT + (0, 6, 0)[k]
        if f < t:
            v = ruck * (1 if k != 1 else -1)
            kugel(bild, SX + v, y, breit, hoch, False, f, False, 0, False)
            if k == 2:
                gesicht(bild, SX + v, y, f, lacht)
                x_hut, y_hut = SX + v, y - hoch + 1
            else:
                bild.setze(SX + v, y - 2, (70, 90, 190))
        else:
            p = min(1, (f - t) / 14)
            x, yy = wurf(p, SX, y, nx, ny, 0.8)
            geht = f >= LAUFEN + (6, 0, 12)[k]
            if geht:
                x -= (f - LAUFEN - (6, 0, 12)[k]) * 0.55
            hop = huepft(f + 3 * k, 1, 8) if geht else huepft(f + 4 * k, 1, 10) if p >= 1 and f < LAUFEN else 0
            kugel(bild, x, min(13, yy) - hop, breit, max(4, hoch), True, f, geht, 6 * k, geht)
            if k == 2:
                x_hut, y_hut = round(x), min(13, round(yy)) - hop - hoch - 1
    for dx, dy, w in HUT:
        bild.rechteck(round(x_hut) + dx, y_hut + dy - 2, w, 1, (112, 56, 196))
    # die Maus wundert sich und kitzelt ihn
    mx = wegpunkt(f, ((10, 70), (FRAGT, 44), (HIN, 44), (KITZELT - 6, 35), (FAELLT - 2, 35), (FAELLT + 14, 55)))
    geht = 10 <= f < FRAGT or HIN <= f < KITZELT - 6 or FAELLT - 2 <= f < FAELLT + 14
    hop = (f // 3) % 2 if geht or lacht else huepft(f, 1, 9) if f >= FAELLT + 20 else 0
    maus(bild, mx - max(0, f - LAUFEN - 24) * 0.5, 13 - hop, f, links=True, schal=(255, 70, 110))
    zeichen(bild, f, "frage", FRAGT, 28, 43, 2, (255, 244, 130))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 206)
