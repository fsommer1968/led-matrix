"""Der große Bär hat Ohrenschützer aus zwei rosa Krapfen, da kommen zwei Mäuse und knabbern sie ihm von den Ohren, bis nichts mehr übrig ist. Der Bär friert und bekommt blaue Ohren, da rollen sich die beiden Mäuse einfach selbst darauf zusammen, und so warm hatte er es noch nie."""

from szene import szene
from _beiwerk import herz
from _buehne import scheibe, weich
from _figurinen import bogen, zittern
from _form import mal, oval
from _gestalten import maus
from _raffen import gerafft

NAME = "ohrenwaermer"
TITEL = "Die warmen Ohren"
MODELL = "Opus 5.6"

HIMMEL, SCHNEE, SCHNEE_D = (40, 80, 180), (236, 242, 255), (170, 190, 238)
FELL, HELL, NASE, TINTE = (190, 114, 54), (238, 184, 120), (70, 36, 50), (24, 14, 34)
KRAPFEN = [".rrrrr.", "rrwrryr", "rr...rr", "ry...rr", "rr...wr", "brrwrrb", ".bbbbb."]
KF = {"r": (255, 120, 190), "w": (255, 255, 255), "y": (255, 230, 90), "b": (236, 170, 90)}
ROLLT = [".aa.....", "aaagggg.", ".aaggggg", "gggggggg", "gkkggggg", "ngggggga", ".ggggaa."]
RF = {"g": (176, 182, 214), "a": (255, 120, 160), "k": (30, 22, 56), "n": (255, 90, 140)}
CX, OHR = 32, 12                                        # Kopfmitte und Abstand der Ohren
KOMMT, NAGT, LEER, FRIERT, KUSCHELT, DA, ENDE = 14, 40, 104, 112, 160, 178, 254


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, HIMMEL)
        for x in range(64):                             # zwei Schneehügel neben dem Bären
            h = max(0, 6 - max(0, x - 21) // 2, 6 - max(0, 42 - x) // 2)
            b.rechteck(x, 15 - h, 1, 1 + h, SCHNEE)
            b.setze(x, 15, SCHNEE_D)


def extra(bild, f, leer):
    kalt = FRIERT <= f < DA
    z = zittern(f) if FRIERT + 8 <= f < DA - 6 else 0
    cx = CX + z
    blau = weich(f, FRIERT - 4, FRIERT + 16) * (1 - weich(f, DA, DA + 14))
    ohr = tuple(round(a + (b - a) * round(blau * 4) / 4) for a, b in zip(FELL, (110, 180, 255)))
    innen = tuple(round(a + (b - a) * round(blau * 4) / 4) for a, b in zip(HELL, (190, 226, 255)))
    # Schultern, Ohren, Kopf
    oval(bild, cx, 17, 13, 4, FELL)
    for s in (-1, 1):
        scheibe(bild, cx + s * 8, 3, 2.7, ohr)
        scheibe(bild, cx + s * 8, 3, 1.2, innen)
    oval(bild, cx, 8, 9.5, 6.4, FELL)
    oval(bild, cx, 11, 4.6, 2.8, HELL)
    bild.rechteck(cx - 1, 9, 3, 2, NASE)
    froh = f >= DA + 6
    if froh:
        for s in (-1, 1):
            for dx, dy in ((-1, 1), (0, 0), (1, 1)):
                bild.setze(cx + s * 5 + dx, 6 + dy, TINTE)
        bild.rechteck(cx - 1, 12, 3, 1, TINTE)
        bild.setze(cx - 2, 11, TINTE)
        bild.setze(cx + 2, 11, TINTE)
        for s in (-1, 1):
            bild.rechteck(cx + 7 * s - 1, 9, 2, 1, (255, 140, 130))
    else:
        lid = f % 52 in (20, 21, 22)
        for s in (-1, 1):
            bild.rechteck(cx + 5 * s, 6 + lid, 2, 2 - lid, TINTE)
        if kalt and f >= FRIERT + 8:                    # die Zähne klappern
            bild.rechteck(cx - 2, 12, 5, 1, TINTE if (f // 3) % 2 else (255, 255, 255))
        else:
            bild.rechteck(cx - 1, 12, 3, 1, TINTE)
    # Ohrenschützer: Bügel und zwei Krapfen, von außen her angeknabbert
    p = min(1, max(0, (f - NAGT) / (LEER - NAGT)))
    rest = 7 - round(7 * p)
    if rest > 0:
        bild.rechteck(cx - 6, 0, 13, 1, (255, 214, 60))
        for s in (-1, 1):
            for dy, zeile in enumerate(KRAPFEN):
                for dx, c in enumerate(zeile):
                    if c != "." and dx < rest - (dy % 2 if 0 < p < 1 else 0):
                        bild.setze(cx + s * (OHR - 5 + dx), 1 + dy, KF[c])
    # die Mäuse auf den Hügeln
    for s in (-1, 1):
        if f < KUSCHELT:
            platz = CX + s * (OHR - 5 + max(1, rest) + 3.5)      # die Schnauze immer am Rand des Krapfens
            p0 = weich(f, KOMMT, NAGT - 4)
            x = CX + s * 38 + (platz - CX - s * 38) * p0
            if p >= 1:
                x = CX + s * (11.5 + 9 * weich(f, LEER, LEER + 12))
            kaut = NAGT <= f < LEER
            maus(bild, x + (s if kaut and (f // 4) % 2 else 0), 8, f, links=s > 0, versatz=6 * (s > 0), zu_=kaut and (f // 8) % 3 == 0)
            if kaut and (f // 4) % 2:
                bild.setze(x - s * 4, 9, KF["r"])
        elif f < DA:
            q = (f - KUSCHELT) / (DA - KUSCHELT)
            x, y = bogen(q, CX + s * 20.5, 8, CX + s * 10, 5, 0.8)
            maus(bild, x, y, f, links=s > 0)
        else:
            r = list(ROLLT)
            if (f // 14) % 2:                           # sie atmen im Schlaf
                r[1] = "aaaggg.."
            mal(bild, cx + s * 10 + (0 if s > 0 else 1), 6, r, RF, links=s > 0)
    if kalt and f >= FRIERT + 8:
        for k in range(4):                              # es schneit und weht
            x = (f * 1.2 + 17 * k) % 64
            bild.rechteck(round(x), (2, 6, 1, 7)[k], 2, 1, (230, 240, 255)) if not 18 <= x <= 45 else None
    if froh:
        herz(bild, 9, 3 + (f // 10) % 2)
        herz(bild, 55, 3 + (f // 10 + 1) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 190)
