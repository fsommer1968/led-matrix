"""Zwei Wichtel beladen den Schlitten des Weihnachtsmanns mit einer Wippe: Der eine springt aufs Brett, und das Geschenk am anderen Ende fliegt in hohem Bogen genau in den Sack. Beim letzten Geschenk steigt der zweite Wichtel selbst mit aufs Brett und landet samt Päckchen im Sack."""
from szene import eff, gestalt, szene
from _winterbild import winterhimmel
from _pfad import pfad

NAME = "geschenkwippe"
TITEL = "Die Geschenkwippe"
MODELL = "Opus 5.5"

PX, PY = 15, 11                                     # Drehpunkt der Wippe; Brett von x=5 bis x=25
BRETT, BOCK = (70, 32, 6), (33, 11, 0)
SX = 42                                             # linke Kante des Schlittens
SACK, SACKRAND, OEFFNUNG = (190, 170, 130), (150, 130, 95), (60, 45, 30)
KUFE, KASTEN, ZIER = (140, 140, 165), (200, 0, 20), (255, 210, 0)
PAKET = gestalt("paket")[0]
GESCHENKE = ({"r": (225, 0, 20), "y": (255, 210, 0)}, {"r": (255, 200, 0), "y": (220, 0, 20)},
             {"r": (255, 0, 160), "y": (255, 255, 255)})
WICHTEL, JUBEL = gestalt("wichtel"), gestalt("wichtel", "jubelt")
SPRUNG = (16, 84, 156)                              # der Springer hebt ab; 10 Bilder später landet er
HOLEN = (46, 114)                                   # der Helfer holt das nächste Geschenk vom Stapel
STAPEL = ((33, 4), (33, 9))                         # die beiden übrigen Geschenke
FLUG, IM_SACK = SPRUNG[2] + 13, 195                 # der Helfer fliegt mit und landet im Sack
# Neigung der Wippe (Bild, Neigung): -1 rechte Seite unten, +1 linke Seite unten
NEIGUNG = [(0, -1, 0), (26, -1, 0), (29, 1, 0), (70, 1, 0), (74, -1, 0), (94, -1, 0), (97, 1, 0),
           (140, 1, 0), (144, -1, 0), (166, -1, 0), (169, 1, 0), (240, 1, 0)]


def neigung(f):
    return pfad(f, NEIGUNG)[0]


def brett_y(x, s):
    return round(PY - s * 2 * (x - PX) / 10)


def bogen(f, t, dauer, x0, y0, x1, y1, hoch):
    p = (f - t) / dauer
    return round(x0 + (x1 - x0) * p), round(y0 + (y1 - y0) * p - hoch * 4 * p * (1 - p))


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=False, boden=13)
        b.rechteck(PX - 2, 12, 5, 1, BOCK)            # Bock unter der Wippe
        b.setze(PX, 11, BOCK)


def sack(bild, dx):
    x = SX + 3 + dx
    bild.rechteck(x + 1, 4, 6, 1, SACKRAND)
    bild.rechteck(x + 2, 4, 4, 1, OEFFNUNG)
    bild.rechteck(x + 1, 5, 6, 1, SACK)
    bild.rechteck(x, 6, 8, 4, SACK)


def schlitten(bild):
    bild.rechteck(SX, 6, 2, 2, KASTEN)                # Lehne
    bild.rechteck(SX, 8, 16, 2, KASTEN)
    bild.rechteck(SX, 10, 16, 1, ZIER)
    for k in (1, 6, 11, 15):
        bild.rechteck(SX + k, 11, 1, 2, KUFE)
    bild.rechteck(SX, 13, 17, 1, KUFE)
    for x, y in ((17, 12), (18, 11), (18, 10), (17, 9)):
        bild.setze(SX + x, y, ZIER)


def springer(f):
    """(x, oben, nach links?) des linken Wichtels: Sprung aufs hohe Ende, danach zurück auf den Boden."""
    for j in SPRUNG:
        if j <= f < j + 10:
            return (*bogen(f, j, 10, 0, 6, 5, 1, 3), False)
        if j + 10 <= f and (f < j + 28 or j == SPRUNG[2]):
            return 5, brett_y(7, neigung(f)) - 8, False
        if j + 28 <= f < j + 36:
            return (*bogen(f, j + 28, 8, 5, 5, 0, 6, 3), True)
    return 0, 6, False


