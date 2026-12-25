"""Nirgends im Zimmer ist ein Haken für die Weihnachtssocken, nur das große Rentier schläft vor der Wand. Da hängen ihm zwei Mäuse vier bunte Socken an sein Geweih und huschen davon. In der Nacht kommt der Weihnachtsmann vorbei und wirft in jede ein Päckchen, und als das Rentier aufwacht, schaut es staunend nach links und nach rechts und lacht."""
from szene import szene
from _form import mal, strich
from _gestalten import huepft, maus, wurf
from _krabbelkiste import kleinsanta
from _krimskrams import wegpunkt
from _raffen import gerafft
from _rappelkiste import stube
from _setzkasten import herzchen
from _stell import mischen

NAME = "geweih_haengt_voller_socken"
TITEL = "Das Geweih hängt voller Socken"
MODELL = "Opus 5.6"

TAG, NACHT = (92, 74, 176), (40, 34, 104)
GEWEIH, GEWEIH_D, FELL, OHR, SCHNAUZE, K, WEISS = (252, 230, 176), (222, 184, 124), (206, 132, 68), (240, 190, 140), (246, 208, 160), (36, 18, 40), (255, 255, 255)
MX = 33
#        x vom Haken, Farbe der Socke, Farbe des Päckchens darin
SOCKEN = ((15, (240, 50, 70), (255, 214, 60)), (22, (60, 200, 110), (255, 120, 200)), (44, (70, 160, 255), (255, 214, 60)), (51, (255, 170, 50), (120, 220, 255)))
HAENGT = (44, 66, 66, 44)
WIRFT = (140, 158, 176, 194)
WEG, NACHTS, SANTA, GEHT, MORGEN, WACH, ENDE = 74, 88, 98, 208, 222, 232, 304
OBEN = 6                                                # oberste Zeile der hängenden Socken
KOPF = ["....fffffff....", "oofffffffffffoo", ".oofffffffffoo.", "...fffffffff...", "...fffffffff...", "..sssssssssss..", "..sssssssssss..", "..sssssssssss..", "...sssssssss..."]


def rentierkopf(b, augen, blick, froh):
    """Großer Rentierkopf von vorn, darüber ein breites geschwungenes Geweih mit Zacken."""
    for s in (-1, 1):
        strich(b, [(MX + 5 * s, 5), (MX + 8 * s, 4), (MX + 16 * s, 4), (MX + 20 * s, 3), (MX + 23 * s, 1), (MX + 23 * s, 0)], GEWEIH)
        strich(b, [(MX + 5 * s, 6), (MX + 9 * s, 5), (MX + 16 * s, 5), (MX + 20 * s, 4), (MX + 22 * s, 3)], GEWEIH_D)
        strich(b, [(MX + 8 * s, 4), (MX + 7 * s, 2), (MX + 8 * s, 1)], GEWEIH)
        strich(b, [(MX + 14 * s, 4), (MX + 14 * s, 2), (MX + 15 * s, 0)], GEWEIH)
    mal(b, MX + 0.5, 13, KOPF, {"f": FELL, "o": OHR, "s": SCHNAUZE})
    b.rechteck(MX - 1, 10, 3, 2, (226, 40, 60))         # rote Nase
    b.setze(MX - 1, 10, (255, 170, 170))
    if froh:
        b.rechteck(MX - 2, 13, 5, 1, (150, 60, 70))
        b.setze(MX - 3, 12, (150, 60, 70))
        b.setze(MX + 3, 12, (150, 60, 70))
    else:
        b.rechteck(MX - 1, 13, 3, 1, (170, 90, 80))
    for s in (-1, 1):
        x0 = MX + 3 * s - 1
        if augen == "zu":
            for dx, y in ((0, 7), (1, 8), (2, 7)):      # schlafende Lider
                b.setze(x0 + dx, y, (110, 58, 40))
        else:
            b.rechteck(x0, 6, 3, 3, WEISS)
            b.rechteck(x0 + 1 + blick, 6, 1, 2, K)


