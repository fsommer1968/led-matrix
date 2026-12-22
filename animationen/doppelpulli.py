"""Kater und Hund bekommen zusammen einen einzigen Pullover mit zwei Kragen, jeder will in seine Richtung, der Pullover wird lang und länger, schnappt zurück, und sie stoßen mit den Köpfen zusammen. Doch bald merken sie, wie warm es zu zweit ist, und mittendrin schaut aus dem dritten Loch die Maus heraus."""
from szene import szene
from _beiwerk import herz
from _buehne import huepft, weich
from _form import mal
from _raffen import gerafft
from _requisiten import katerkopf
from _stell import zimmer, zu
from _truhe import mausvorn
from _zutaten import lichterbaum

NAME = "doppelpulli"
TITEL = "Ein Pullover für zwei"
MODELL = "Opus 5.6"

WAND = (30, 66, 124)
ROT, WEISS, ROT_D = (230, 40, 66), (250, 246, 240), (166, 20, 54)
HUND = [".hhhhh.", "bhhhhhb", "bhkhkhb", "bhhhhhb", "bhhnhhb", ".hhhhh.", ".hhzhh."]
HF = {"h": (250, 228, 184), "b": (206, 116, 60), "k": (24, 16, 40), "n": (50, 34, 60), "z": (250, 228, 184)}
MITTE = 37
ZIEH1, RUMS1, ZIEH2, RUMS2, KALT, KUSCHELT, MAUS, ENDE = 24, 60, 84, 124, 142, 160, 184, 252


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND)
    lichterbaum(bild, 6, 5, 12, f, hell=True)


def spreizung(f):
    """Abstand der beiden Köpfe von der Mitte."""
    a = 7.0
    for t0, t1, weit in ((ZIEH1, RUMS1, 7), (ZIEH2, RUMS2, 12)):
        if t0 <= f < t1 - 4:
            a += weit * weich(f, t0, t1 - 12)
        elif t1 - 4 <= f < t1:
            a += weit * (1 - (f - t1 + 4) / 4) - 2 * ((f - t1 + 4) / 4)
        elif t1 <= f < t1 + 10:
            a += -2 + 2 * (f - t1) / 10
    a -= 2.5 * weich(f, KALT, KUSCHELT)
    a += 2.5 * weich(f, MAUS - 6, MAUS + 4)
    return a


def extra(bild, f, leer):
    a = spreizung(f)
    zieht = ZIEH1 + 2 <= f < RUMS1 - 4 or ZIEH2 + 2 <= f < RUMS2 - 4
    froh = f >= MAUS + 14
    kuschelt = KUSCHELT <= f
    xl, xr = MITTE - a, MITTE + a
    # Beine: orange links, hell rechts; beim Ziehen strampeln sie auf der Stelle
    s = (f // 3) % 2 if zieht else 0
    for x, c, r in ((xl, (255, 140, 40), -1), (xr, HF["h"], 1)):
        for d in (-2, 2):
            bild.rechteck(round(x + d + (r * s if d * r > 0 else -r * s)) - 1, 12, 2, 2, c)
    if not zieht:                                       # der Schwanz schaut hinten heraus
        w = (f // 7) % 2
        for k in range(3):
            bild.setze(round(xl) - 5 - (k > 1), 10 - k - w, (255, 140, 40))
    # der Pullover: geringelt, die Streifen dehnen sich mit
    links, rechts = round(xl) - 4, round(xr) + 4
    for x in range(links, rechts + 1):
        q = (x - links) / (rechts - links)
        streifen = int(q * 10.999) % 2
        dick = 4 - (1 if zieht and a > 14 and 0.3 < q < 0.7 else 0)
        bild.rechteck(x, 12 - dick, 1, dick, WEISS if streifen else ROT)
    bild.rechteck(links, 11, rechts - links + 1, 1, ROT_D)
    # Köpfe mit Kragen; beim Rums fliegen Sternchen
    rums = RUMS1 <= f < RUMS1 + 14 or RUMS2 <= f < RUMS2 + 14
    nick = (f // 3) % 2 if rums else 0
    hoch = 1 if froh and (f // 9) % 2 else 0
    for x in (xl, xr):
        bild.rechteck(round(x) - 2, 8, 5, 1, (90, 210, 120))
    ky = 7 + nick - hoch
    katerkopf(bild, xl + 0.5, ky, blick=-1 if zieht or f < ZIEH1 else 1, zu_=rums or kuschelt and (f < MAUS or froh and (f // 11) % 3 == 1) or zu(f, 50, 9))
    z = list(HUND)
    if rums or kuschelt and (f < MAUS or froh and (f // 11) % 3 == 1) or zu(f, 47, 20):
        z[2] = "bhhhhhb"
    elif zieht or f < ZIEH1:
        z[2] = "bhhkhkb"
    elif f < KALT:
        z[2] = "bkhkhhb"
    if froh:
        z[6] = ".hhzhh."
    mal(bild, xr + 0.5, ky, z, {**HF, "z": (255, 110, 140) if froh else HF["h"]})
    for t in (RUMS1, RUMS2):
        if t <= f < t + 12:                             # Sternchen genau dort, wo es bumst
            r = (f - t) // 3
            for dx, dy in ((0, -r), (0, 0)) if r > 1 else ((0, 0), (-1, 0), (1, 0), (0, -1), (0, 1)):
                bild.setze(MITTE + dx, 3 + dy, (255, 225, 80))
    if f >= MAUS:
        p = weich(f, MAUS, MAUS + 8)
        n = round(5 * p)
        voll = f >= MAUS + 8
        if voll:
            bild.rechteck(MITTE - 2, 8, 5, 1, (90, 210, 120))
            mausvorn(bild, MITTE, 7 - (huepft(f, 1, 9) if froh else 0), f, froh=froh)
        else:
            bild.rechteck(MITTE - 1, 8 - n, 3, max(1, n), (196, 200, 226))
    if KUSCHELT + 6 <= f:
        herz(bild, 55, 2 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 216)
