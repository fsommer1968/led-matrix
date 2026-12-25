"""Die Maus baut auf einem runden Stein einen Schneemann und holt ihm eine Möhre. Als sie zurückkommt, steht er ein ganzes Stück weiter, und beim Hut ist es genauso. Da bekommt der Stein auf einmal einen Kopf und schaut sie an, denn er ist eine Schildkröte, und nun fährt der Schneemann mit ihr spazieren."""
from szene import szene
from _form import zeichen
from _gestalten import huepft, maus, wurf
from _kramkiste import winternacht
from _krimskrams import wegpunkt
from _raffen import gerafft
from _setzkasten import herzchen
from _stell import zu

NAME = "schneemann_laeuft_davon"
TITEL = "Der Schneemann läuft davon"
MODELL = "Opus 5.6"

HIMMEL = (26, 44, 126)
STEIN, STEIN_H, STEIN_D = (150, 140, 176), (190, 182, 214), (104, 94, 142)
GRUEN, GRUEN_D, SCHNEE, SCHATTEN, K = (110, 214, 110), (60, 160, 84), (252, 253, 255), (190, 206, 246), (40, 50, 130)
MOEHRE, HUT = (255, 130, 30), (130, 70, 210)
HOLT1, LAEUFT1, STEHT1, DA1, NASE, HOLT2, LAEUFT2, STEHT2, DA2, HUTAUF, WACH, REISE, ENDE = 16, 34, 62, 72, 100, 112, 128, 156, 164, 196, 206, 250, 316
P0, P1, P2 = 20, 35, 49


