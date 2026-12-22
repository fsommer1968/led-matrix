"""Von oben sieht man das Kind auf dem zugefrorenen See seine Bögen laufen, und die Schlittschuhspuren malen einen Kreis, zwei Augen und einen Mund. Da zwinkert ihm das Eisgesicht zu, und das Kind plumpst vor Staunen auf den Po."""
import math

from szene import eff, szene
from basis import mischen

NAME = "eisgesicht"
TITEL = "Das Eisgesicht"
MODELL = "Opus 5.6"

SEE, UFER, SPUR = (22, 84, 176), (214, 224, 246), (240, 250, 255)
PUPILLE, WANGE, MUND, ZUNGE = (6, 14, 50), (255, 120, 150), (120, 10, 50), (255, 80, 110)
KF = {"p": (255, 255, 255), "r": (255, 30, 40), "h": (226, 180, 146), "k": (20, 12, 16), "g": (255, 200, 0), "b": (120, 50, 190), "m": (150, 0, 30)}
VORN = ["..p..", ".rrr.", "rrrrr", ".khk.", ".ggg.", "hbbbh", ".b.b.", ".k.k."]
HINTEN = VORN[:3] + [".rrr."] + VORN[4:]
SEITE = ["..p..", ".rrr.", "rrrrr", ".hhk.", ".ggg.", ".bbbh", ".b.b.", "kk.kk"]
SITZT = ["...p...", "..rrr..", ".rrrrr.", "..khk..", "..hmh..", "h.ggg.h", ".bbbbb.", ".bk.kb."]
FROH = ["...p...", "..rrr..", "hrrrrrh", ".bkhkb.", "..mmm..", "..ggg..", ".bbbbb.", ".bk.kb."]
MX, MY, RX, RY = 22, 8.4, 13, 5.8                          # Mitte und Halbmesser des Gesichts
AUGE_L, AUGE_R = 15, 26                                 # linke Kanten der Augen, 4×4
ZEICHNET, AUGE1, AUGE2, LAECHELT, RAUS, SCHAUT, LEBT, ZWINKERT, PLUMPS, LACHT, ENDE = 24, 92, 116, 140, 160, 172, 182, 192, 202, 220, 252


def ring(x, y, p):
    """Punkt auf dem Ring eines Auges, p = 0..1."""
    w = -math.pi / 2 + 2 * math.pi * p
    return x + 1.5 + 1.9 * math.cos(w), y + 1.5 + 1.9 * math.sin(w)


def ort(f):
    """(x, y, zieht eine Spur?, Hopshöhe) des Kindes."""
    if f < ZEICHNET:
        p = min(1, max(0, (f - 4) / (ZEICHNET - 4)))
        return 66 + (MX + RX - 66) * p, MY, False, 0
    if f < AUGE1 - 8:                                   # der große Kreis
        w = 2 * math.pi * (f - ZEICHNET) / (AUGE1 - 9 - ZEICHNET)
        return MX + RX * math.cos(w), MY - RY * math.sin(w), True, 0
    teile = ((AUGE1, 14, lambda p: ring(AUGE_R, 5, p), (MX + RX, MY)), (AUGE2, 14, lambda p: ring(AUGE_L, 5, p), ring(AUGE_R, 5, 1)),
             (LAECHELT, 14, lambda p: (15 + 14 * p, 10 + 2.2 * math.sin(math.pi * p)), ring(AUGE_L, 5, 1)), (RAUS + 8, 900, lambda p: (52, 9), (29, 10)))
    for t, dauer, weg, von in teile:
        if f < t:                                       # ein Hops ohne Spur
            p = max(0, 1 - (t - f) / 9)
            zx, zy = weg(0)
            return von[0] + (zx - von[0]) * p, von[1] + (zy - von[1]) * p, False, 4 * p * (1 - p) * 1.6
        if f <= t + dauer:
            return (*weg((f - t) / dauer), dauer < 100, 0)
    return 52, 9, False, 0


