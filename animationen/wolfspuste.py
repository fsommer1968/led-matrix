"""Der Wolf pustet das Haus aus Stroh weg und dann das Haus aus Holz, die drei Schweinchen flüchten ins Iglu, er pustet und pustet, doch davon wird es nur noch fester und er selbst immer blauer, bis er steif gefroren ist. Da bringen ihm die Schweinchen einen Schal und heißen Tee."""
import math

from basis import mischen
from szene import szene
from _beiwerk import herz
from _buehne import draussen, huepft, weich
from _form import mal
from _raffen import gerafft
from _stell import zu

NAME = "wolfspuste"
TITEL = "Der Wolf pustet"
MODELL = "Opus 5.6"

HIMMEL = (30, 46, 122)
WOLF = ["......g..g..", "......gggg..", "......gkggg.", "g....ggggggn", "gg...gggwww.", ".gg.ggggg...", ".ggggwwgg...", "..gggwwgg...", "..ggggggg...", "..gg..gg....", "..gg..ggg..."]
PUSTET = WOLF[:3] + ["g....wwggggn", "gg..wwwwggo.", ".gg.wwwwg...", ".ggggwwgg..."] + WOLF[7:]
WF = {"g": (150, 154, 186), "k": (20, 14, 40), "w": (226, 226, 242), "n": (40, 24, 60), "o": (40, 24, 60)}
EIS = {"g": (90, 170, 255), "k": (20, 40, 110), "w": (190, 235, 255), "n": (50, 90, 190), "o": (50, 90, 190)}
SCHWEIN = [".e..e.", ".pppp.", "pkppkp", ".pnnp.", "pppppp", ".p..p."]
SF = {"p": (255, 150, 185), "e": (240, 90, 140), "k": (30, 14, 40), "n": (255, 200, 215)}
STROH, STROH_D, HOLZ, HOLZ_D = (255, 216, 90), (214, 160, 50), (206, 128, 66), (140, 80, 44)
ICE, ICE_D = (220, 240, 255), (140, 180, 240)
WX, H1, H2, H3 = 7, 22, 36, 53                          # Wolf und die drei Häuser
PUST1, FORT1, PUST2, FORT2, PUST3, STARR, TEE, TAUT, ENDE = 24, 40, 74, 90, 118, 172, 180, 208, 254


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL)
    if f < FORT1:
        strohhaus(bild, 0)
    if f < FORT2:
        holzhaus(bild, 0)
    iglu(bild, f)


def strohhaus(b, w):
    for k in range(5):
        b.rechteck(H1 - k - 1 + w, 4 + k, 2 * k + 3, 1, STROH if k % 2 == 0 else STROH_D)
    b.rechteck(H1 - 4 + w, 9, 9, 5, STROH)
    for x in (-3, 0, 3):
        b.rechteck(H1 + x + w, 9, 1, 5, STROH_D)
    b.rechteck(H1 - 2 + w, 10, 5, 4, (90, 50, 40))


def holzhaus(b, w):
    for k in range(5):
        b.rechteck(H2 - k - 1 + w, 4 + k, 2 * k + 3, 1, HOLZ_D)
    for y in range(9, 14):
        b.rechteck(H2 - 4 + w, y, 9, 1, HOLZ if y % 2 else HOLZ_D)
    b.rechteck(H2 - 2 + w, 10, 5, 4, (70, 36, 36))


def iglu(b, f):
    fest = weich(f, PUST3, STARR)
    c = mischen(ICE, (255, 255, 255), fest)
    d = mischen(ICE_D, (110, 160, 240), fest)
    for k, h in enumerate((4, 6, 8, 9, 9, 10, 10, 10, 10)):
        b.rechteck(H3 - h, 5 + k, 2 * h + 1, 1, c)
    for y in (8, 11):
        b.rechteck(H3 - 9, y, 19, 1, d)
    for x, y in ((-5, 9), (5, 9), (0, 6), (-8, 12), (8, 12)):
        b.rechteck(H3 + x, y, 1, 2, d)
    b.rechteck(H3 - 6, 8, 13, 6, (44, 60, 130))


