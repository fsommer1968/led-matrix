"""Das Kind gießt ein winziges Tannenbäumchen, und mit jedem Guss schießt es ein Stück höher. Beim letzten stößt die Spitze genau an den Stern am Himmel, der bleibt oben sitzen, und der ganze Baum leuchtet auf."""
import math

from szene import eff, szene
from _pfad import pfad

NAME = "baumgiesser"
TITEL = "Der gegossene Baum"
MODELL = "Opus 5.6"

HIMMEL, FERN, KANTE, SCHNEE, PUNKT = (6, 8, 40), (14, 22, 70), (240, 245, 255), (185, 200, 235), (130, 135, 185)
GRUEN, HELL, STAMM = (0, 125, 45), (0, 185, 70), (110, 60, 20)
GOLD, KERN = (255, 205, 0), (255, 250, 200)
KANNE, KANTE_K, WASSER = (230, 60, 160), (255, 130, 200), (60, 190, 255)
LICHTER = ((255, 40, 40), (255, 210, 0), (60, 160, 255), (255, 80, 200))
STERN = ["..s..", "sskss", ".sss.", ".s.s."]
# das Kind mit Gesicht, Blick nach rechts
KOPF = ["..mmmm..", ".mmmmmm.", ".wwwwww.", ".ahhkhk.", ".ahhhhh.", "..hhrh.."]
LEIB = {"haelt": [".jjjjjg.", ".jjjjj..", ".bb.bb.."], "geht": [".jjjjjg.", ".jjjjj..", "..bbb..."], "jubelt": [".jjjjjj.", ".jjjjj..", ".bb.bb.."]}
KF = {"m": (255, 40, 40), "w": (255, 255, 255), "h": (225, 180, 150), "k": (20, 10, 20), "a": (150, 70, 10), "r": (220, 60, 60), "j": (255, 190, 0), "g": (225, 180, 150), "b": (40, 90, 220)}
GERADE = [".lll....", "l...l..k", "kkkkk.k.", "kkkkkkk.", "kkkkk..."]
KIPPT = ["..lkk....", ".l.kkk...", ".l.kkkkk.", "..l.kk.kk", "........k"]
BX = 43                                             # Stamm des Bäumchens
GUSS = (38, 84, 130)                                # so beginnt das Kind zu gießen
AN = GUSS[2] + 27                                   # der Baum stößt an den Stern
WUCHS = [(0, 2, 0), (GUSS[0] + 20, 2, 0), (GUSS[0] + 26, 5, 0), (GUSS[0] + 29, 4, 0), (GUSS[1] + 20, 4, 0), (GUSS[1] + 26, 7, 0),
         (GUSS[1] + 29, 6, 0), (GUSS[2] + 20, 6, 0), (GUSS[2] + 27, 9, 0), (240, 9, 0)]
WEG = [(0, -9, 0), (30, 24, 0), (GUSS[0] + 26, 24, 0), (GUSS[0] + 34, 22, 0), (GUSS[1] + 26, 22, 0), (GUSS[1] + 34, 19, 0), (AN + 2, 19, 0), (AN + 10, 13, 0), (240, 13, 0)]


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 13, HIMMEL)
        b.rechteck(0, 11, 64, 2, FERN)
        b.rechteck(0, 13, 64, 1, KANTE)
        b.rechteck(0, 14, 64, 2, SCHNEE)
        for x, y in ((5, 2), (23, 2), (59, 4)):
            b.setze(x, y, PUNKT)


