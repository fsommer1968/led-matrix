"""Das Rentier hat Schnupfen, da hüpft der Weihnachtsmann mit seinem Sack auf einem Steckenpferd los, und die Maus lacht ihn aus. Doch das hölzerne Pferd zwinkert, wiehert und fliegt mit ihm hoch über die Dächer davon, und die Maus hält sich gerade noch hinten am Stiel fest."""
import math

from szene import szene
from _beiwerk import ausruf
from _buehne import huepft, weich
from _form import mal
from _gestalten import maus
from _manege import herzen, note
from _raffen import gerafft
from _requisiten import SANTA, SANTAF, santa
from _stell import zu
from _tiere import rentier

NAME = "steckenpferd"
TITEL = "Das Steckenpferd"
MODELL = "Opus 5.6"

NACHT, SCHNEE, SCHATTEN = (18, 28, 100), (225, 232, 250), (120, 136, 192)
STIEL, SACK, SACK_H = (240, 180, 90), (160, 90, 200), (210, 150, 240)
PFERD = ["..w.w..", ".mwwww.", "mwwkwww", "mwwwwww", "mww.wnn", "mww....", ".rrr..."]
PF = {"w": (255, 246, 226), "k": (24, 14, 40), "m": (255, 120, 60), "n": (240, 170, 170), "r": (240, 50, 70)}
HATSCHI, HOLT, REITET, ZWINKERT, HEBT, FLIEGT, ENDE = 14, 34, 56, 112, 130, 146, 254


def hinten(bild, f, leer):
    sinkt = 0 if f < HEBT else round(9 * weich(f, HEBT, FLIEGT + 8))
    for b, y in ((bild, 14 + sinkt), (leer, 14)):
        b.rechteck(0, 0, 64, 16, NACHT)
        b.rechteck(0, y, 64, 1, SCHNEE)
        b.rechteck(0, y + 1, 64, 16, SCHATTEN)
    if f < FLIEGT:
        for b in (bild, leer):
            for x, y in ((34, 2), (52, 4), (60, 1)):
                b.setze(x, y, (200, 205, 240))
    else:
        for b in (leer,):
            for x, y in ((34, 2), (52, 4), (60, 1)):
                b.setze(x, y, (200, 205, 240))
        lauf = 1.3 * (f - FLIEGT)
        for k in range(5):                              # Sterne ziehen vorbei
            x = (12 + 27 * k - 0.6 * lauf) % 76 - 6
            bild.setze(x, (1, 5, 2, 9, 4)[k], (220, 225, 255))
        for k in range(4):                              # winzige Dächer tief unten
            x = round((60 + 24 * k - lauf) % 96) - 16
            bild.rechteck(x, 15, 9, 1, (90, 60, 130))
            bild.rechteck(x + 1, 14, 7, 1, SCHNEE)
            bild.rechteck(x + 2, 13, 5, 1, SCHNEE)
            bild.setze(x + 4, 15, (255, 215, 80))


def steckenpferd(b, x, y, zwinkert=False, steil=0):
    """Kopf mit der Mitte bei x+8, der Stiel läuft schräg nach hinten bis x-8; y = Bodenzeile."""
    x, y = round(x), round(y)
    b.linie(x - 9, y - steil, x + 6, y - 4, STIEL)
    b.linie(x - 9, y + 1 - steil, x + 6, y - 3, (190, 120, 60))
    z = list(PFERD)
    if zwinkert:
        z[2] = "mwwnwww"
    mal(b, x + 8, y - 2, z, PF)


