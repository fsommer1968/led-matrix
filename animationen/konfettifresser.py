"""Dem runden Käse fehlt eine Ecke, er klappt sie auf und zu wie ein Maul und frisst nach Mitternacht das ganze bunte Konfetti auf, da kommen drei kleine Gespenster und jagen ihn. Schnell schluckt er die dicke goldene Kugel, wird riesengroß, und die Gespenster fliehen vor ihm, bis eine winzige hungrige Maus vor ihm steht."""
import math

from szene import szene
from _beiwerk import ausruf, herz
from _buehne import huepft, scheibe, weich
from _figurinen import zittern
from _form import mal
from _gestalten import maus
from _raffen import gerafft

NAME = "konfettifresser"
TITEL = "Der Käse räumt auf"
MODELL = "Opus 5.6"

GRUND, BODEN, BODEN_D = (26, 24, 84), (110, 90, 190), (64, 50, 130)
KAESE, KAESE_D, RINDE = (255, 215, 50), (226, 150, 30), (255, 240, 150)
BUNT = ((255, 80, 100), (90, 190, 255), (120, 235, 120), (255, 130, 220), (255, 160, 50))
GEIST = [".ggggg.", "ggggggg", "gwwgwwg", "gkwgkwg", "ggggggg", "ggggggg", "ggggggg", "g.gg.gg"]
GFARBEN = ((255, 110, 130), (120, 225, 255), (255, 180, 90))
FRISST, RECHTS, JAGD, KUGEL, RIESIG, FLUCHT, LEER, MAUS_DA, ANGST, FLIEHT, ENDE = 6, 70, 78, 124, 136, 142, 178, 188, 208, 216, 254
KX = 12                                                 # hier liegt die goldene Kugel


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, GRUND)
        b.rechteck(0, 14, 64, 1, BODEN)
        b.rechteck(0, 15, 64, 1, BODEN_D)
        for k, x in enumerate(range(3, 64, 9)):         # Girlande vom Fest
            b.setze(x, 0, BUNT[k % 5])
            b.setze(x + 1, 0, BUNT[k % 5])


