"""Für den Elefanten liegt ein winziges Paket da und für die Maus ein riesiges. In seinem ist eine Mütze, so klein wie ein Punkt, und in ihrem eine, unter der sie ganz verschwindet und blind durch die Stube läuft. Da merken es die beiden und tauschen, und nun passt jedem seine."""
from szene import szene
from _beiwerk import frage
from _form import mal
from _gestalten import huepft, maus, wurf
from _krimskrams import puffchen, wegpunkt
from _naehkaestchen import kistendeckel
from _raffen import gerafft
from _rappelkiste import ZIPFEL, splitter, stube, zipfelchen, zipfelmuetze
from _setzkasten import herzchen
from _spielkiste import elefantchen

NAME = "zwei_muetzen_vertauscht"
TITEL = "Vertauschte Mützen"
MODELL = "Opus 5.6"

WAND = (72, 104, 186)
MX, EX, KX, PX = 9, 53, 23, 41                          # Maus, Elefant, großes und winziges Paket
AUF, DRAUF, IRRT, HALT, TAUSCH, SITZT, ENDE = 34, 58, 72, 140, 158, 184, 256
GRUEN, GOLD = (40, 180, 100), (255, 214, 60)


def extra(bild, f, leer):
    stube(bild, leer, WAND)
    froh = f >= SITZT
    # die beiden Pakete
    if f < AUF + 8:
        offen = f >= AUF
        bild.rechteck(KX - 6, 7, 12, 7, GRUEN)
        bild.rechteck(KX - 1, 7, 2, 7, GOLD)
        bild.rechteck(PX - 2, 12, 4, 2, (255, 120, 60))
        bild.rechteck(PX - 1, 12, 1, 2, GOLD)
        if not offen:
            kistendeckel(bild, KX, 7, 12, GRUEN, GOLD)
            bild.rechteck(PX - 2, 11, 4, 1, (255, 170, 90))
            bild.setze(PX - 1, 10, GOLD)
    puffchen(bild, KX, 12, f - AUF - 6, (120, 220, 150), 8, 12)
    puffchen(bild, PX, 13, f - AUF - 6, (255, 190, 130), 4, 12)
    # der Elefant bekommt den Punkt auf den Kopf
    hop = 0                                             # er bleibt stehen, die große Mütze reicht bis zum Rand
    elefantchen(bild, EX, 13 - hop, f, links=True, ruessel=1 if froh else 0)
    kopfx, kopfy = EX - 3, 5 - hop                      # über seinem Kopf
    # die Maus unter der riesigen Mütze
    mx = wegpunkt(f, ((IRRT, MX), (IRRT + 22, 34), (IRRT + 30, 34), (IRRT + 54, 14), (HALT, 14)))
    laeuft = IRRT <= f < IRRT + 22 or IRRT + 30 <= f < IRRT + 54
    maushop = huepft(f + 4, 2, 9) if froh else 0
    if not DRAUF - 3 <= f < TAUSCH + 1:                 # unter der Mütze ist nichts mehr von ihr zu sehen
        maus(bild, mx, 13 - maushop, f)
    if f >= AUF:
        if f < DRAUF:
            p = (f - AUF) / (DRAUF - AUF)
            gx, gy = wurf(p, KX, 11, MX, 13, 7)
            gy = max(6, gy)
            wx, wy = wurf(p, PX, 13, kopfx, kopfy, 3)
        elif f < TAUSCH:
            gx, gy, wx, wy = mx, 13 - ((f // 3) % 2 if laeuft else 0), kopfx, kopfy
        elif f < SITZT:                                 # die eine fliegt oben, die andere unten
            p = (f - TAUSCH) / (SITZT - TAUSCH)
            gx, gy = wurf(p, 14, 13, kopfx + 1, kopfy, 2)
            gy = max(5, gy)
            wx, wy = wurf(p, kopfx, kopfy, 15, 9, -2)
        else:
            gx, gy, wx, wy = kopfx + 1, kopfy, 15, 9 - maushop
        zipfelmuetze(bild, gx, gy, links=f >= SITZT)
        if DRAUF <= f < TAUSCH and laeuft:              # die Füße schauen unten heraus
            bild.setze(round(mx) - 2 + (f // 3) % 2, 13, (255, 120, 160))
            bild.setze(round(mx) + 1 + (f // 3) % 2, 13, (255, 120, 160))
        zipfelchen(bild, wx, wy)
    if IRRT + 4 <= f < HALT - 8:
        frage(bild, round(mx), 2, GOLD)
    if HALT <= f < TAUSCH - 2:
        bild.rechteck(42, 3, 1, 3, GOLD)                # der Elefant merkt es zuerst
        bild.setze(42, 7, GOLD)
    splitter(bild, f, AUF, KX, 5, GOLD, 8, 10)
    if froh and f > SITZT + 8:
        herzchen(bild, 31, 3 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 206)
