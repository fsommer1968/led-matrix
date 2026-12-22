"""Drei Pinguine stehen am Ufer und wollen hinüber, da taucht der Wal auf und klappt sein Maul auf wie eine Fähre. Zwei steigen auf der anderen Seite brav wieder aus, der dritte kommt oben mit der Fontäne heraus und jubelt."""
import math

from szene import eff, szene
from _buehne import huepft, weich
from _figurinen import bogen
from _form import mal
from _raffen import gerafft
from _stell import zu

NAME = "walfaehre"
TITEL = "Die Walfähre"
MODELL = "Opus 5.6"

HIMMEL, MEER, MEER_D, SCHAUM, EIS, EIS_D = (110, 190, 250), (24, 96, 200), (14, 64, 150), (190, 228, 255), (240, 247, 255), (160, 195, 240)
WAL, WAL_H, BAUCH, RACHEN, AUGE = (58, 70, 140), (92, 108, 190), (214, 226, 250), (240, 110, 130), (12, 10, 26)
PINGU = [".kkk.", "kwkoo", "kwwk.", "kwwk.", ".oo.."]
JUBEL = ["kkkkk", ".wkoo", ".wwk.", ".wwk.", ".oo.."]
PF = {"k": (20, 26, 64), "w": (255, 255, 255), "o": (255, 140, 20)}
UFER = 10                                               # Oberkante des Eises
WASSER = 11
# Wal, Blick nach links, Maul geschlossen: 26 breit; das offene Maul wird eigens gezeichnet
ZU_ = ["........wwwwwwwwwwww......", "....wwwwwwwwwwwwwwwwwww...", "..wwwwwwwwwwwwwwwwwwwwwww.", ".wwwwkwwwwwwwwwwwwwwwwwwww", "wwwwwwwwwwwwwwwwwwwwwwwwww", "wbbbbbbbbwwwwwwwwwwwwwwwww", ".bbbbbbbbbbbwwwwwwwwwwwww."]
AUF_ = ["..wwwwwwwwwwwwwwwwww......", "wwwwwwwwwwwwwwwwwwwwwww...", "wwwwwkwwwwwwwwwwwwwwwwwww.", "rrrrrrrrwwwwwwwwwwwwwwwwww", "rrrrrrrrrwwwwwwwwwwwwwwwww", "rrrrrrrrwwwwwwwwwwwwwwwwww", "bbbbbbbbbbbbwwwwwwwwwwwww."]
WF = {"w": WAL, "k": AUGE, "b": BAUCH, "r": RACHEN}
FLOSSE = ["w...w", "ww.ww", ".www.", "..w..", "..ww."]
TAUCHT, OFFEN, EIN, ZU_T, DREHT, LOS, AN, AUS, SUCHT, BLAEST, ENDE = 18, 32, 38, 80, 84, 104, 152, 158, 184, 200, 254
LINKS, RECHTS, WELT = 31, 97, 64                        # Mitte des Wals an beiden Ufern; so weit fährt die Kamera mit


def kamera(f):
    return WELT * weich(f, LOS + 2, AN)


