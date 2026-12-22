"""Schlafanzug und Nachthemd hängen auf der Leine und frieren steif, da springen sie herunter, verbeugen sich und tanzen miteinander durch den Schnee. Als die Sonne kommt, werden beide auf der Stelle wieder weich und sinken Arm in Arm zusammen."""
import math

from basis import mischen
from szene import eff, szene
from _buehne import scheibe, weich

NAME = "waeschetanz"
TITEL = "Der Wäschetanz"
MODELL = "Opus 5.6"

NACHT, TAG, SCHNEE, SCHATTEN, LEINE, PFOSTEN, KLAMMER = (30, 44, 128), (112, 84, 190), (236, 242, 255), (150, 170, 225), (215, 215, 235), (150, 90, 50), (255, 210, 70)
BLAU, BLAU_H, ROSA, ROSA_H, FROST = (50, 120, 235), (190, 220, 255), (240, 80, 150), (255, 200, 225), (225, 245, 255)
ANZUG = ["..bb.bb..", "bbbbhbbbb", "bhhhhhhhb", "b.bbhbb.b", "h.hhhhh.h", "..bbbbb..", "..bbbbb..", "..hh.hh..", "..bb.bb..", "..hh.hh.."]
HEMD = ["..rr.rr..", "rrrrhrrrr", "rhrrrrrhr", "r.rrhrr.r", "h.rrrrr.h", "..rrhrr..", ".rrrrrrr.", ".rhrrrhr.", "rrrrrrrrr", "hhhhhhhhh"]
A_X, H_X, OBEN, BODEN = 17, 46, 2, 13                   # Plätze auf der Leine
FRIERT, STEIF, SPRINGT, UNTEN, BEUGT, TANZT, SONNE, WEICH, HAUFEN, ENDE = 26, 52, 60, 74, 78, 98, 176, 198, 212, 250


def hinten(bild, f, leer):
    nacht = weich(f, ENDE - 26, ENDE - 8)               # am Ende geht die Sonne wieder unter, damit die Runde schließt
    p = round(5 * (weich(f, SONNE - 8, WEICH) - nacht)) / 5
    for b, q in ((bild, p), (leer, 0)):
        b.rechteck(0, 0, 64, 14, mischen(NACHT, TAG, q))
        if q > 0:
            scheibe(b, 57, 14 - 10 * (weich(f, SONNE - 4, WEICH) - nacht), 3.1, (255, 225, 70))
        b.rechteck(0, 14, 64, 1, SCHNEE)
        b.rechteck(0, 15, 64, 1, SCHATTEN)
        for x in (3, 61):
            b.rechteck(x, 0, 1, 14, PFOSTEN)
        b.rechteck(4, 1, 57, 1, LEINE)


def farben(f):
    p = round(4 * (weich(f, FRIERT, STEIF) - weich(f, WEICH - 8, WEICH + 4))) / 4 * 0.45
    return {"b": mischen(BLAU, FROST, p), "h": mischen(BLAU_H, FROST, p), "r": mischen(ROSA, FROST, p)}, {"r": mischen(ROSA, FROST, p), "h": mischen(ROSA_H, FROST, p)}


def orte(f):
    """Mitten der beiden und ihre Unterkanten."""
    if f < SPRINGT:
        return (A_X, OBEN + 9), (H_X, OBEN + 9)
    if f < UNTEN:
        p = (f - SPRINGT) / (UNTEN - SPRINGT)
        y = OBEN + 9 + (BODEN - OBEN - 9) * p - 6 * p * (1 - p)
        return (A_X + 4 * p, y), (H_X - 4 * p, y)
    if f < TANZT:
        p = weich(f, BEUGT + 10, TANZT)
        return (A_X + 4 + 6 * p, BODEN), (H_X - 4 - 6 * p, BODEN)
    # Drehen: beide kreisen umeinander und wandern dabei hin und her
    u = f - TANZT
    ende = min(1, max(0, (WEICH - 14 - f) / 10))
    w = u * 0.13
    mitte = 31.5 + 9 * math.sin(u * 0.055) * ende
    halb = 5.6 * math.cos(w) if f < WEICH - 14 else 5.6
    if f >= WEICH - 14:
        halb = 5.6
        mitte = 31.5
    hoch = round(1.6 * abs(math.sin(u * 0.26))) if f < WEICH - 6 else 0
    return (mitte - halb, BODEN - hoch), (mitte + halb, BODEN - hoch)


