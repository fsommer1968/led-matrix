"""Vor dem großen Tor zum neuen Jahr steht die Maus mit ihrem Schlüsselbund, der erste Schlüssel ist zu groß, der zweite zu klein, ratlos setzt sie sich hin. Da passt ihr eigener geringelter Schwanz genau ins Schloss, das Tor geht auf, und dahinter leuchten Sonne, Blumen und Feuerwerk."""
import math

from basis import mischen
from szene import szene
from _buehne import draussen, huepft, scheibe, weich
from _form import mal, strich
from _raffen import gerafft
from _stell import zu
from _strahlen import strahlen

NAME = "jahrestor"
TITEL = "Das Tor zum neuen Jahr"
MODELL = "Opus 5.6"

NACHT = (14, 18, 78)
STEIN, STEIN_D = (128, 136, 186), (88, 94, 146)
HOLZ, HOLZ_D, EISEN, GOLD = (196, 112, 58), (134, 72, 38), (90, 80, 120), (255, 210, 70)
HIMMEL, WIESE, WIESE_D = (110, 200, 255), (90, 215, 100), (50, 160, 80)
MAUS = [".pp...", "pppbb.", ".bbbbb", "bbkbbn", "bbbbb.", "bbbb..", "bbbbb.", ".b.b.."]
MF = {"p": (255, 130, 170), "b": (196, 198, 220), "k": (16, 12, 30), "n": (255, 110, 150)}
L, R, O = 24, 56, 1                                     # Tor: linke und rechte Innenkante, Oberkante
SX, SY = 40, 9                                          # Schloss in der Mitte
KOMMT, GROSS, KLEIN, RATLOS, DREHT, STECKT, SCHLIESST, OFFEN, GEHT, ENDE = 22, 34, 76, 116, 138, 152, 164, 186, 214, 254


def hinten(bild, f, leer):
    draussen(bild, leer, NACHT)
    for b in (bild, leer):                              # Mauer und Torbogen
        b.rechteck(L - 5, 0, R - L + 11, 14, STEIN)
        for k in range(4):
            b.rechteck(L - 5 + (k % 2) * 2, 2 + 3 * k, 2, 1, STEIN_D)
            b.rechteck(R + 2 + (k % 2) * 2, 2 + 3 * k, 2, 1, STEIN_D)
        fluegel(b, 0)


def fluegel(b, auf):
    """Zwei Torflügel; auf = 0 (zu) bis 1 (nach außen geklappt, nur noch schmale Streifen)."""
    halb = (R - L) // 2
    w = round(halb * (1 - 0.86 * auf))
    for s in (-1, 1):
        x0 = L if s < 0 else R - w + 1
        b.rechteck(x0, O, w, 14 - O, HOLZ)
        for k in range(0, w, 4):
            b.rechteck(x0 + (k if s < 0 else w - 1 - k), O, 1, 14 - O, HOLZ_D)
        for y in (3, 11):
            b.rechteck(x0, y, w, 1, EISEN)
    if auf == 0:
        b.rechteck(SX - 1, O, 2, 14 - O, HOLZ_D)
        b.rechteck(SX - 3, SY - 3, 7, 6, GOLD)          # Schlossblech mit Schlüsselloch
        b.rechteck(SX - 1, SY - 2, 2, 2, (30, 16, 40))
        b.rechteck(SX - 1, SY, 2, 2, (30, 16, 40))


def schluessel(bild, x, y, gross):
    """Schlüssel, der Bart zeigt nach rechts; x, y = Spitze."""
    x, y = round(x), round(y)
    c, d = (220, 226, 250), (150, 160, 205)
    if gross:                                           # viel zu groß
        bild.rechteck(x - 13, y - 3, 6, 7, c)
        bild.rechteck(x - 11, y - 1, 2, 3, d)
        bild.rechteck(x - 7, y - 1, 8, 2, c)
        bild.rechteck(x - 3, y + 1, 1, 3, c)
        bild.rechteck(x, y + 1, 1, 3, c)
    else:                                               # winzig klein
        bild.rechteck(x - 4, y - 1, 2, 2, c)
        bild.rechteck(x - 2, y, 3, 1, c)
        bild.setze(x, y + 1, c)