def schildkroete(b, x, f, beine, kopf):
    """Runder Stein mit Schneemann darauf; beine = er geht, kopf = 0, 1 (rechts) oder -1 (links): so schaut die Schildkröte heraus."""
    x = round(x)
    y = 1 if beine else 0
    if beine:                                           # vier kurze grüne Beine
        for k, dx in enumerate((-5, 3)):
            b.rechteck(x + dx + (f // 4 + k) % 2, 12, 3, 2, GRUEN_D)
    if kopf:
        kx = x + kopf * 9
        b.rechteck(min(x + kopf * 7, x + kopf * 9), 11, 3, 2, GRUEN_D)
        a = kx - 1 if kopf > 0 else kx - 3              # runder Kopf, 5 breit und 5 hoch
        b.rechteck(a + 1, 8, 3, 5, GRUEN)
        b.rechteck(a, 9, 5, 3, GRUEN)
        ax = a + (2 if kopf > 0 else 1)
        if zu(f, 46, 14):
            b.rechteck(ax, 10, 2, 1, GRUEN_D)
        else:
            b.rechteck(ax, 9, 2, 2, (255, 255, 255))
            b.rechteck(ax + (kopf > 0), 9, 1, 2, K)
        b.rechteck(a + (3 if kopf > 0 else 0), 11, 2, 1, (226, 70, 90))
    for k, (h, c) in enumerate(((4, STEIN_H), (6, STEIN), (7, STEIN), (7, STEIN_D))):
        b.rechteck(x - h, 10 + k - y, 2 * h + 1, 1, c)
    for dx, dy in ((-3, 11), (1, 12), (4, 11)):
        b.rechteck(x + dx, dy - y, 2, 1, STEIN_D)
    return y


def schneemann(b, x, y, f, nase, hut):
    """Zwei Schneekugeln auf dem Stein; y = wie viele Zeilen er höher steht."""
    x = round(x)
    b.rechteck(x - 3, 7 - y, 7, 3, SCHNEE)
    b.rechteck(x - 4, 8 - y, 9, 1, SCHNEE)
    b.rechteck(x - 3, 9 - y, 7, 1, SCHATTEN)
    b.rechteck(x - 2, 3 - y, 5, 4, SCHNEE)
    b.rechteck(x - 2, 6 - y, 5, 1, SCHATTEN)
    for dx in (-1, 1):
        b.setze(x + dx, 4 - y, SCHATTEN if zu(f, 50, 6) else K)
    b.setze(x, 8 - y, (80, 100, 200))
    if nase:
        b.rechteck(x, 5 - y, 4, 1, MOEHRE)
    if hut:
        zylinder(b, x, 3 - y)


def zylinder(b, x, y):
    x, y = round(x), round(y)
    b.rechteck(x - 3, y, 7, 1, HUT)
    b.rechteck(x - 2, y - 2, 5, 2, HUT)


def extra(bild, f, leer):
    winternacht(bild, leer, ((3, 2), (39, 1), (60, 3)), HIMMEL)
    sx = wegpunkt(f, ((LAEUFT1, P0), (STEHT1, P1), (LAEUFT2, P1), (STEHT2, P2)))
    reist = f >= REISE
    if reist:
        sx = P2 - 0.36 * (f - REISE)
    beine = LAEUFT1 <= f < STEHT1 or LAEUFT2 <= f < STEHT2 or reist
    kopf = 1 if LAEUFT1 - 8 <= f < STEHT1 + 4 or LAEUFT2 - 6 <= f < STEHT2 + 4 else -1 if f >= WACH else 0
    y = schildkroete(bild, sx, f, beine, kopf)
    schneemann(bild, sx, y, f, f >= NASE, f >= HUTAUF)
    # die Maus: erst Möhre holen, dann den Hut
    if reist:
        mx = max(-8, sx - 20 - 0.1 * (f - REISE))
    else:
        mx = wegpunkt(f, ((HOLT1, 6), (HOLT1 + 14, -8), (DA1 - 10, -8), (DA1, 5), (DA1 + 14, 5), (NASE - 8, 25), (HOLT2, 25), (HOLT2 + 16, -8), (DA2 - 6, -8), (DA2 + 4, 12), (DA2 + 16, 12), (HUTAUF - 10, 31)))
    links = HOLT1 <= f < HOLT1 + 16 or HOLT2 <= f < HOLT2 + 18 or reist
    geht = HOLT1 <= f < DA1 or DA1 + 14 <= f < NASE - 8 or HOLT2 <= f < DA2 or DA2 + 16 <= f < HUTAUF - 10 or reist
    froh = f >= WACH + 20
    hop = (f // 3) % 2 if geht else huepft(f - WACH, 3, 12) if WACH <= f < WACH + 12 else huepft(f, 1, 9) if froh else 0
    maus(bild, mx, 13 - hop, f, links=links, schal=(255, 90, 160))
    if HOLT1 + 20 <= f < NASE - 6:                      # sie hält die Möhre steil nach oben
        bild.rechteck(round(mx) + 3, 6 - hop, 2, 3, MOEHRE)
        bild.setze(round(mx) + 3, 9 - hop, MOEHRE)
        bild.rechteck(round(mx) + 3, 5 - hop, 2, 1, (90, 220, 100))
    elif NASE - 6 <= f < NASE:
        px, py = wurf((f - NASE + 6) / 6, mx + 3, 8, sx + 1, 5, 0.3)
        bild.rechteck(round(px), round(py), 3, 1, MOEHRE)
    if HOLT2 + 18 <= f < HUTAUF - 8:
        zylinder(bild, mx, 8 - hop)
    elif HUTAUF - 8 <= f < HUTAUF:
        px, py = wurf((f - HUTAUF + 8) / 8, mx, 8, sx, 3, 0.2)
        zylinder(bild, px, max(2, py))
    zeichen(bild, f, "frage", DA1, 16, 4, 1, (255, 230, 90))
    zeichen(bild, f, "frage", DA2 + 4, 14, 19, 2, (255, 230, 90))
    zeichen(bild, f, "ausruf", WACH, 22, 31, 0, (255, 230, 90))
    if WACH + 22 <= f < REISE:
        herzchen(bild, 30, 1)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 206)
