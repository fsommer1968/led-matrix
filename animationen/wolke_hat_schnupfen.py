"""Die dicke Wolke hat eine rote Nase und muss niesen, und mit jedem Hatschi fällt der Maus ein ganzer Berg Schnee auf den Kopf. Beim zweiten Mal schauen nur noch die Ohren heraus. Da klettert sie auf den Schneeberg und wirft der Wolke ihren langen roten Schal um, und nun geht es ihr wieder gut, und sie lächelt."""
import math

from szene import szene
from _beiwerk import herz
from _buehne import scheibe
from _gestalten import huepft, maus
from _krimskrams import wegpunkt
from _raffen import gerafft

NAME = "wolke_hat_schnupfen"
TITEL = "Die Wolke hat Schnupfen"
MODELL = "Opus 5.6"

HIMMEL, SCHNEE, SCHATTEN = (54, 96, 184), (240, 244, 255), (166, 184, 238)
WOLKE, WOLKE_D, AUGE, ROT, SCHAL = (255, 255, 255), (190, 206, 246), (40, 30, 70), (255, 60, 70), (226, 30, 60)
WX, MX = 44, 15                                         # Mitte der Wolke, Platz der Maus
HOL1, TSCHI1, HOL2, TSCHI2, HERAUS, OBEN, WURF, UM, FROH, ENDE = 22, 44, 84, 106, 146, 166, 178, 196, 210, 290


def wolke(b, x, y, dick, gesicht, rot):
    """Dicke Wolke, rund 25 breit und 9 hoch, Mitte bei (x, y); gesicht: müde, holt (Luft), niest, froh."""
    x, y = round(x), round(y)
    for dx, dy, r in ((-8, 1, 3.4), (-3, -1, 4.2 + dick), (4, -1, 4.0 + dick), (9, 1, 3.4)):
        scheibe(b, x + dx, y + dy, r, WOLKE)
    b.rechteck(x - 9, y + 1, 19, 4, WOLKE)
    b.rechteck(x - 7, y + 4, 15, 1, WOLKE_D)
    for s in (-1, 1):
        ex = x - 1 + 4 * s
        if gesicht == "muede":
            b.rechteck(ex - 1, y - 1, 3, 1, AUGE)
            b.rechteck(ex, y, 1, 1, AUGE)
        elif gesicht in ("holt", "niest"):
            b.setze(ex - s, y - 1, AUGE)
            b.setze(ex, y, AUGE)
            b.setze(ex - s, y + 1, AUGE) if gesicht == "niest" else b.setze(ex + s, y + 0, AUGE)
        else:
            b.rechteck(ex, y - 2, 1, 2, AUGE)
            b.setze(ex + s, y, (255, 180, 190))
    b.rechteck(x - 2, y, 2, 2, ROT if rot else (255, 150, 150))
    if gesicht == "niest":
        b.rechteck(x - 3, y + 2, 4, 2, (150, 30, 70))
    elif gesicht == "holt":
        b.rechteck(x - 2, y + 2, 2, 1, (150, 30, 70))
    elif gesicht == "froh":
        b.rechteck(x - 2, y + 3, 3, 1, (226, 60, 90))
        b.setze(x - 3, y + 2, (226, 60, 90))
        b.setze(x + 1, y + 2, (226, 60, 90))


def berg(b, hoch):
    """Runder Schneeberg um die Maus, hoch Zeilen hoch."""
    for x in range(MX - 13, MX + 14):
        h = round(hoch * math.cos((x - MX) / 13.5 * math.pi / 2) ** 0.8)
        if h > 0:
            b.rechteck(x, 14 - h, 1, h, SCHNEE)
            b.setze(x, 13, SCHATTEN)