def neues_jahr(bild, f):
    """Hinter dem Tor: heller Himmel, Sonne, Wiese, Blumen."""
    bild.rechteck(L, O, R - L + 1, 14 - O, HIMMEL)
    bild.rechteck(L, 11, R - L + 1, 2, WIESE)
    bild.rechteck(L, 13, R - L + 1, 1, WIESE_D)
    scheibe(bild, 46, 5, 2.6, (255, 236, 80))
    for k in range(8):
        w = k * math.pi / 4 + f * 0.03
        if 5 + 4.6 * math.sin(w) >= O - 0.4:
            bild.setze(46 + 4.6 * math.cos(w), 5 + 4.6 * math.sin(w), (255, 236, 80))
    for k, (x, c) in enumerate(((30, (255, 80, 110)), (35, (255, 255, 255)), (50, (255, 120, 220)), (54, (255, 160, 50)))):
        y = 10 - (f // 14 + k) % 2
        bild.rechteck(x, y + 1, 1, 12 - y, WIESE_D)
        for dx, dy in ((0, -1), (-1, 0), (1, 0), (0, 1)):
            bild.setze(x + dx, y + dy, c)
        bild.setze(x, y, (255, 230, 60))
    for t, x, y, c in ((OFFEN + 4, 31, 4, 0), (OFFEN + 24, 38, 4, 1), (OFFEN + 44, 31, 4, 2)):
        strahlen(bild, f, t, x, y, (((255, 60, 120), (255, 250, 240)), ((170, 60, 230), (255, 120, 60)), ((255, 90, 40), (255, 60, 160)))[c], 3, HIMMEL, 24)


def extra(bild, f, leer):
    auf = weich(f, SCHLIESST + 8, OFFEN)
    if auf > 0:
        neues_jahr(bild, f)
        fluegel(bild, max(0.01, auf))
        # Licht fällt hinaus auf den Schnee
        b = round(14 * auf)
        bild.rechteck(SX - 8 - b, 14, 17 + 2 * b, 1, mischen((225, 232, 250), (255, 240, 130), 0.8 * auf))
    # die Maus
    x, y, links, geht = 14, 13, False, False
    if f < KOMMT:
        x, geht = -6 + 20 * weich(f, 0, KOMMT), True
    for t, gross in ((GROSS, True), (KLEIN, False)):
        if t <= f < t + 36:
            u = f - t
            weit = 4 if gross else 14                   # der große Schlüssel ist lang, mit dem kleinen muss sie nah heran
            hin = weich(f, t, t + 8) * (1 - weich(f, t + 28, t + 36))
            x = 14 + weit * hin
            geht = u < 8 or u > 28
            if gross:
                stoss = 1 if 10 <= u < 26 and (u // 4) % 2 else 0
                schluessel(bild, x + 20 - stoss * 2 if u < 28 else x + 18, 9, True)
                if stoss and u < 26:                    # stößt an
                    for dy in (-3, 3):
                        bild.setze(SX - 3, SY + dy, (255, 255, 255))
            elif u < 28:
                rutscht = u >= 14                       # der kleine fällt einfach hindurch
                if not rutscht:
                    schluessel(bild, x + 9, 8, False)
                elif u < 22:
                    schluessel(bild, SX + 1, 8 + (u - 14), False)
    sitzt = RATLOS <= f < DREHT
    if sitzt:
        x = 14 + 18 * weich(f, RATLOS, RATLOS + 10)
        geht = f < RATLOS + 10
    if f >= DREHT:                                      # dreht sich um, der Schwanz sucht das Schloss
        x, links = 32, True
    if f >= STECKT:
        x = 32 + (0.6 if SCHLIESST <= f < SCHLIESST + 8 and (f // 2) % 2 else 0)
    if f >= SCHLIESST + 8:                              # das Tor geht auf, sie springt zur Seite und staunt
        p = weich(f, SCHLIESST + 8, OFFEN)
        x, links = 32 - 18 * p, False
        y = 13 - 3 * math.sin(math.pi * p)
    if f >= GEHT:                                       # und hüpft hinein ins neue Jahr
        p = weich(f, GEHT, GEHT + 24)
        x = 14 + 26 * p
        y = 13 - huepft(f, 2, 7)
    z = list(MAUS)
    if zu(f, 48, 12) or f > GEHT + 24 and (f // 10) % 2:
        z[3] = z[3].replace("k", "b")
    if geht and (f // 4) % 2:
        z[-1] = "b...b."
    if sitzt and f >= RATLOS + 10:
        z = z[:6] + ["bbbbb."]
    r = -1 if links else 1
    # der Schwanz: hängt hinten herum oder ringelt sich ins Schlüsselloch
    rosa = MF["p"]
    if DREHT <= f < SCHLIESST + 8:
        p = weich(f, DREHT + 2, STECKT)
        ende = (36 + (SX - 36) * p, 12 - 3 * p)
        strich(bild, [(x + 2, 12), (x + 4, 11 + round(math.sin(f * 0.5)) * (p < 1)), ende], rosa)
        if p == 1:
            bild.setze(SX, SY - 1, rosa)
            bild.setze(SX - 1, SY + 1, rosa)
            dreh = f >= SCHLIESST
            if f >= STECKT + 2 and (f // 3) % 2:        # klick
                for dx, dy in ((-5, -5), (5, -5), (5, 4)):
                    bild.setze(SX + dx, SY + dy, (255, 255, 200) if not dreh else (255, 235, 90))
    else:
        wippt = (f // 8) % 2
        strich(bild, [(x - 3 * r, y - 1), (x - 4 * r, y - 1), (x - 5 * r, y - 2), (x - 5 * r, y - 4 - wippt)], rosa)
    mal(bild, x, y, z, MF, links)
    if RATLOS + 10 <= f < DREHT:                        # Fragezeichen
        for dx, dy in ((0, 0), (1, 0), (2, 1), (1, 2), (1, 4)):
            bild.setze(12 + dx, 1 + dy, (255, 215, 0))
    if OFFEN <= f < OFFEN + 14:
        bild.rechteck(9, 1, 1, 3, (255, 215, 0))
        bild.setze(9, 5, (255, 215, 0))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 236)
