"""Der Hase schießt Schneebälle aufs Tor, und der Igel rollt sich zusammen und hält sie alle, denn jeder bleibt auf seinen Stacheln stecken. Bald ist er ganz weiß und rund und flauschig, da kommt ein Schaf vorbei, schaut ihn verliebt an und kuschelt sich an ihn."""
import math

from szene import szene
from _beiwerk import herz
from _buehne import draussen, scheibe, weich
from _figurinen import hase
from _fundgrube import IGELF, schaf
from _manege import IGEL, tier
from _raffen import gerafft

NAME = "igel_im_tor"
TITEL = "Der Igel im Tor"
MODELL = "Opus 5.6"

HIMMEL, NETZ = (34, 62, 150), (62, 94, 186)
WEISS, KANTE = (250, 252, 255), (180, 198, 246)
# (Schuss, Höhe am Tor, Platz auf den Stacheln)
SCHUESSE = ((22, 9, (-3, -1)), (46, 5, (-1, -3)), (70, 10, (-3, 2)), (92, 4, (2, -3)), (112, 8, (0, 0)), (130, 6, (3, 0)))
FLUG = 14
KUGEL, SCHAF, DA, KUSS, ENDE = 16, 164, 192, 204, 254
IX = 41


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL)


def tor(b):
    for x in range(33, 50, 4):
        b.rechteck(x, 3, 1, 11, NETZ)
    for y in range(5, 14, 4):
        b.rechteck(31, y, 20, 1, NETZ)
    b.rechteck(30, 2, 22, 1, (255, 255, 255))
    b.rechteck(30, 2, 1, 12, (255, 255, 255))
    b.rechteck(51, 2, 1, 12, (255, 255, 255))


def schneeball(b, x, y):
    x, y = round(x), round(y)
    b.rechteck(x - 1, y - 1, 3, 3, WEISS)
    b.setze(x + 1, y + 1, KANTE)


def extra(bild, f, leer):
    tor(bild)
    # der Igel springt jedem Ball entgegen
    y = 9.0
    for t, hoch, _ in SCHUESSE:
        ziel = min(9, max(5, hoch + 1))
        y += (ziel - 9) * (weich(f, t + 5, t + FLUG) - weich(f, t + FLUG + 2, t + FLUG + 10))
    voll = sum(f >= t + FLUG for t, *_ in SCHUESSE)
    x = IX + 5 * weich(f, DA + 2, KUSS)
    if f < KUGEL:
        tier(bild, IX, 13, f, IGEL, {**{k: IGELF.get(k, (168, 100, 66)) for k in "sgkn"}, "S": IGELF["h"]}, links=True, haut="g")
    else:
        rollt = f < SCHUESSE[-1][0] + FLUG + 6
        # Stachelkugel mit Gesicht
        if voll < 6:
            for k in range(10):
                w = k * math.pi / 5 + 0.2
                bild.setze(x + 5 * math.cos(w), min(13, y + 5 * math.sin(w)), IGELF["h"])
            scheibe(bild, x, y, 4, IGELF["s"])
            for k in range(6):
                w = k * math.pi / 3
                bild.setze(x + 2.6 * math.cos(w), y + 2.6 * math.sin(w), IGELF["h"])
        # die Bälle stecken auf den Stacheln
        for t, _, (dx, dy) in SCHUESSE:
            if f >= t + FLUG:
                scheibe(bild, x + dx, y + dy, 1.6 if voll < 6 else 2, WEISS)
        if voll == 6:                                   # jetzt ist er rundum flauschig
            for dx, dy in ((-3, 1), (0, -3), (3, 1), (0, 2), (-2, -2), (2, -2)):
                scheibe(bild, x + dx, y + dy, 2, WEISS)
            for dx, dy in ((-4, 2), (4, 2), (1, -4), (-3, -3)):
                bild.setze(x + dx, y + dy, KANTE)
        if not rollt or voll < 5:
            # das Gesicht schaut heraus: anfangs zum Hasen, dann zum Schaf
            s = -1 if f < SCHAF + 12 else 1
            gx = round(x) + s * 2
            zu_ = f % 50 in (4, 5, 6) or f > KUSS and (f // 12) % 2 == 0
            bild.rechteck(gx - 1, round(y) - 1, 3, 3, IGELF["g"])
            bild.setze(gx, round(y) - 1, IGELF["g"] if zu_ else IGELF["k"])
            bild.setze(gx + 2 * s, round(y), IGELF["n"])
            if f > KUSS:
                bild.setze(gx - s, round(y) + 1, (255, 130, 150))
    # der Hase schießt
    hop = 0
    for t, *_ in SCHUESSE:
        if t - 5 <= f < t + 5:
            hop = 2 * math.sin(math.pi * (f - t + 5) / 10)
    hase(bild, 9, 13 - round(hop), f, froh=f > SCHAF)
    naechster = next((t for t, *_ in SCHUESSE if f < t), None)
    if naechster is not None:
        schneeball(bild, 15, 12)
    for t, hoch, _ in SCHUESSE:
        if t <= f < t + FLUG:
            u = (f - t) / FLUG
            schneeball(bild, 15 + (IX - 6 - 15) * u, 12 + (hoch - 12) * u - 2 * math.sin(math.pi * u))
    # das Schaf kommt von rechts
    if f >= SCHAF:
        sx = 70 - 12 * weich(f, SCHAF, DA)
        schaf(bild, sx, 13, f, geht=f < DA, froh=f > KUSS)
    if f >= KUSS:
        herz(bild, 57, 1 + (f // 12) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 240)