def hatschi(b, u):
    """Eine Ladung Schnee fliegt von der Wolke schräg hinunter zur Maus."""
    if not 0 <= u < 26:
        return
    for k in range(16):
        p = (u - k * 0.6) / 14
        if 0 <= p < 1:
            x = WX - 5 + (MX + (k * 7) % 15 - 7 - WX + 5) * p
            y = 6 + (12 - 6) * p - 9 * p * (1 - p) + (k % 4 - 1.5)
            b.rechteck(round(x), round(y), 2, 2, SCHNEE if k % 3 else SCHATTEN)


def extra(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, HIMMEL)
        b.rechteck(0, 14, 64, 1, SCHNEE)
        b.rechteck(0, 15, 64, 1, SCHATTEN)
    # der Schneeberg wächst mit jedem Nieser
    hoch = 3 * min(1, max(0, (f - TSCHI1 - 10) / 12)) + 4 * min(1, max(0, (f - TSCHI2 - 10) / 12))
    gut = f >= UM
    holt = HOL1 <= f < TSCHI1 or HOL2 <= f < TSCHI2
    niest = TSCHI1 <= f < TSCHI1 + 16 or TSCHI2 <= f < TSCHI2 + 16
    t = HOL1 if f < TSCHI1 else HOL2
    dick = 0.9 * min(1, (f - t) / 18) if holt else 0
    wy = 5 + (0.4 * math.sin(f * 0.08) if not niest else (f // 2) % 2)
    wolke(bild, WX - (2 if niest else 0) + (2 * dick), wy, dick, "froh" if gut else "holt" if holt else "niest" if niest else "muede", not gut)
    # die Maus: erst unten, dann im Berg, dann obenauf
    if f < HERAUS:
        hop = 2 if TSCHI1 - 2 <= f < TSCHI1 + 6 else 0
        maus(bild, MX, 13 - hop, f, schal=SCHAL)
        if hoch:
            berg(bild, hoch)
            if hoch > 3.5 and f > TSCHI2 + 22:          # nur die rosa Ohren schauen noch heraus und zucken
                z = (f // 5) % 2
                for dx in (-3, 1):
                    bild.rechteck(MX + dx, 6 - z, 2, 2, (255, 120, 160))
                    bild.rechteck(MX + dx, 7, 2, 1, (185, 188, 210))
            elif 1 < hoch <= 3.5:
                maus(bild, MX, 13 - round(hoch * 0.4), f, schal=SCHAL)
                b = bild
                for x in range(MX - 5, MX + 6):
                    b.rechteck(x, 12, 1, 2, SCHNEE)
    else:
        p = wegpunkt(f, ((HERAUS, 0), (OBEN, 1)))
        y = 11 - 5 * p
        hop = huepft(f, 2, 11) if f >= FROH else 2 if WURF - 4 <= f < WURF + 6 else 0
        maus(bild, MX, y - hop, f, schal=SCHAL if f < WURF else None)
        berg(bild, hoch)
    hatschi(bild, f - TSCHI1)
    hatschi(bild, f - TSCHI2)
    # der Schal fliegt hinüber und legt sich um die Wolke
    if WURF <= f < UM:
        p = (f - WURF) / (UM - WURF)
        for k in range(14):
            x = MX + 4 + (WX - 16 - MX) * p + k
            y = 5 - 3 * p * (1 - p) + 1.0 * math.sin(f * 0.25 + k * 0.45) + 3 * p
            bild.rechteck(round(x), max(0, round(y)), 1, 2, SCHAL)
    elif gut:
        y = round(wy)
        bild.rechteck(WX - 11, y + 4, 23, 2, SCHAL)
        for x in range(WX - 10, WX + 12, 4):
            bild.rechteck(x, y + 4, 1, 2, (255, 214, 220))
        bild.rechteck(WX + 5, y + 6, 3, 3, SCHAL)
        bild.rechteck(WX + 5, y + 8, 3, 1, (255, 214, 220))
    if f >= FROH:
        herz(bild, 26, 1 + (f // 10) % 2, (255, 70, 110))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 206)
