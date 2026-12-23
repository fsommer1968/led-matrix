"""Das Kind hat zwei Schneemänner gebaut, einen ganz links und einen ganz rechts, und sie schauen sich sehnsüchtig an, in der Nacht hüpfen sie heimlich aufeinander zu, und am Morgen wundert sich das Kind und zieht den einen zurück. In der nächsten Nacht hüpfen sie wieder los, und am Morgen stehen sie Hand in Hand in der Mitte, da legt das Kind beiden zusammen einen langen roten Schal um."""
from szene import szene
from _beiwerk import frage
from _buehne import huepft, scheibe, weich
from _figurinen import bogen, kind
from _form import mal
from _manege import herzen
from _raffen import gerafft
from _stell import mischen, zu

NAME = "schneemannliebe"
TITEL = "Zwei Schneemänner"
MODELL = "Opus 5.6"

TAG, NACHT = (90, 160, 246), (12, 16, 78)
SCHNEE_T, SCHNEE_N = (240, 246, 255), (130, 150, 214)
MANN = ["..hhhhh..", "..hhhhh..", ".hhhhhhh.", "..wwwww..", "..wkwkw..", "..wwwoo..", ".wwwwwww.", "wwwwkwwww", "wwwwwwwww", "wwwwkwwww", ".wwwwwww."]
FRAU = ["..p...p..", "..ppppp..", "..pwwwp..", "..wwwww..", "..wkwkw..", "..wwwoo..", ".wwwwwww.", "wwwwpwwww", "wwwwwwwww", "wwwwpwwww", ".wwwwwww."]
SF = {"h": (70, 40, 130), "w": (255, 255, 255), "k": (20, 20, 60), "o": (255, 130, 30), "p": (255, 70, 150)}
N1, N1A, M1, N2, N2A, M2, SCHAL, ENDE = 34, 46, 84, 134, 146, 186, 214, 254


def dunkel(f):
    """0 = Tag, 1 = Nacht, in fünf Stufen."""
    p = weich(f, N1, N1A) - weich(f, M1, M1 + 12) + weich(f, N2, N2A) - weich(f, M2, M2 + 12)
    return round(p * 5) / 5


def hinten(bild, f, leer):
    for b, p in ((bild, dunkel(f)), (leer, 0)):
        b.rechteck(0, 0, 64, 14, mischen(TAG, NACHT, p))
        b.rechteck(0, 14, 64, 1, mischen(SCHNEE_T, SCHNEE_N, p))
        b.rechteck(0, 15, 64, 1, mischen((170, 190, 236), (70, 84, 160), p))


def hopst(f, t0, t1):
    """Hüpfhöhe während eines nächtlichen Wegs."""
    return huepft(f - t0, 2, 8) if t0 <= f < t1 else 0


def extra(bild, f, leer):
    p = dunkel(f)
    # Sonne oder Mond
    if p < 0.3:
        scheibe(bild, 32, 1, 2.2, (255, 220, 60))
    elif p > 0.7:
        scheibe(bild, 32, 2, 2.2, (255, 250, 210))
        scheibe(bild, 33.4, 1.4, 1.8, mischen(TAG, NACHT, p))
        for x, y in ((8, 2), (20, 4), (46, 3), (57, 1)):
            bild.setze(x, y, (200, 210, 255))
    # die beiden Schneemänner
    lx = 7 + 9 * weich(f, N1A + 4, M1 - 4) + 11 * weich(f, N2A + 2, M2 - 4)
    rx = 56 - 10 * weich(f, N1A + 4, M1 - 4) + 10 * weich(f, M1 + 36, M1 + 48) - 19 * weich(f, N2A + 2, M2 - 4)
    hl = hopst(f, N1A + 4, M1 - 6) + hopst(f, N2A + 2, M2 - 6)
    hr = hopst(f + 4, N1A + 4, M1 - 2) + hopst(f + 4, N2A + 2, M2 - 2)
    weiss = mischen(SF["w"], (170, 186, 240), p)
    farben = {**SF, "w": weiss}
    froh = f >= M2
    for x, hoch, z0, links, v in ((lx, hl, MANN, False, 0), (rx, hr, FRAU, True, 9)):
        z = list(z0)
        if zu(f, 52, 12 + v) or froh and (f // 12) % 3 == 0:
            z[4] = "..wwwww.."
        mal(bild, x + 0.5, 13 - hoch, z, farben, links)
    if hl == 0 and N1A + 8 < f < M1 - 6 or hr == 0 and N2A + 8 < f < M2 - 6:
        for x in (lx - 5, rx + 5):                      # Schnee stiebt beim Hüpfen
            bild.setze(x, 12, (220, 230, 255))
    if N1A <= f < M1 or N2A <= f < M2:
        herzen(bild, f, N1A if f < M1 else N2A, ((round(lx) + 6, 4), (round(rx) - 7, 4)) if rx - lx > 22 else ((31, 7),), farbe=(255, 90, 150))
    if froh:                                            # Hand in Hand
        bild.rechteck(round(lx) + 5, 11, round(rx) - round(lx) - 9, 1, (150, 90, 60))
    # das Kind
    if f < 30:                                          # klopft das letzte bisschen Schnee fest
        x = 47 + 24 * weich(f, 14, 29)
        kind(bild, x, 13, f, links=f < 14, geht=f >= 14)
        if f < 12 and (f // 4) % 2:
            bild.rechteck(50, 10, 1, 1, (245, 200, 165))
    elif M1 + 4 <= f < N2 + 2:
        t = M1
        x = 72 - 16 * weich(f, t + 4, t + 16) + 8 * weich(f, t + 34, t + 48) + 12 * weich(f, N2 - 10, N2 + 2)
        zieht = t + 34 <= f < t + 48
        kind(bild, x, 13, f, links=f < N2 - 10, geht=f < t + 16 or f > t + 34)
        if t + 16 <= f < t + 34:
            frage(bild, 60, 0)
        if zieht:
            bild.rechteck(round(x) - 4, 10, 2, 1, (245, 200, 165))
    elif f >= M2 + 4:
        x = 72 - 20 * weich(f, M2 + 4, M2 + 18)
        h = huepft(f, 2, 9) if f > M2 + 20 else 0
        kind(bild, x, 13 - h, f, links=True, geht=f < M2 + 18, froh=f > M2 + 20)
    # ein Schal für beide
    if SCHAL - 12 <= f < SCHAL:
        sx, sy = bogen((f - SCHAL + 12) / 12, 48, 8, 32, 7, 4)
        bild.rechteck(round(sx) - 6, max(0, round(sy)), 13, 1, (240, 40, 60))
    elif f >= SCHAL:
        for x in range(round(lx) - 3, round(rx) + 4):
            tief = 1 if round(lx) + 4 < x < round(rx) - 4 else 0
            bild.setze(x, 9 + tief, (240, 40, 60) if (x // 2) % 3 else (255, 220, 220))
        bild.rechteck(round(lx) - 4, 10, 2, 3, (240, 40, 60))
        bild.rechteck(round(rx) + 3, 10, 2, 3, (240, 40, 60))
        herzen(bild, f, SCHAL + 2, ((14, 5), (44, 4)), farbe=(240, 40, 110))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
