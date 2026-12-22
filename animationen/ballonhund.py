"""Der Wichtel dreht aus einem langen Luftballon einen Hund, der wird lebendig und tollt mit dem Welpen herum. Um Mitternacht geht ihm vor Aufregung der Knoten auf, und er saust in wilden Schleifen durch die Luft, bis der Welpe das leere Häufchen zum Wichtel trägt und der ihn einfach wieder aufbläst."""
import math

from szene import eff, szene
from _buehne import draussen, scheibe, weich
from _stell import bluete, stell

NAME = "ballonhund"
TITEL = "Der Luftballonhund"
MODELL = "Opus 5.6"

HIMMEL = (22, 44, 130)
P = {"p": (255, 70, 150), "h": (255, 200, 230), "d": (190, 20, 100), "k": (20, 10, 30)}
HUND = [                                                # Blick nach rechts, aus lauter Ballonwürstchen
    ".......pp.pp..",
    "p......pp.pp..",
    "pp.....php....",
    ".p....phppppp.",
    ".pd...pppkpppp",
    "..phhhpdppppp.",
    "..ppppppd.....",
    "..pp.d.pp.....",
    "..pp...pp.....",
    "..pp...pp.....",
]
WX = 6                                                  # Platz des Wichtels
DREHT, FERTIG, LEBT, KOMMT, SPIEL, KNALL, PFFT, LIEGT, NIMMT, BRINGT, BLAEST, WIEDER, ENDE = 14, 42, 50, 54, 72, 122, 132, 172, 182, 198, 206, 222, 252


def hinten(bild, f, leer):
    draussen(bild, leer, himmel=HIMMEL)


def wurst(bild, x, y, lang, dick):
    """Der noch ungedrehte Ballon."""
    bild.rechteck(round(x), round(y), round(lang), dick, P["p"])
    bild.rechteck(round(x) + 1, round(y), max(1, round(lang) - 3), 1, P["h"])