def socke(b, x, y, c, voll, paket):
    """Weihnachtssocke, 5 breit und 5 hoch, oben weißer Rand auf Zeile y; voll = es schaut ein Päckchen heraus."""
    x, y = round(x), round(y)
    d = tuple(v * 3 // 4 for v in c)
    if voll:
        paeckchen(b, x, y, paket)
    b.rechteck(x - 1, y + 1, 3, 3, c)
    b.rechteck(x - 1, y + 3, 5, 2, c)
    b.setze(x + 3, y + 4, d)
    b.setze(x - 1, y + 4, d)
    if voll:
        b.rechteck(x - 2, y + 1, 5, 3, c)
    b.rechteck(x - 1 - voll, y, 3 + 2 * voll, 1, WEISS)


def paeckchen(b, x, y, c):
    """Geschenk mit rotem Band und Schleife, 5 breit und 5 hoch, unterste Zeile y."""
    band = (230, 40, 70) if c[0] < 255 or c[1] > 200 else WEISS
    mal(b, round(x) + 0.5, round(y), [".r.r.", "ccrcc", "rrrrr", "ccrcc"], {"c": c, "r": band})


def extra(bild, f, leer):
    p = min(1, max(0, (f - NACHTS) / 12)) * (1 - min(1, max(0, (f - MORGEN) / 10)))
    stube(bild, leer, mischen(TAG, NACHT, round(p * 4) / 4), TAG)
    wach = f >= WACH
    blick = -1 if WACH + 8 <= f < WACH + 22 else 1 if WACH + 22 <= f < WACH + 36 else 0
    froh = f >= WACH + 36
    rentierkopf(bild, "auf" if wach and f % 60 not in (40, 41, 42) else "zu", blick, froh)
    for (x, c, paket), t, w in zip(SOCKEN, HAENGT, WIRFT):
        voll = f >= w + 16
        if f >= t:
            u = f - t
            y = OBEN if u >= 6 else OBEN + 3 - u // 2
            schaukelt = (0, 1, 0, -1)[(f - w) // 3 % 4] if w + 16 <= f < w + 28 else 0
            socke(bild, x + schaukelt, y, c, voll, paket)
    # zwei Mäuse hängen die Socken auf, eine von links, eine von rechts; am Morgen freuen sie sich mit
    for s, aussen, innen, rand in ((1, SOCKEN[0][0] - 5, SOCKEN[1][0] - 5, -6), (-1, SOCKEN[3][0] + 6, SOCKEN[2][0] + 6, 70)):
        schal = (255, 90, 160) if s > 0 else (110, 220, 255)
        if 12 <= f < WEG + 24:
            x = wegpunkt(f, ((12, rand), (34, aussen), (50, aussen), (60, innen), (WEG, innen), (WEG + 24, rand)))
            geht = 12 <= f < 34 or 50 <= f < 60 or f >= WEG
            maus(bild, x, 13 - ((f // 3) % 2 if geht else 0), f, links=(s < 0) != (f >= WEG), schal=schal)
            k = 0 if f < HAENGT[0] else 1
            if f < HAENGT[1] and not 0 <= f - HAENGT[0] < 9:    # die nächste Socke hält sie hoch
                n = k if s > 0 else 3 - k
                bild.rechteck(round(x) + (1 if s > 0 else -3), 7, 3, 2, SOCKEN[n][1])
                bild.rechteck(round(x) + (1 if s > 0 else -3), 6, 3, 1, WEISS)
        elif f >= WACH + 10:
            x = wegpunkt(f, ((WACH + 10, rand), (WACH + 30, 4 if s > 0 else 60)))
            maus(bild, x, 13 - (huepft(f + 3 * s, 2, 9) if f >= WACH + 30 else (f // 3) % 2), f, links=s < 0, schal=schal)
    # der Weihnachtsmann steht links, hält jedes Päckchen hoch und wirft es
    if SANTA <= f < GEHT + 26:
        x = wegpunkt(f, ((SANTA, -6), (SANTA + 24, 4), (GEHT, 4), (GEHT + 24, -7)))
        hoch = any(w - 9 <= f < w + 3 for w in WIRFT)
        kleinsanta(bild, x, 13, f, links=f >= GEHT, geht=f < SANTA + 24 or f >= GEHT, arme=1 if hoch else 0)
    for (x, c, paket), w in zip(SOCKEN, WIRFT):
        if w - 9 <= f < w:
            paeckchen(bild, 4, 5, paket)
        elif w <= f < w + 16:
            px, py = wurf((f - w) / 16, 4, 5, x, OBEN, 1.2)
            paeckchen(bild, px, max(3, py), paket)
    if froh:
        herzchen(bild, MX, huepft(f, 1, 12))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 186)