def reiter(b, x, y, f, froh=False, beine=0):
    """Weihnachtsmann auf dem Steckenpferd mit dem Sack auf dem Rücken."""
    x, y = round(x), round(y)
    for dx, dy, w, h in ((-9, -9, 6, 5), (-8, -10, 4, 7)):
        b.rechteck(x + dx, y + dy, w, h, SACK)
    b.rechteck(x - 7, y - 10, 2, 1, SACK_H)
    z = list(SANTA[:10])
    if zu(f, 50, 20) or froh and (f // 9) % 2:
        z[4] = z[4].replace("k", "h")
    mal(b, x, y - 1, z, SANTAF)
    s = (f // 5) % 2 if not beine else beine
    b.rechteck(x - 3 + s, y - 0, 2, 1, SANTAF["k"])
    b.rechteck(x + 1 - s, y - 0, 2, 1, SANTAF["k"])
    b.rechteck(x + 3, y - 3, 2, 2, SANTAF["h"])


def extra(bild, f, leer):
    weg = 0 if f < HEBT else 40 * weich(f, HEBT, FLIEGT)
    # das verschnupfte Rentier mit Schal
    if weg < 34:
        niest = HATSCHI <= f % 60 < HATSCHI + 8 and f < HEBT
        rx, ry = 7 - weg, 13 + 0.4 * weg
        rentier(bild, rx, ry, f, links=False, zu_=niest, farben={"n": (255, 50, 60)})
        bild.rechteck(round(rx) - 1, round(ry) - 3, 6, 1, (90, 200, 255))
        bild.rechteck(round(rx) + 3, round(ry) - 2, 1, 2, (90, 200, 255))
        if niest:
            for k in range(5):
                bild.setze(rx + 8 + (f % 60 - HATSCHI) * 0.6 + k % 2, 6 + k, (255, 255, 255))
    if ZWINKERT <= f < HEBT:                            # die Maus rennt hinter ihm vorbei zum Stiel
        maus(bild, 55 - 38 * weich(f, ZWINKERT, HEBT), 13, f, links=True)
    # der Weihnachtsmann
    if f < HOLT:
        santa(bild, 26, 13, f)
        bild.rechteck(34, 9, 6, 5, SACK)
        bild.rechteck(35, 8, 4, 1, SACK_H)
        if HATSCHI + 8 <= f:
            ausruf(bild, 32, 0)
    elif f < REITET:                                    # er holt das Steckenpferd hervor
        if f < HOLT + 14:                               # der Pferdekopf wächst aus dem Sack
            mal(bild, 37, 13 - 5 * weich(f, HOLT, HOLT + 10), PFERD, PF)
            santa(bild, 26, 13, f)
            bild.rechteck(34, 9, 6, 5, SACK)
            bild.rechteck(35, 8, 4, 1, SACK_H)
        else:
            steckenpferd(bild, 29, 13)
            reiter(bild, 29, 13, f, beine=1)
    elif f < HEBT:
        u = f - REITET
        x = 29 + 6 * math.sin(u * 2 * math.pi / 56)
        h = huepft(f, 2, 7)
        zw = f >= ZWINKERT
        steckenpferd(bild, x if not zw else 29, 13 - (h if not zw else 0), zwinkert=zw and (f // 5) % 2 == 0)
        reiter(bild, x if not zw else 29, 13 - (h if not zw else 0), f)
        if zw:
            ausruf(bild, 47, 1)
            for s, (dx, dy) in enumerate(((42, 9), (43, 11), (42, 13))):
                if (f // 3) % 2:
                    bild.rechteck(dx, dy, 2, 1, (255, 235, 130))
    else:
        u = f - HEBT
        x = 29 + 7 * weich(f, HEBT, FLIEGT) + 3 * math.sin(u * 0.06) * weich(f, FLIEGT, FLIEGT + 20)
        y = 13 - 2 * weich(f, HEBT, HEBT + 8) + 1.2 * math.sin(u * 0.16) * weich(f, FLIEGT, FLIEGT + 10)
        for k in range(9):                              # Funkenspur
            sx = x - 11 - 2.6 * k - (f % 3)
            sy = y - 1 + 1.6 * math.sin((f - 2 * k) * 0.3)
            if sx > 0 and (f // 2 + k) % 3:
                bild.setze(sx, sy, ((255, 230, 110), (255, 160, 70), (255, 255, 230))[k % 3])
        steckenpferd(bild, x, y, zwinkert=(f // 14) % 4 == 0)
        reiter(bild, x, y, f, froh=True, beine=1)
        # die Maus hängt hinten am Stiel
        mx, my = x - 12, y + 3 + (f // 6) % 2
        maus(bild, mx, my, f)
        bild.setze(round(mx) + 2, round(my) - 4, (185, 188, 210))
        if f > FLIEGT + 14:
            herzen(bild, f, FLIEGT + 14, ((56, 4),))
    # die Maus lacht
    if f < HEBT:
        lacht = REITET + 6 <= f < ZWINKERT
        if f < ZWINKERT:
            mx, my = 55, 13 - (huepft(f, 1, 4) if lacht else 0)
            maus(bild, mx, my, f, links=True, zu_=lacht and (f // 6) % 2 == 0)
            if lacht and (f // 12) % 2:
                note(bild, 58, 3, (255, 235, 120))
                note(bild, 51, 2, (150, 230, 255))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)