def stueck(bild, x, y, zeilen, c, weht=0.0, beugt=0):
    """Ein Kleidungsstück, unten bei y; weht verschiebt die unteren Zeilen, beugt die oberen."""
    h = len(zeilen)
    for k, r in enumerate(zeilen):
        dx = round(weht * k / h) + (round(beugt * (1 - k / 5)) if k < 5 else 0)
        yy = y - h + 1 + k + (1 if beugt and k < 3 else 0)
        bild.figur(round(x) - 4 + dx, yy, [r], c)


def extra(bild, f, leer):
    ca, ch = farben(f)
    (ax, ay), (hx, hy) = orte(f)
    if f < SPRINGT:                                     # sie wehen im Wind, bis sie steif sind
        weht = 2.2 * math.sin(f * 0.24) * (1 - weich(f, FRIERT, STEIF))
        stueck(bild, ax, OBEN + 9, ANZUG, ca, weht)
        stueck(bild, hx, OBEN + 9, HEMD, ch, weht)
        for x in (ax, hx):
            bild.rechteck(x - 2, 0, 1, 3, KLAMMER)
            bild.rechteck(x + 2, 0, 1, 3, KLAMMER)
        if f >= STEIF - 14:                             # der Frost glitzert
            for k, (x, y) in enumerate(((ax - 3, 5), (ax + 3, 9), (hx - 2, 8), (hx + 3, 4))):
                if (f // 4 + k) % 3 == 0:
                    bild.setze(x, y, (255, 255, 255))
        return
    if f < HAUFEN:
        beugt = 3 if BEUGT <= f < BEUGT + 12 else 0
        sinkt = weich(f, WEICH, HAUFEN)
        zeilen = round(10 - 6 * sinkt)
        za, zh = ANZUG[:], HEMD[:]
        if f >= TANZT and f < WEICH and (f // 6) % 2:   # die Ärmel und Beine schwingen
            za[8], za[9] = ".bb...bb.", ".hh...hh."
            zh[8], zh[9] = ".rrrrrrrr", ".hhhhhhhh"
        if sinkt > 0:
            za, zh = za[:zeilen], zh[:zeilen]
        vorn = math.sin((f - TANZT) * 0.13) > 0 if TANZT <= f < WEICH - 14 else True
        paar = [(hx, hy, zh, ch, -beugt), (ax, ay, za, ca, beugt)]
        for x, y, z, c, bg in (paar if vorn else paar[::-1]):
            stueck(bild, x, round(y), z, c, 0, bg)
    else:                                               # ein weiches Häufchen, Arm in Arm
        for dy, r in enumerate(["....bb.b...r.rr....", "...bbhbbb.rrrhrr...", "..bbbbhhbbrrrrrhrr.", ".hhbbbbbhhrrhrrrrhh"]):
            bild.figur(22, 10 + dy, [r], {**ca, "h": mischen(BLAU_H, ROSA_H, 0.5)})
    if TANZT <= f < WEICH - 14 and (f // 5) % 3 == 0:   # Schnee stiebt auf
        for s in (-1, 1):
            bild.setze((ax + hx) / 2 + s * 12, 12, SCHNEE)
            bild.setze((ax + hx) / 2 + s * 14, 11, SCHNEE)


bilder = szene("kammer", [], [eff("ausruf", STEIF, 8, 32, 5), eff("note", TANZT + 6, 24, 10, 6), eff("note", TANZT + 30, 24, 55, 6), eff("note", TANZT + 54, 22, 10, 6), eff("herz", HAUFEN + 4, 28, 32, 6)], ende=ENDE, hinten=hinten, extra=extra)