def hinten(bild, f, leer):
    for b, cam in ((bild, kamera(f)), (leer, 0)):
        b.rechteck(0, 0, 64, WASSER, HIMMEL)
        for x0, y in ((8, 2), (52, 3), (84, 1)):        # Wolken ziehen langsamer vorbei
            x = round(x0 - cam * 0.6)
            b.rechteck(x, y, 9, 1, (225, 240, 255))
            b.rechteck(x + 2, y - 1, 5, 1, (225, 240, 255))
        b.rechteck(0, WASSER, 64, 5, MEER)
    x = round(72 - kamera(f))                            # ein Eisberg am Weg
    for k in range(7):
        bild.rechteck(x - k, 4 + k, 2 * k + 2, 1, EIS if k < 6 else EIS_D)
        bild.rechteck(x + 1 + k // 2, 4 + k, k - k // 2 + 1, 1, EIS_D)


def ufer(bild, cam):
    """Eis an beiden Ufern und das Wasser vor dem Wal."""
    bild.rechteck(0, 14, 64, 2, MEER_D)
    for n in range(4):                                  # kleine Wellen
        x = (n * 19 + 7 - cam * 1.3) % 70 - 3
        bild.rechteck(round(x), 14, 4, 1, (60, 130, 225))
    for x, b in ((0, 17), (111, 17)):
        x = round(x - cam)
        bild.rechteck(x, UFER, b, 1, EIS)
        bild.rechteck(x, UFER + 1, b, 2, EIS_D)
        bild.rechteck(x, UFER + 3, b, 1, MEER_D)


def wal_ort(f):
    """(Mitte in der Welt, Tauchtiefe, nach rechts?, Maul offen?)"""
    if f < TAUCHT:
        return None
    if f < DREHT:
        return LINKS, 9 * (1 - weich(f, TAUCHT, OFFEN - 2)), False, OFFEN <= f < ZU_T
    if f < DREHT + 10:                                  # taucht kurz ab, um sich umzudrehen
        return LINKS, 9 * weich(f, DREHT, DREHT + 9), False, False
    if f < AN:
        return LINKS + (RECHTS - LINKS) * weich(f, LOS, AN), 9 * (1 - weich(f, DREHT + 10, LOS)), True, False
    return RECHTS, 0, True, AN + 2 <= f < SUCHT


def pingu(bild, x, y, f, links=False, froh=False):
    mal(bild, x, y, JUBEL if froh and (f // 6) % 2 else PINGU, PF, links)


def extra(bild, f, leer):
    o = wal_ort(f)
    cam = kamera(f)
    land = UFER - 1
    if o:
        x, tief, rechts, offen = o
        x -= cam
        y = 13 + round(tief + 0.6 * math.sin(f * 0.16))
        z = list(AUF_ if offen else ZU_)
        if zu(f, 50) or f >= BLAEST + 6:
            z = [r.replace("k", "h") for r in z]
        s = -1 if rechts else 1
        for dy, r in enumerate(FLOSSE):                 # Schwanzflosse
            yy = y - 9 + dy + (1 if (f // 7) % 2 else 0)
            if yy <= 13:
                mal(bild, x + s * 12, yy, [r], WF, rechts)
        for dy, r in enumerate(z):
            yy = y - len(z) + 1 + dy
            if yy <= 13:
                mal(bild, x, yy, [r], {**WF, "h": WAL_H}, rechts)
        if 1 < tief < 8.5:
            for k in range(-12, 13, 4):
                bild.setze(x + k + (f // 3) % 3, WASSER, SCHAUM)
        if LOS + 8 < f < AN - 6:                        # Bugwelle
            bild.rechteck(round(x) + 13, 12 - (f // 4) % 2, 2, 1, SCHAUM)
            bild.rechteck(round(x) - 16 - (f // 4) % 3, 12, 3, 1, SCHAUM)
    ufer(bild, cam)
    # die Pinguine: warten links, steigen ein, steigen rechts aus
    for n in range(3):
        platz = 13.5 - 5.5 * n
        t = EIN + 11 * n
        if f < t:
            hoch = huepft(f + 4 * n, 2, 7) if TAUCHT + 4 <= f < OFFEN + 2 else 0
            pingu(bild, platz - cam, land - hoch, f, froh=hoch > 0)
        elif f < t + 13:                                # hüpft ins Maul
            p = (f - t) / 13
            a, b = bogen(p, platz, land, 23, 13, 1.5)
            if p < 0.85:
                pingu(bild, a, b, f)
    if o and o[3] and f < DREHT:                        # der Oberkiefer liegt vor dem, der schon drin ist
        for dy, r in enumerate(AUF_[:3]):
            mal(bild, x, y - 6 + dy, [r], WF)
    for n in range(2):                                  # zwei kommen brav wieder heraus
        t = AUS + 12 * n
        ziel = 124 - 6 * n
        if f >= t:
            p = min(1, (f - t) / 13)
            a, b = bogen(p, 106, 13, ziel, land, 2)
            hoch = huepft(f + 5 * n, 2, 7) if f > BLAEST + 26 else 0
            pingu(bild, a - cam, b - hoch, f, links=p >= 1, froh=hoch > 0)
            if p < 0.4:                                 # noch halb im Maul
                for dy, r in enumerate(AUF_[:3]):
                    mal(bild, x, y - 6 + dy, [r], WF, True)
    if f >= BLAEST:                                     # der dritte kommt oben heraus
        lx = round(RECHTS - cam) - 4                    # das Blasloch
        u = f - BLAEST
        oben = 6
        if u < 34:
            h = min(3, u // 2) if u < 26 else max(0, 3 - (u - 26) // 2)
            for k in range(h):
                bild.rechteck(lx - 1, oben - k, 4, 1, (225, 245, 255) if (f // 3 + k) % 2 else (170, 215, 255))
            for k in range(8):
                q = ((f + 3 * k) % 14) / 14
                s = -1 if k % 2 else 1
                bild.setze(lx + 0.5 + s * (2 + 9 * q), oben - h - 1 + 10 * q * q - 2 * q, (225, 245, 255))
        if u < 26:
            yy = max(4, 9 - u)
            pingu(bild, lx + 0.5, yy, f, froh=True)
        else:
            q = min(1, (u - 26) / 8)
            pingu(bild, lx + 0.5, 4 + 2 * q - (huepft(f, 2, 7) if q >= 1 else 0), f, froh=True)
    elif f >= SUCHT + 4 and (f // 3) % 2:               # es gluckst im Wal
        bild.rechteck(round(RECHTS - cam) - 5, 6, 3, 1, SCHAUM)


bilder = gerafft(szene("kammer", [], [eff("ausruf", TAUCHT + 2, 12, 22, 1), eff("frage", SUCHT + 1, 16, 53, 0), eff("herz", BLAEST + 32, 18, 42, 1)], ende=ENDE, hinten=hinten, extra=extra), 236)