WEG = [ort(f) for f in range(ENDE + 1)]
FEIN = [(f, *(ort(f + k / 4)[:3])) for f in range(ENDE) for k in range(4)]     # Zwischenpunkte, damit die Spur dicht ist


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, SEE)
        for y in range(16):                             # das verschneite Ufer rahmt den See
            links, rechts = (5, 4, 2, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 2, 4, 6)[y], (3, 2, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 2, 4, 5, 7)[y]
            b.rechteck(0, y, links, 1, UFER)
            b.rechteck(64 - rechts, y, rechts, 1, UFER)


def gesicht(bild, f):
    fertig = f >= LEBT
    if fertig:                                          # es wacht auf: Pupillen, Bäckchen, ein breites Lachen
        p = min(1, (f - LEBT) / 6)
        for k, ax in enumerate((AUGE_L, AUGE_R)):
            zu = k == 1 and any(t <= f < t + 9 for t in (ZWINKERT, ZWINKERT + 40)) or f >= LACHT + 6 and (f // 5) % 5 == 4
            if zu:
                bild.rechteck(ax, 5, 4, 4, SEE)
                bild.rechteck(ax, 7, 4, 1, PUPILLE)
                bild.setze(ax - 1, 6, PUPILLE)
                bild.setze(ax + 4, 6, PUPILLE)
            else:
                bild.rechteck(ax, 5, 4, 4, SPUR)
                bild.rechteck(ax + (2 if f >= LEBT + 4 else 1), 6, 2, 2, PUPILLE)
        for x in (11, 32):
            bild.rechteck(x, 9, 2, 2, mischen(SEE, WANGE, p))
        if f >= ZWINKERT - 4:
            bild.rechteck(15, 10, 15, 2, SPUR)
            bild.rechteck(16, 11, 13, 2, SEE)
            bild.rechteck(16, 11, 13, 1, MUND)
            bild.rechteck(18, 12, 9, 1, ZUNGE)


def extra(bild, f, leer):
    for t, x, y, zieht in FEIN:
        if t > f:
            break
        if zieht and ZEICHNET <= t:
            bild.setze(x, y, SPUR)
    gesicht(bild, f)
    x, y, zieht, hopp = WEG[f]
    x1, y1 = WEG[min(ENDE, f + 2)][:2]
    if f < RAUS + 8:
        dx, dy = x1 - x, y1 - y
        if abs(dx) >= abs(dy) * 0.8:
            zeilen, links = SEITE, dx < 0
        else:
            zeilen, links = (HINTEN if dy < 0 else VORN), False
        if hopp > 1:                                    # Schatten unter dem Hops
            bild.rechteck(round(x) - 1, round(y) + 3, 3, 1, (12, 50, 120))
        bild.figur(round(x) - 2, min(8, max(-1, round(y) - 5 - round(hopp))), zeilen, KF, spiegeln=links)
    elif f < SCHAUT:
        bild.figur(50, 4, SEITE, KF)
    elif f < PLUMPS:                                    # es dreht sich um
        bild.figur(50, 4, SEITE if f < LEBT + 6 or (f // 6) % 2 else VORN, KF, spiegeln=True)
    elif f < PLUMPS + 5:
        bild.figur(49, 2 + (f - PLUMPS), SITZT, KF)
    else:
        froh = f >= LACHT
        bild.figur(49, 7 - ((f // 5) % 2 if froh else 0), FROH if froh and (f // 5) % 2 else SITZT, KF)
        u = f - PLUMPS - 5
        if u < 12:                                      # plumps
            for s in (-1, 1):
                bild.setze(52 + s * (5 + u // 2), 13 - u // 4, SPUR)
                bild.setze(52 + s * (4 + u // 3), 14, SPUR)


bilder = szene("kammer", [], [eff("ausruf", LEBT + 4, 16, 46, 3), eff("herz", LACHT + 4, 26, 42, 5)], ende=ENDE, hinten=hinten, extra=extra)
