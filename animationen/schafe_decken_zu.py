"""Der kleine Bär sitzt in der Nacht im Schnee und zittert. Da kommt von links ein Schaf und kuschelt sich an ihn, und von rechts kommt noch eines, doch oben am Kopf ist ihm immer noch kalt. Da springt ein kleines Schaf auf seinen Kopf und ist seine Pelzmütze, und er hört auf zu zittern und schläft selig ein."""
import math

from szene import szene
from _beiwerk import ausruf
from _brotdose import lamm
from _fundgrube import schaf
from _kramkiste import winternacht
from _krimskrams import wegpunkt
from _raffen import gerafft
from _sammelsurium import baerchen
from _setzkasten import herzchen
from _zettelkasten import schlafz

NAME = "schafe_decken_zu"
TITEL = "Eine Decke aus Schafen"
MODELL = "Opus 5.6"

HIMMEL = (26, 38, 118)
KALT = (150, 200, 255)
M = 32
LINKS, RECHTS, LAMM, SPRUNG, OBEN, WARM, SCHLAF, ENDE = (34, 66), (72, 104), (122, 146), 150, 166, 172, 190, 268


def extra(bild, f, leer):
    winternacht(bild, leer, ((6, 2), (15, 4), (58, 3)), HIMMEL)
    warm = f >= WARM
    zittert = (f // 2) % 2 if f < WARM and f > 6 else 0
    schlaeft = f >= SCHLAF
    # zwei Schafe kommen und kuscheln sich an ihn
    for (t0, t1), s in ((LINKS, -1), (RECHTS, 1)):
        x = wegpunkt(f, ((t0, M + s * 40), (t1, M + s * 8 + (s > 0))))
        geht = t0 < f < t1 - 3
        schaf(bild, x, 13 - (1 if geht and (f // 4) % 2 else 0), f, links=s > 0, geht=geht, zu_=schlaeft or t1 + 4 <= f < t1 + 16)
    baerchen(bild, M + zittert, 13, f, zu_=schlaeft or f < LINKS[0] and f % 30 > 22)
    if f < WARM:                                        # Zitterstriche, erst rundherum, zuletzt nur noch am Kopf
        an = (f // 3) % 2
        for s, t in ((-1, LINKS[1]), (1, RECHTS[1])):
            if f < t:
                for y in (8, 11):
                    bild.rechteck(M + s * (6 + an), y, 1, 2, KALT)
        for dx, y in ((-3, 3), (0, 2), (3, 3)):
            bild.rechteck(M + dx, y + an, 1, 2, KALT)
    # ein kleines Schaf springt ihm als Mütze auf den Kopf
    if f >= LAMM[0]:
        if f < SPRUNG:
            x = wegpunkt(f, ((LAMM[0], 69), (LAMM[1], 52)))
            lamm(bild, x, 13 - (1 if f < LAMM[1] and (f // 3) % 2 else 0), f, geht=f < LAMM[1])
        elif f < OBEN:
            p = (f - SPRUNG) / (OBEN - SPRUNG)
            lamm(bild, 52 + (M + 0.5 - 52) * p, round(13 - 7 * p - 5 * math.sin(math.pi * p)), f)
        else:
            lamm(bild, M + 0.5 + (zittert if f < WARM else 0), 7, f, beine=False)
    if LAMM[1] <= f < SPRUNG:
        ausruf(bild, 52, 2)
    if WARM + 4 <= f < SCHLAF + 14:
        herzchen(bild, 44, 1 + (f // 10) % 2)
    if f >= SCHLAF + 14:
        schlafz(bild, f, 39, 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 208)
