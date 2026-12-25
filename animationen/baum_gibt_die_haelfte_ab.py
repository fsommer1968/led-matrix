"""Der große Christbaum glitzert von oben bis unten, und daneben steht ein kleiner ganz kahl und schaut traurig. Da wirft ihm der große eine Kugel nach der anderen hinüber, und zuletzt schenkt er ihm sogar seinen Stern. Nun strahlt der Kleine, und vom Himmel fällt ein neuer Stern genau auf die Spitze des Großen."""
from szene import szene
from _gestalten import wurf
from _krimskrams import wegpunkt
from _raffen import gerafft
from _rappelkiste import DUNKEL, GRUEN, GRUEN_H, STAMM, WEISS
from _rumpelkammer import BUNT, spitzenstern
from _setzkasten import herzchen
from _stell import zu

NAME = "baum_gibt_die_haelfte_ab"
TITEL = "Der Baum gibt die Hälfte ab"
MODELL = "Opus 5.6"

HIMMEL = (22, 34, 112)
GX, KX = 17, 46                                         # großer und kleiner Baum
SCHAUT, WIRFT, TAKT, STERN, FROH, FAELLT, OBEN, ENDE = 20, 50, 24, 156, 180, 206, 224, 304
GROSS, KLEIN = (0, 1, 2, 3, 3, 5, 6, 6, 8, 9), (0, 1, 2, 3, 3, 4, 5, 6)
#        Kugeln am großen Baum (linke Spalte, Zeile) und ihr neuer Platz am kleinen
KUGELN = [((7, 12), (-5, 12)), ((4, 9), (4, 12)), ((-5, 12), (-2, 12)), ((1, 12), (1, 12))]
BLEIBT = [(-9, 12), (-2, 12), (4, 12), (-6, 9), (0, 5)]


def tanne(b, x, oben, stufen):
    n = len(stufen)
    for k, h in enumerate(stufen):
        b.rechteck(x - h, oben + k, 2 * h + 1, 1, GRUEN)
        if k + 1 == n or stufen[k + 1] <= h:
            b.setze(x - h, oben + k, GRUEN_H)
            b.setze(x + h, oben + k, GRUEN_H)
    b.rechteck(x - 1, oben + n, 3, 15 - oben - n, STAMM)


def gesicht(b, x, y, f, traurig, froh, blick, gross):
    """Augen auf Zeile y und y + 1, Mund zwei Zeilen darunter."""
    lid = zu(f, 58, 22 + x) or froh and (f // 10) % 2
    for s in (-1, 1):
        if gross:
            ax = x + 2 * s - (s < 0)
            if lid:
                b.rechteck(ax, y + 1, 2, 1, (4, 60, 40))
            else:
                b.rechteck(ax, y, 2, 2, WEISS)
                b.rechteck(ax + (blick > 0 or not blick and s < 0), y, 1, 2, DUNKEL)
        elif lid:
            b.setze(x + 2 * s, y + 1, (4, 60, 40))
        else:
            b.rechteck(x + 2 * s, y + traurig, 1, 2 - traurig, DUNKEL)
            if not traurig:
                b.setze(x + 2 * s + blick, y, WEISS)
    m = y + 3
    b.rechteck(x - 1, m - traurig, 3, 1, (255, 120, 130))
    for s in (-2, 2):
        b.setze(x + s, m - 1 + traurig, (255, 120, 130))


def kugel(b, x, y, c):
    b.rechteck(round(x), round(y), 2, 2, c)


def extra(bild, f, leer):
    for e in (bild, leer):
        e.rechteck(0, 0, 64, 15, HIMMEL)
        for x, y in ((3, 3), (33, 1), (60, 2)):
            e.setze(x, y, (190, 200, 250))
        e.rechteck(0, 15, 64, 1, (238, 242, 255))
    bekommen = sum(f >= WIRFT + TAKT * k + 14 for k in range(4))
    traurig = bekommen == 0
    ruck = 1 if WIRFT <= f < WIRFT + 4 * TAKT and (f - WIRFT) % TAKT < 4 else 0
    tanne(bild, GX + ruck, 4, GROSS)
    gesicht(bild, GX + ruck, 8, f, False, f >= FROH, 1 if SCHAUT <= f < FROH else 0, True)
    tanne(bild, KX, 6, KLEIN)
    gesicht(bild, KX, 8, f, traurig, f >= FROH, -1, False)
    for k, (dx, y) in enumerate(BLEIBT):
        kugel(bild, GX + ruck + dx, y, BUNT[(k + 3) % 6] if (f // 11 + k) % 4 else WEISS)
    for k, ((gx, gy), (kx, ky)) in enumerate(KUGELN):
        t = WIRFT + TAKT * k
        c = BUNT[k % 6]
        if f < t:
            kugel(bild, GX + ruck + gx, gy, c if (f // 11 + k) % 4 else WEISS)
        elif f < t + 14:
            px, py = wurf((f - t) / 14, GX + gx, gy, KX + kx, ky, 6 if gy > 9 else 5)
            kugel(bild, px, max(0, py), c)
        else:
            kugel(bild, KX + kx, ky, c if f < STERN or (f // 11 + k) % 4 else WEISS)
    if f < STERN:                                       # der Stern wandert hinüber
        spitzenstern(bild, GX + ruck, 0)
    elif f < STERN + 18:
        px, py = wurf((f - STERN) / 18, GX, 0, KX, 2, 0.5)
        spitzenstern(bild, round(px), max(0, round(py)))
    else:
        spitzenstern(bild, KX, 2)
    if f >= FAELLT:                                     # und vom Himmel fällt ein neuer
        x = round(wegpunkt(f, ((FAELLT, -4), (OBEN, GX))))
        if f < OBEN:                                    # mit einem kleinen Schweif
            for k in range(1, 7):
                bild.setze(x - 2 - k, 1 - (k > 3), (255, 240, 170) if k < 4 else (170, 160, 150))
        spitzenstern(bild, x, 0)
    if f >= OBEN + 8:
        herzchen(bild, 32, 5 + (f // 12) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 206)
