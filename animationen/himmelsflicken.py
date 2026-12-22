"""Eine Rakete saust zu hoch und reißt ein Loch in den Nachthimmel, dahinter scheint schon der helle Tag, und ein verdutzter Vogel schaut heraus. Da steigt die Maus auf die Leiter und näht einen rot-weiß karierten Flicken darüber, und der Mond nickt zufrieden."""
import math

from szene import szene
from _beiwerk import ausruf, herz
from _buehne import draussen, huepft, scheibe, weich
from _form import mal, strich
from _gestalten import maus
from _raffen import gerafft
from _strahlen import strahlen

NAME = "himmelsflicken"
TITEL = "Ein Flicken für den Himmel"
MODELL = "Opus 5.6"

NACHT, TAG, SONNE = (16, 18, 82), (110, 205, 255), (255, 235, 90)
ROT, WEISS, FADEN, HOLZ, HOLZ_D = (240, 50, 70), (255, 250, 250), (255, 225, 110), (214, 142, 84), (150, 90, 50)
LX, LY = 39, 4                                          # Mitte des Lochs
RISS = ["....t..tt......", "..tttttttttt...", ".tttttttttttttt", "tttttttttttttt.", ".tttttttttttttt", "..ttttttttttt..", "...tt..ttt.t..."]
VOGEL = [".ggg...", "gwkggg.", "oggggg.", ".gwwgg."]
STEIGT, REISST, VOGEL_T, LEITER, HOCH, NAEHT, FERTIG, RUNTER, FROH, ENDE = 14, 30, 48, 76, 92, 108, 178, 184, 204, 254


def hinten(bild, f, leer):
    draussen(bild, leer, NACHT)
    for b in (bild, leer):
        for x, y in ((20, 2), (27, 8), (56, 3), (61, 9), (4, 11)):
            b.setze(x, y, (170, 175, 235))