def helfer(f):
    """(x, oben, nach links?, geht?) des rechten Wichtels, None ab dem Flug."""
    for c, t in enumerate(HOLEN):
        if t <= f < t + 8:
            return 26 + (f - t) // 4, 6, False, True
        if t + 8 <= f < t + 12:
            return 28, 6, False, False
        if t + 12 <= f < t + 20:
            return 28 - (f - t - 12) // 4, 6, True, True
    t = HOLEN[1]
    if t + 20 <= f < t + 26:                            # hüpft mit dem Päckchen aufs hohe Ende
        return (*bogen(f, t + 20, 6, 26, 6, 21, 2, 2), True, False)
    if t + 26 <= f < FLUG:
        return 21, brett_y(23, neigung(f)) - 8, True, False
    if f >= FLUG:
        return None
    return 26, 6, True, False


def geschenk(f, i):
    """Linke obere Ecke von Geschenk i; None, wenn es im Sack ist (das letzte trägt der Helfer selbst)."""
    if i == 0:
        if f < SPRUNG[0] + 13:
            return 21, brett_y(23, neigung(f)) - 5
        if f < SPRUNG[0] + 37:
            return bogen(f, SPRUNG[0] + 13, 24, 21, 4, 47, 6, 9)
        return None
    t = HOLEN[i - 1]
    sx, sy = STAPEL[i - 1]
    if f < t + 8:
        return sx, sy
    if i == 2:
        return None
    hx, hy, links, _ = helfer(min(f, t + 20))
    kx, ky = hx + (0 if links else 1), hy - 5         # über dem Kopf
    if f < t + 12:                                      # erst hoch, dann zum Kopf
        u = f - t - 8
        return (sx, sy - 3 * u) if u < 2 else (round(sx + (kx - sx) * (u - 1) / 3), ky)
    if f < t + 20:
        return kx, ky
    if f < t + 24:                                      # aufs hohe Ende legen
        p = (f - t - 20) / 4
        y1 = brett_y(23, neigung(f)) - 5
        return round(kx + (21 - kx) * p), round(ky + (y1 - ky) * p)
    sp = SPRUNG[1]
    if f < sp + 13:
        return 21, brett_y(23, neigung(f)) - 5
    if f < sp + 37:
        return bogen(f, sp + 13, 24, 21, 4, 47, 6, 9)
    return None


def wichtel(bild, x, y, links, geht, haltung=WICHTEL):
    zeilen, farben = gestalt("wichtel", "geht", (x + y) % 2) if geht else haltung
    bild.figur(x, y + 8 - len(zeilen), zeilen, farben, spiegeln=links)


def extra(bild, f, leer):
    s = neigung(f)
    for x in range(5, 26):                              # das Brett
        bild.setze(x, brett_y(x, s), BRETT)
    for i, farben in enumerate(GESCHENKE):
        g = geschenk(f, i)
        if g:
            bild.figur(g[0], g[1], PAKET, farben)
    x, y, links = springer(f)
    wichtel(bild, x, y, links, False, JUBEL if f >= 204 and (f // 8) % 2 else WICHTEL)
    t = HOLEN[1]
    h = helfer(f)
    if h:
        wichtel(bild, *h)
        if f >= t + 8:                                  # das letzte Päckchen trägt er vor dem Bauch
            hx, hy, links, _ = h
            if f < t + 12:
                p = (f - t - 8) / 4
                g = round(33 + (hx + 1 - 33) * p), round(10 + (hy + 4 - 10) * p)
            else:
                g = hx + (-2 if links else 1), hy + 4
            bild.figur(*g, PAKET[1:], GESCHENKE[2])
    elif f < IM_SACK:                                   # fliegt rückwärts mit dem Päckchen in den Sack
        hx, hy = bogen(f, FLUG, IM_SACK - FLUG, 21, 1, 47, 2, 1.5)
        wichtel(bild, hx, hy, True, False)
        bild.figur(hx - 2, hy + 4, PAKET[1:], GESCHENKE[2])
    wackel = 0
    for t0 in (SPRUNG[0] + 37, SPRUNG[1] + 37, IM_SACK):
        if 0 <= f - t0 < 8:
            wackel = (1, 0, -1, 0)[(f - t0) // 2]
    sack(bild, wackel)
    schlitten(bild)
    if f >= IM_SACK:                                    # steckt im Sack, taucht ab und wieder auf
        oben = 2 if f < IM_SACK + 4 else 3 if f < IM_SACK + 10 else max(0, 3 - (f - IM_SACK - 10) // 2)
        zeilen, farben = JUBEL if f >= IM_SACK + 16 and (f // 6) % 2 else WICHTEL
        bild.figur(47 + wackel, oben, zeilen[:5 - oben], farben, spiegeln=True)


bilder = szene("kammer", [],
    [eff("stern", SPRUNG[0] + 38, 10, SX + 8, 1), eff("stern", SPRUNG[1] + 38, 10, SX + 8, 1),
     eff("ausruf", FLUG + 2, 16, 8, 0), eff("herz", IM_SACK + 18, 36, 36, 3)],
    ende=240, hinten=hinten, extra=extra)