def kaese(b, x, r, f, links=False, auf=None, blass=False):
    """Der Käse rollt auf dem Boden; das Maul klappt auf und zu."""
    cy = 13.4 - r
    weit = (0.75 if (f // 3) % 2 else 0.12) if auf is None else auf
    s = -1 if links else 1
    for y in range(int(cy - r - 1), 15):
        for xx in range(int(x - r - 2), int(x + r + 3)):
            dx, dy = (xx - x) * s, y - cy
            d = math.hypot(dx, dy)
            if d <= r + 0.15 and not (dx > -0.6 and abs(math.atan2(dy, dx + 0.6)) < weit):
                b.setze(xx, y, RINDE if d > r - 0.9 else KAESE)
    for hx, hy in ((-0.45, 0.35), (-0.55, -0.3), (0.1, 0.68)):    # Löcher
        px, py = round(x + s * hx * r), round(cy + hy * r)
        b.setze(px, py, KAESE_D)
        if r > 5:
            b.rechteck(px, py, 2, 2, KAESE_D)
    ex, ey = round(x + s * 0.18 * r), round(cy - 0.55 * r)
    b.setze(ex, ey, (40, 20, 40))
    if r > 5:
        b.rechteck(ex, ey - 1, 1, 2, (40, 20, 40))


def geist(b, x, y, f, k, blau=False, links=True):
    z = list(GEIST)
    if (f // 5 + k) % 2:
        z[-1] = ".gg.gg.g"[:7]
    if links is False:
        z[3] = "gwkgwkg"
    if blau:
        z[2], z[3], z[5] = "ggggggg", "gwggwgg", "gwgwgwg"
    c = (90, 120, 255) if blau else GFARBEN[k]
    mal(b, x + (zittern(f + k) if blau else 0), y - (1 if (f // 6 + k) % 2 else 0), z, {"g": c, "w": (255, 255, 255), "k": (20, 16, 50)})


def extra(bild, f, leer):
    # wo ist der Käse?
    r, links, x = 4.5, False, None
    if f < RECHTS:
        x = -6 + 76 * (f - FRISST) / (RECHTS - FRISST)
        vorn = x + 3
    elif JAGD <= f < KUGEL:                             # zurück, die Gespenster hinter ihm her
        x, links = 70 - (70 - KX - 2) * (f - JAGD) / (KUGEL - JAGD), True
        vorn = -9
    else:
        vorn = 99
    # das Konfetti auf dem Boden
    for k, kx in enumerate(range(6, 64, 5)):
        if f < RECHTS and kx > vorn or f < FRISST:
            bild.rechteck(kx, 9, 2, 2, BUNT[k % 5])
            bild.setze(kx + 2, 12, BUNT[(k + 2) % 5])
            bild.setze(kx - 1, 13, BUNT[(k + 3) % 5])
    if RECHTS - 8 <= f < KUGEL:                         # eine goldene Kugel plumpst herunter und glänzt
        u = f - RECHTS + 8
        ky = min(11, -3 + 0.14 * u * u) if u < 11 else 11 - round(3 * abs(math.sin((u - 10) * 0.3)) * math.exp(-(u - 10) / 9))
        scheibe(bild, KX, round(ky), 2.3, (255, 180, 20))
        bild.setze(KX - 1, round(ky) - 1, (255, 255, 230))
        if u > 20 and (f // 6) % 2:
            for dx, dy in ((-4, -3), (4, -3), (4, 3), (-4, 3)):
                bild.setze(KX + dx, 10 + dy, (255, 245, 170))
    if x is not None:
        kaese(bild, x, r, f, links)
    elif KUGEL <= f:
        # er wächst, dann jagt er die Gespenster nach rechts hinaus
        r = 4.5 + 2.4 * weich(f, KUGEL, RIESIG)
        if f < FLUCHT:
            x = KX + 2
            kaese(bild, x, r, f, links=f < KUGEL + 4, auf=0.1)
            if (f // 3) % 2:
                for dx in (-9, 11):
                    bild.setze(x + dx, 3, (255, 245, 170))
                    bild.setze(x + dx, 8, (255, 245, 170))
        elif f < LEER:
            x = KX + 2 + 30 * (f - FLUCHT) / (LEER - FLUCHT)
            kaese(bild, x, r, f)
        elif f < FLIEHT:
            x = 44 - 14 * weich(f, LEER, MAUS_DA)
            if f < ANGST:
                kaese(bild, x, r, f, links=False, auf=0.25 if (f // 8) % 2 else 0.1)
            else:                                       # er bekommt selber Angst
                kaese(bild, x + zittern(f), r, f, links=False, auf=0.9)
                ausruf(bild, 22, 1)
        else:
            x = 30 - 46 * ((f - FLIEHT) / (ENDE - FLIEHT)) ** 1.15
            kaese(bild, x, r, f, links=True)
            for k in range(3):
                bild.rechteck(round(x + 10 + 3 * k), 5 + 3 * k, 3, 1, (170, 170, 240))
    # die Gespenster
    if JAGD + 8 <= f < KUGEL:
        for k in range(3):
            gx = 70 - (70 - KX - 2) * (f - JAGD) / (KUGEL - JAGD) + 12 + 9 * k
            geist(bild, gx, 13, f, k)
    elif KUGEL <= f < LEER:
        for k in range(3):
            halt_ = KX + 14 + 9 * k
            if f < FLUCHT:
                geist(bild, halt_ + 4 * weich(f, KUGEL, FLUCHT), 13, f, k, blau=f > KUGEL + 6)
            else:
                geist(bild, halt_ + 4 + 1.5 * (f - FLUCHT), 13, f, k, blau=True, links=False)
    # die winzige Maus
    if f >= MAUS_DA:
        if f < FLIEHT:
            mx = 68 - 20 * weich(f, MAUS_DA, ANGST - 6)
        else:
            mx = 48 - 40 * ((f - FLIEHT) / (ENDE - FLIEHT)) ** 1.15
        maus(bild, mx, 13 - (huepft(f, 1, 5) if f > FLIEHT or f < ANGST - 6 else huepft(f, 1, 9)), f, links=True)
        if ANGST - 8 < f < FLIEHT and (f // 4) % 2:     # sie leckt sich das Maul
            bild.setze(mx - 4, 12, (255, 60, 100))
        if f > ANGST - 8:
            herz(bild, round(mx) + 1, 3 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
