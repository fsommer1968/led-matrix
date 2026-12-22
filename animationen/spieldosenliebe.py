"""Auf der Spieldose dreht sich die kleine Tänzerin, der Zinnsoldat hält ihr eine Blume hin, doch jedes Mal schaut sie gerade in die andere Richtung, traurig lässt er den Kopf hängen. Da hält die Maus die Kurbel an, die Tänzerin sieht ihn, und nun drehen sich beide zusammen im Kreis."""
import math

from szene import szene
from _beiwerk import ausruf, herz, note
from _buehne import huepft, weich
from _form import mal
from _gestalten import maus
from _raffen import gerafft
from _stell import zimmer

NAME = "spieldosenliebe"
TITEL = "Der Zinnsoldat und die Tänzerin"
MODELL = "Opus 5.6"

WAND = (58, 34, 104)
SOLDAT = [".bbb.", ".bbb.", ".byb.", ".heh.", ".hhh.", "rrrrr", "rwrwr", "hrrrh", ".lll.", ".l.l.", ".k.k."]
SF = {"k": (110, 80, 90), "e": (24, 16, 44), "l": (240, 244, 255), "y": (255, 215, 70), "h": (250, 208, 175), "r": (240, 45, 60), "w": (255, 235, 150), "b": (70, 150, 255)}
VORN = ["..b..", ".bbb.", "bhhhb", ".khk.", ".hhh.", "h.p.h", ".ppp.", "ppppp", "..h.."]
SEITE = ["..bb.", ".bbb.", ".hhbb", ".khb.", ".hhh.", "h.p..", ".pppp", "ppppp", "..h.."]
HINTEN = ["..b..", ".bbb.", "bbbbb", ".bbb.", ".hbh.", "h.p.h", ".ppp.", "ppppp", "..h.."]
TF = {"b": (190, 100, 50), "h": (250, 208, 175), "k": (24, 16, 44), "p": (255, 130, 190)}
DX, SX = 38, 22                                         # Spieldose und Soldat
TAKT = 32                                               # eine Umdrehung
MAUS, HAELT, SIEHT, SCHENKT, SPRINGT, TANZ, ENDE = 92, 122, 128, 146, 166, 184, 254


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND)
    for b in (bild, leer):
        b.rechteck(DX - 7, 11, 15, 3, (255, 190, 60))   # die Spieldose
        b.rechteck(DX - 7, 12, 15, 1, (240, 70, 120))
        b.rechteck(DX - 6, 10, 13, 1, (255, 230, 140))


def ansicht(f):
    """Wohin die Tänzerin schaut: 0 = links (zum Soldaten), 1 = vorn, 2 = rechts, 3 = weg."""
    return ((f % TAKT) * 4 // TAKT + 1) % 4 if f < HAELT else 0


def taenzerin(b, x, y, wie, hoch=0):
    z = {0: SEITE, 1: VORN, 2: SEITE, 3: HINTEN}[wie]
    mal(b, x + 0.5, y - hoch, z, TF, links=wie == 2)


def extra(bild, f, leer):
    # die Kurbel rechts an der Dose
    w = f * 0.35 if f < HAELT or f > TANZ else HAELT * 0.35
    kx, ky = DX + 8, 11
    ex, ey = kx + 2 + 1.6 * math.cos(w), ky + 1.6 * math.sin(w)
    bild.rechteck(kx, ky, 2, 1, (200, 206, 240))
    bild.linie(kx + 2, ky, round(ex), round(ey), (200, 206, 240))
    bild.setze(ex, ey, (255, 90, 90))
    # der Soldat: hält die Blume hin, wenn sie sich gerade wegdreht
    if f < HAELT:
        u = f % TAKT
        reicht = 12 <= u < 26 and f > 12
        traurig = f > 26 and u < 12 or f > MAUS - 6
    else:
        reicht, traurig = f >= SIEHT + 4 and f < SCHENKT, False
    if f < SPRINGT:
        sx, sy = SX + (1 if f >= SIEHT else 0) + 4 * weich(f, SIEHT + 4, SCHENKT - 6), 13
        z = list(SOLDAT)
        if traurig and not reicht:
            z = ["....."] + z[:3] + [".hhh."] + z[5:]
            z[4] = ".hhh."
        elif f >= SIEHT and (f // 9) % 3 == 1:
            z[3] = ".hhh."
        mal(bild, sx, sy - (huepft(f, 2, 8) if SIEHT <= f < SIEHT + 8 else 0), z, SF)
        if reicht or f >= SIEHT + 4 and f < SCHENKT:
            bild.rechteck(round(sx) + 2, 7, 3, 1, SF["r"])
            bx, by = round(sx) + 5, 7
        else:
            bx, by = round(sx) + 3, 9
        if f < SCHENKT:                                 # die Blume
            bild.rechteck(bx, by - 1, 1, 3, (70, 220, 100))
            for dx, dy in ((0, -3), (-1, -2), (1, -2), (0, -1)):
                bild.setze(bx + dx, by + dy, (255, 90, 110))
            bild.setze(bx, by - 2, (255, 230, 90))
        taenzerin(bild, DX, 9, ansicht(f), hoch=1 if f >= SCHENKT and (f // 8) % 2 else 0)
        if f >= SCHENKT:                                # nun trägt sie die Blume im Haar
            bild.rechteck(DX - 1, 0, 2, 2, (255, 90, 110))
    else:
        # beide stehen auf der Dose und drehen sich umeinander
        p = weich(f, SPRINGT, TANZ - 4)
        w = (f - TANZ) * 0.13 if f > TANZ else 0
        sx = SX + 5 + (DX - 3 - SX - 5) * p if f < TANZ else DX - 3.5 * math.cos(w)
        sy = 13 - 4 * p - 3 * math.sin(p * math.pi)
        tx = DX + 3 * p if f < TANZ else DX + 3.5 * math.cos(w)
        paar = [("s", sx), ("t", tx)]
        if f > TANZ and math.sin(w) > 0:
            paar.reverse()
        for wer, x in paar:
            if wer == "s":
                mal(bild, x, max(10, sy) if f < TANZ else 9, [r for n, r in enumerate(SOLDAT) if n not in (1, 6)] if f >= TANZ - 6 else SOLDAT, SF, links=f > TANZ and math.cos(w) < 0)
            else:
                wie = 0 if f < TANZ else (0 if math.cos(w) > 0.3 else 2 if math.cos(w) < -0.3 else 1)
                taenzerin(bild, x, 9, wie)
    # die Maus hält die Kurbel an
    if f >= MAUS:
        mx = 70 - 17 * weich(f, MAUS, HAELT - 4) + 3 * weich(f, SPRINGT, SPRINGT + 10)
        my = 13 - (huepft(f, 2, 9) if f > TANZ else 0) - (2 if HAELT - 6 < f < HAELT else 0)
        maus(bild, mx, my, f, links=True)
    if f < HAELT or f > TANZ:
        note(bild, f, 47, 3, (255, 235, 120) if f < HAELT else (255, 150, 200))
        if f > TANZ:
            note(bild, f + 10, 27, 3, (130, 230, 255))
    if HAELT <= f < SIEHT + 12:
        ausruf(bild, SX + 1, 0) if f > SIEHT + 7 else None
    if f >= SCHENKT:
        herz(bild, 12, 3 + (f // 10) % 2, gross=True)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 216)