def wichtel(bild, f):
    h = "steht"
    if f < FERTIG:
        h = "jubelt" if (f // 4) % 2 else "steht"
    elif f >= WIEDER or KNALL <= f < PFFT:
        h = "jubelt"
    stell(bild, "wichtel", WX, 13 - (1 if f >= WIEDER and (f // 6) % 2 else 0), h)


def herstellung(bild, f):
    if f < DREHT:                                       # er pustet ihn auf
        lang = 4 + 18 * weich(f, 0, DREHT)
        wurst(bild, WX + 3, 9, lang, 3)
    elif f < FERTIG:                                    # quietsch, dreh, quietsch
        n = (f - DREHT) // 7
        w = (f // 2) % 2
        if n == 0:
            wurst(bild, WX + 3, 9 + w, 9, 3)
            wurst(bild, WX + 13, 9 - w, 9, 3)
            bild.setze(WX + 12, 10, P["d"])
        elif n == 1:
            wurst(bild, WX + 4, 9, 9, 3)
            wurst(bild, WX + 13, 5 + w, 4, 3)
            wurst(bild, WX + 13, 9 - w, 6, 3)
            bild.setze(WX + 12, 8, P["d"])
        elif n == 2:
            wurst(bild, WX + 5, 9 - w, 9, 3)
            bild.rechteck(WX + 5, 11 - w, 2, 3, P["p"])
            wurst(bild, WX + 13, 5 + w, 4, 3)
            wurst(bild, WX + 15, 7 + w, 5, 3)
        else:
            hund(bild, WX + 5, 13 - w, f, False)


def hund(bild, x, unten, f, links=False, gross=1.0):
    x, unten = round(x), round(unten)
    bild.figur(x, unten - 9, HUND, P, spiegeln=links)
    if (f // 5) % 2:                                    # der Schwanz wackelt
        sx = x if not links else x + 13
        r = 1 if not links else -1
        bild.setze(sx, unten - 8, HIMMEL)
        bild.setze(sx + r, unten - 9, P["p"])


def welpe(bild, x, y, f, h="steht", links=True):
    stell(bild, "husky", x, y, h, f // 4, links)


def spielort(f):
    """Beide jagen einander hin und her: (Ballonhund links, Welpe Mitte, nach links?)."""
    u = (f - SPIEL) / (KNALL - SPIEL)
    s = math.sin(2 * math.pi * u)
    return 24 + 13 * math.sin(2 * math.pi * u + 0.0), 48 + 10 * s, math.cos(2 * math.pi * u) < 0


def flug(f):
    """Der Ballon entleert sich: Schleifen durch die Luft, Ort und Größe."""
    p = (f - PFFT) / (LIEGT - PFFT)
    x = 30 + 24 * math.sin(p * 11) * (1 - p * 0.75) + 6 * p
    y = 6 + 4.5 * math.sin(p * 17 + 1) * (1 - p * 0.4) + 6 * p ** 3
    return x, max(4, min(13, y)), 4 * (1 - p) + 1


def extra(bild, f, leer):
    for t, x, y, c in ((KNALL - 12, 52, 4, (255, 215, 70)), (KNALL + 2, 20, 4, (110, 230, 140)), (KNALL + 14, 57, 4, (110, 200, 255)), (WIEDER + 2, 52, 4, (255, 215, 70)), (WIEDER + 9, 36, 4, (120, 230, 140))):
        bluete(bild, f, t, x, y, c, HIMMEL, 4)
    wichtel(bild, f)
    if f < FERTIG:
        herstellung(bild, f)
    elif f < SPIEL:
        x = 11 + 13 * weich(f, LEBT + 4, SPIEL)
        hund(bild, x, 13 - (round(2 * abs(math.sin(f * 0.4))) if f >= LEBT else 0), f if f >= LEBT else 0)
    elif f < KNALL:
        x, _w, links = spielort(f)
        hund(bild, x, 13 - round(1.5 * abs(math.sin(f * 0.5))), f, links)
    elif f < PFFT:                                      # vor Freude hüpft er immer höher
        hund(bild, 24, 13 - round(3 * abs(math.sin((f - KNALL) * 0.6))), f)
    elif f < LIEGT:                                     # der Knoten ist auf: pfffft
        for k in range(1, 7):
            if f - 2 * k >= PFFT:
                x, y, r = flug(f - 2 * k)
                bild.setze(x, y, (235, 240, 255) if k % 2 else (150, 170, 230))
        x, y, r = flug(f)
        x2, y2, _r = flug(f + 1)
        d = math.hypot(x2 - x, y2 - y) or 1
        for k in range(round(r) + 2):
            scheibe(bild, x + (x2 - x) / d * k * 1.2, y + (y2 - y) / d * k * 1.2, r * 0.5, P["p"])
        bild.setze(x, y, P["d"])
    # der Welpe
    if KOMMT <= f < SPIEL:
        welpe(bild, 70 - 22 * weich(f, KOMMT, SPIEL - 4), 13, f, "geht")
    elif SPIEL <= f < KNALL:
        _x, w, links = spielort(f)
        welpe(bild, w, 13 - round(1.5 * abs(math.sin(f * 0.5 + 1))), f, "geht", links)
    elif KNALL <= f < LIEGT + 4:
        links = f < PFFT or flug(min(f, LIEGT))[0] < 48
        welpe(bild, 48, 13 - (2 if PFFT <= f < PFFT + 8 and (f // 3) % 2 else 0), f, "sitzt", links)
    elif f >= LIEGT:
        ziel = 44
        if f < NIMMT:
            wx = 48 - (48 - ziel) * weich(f, LIEGT + 4, NIMMT)
        else:                                           # er trägt das Häufchen zum Wichtel
            wx = ziel - (ziel - 18) * weich(f, NIMMT, BRINGT)
        rueck = BRINGT + 4 <= f < BLAEST + 8
        if f >= BRINGT + 4:                             # und macht ihm Platz
            wx = 18 + 24 * weich(f, BRINGT + 4, BLAEST + 8)
        h = "geht" if NIMMT <= f < BRINGT or rueck else "steht"
        links = not rueck
        welpe(bild, wx, 13 - (f // 5) % 2 * (1 if f >= WIEDER else 0), f, h, links)
        if f < BLAEST:
            hx = 36 if f < NIMMT else 12 if f >= BRINGT else wx - 6
            hy = 13 if f < NIMMT else 11
            bild.rechteck(round(hx) - 1, hy - 1, 4, 1, P["p"])
            bild.rechteck(round(hx) - 2, hy, 5, 1, P["d"] if f < NIMMT else P["p"])
        elif f < WIEDER:                                # und noch einmal von vorn
            q = (f - BLAEST) / (WIEDER - BLAEST)
            if q < 0.6:
                wurst(bild, WX + 3, 9, 3 + 17 * q / 0.6, 3)
            else:
                hund(bild, WX + 5, 13 - (f // 2) % 2, f)
        else:
            hund(bild, WX + 8, 13 - round(2 * abs(math.sin(f * 0.4))), f)


bilder = szene("kammer", [], [eff("ausruf", PFFT, 14, 54, 4), eff("frage", LIEGT + 2, 10, 54, 1), eff("herz", WIEDER + 4, 24, 33, 3)], ende=ENDE, hinten=hinten, extra=extra)