def schweinchen(b, x, y, f, n, froh=False, zittert=False):
    z = list(SCHWEIN)
    if zu(f, 40, 6 + 11 * n) or froh and (f // 9 + n) % 2:
        z[2] = "pppppp"
    mal(b, x + ((f // 2) % 2 if zittert else 0), y, z, SF)


def truemmer(b, f, t, x, farbe, dunkel):
    """Das Haus zerfliegt in Halme oder Bretter."""
    u = f - t
    if 0 <= u < 26:
        for k in range(11):
            px = x - 5 + (k * 3) % 11 + u * (1.6 + (k % 4) * 0.5)
            py = 5 + (k * 5) % 9 - 3 * math.sin(u * 0.16 + k) - u * 0.12
            if (k + u // 4) % 2:
                b.rechteck(round(px), round(py), 3, 1, farbe if k % 3 else dunkel)
            else:
                b.rechteck(round(px), round(py) - 1, 1, 3, farbe if k % 3 else dunkel)


def extra(bild, f, leer):
    truemmer(bild, f, FORT1, H1, STROH, STROH_D)
    truemmer(bild, f, FORT2, H2, HOLZ, HOLZ_D)
    # die drei Schweinchen: jedes in seinem Haus, dann alle im Iglu
    raus = f >= TEE
    for n, heim in enumerate((H1, H2, H3)):
        x, y, z = heim, 13, False
        if n == 0:
            x = H1 + (H2 - H1) * weich(f, FORT1 + 4, FORT1 + 24) + (H3 - 3 - H2) * weich(f, FORT2 + 4, FORT2 + 24)
            y -= (f // 3) % 2 if FORT1 + 4 <= f < FORT1 + 24 or FORT2 + 4 <= f < FORT2 + 24 else 0
            z = f < FORT1 and f > PUST1 or FORT1 + 24 <= f < FORT2 + 4
            if FORT1 + 24 <= f < FORT2 + 4:
                x = H2 - 2
        elif n == 1:
            x = H2 + (H3 + 3 - H2) * weich(f, FORT2 + 2, FORT2 + 20)
            y -= (f // 3) % 2 if FORT2 + 2 <= f < FORT2 + 20 else 0
            z = PUST2 < f < FORT2
        elif f >= FORT2 + 10:
            y = 11 + round(2 * weich(f, TEE + 14, TEE + 22))
        if raus and n < 2:                              # zwei gehen zum Wolf hinaus
            p = weich(f, TEE + 8 * n, TEE + 22 + 8 * n)
            x = (H3 - 3, H3 + 3)[n] + ((25, 34)[n] - (H3 - 3, H3 + 3)[n]) * p
            y = 13 - ((f // 3) % 2 if 0 < p < 1 else huepft(f + 4 * n, 1, 9) if f > TAUT + 12 else 0)
        schweinchen(bild, x, y, f, n, froh=f >= TAUT + 12, zittert=z)
        if raus and n == 0:                             # das erste bringt den Tee
            tx = round(x) - 6
            bild.rechteck(tx, round(y) - 4, 3, 3, (255, 225, 90))
            bild.setze(tx + 1, round(y) - 3, (240, 90, 60))
            bild.setze(tx + 1, round(y) - 6 - (f // 6) % 2, (235, 240, 255))
    # der Wolf
    pustet = PUST1 + 6 <= f < FORT1 + 8 or PUST2 + 6 <= f < FORT2 + 8 or PUST3 + 4 <= f < STARR
    holt = PUST1 - 6 <= f < PUST1 + 6 or PUST2 - 6 <= f < PUST2 + 6
    x = -9 + (WX + 9) * weich(f, 0, 16)
    z = list(PUSTET if pustet or holt else WOLF)
    if STARR <= f < TAUT:
        z = list(PUSTET)
        z[4] = "gg..wwwwggo."
    elif zu(f, 44, 18) or pustet and (f // 6) % 2 or f >= TAUT + 12 and (f // 9) % 2:
        z[2] = z[2].replace("k", "g")
    hopp = (f // 4) % 2 if f < 16 else 0
    mal(bild, x - (1 if holt else 0), 13 - hopp - (huepft(f, 1, 9) if f > TAUT + 12 else 0), z, WF)
    kalt = 11 * weich(f, PUST3 + 10, STARR) * (1 - weich(f, TAUT - 8, TAUT + 8))
    if kalt >= 1:                                       # von unten her wird er blau
        for k, zeile in enumerate(z):
            if k >= 11 - round(kalt):
                mal(bild, x, 13 - (10 - k), [zeile], EIS)
        if STARR <= f < TAUT and (f // 6) % 2:
            bild.setze(round(x) - 2, 4, (255, 255, 255))
            bild.setze(round(x) + 1, 9, (255, 255, 255))
    if f >= TEE + 24:                                   # der rote Schal
        bild.rechteck(round(x) - 1, 8 - (huepft(f, 1, 9) if f > TAUT + 12 else 0), 6, 1, (240, 50, 70))
        bild.rechteck(round(x) - 1, 9 - (huepft(f, 1, 9) if f > TAUT + 12 else 0), 2, 3, (240, 50, 70))
    # der Atem
    if pustet:
        ziel = H1 - 6 if f < FORT1 + 8 else H2 - 6 if f < FORT2 + 8 else H3 - 12
        for k in range(5):
            u = ((f * 2 + 9 * k) % 45) / 45
            bx = x + 7 + (ziel - x - 7) * u
            by = 6 + (k % 3 - 1) * 2.4 * u + 0.6 * math.sin(f * 0.3 + k)
            bild.rechteck(round(bx), round(by), 3, 1, (215, 232, 255))
    if f >= TAUT + 14:
        herz(bild, 16, 1 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 210)