def tanne(bild, hoch, an):
    """Tanne mit hoch grünen Zeilen über dem Stamm auf Zeile 12."""
    for k in range(hoch):
        halb = round((k + 0.6) * (0.62 if hoch > 2 else 1))
        if hoch > 4 and k % 3 == 2:
            halb += 1
        y = 12 - hoch + k
        bild.rechteck(BX - halb, y, 2 * halb + 1, 1, GRUEN)
        if hoch > 4 and k % 3 == 2:
            bild.setze(BX - halb, y, HELL)
            bild.setze(BX + halb, y, HELL)
    bild.rechteck(BX, 12, 1, 1, STAMM)
    if hoch > 4:
        bild.rechteck(BX - 1, 12, 3, 1, STAMM)
    if an >= 0:                                     # die Lichter gehen von oben nach unten an
        for k, (dx, dy) in enumerate(((0, 5), (-1, 7), (2, 8), (-3, 9), (1, 10), (4, 11), (-4, 11), (-1, 11))):
            if an > 4 + k * 3:
                blinkt = (an // 12 + k) % 4
                bild.setze(BX + dx, dy, LICHTER[k % 4] if blinkt else KERN)


def extra(bild, f, leer):
    hoch = round(pfad(f, WUCHS)[0])
    an = f - AN
    # der Stern hängt am Himmel und sitzt am Ende auf der Spitze
    for i in range(8 if 0 <= an < 16 else 0):
        w = i * math.pi / 4
        r = 3 + an // 3
        bild.setze(BX + r * 1.2 * math.cos(w), 1.5 + r * math.sin(w), KERN)
    tanne(bild, hoch, an)
    funkelt = (f // 12) % 3 == 0 or an >= 0 and (f // 5) % 2
    bild.figur(BX - 2, 0, STERN, {"s": GOLD, "k": KERN if funkelt else GOLD})
    # das Kind mit der Gießkanne
    x, naechst = pfad(f, WEG)[0], pfad(f + 1, WEG)[0]
    laeuft = naechst != x
    x = round(x)
    froh = an >= 10
    hopst = round(1.6 * abs(math.sin(an * 0.25))) if froh else 0
    kopf = list(KOPF)
    if froh or any(t + 22 <= f < t + 40 for t in GUSS):    # es staunt und lacht mit offenem Mund
        kopf[5] = "..hrrh.."
    bild.figur(x, 4 - hopst, kopf + LEIB["jubelt" if froh else "geht" if laeuft and (f // 4) % 2 else "haelt"], KF)
    if froh:                                        # beide Arme hoch
        for ax, dx in ((x, -1), (x + 7, 1)):
            bild.linie(ax, 10 - hopst, ax + dx, 8 - hopst, KF["j"])
            bild.setze(ax + dx, 7 - hopst, KF["h"])
    guss = next((t for t in GUSS if t <= f < t + 24), None)
    if guss is not None:
        kx, ky = x + 7, 5
        bild.linie(x + 6, 10, x + 8, 7, KF["j"])
        bild.setze(x + 8, 7, KF["h"])
        bild.figur(kx, ky, KIPPT, {"k": KANNE, "l": KANTE_K})
        u = f - guss
        if u >= 3:                                  # der Strahl fällt im Bogen an den Stamm
            for k in range(6):
                q = u * 0.09 + k / 6
                p = q % 1
                if q > 0.7:
                    bild.rechteck(round(kx + 9 + (BX - 2 - kx - 9) * p), round(ky + 4 + 3 * p ** 1.3), 1, 1 if k % 2 else 2, WASSER)
            if u >= 8 and (f // 3) % 2:             # und spritzt am Boden
                bild.setze(BX - 3, 11, WASSER)
                bild.setze(BX + 1, 11 if hoch < 3 else 12, WASSER)
    else:
        kx, ky = (22, 8) if froh else (x + 7, 7)    # am Ende steht die Kanne im Schnee
        bild.figur(kx, ky, GERADE, {"k": KANNE, "l": KANTE_K})
    # beim Wachsen stiebt der Schnee
    for t in GUSS:
        u = f - t - 20
        if 0 <= u < 9:
            for s in (-1, 1):
                bild.setze(BX + s * (3 + u // 2), 12 - u // 3, KANTE)
                bild.setze(BX + s * (5 + u // 2), 11 + (u // 4) - 1, KANTE)


bilder = szene("kammer", [],
    [eff("ausruf", GUSS[0] + 28, 16, 34, 0), eff("ausruf", GUSS[1] + 30, 16, 32, 0), eff("herz", AN + 34, 36, 28, 4)],
    ende=240, hinten=hinten, extra=extra)