def loch(bild, f):
    """Das ausgefranste Loch, dahinter heller Tag mit Sonne und Vogel."""
    p = weich(f, REISST, REISST + 8)
    x0, y0 = LX - 7, LY - 3
    for r, z in enumerate(RISS):
        for c, ch in enumerate(z):
            if ch == "t" and abs(c - 7) <= 7.5 * p and abs(r - 3) <= 1 + 3 * p:
                bild.setze(x0 + c, y0 + r, TAG)
    if p < 1:
        return
    for r, z in enumerate(RISS):                        # umgeschlagene, ausgefranste Kanten
        for c, ch in enumerate(z):
            if ch == "." and any(0 <= r + b < 7 and 0 <= c + a < 15 and RISS[r + b][c + a] == "t" for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1))):
                bild.setze(x0 + c, y0 + r, (84, 96, 200))
    for dx, dy in ((0, 0), (1, 0), (0, 1), (1, 1), (2, 1), (1, 2), (0, 2), (2, 0)):
        bild.setze(x0 + 10 + dx, y0 + 1 + dy, SONNE)
    if (f // 8) % 2:
        bild.setze(x0 + 9, y0 + 4, SONNE)
        bild.setze(x0 + 13, y0 + 4, SONNE)
    if f >= VOGEL_T:                                    # ein verdutzter Vogel schaut heraus
        q = weich(f, VOGEL_T, VOGEL_T + 8)
        n = round(4 * q)
        z = VOGEL if f % 40 > 3 else [r.replace("wk", "gg") for r in VOGEL]
        if n:
            mal(bild, x0 + 5, y0 + 5, z[:n], {"g": (255, 150, 60), "w": WEISS, "k": (20, 12, 36), "o": (255, 240, 120)})


def flicken(bild, n):
    """Der karierte Flicken, von links her bis Spalte n festgenäht."""
    x0, y0 = LX - 8, LY - 4
    for c in range(min(17, n)):
        for r in range(9):
            bild.setze(x0 + c, y0 + r, ROT if (c // 2 + r // 2) % 2 else WEISS)
        if c % 3 == 0:                                  # Stiche über den Rand
            bild.setze(x0 + c, y0 + 9, FADEN)
            bild.setze(x0 + c, y0 + 8, FADEN)
    for r in (1, 4, 7):                                 # und an den Seiten
        bild.rechteck(x0 - 1, y0 + r, 2, 1, FADEN)
        if n >= 17:
            bild.rechteck(x0 + 16, y0 + r, 2, 1, FADEN)


def leiter(bild, x, oben):
    for y in range(max(0, round(oben)), 14):
        bild.setze(x, y, HOLZ)
        bild.setze(x + 4, y, HOLZ)
        if y % 2:
            bild.rechteck(x + 1, y, 3, 1, HOLZ_D)


def mond(bild, f):
    froh = f >= FERTIG
    y = 5 + ((f // 9) % 2 if froh else 0)
    scheibe(bild, 9, y, 4.2, (255, 226, 120))
    schaut = REISST <= f < FERTIG
    k = (90, 50, 60)
    if froh and (f // 9) % 2 or f % 52 in (6, 7, 8):
        bild.rechteck(7, y - 1, 2, 1, (200, 150, 70))
        bild.rechteck(11, y - 1, 2, 1, (200, 150, 70))
    else:
        for x in (8, 11):
            bild.rechteck(x + (1 if schaut else 0), y - 2, 1, 2, k)
    if REISST + 4 <= f < NAEHT:                         # ihm bleibt der Mund offen
        bild.rechteck(9, y + 1, 2, 2, k)
    elif froh:
        bild.rechteck(8, y + 2, 4, 1, k)
        bild.setze(7, y + 1, k)
        bild.setze(12, y + 1, k)
    else:
        bild.rechteck(8, y + 1, 3, 1, k)


def extra(bild, f, leer):
    mond(bild, f)
    # die Rakete saust hinauf, geradewegs in den Himmel
    if STEIGT <= f < REISST:
        y = 13 - 10 * (f - STEIGT) / (REISST - STEIGT)
        for k, c in enumerate(((240, 50, 70), (240, 50, 70), WEISS, (255, 200, 60), (190, 100, 20))):
            if y + k < 14:
                bild.rechteck(LX, round(y) + k, 2, 1, c)
    if REISST <= f < FERTIG:
        loch(bild, f)
    if REISST <= f < REISST + 12:                       # ratsch: Fetzen fliegen
        u = f - REISST
        for k in range(8):
            w = k * math.pi / 4 + 0.3
            bild.setze(LX + (6 + u * 0.8) * math.cos(w), LY + (4 + u * 0.7) * math.sin(w), (90, 100, 190))
    naht = 0
    if f >= NAEHT:
        naht = round(17 * min(1, (f - NAEHT) / (FERTIG - 8 - NAEHT)))
        flicken(bild, naht)
    # Leiter und Maus
    if LEITER <= f < RUNTER + 26:
        lx = LX - 9 + (12 * min(1, max(0, (f - NAEHT) / (FERTIG - NAEHT))))
        kommt = 1 - weich(f, LEITER, LEITER + 10) + weich(f, RUNTER + 14, RUNTER + 26)
        lx, oben = round(lx), 8 + 7 * kommt
        leiter(bild, lx, oben)
        p = weich(f, LEITER + 6, HOCH) * (1 - weich(f, RUNTER, RUNTER + 12))
        y = 13 - 5 * p
        if f < LEITER + 6:
            mx = lx + 20 - 18 * weich(f, LEITER - 10, LEITER + 6)
        else:
            mx = lx + 2 + (53 - lx - 2) * weich(f, RUNTER + 12, RUNTER + 26)
        maus(bild, mx, round(y), f, links=f < LEITER + 6, schal=(255, 215, 60))
        if NAEHT <= f < FERTIG - 6:                     # die Nadel geht auf und ab, der Faden folgt
            nx, ny = LX - 8 + naht, 5 + round(3 * math.sin(f * 0.55))
            strich(bild, [(mx + 2, y - 3), (nx, ny)], FADEN)
            bild.rechteck(nx, ny - 1, 1, 3, (225, 235, 255))
    else:
        if f < LEITER:
            mx, links = LX + 11, True
            y = 13 - (round(2 * math.sin(math.pi * (f - REISST) / 8)) if REISST <= f < REISST + 8 else 0)
        else:
            mx, links, y = 53, True, 13 - huepft(f, 2, 9)
        maus(bild, mx, y, f, links=links, schal=(255, 215, 60), zu_=f > FROH and (f // 9) % 2 == 1)
    if REISST + 2 <= f < REISST + 18:
        ausruf(bild, 53, 5)
    if f >= FERTIG + 4:                                 # jetzt darf wieder gefeiert werden
        for t, x, y, c in ((FERTIG + 14, 22, 5, 0), (FERTIG + 34, 58, 4, 1), (FERTIG + 52, 22, 4, 2)):
            strahlen(bild, f, t, x, y, (((255, 215, 70), (255, 80, 120)), ((120, 235, 255), (255, 215, 70)), ((140, 240, 140), (255, 240, 200)))[c], 4, NACHT, 26)
    if f >= FROH + 14:
        herz(bild, 45, 10)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 236)
