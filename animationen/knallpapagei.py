"""Der Papagei macht auf seiner Stange das Knallen der Raketen nach, jedes Mal springt der Hund erschrocken unter die Decke, und der Papagei lacht. Da knallt es um Mitternacht wirklich, der Papagei fällt vor Schreck von der Stange und schlüpft zum Hund unter die Decke."""
import math

from szene import szene
from _beiwerk import ausruf
from _form import mal
from _raffen import gerafft
from _stell import stell, zimmer
from _strahlen import strahlen

NAME = "knallpapagei"
TITEL = "Der Knall-Papagei"
MODELL = "Opus 5.6"

WAND, DECKE, DECKE_H, HOLZ, SCHEIBE = (36, 70, 104), (230, 80, 130), (255, 150, 190), (214, 142, 84), (12, 16, 64)
PAPAGEI = ["..rrrr..", ".rrwkrr.", "yyrwwrr.", "yyyrrrr.", "y.rrrgg.", "..rrggbb", "..rrgbbb", "...rrbb.", "....b.bb", ".......b"]
AUF = ["yy.rrrr..", ".yyrwkrr.", "...rwwrr.", ".yyrrrrr.", "y..rrrgg.", "...rrggbb", "...rrgbbb", "....rrbb.", ".....b.bb", "........b"]
LACHT = ["..rrrr..", ".rrkkrr.", "yyrwwrr.", ".mrrrrr.", "yyrrrgg.", "..rrggbb", "..rrgbbb", "...rrbb.", "....b.bb", ".......b"]
PF = {"r": (240, 50, 60), "w": (255, 255, 255), "k": (20, 14, 36), "y": (255, 215, 60), "g": (80, 210, 100), "b": (70, 140, 255), "m": (130, 20, 50)}
PX, STANGE = 52, 10                                     # Papagei, Zeile der Sitzstange
DX = 12                                                 # die Decke
RUFT1, RAUS1, RUFT2, RAUS2, KNALL, FAELLT, DRUNTER, ENDE = 24, 58, 92, 126, 146, 152, 178, 254


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND)
    for b in (bild, leer):
        b.rechteck(25, 0, 17, 10, HOLZ)                 # Fenster
        b.rechteck(26, 0, 15, 9, SCHEIBE)
        b.rechteck(PX - 5, STANGE + 1, 11, 1, HOLZ)     # Stange mit Fuß
        b.rechteck(PX, STANGE + 2, 1, 2, HOLZ)
        b.rechteck(PX - 2, 13, 5, 1, HOLZ)
    if f >= KNALL:                                      # jetzt knallt es wirklich
        for t, x, y, r, c in ((KNALL, 33, 4, 7, 0), (KNALL + 26, 30, 4, 4, 1), (KNALL + 44, 36, 4, 4, 2), (KNALL + 66, 33, 4, 5, 0)):
            strahlen(bild, f, t, x, y, (((255, 230, 90), (255, 80, 60)), ((120, 235, 255), (255, 215, 70)), ((140, 240, 140), (255, 130, 220)))[c], r, SCHEIBE, 28)
        bild.rechteck(0, 0, 25, 14, WAND)
        bild.rechteck(42, 0, 22, STANGE + 1, WAND)
        bild.rechteck(25, 0, 1, 10, HOLZ)
        bild.rechteck(41, 0, 1, 10, HOLZ)
        bild.rechteck(25, 9, 17, 1, HOLZ)
        for y in range(10, 14):
            bild.rechteck(25, y, 22, 1, WAND)
        if f < KNALL + 4:                               # das ganze Zimmer blitzt auf
            for y in range(14):
                for x in range(64):
                    if bild.px[y][x] == WAND:
                        bild.px[y][x] = (130, 150, 170)


def peng(bild, x, y, u):
    """Der nachgemachte Knall: ein gezackter Stern, der aus dem Schnabel springt."""
    r = min(3, 1 + u // 2)
    for dy in range(-r, r + 1):
        for dx in range(-r, r + 1):
            if abs(dx) + abs(dy) <= r or abs(dx) == abs(dy) and abs(dx) < r:
                bild.setze(x + dx, y + dy, (255, 90, 50) if abs(dx) + abs(dy) >= r else (255, 235, 90))


def decke(bild, f, beulen, augen=(), zittert=False):
    """Die rosa Decke: flach oder mit einer Beule, darunter glühen Augen."""
    z = (f // 2) % 2 if zittert else 0
    for x in range(DX - 11, DX + 12):
        h = 2
        for cx, halb, hoch in beulen:
            d = abs(x - cx - z) / halb
            if d < 1:
                h = max(h, round(hoch * math.sqrt(1 - d * d)) + 1)
        for k in range(h):
            bild.setze(x, 13 - k, DECKE_H if k == h - 1 or (x // 3) % 3 == 0 and k < h - 1 and k % 3 == 1 else DECKE)
    for x, y in augen:
        for s in (0, 3):
            bild.rechteck(round(x) + s + z, y, 2, 2, (255, 255, 255))
            bild.setze(round(x) + s + 1 + z, y + 1, (20, 14, 36))


def extra(bild, f, leer):
    # Papagei auf der Stange
    ruft = next((f - t for t in (RUFT1, RUFT2) if 0 <= f - t < 14), None)
    lacht = any(t + 16 <= f < t + 34 for t in (RUFT1, RUFT2))
    if f < FAELLT:
        dy = 0
        z = PAPAGEI
        if ruft is not None:
            z = AUF
        elif lacht:
            z = LACHT if (f // 4) % 2 else PAPAGEI
            dy = -((f // 4) % 2)
        elif f >= KNALL:
            z = [r.replace("k", "w") for r in AUF]
            dy = -1
        mal(bild, PX, STANGE + 1 + dy, z, PF)
        if f >= KNALL:
            ausruf(bild, PX - 8, 0)
        if ruft is not None:
            peng(bild, round(PX - 9 - ruft * 0.6), 4, ruft)
        if lacht:                                       # ha, ha, ha
            for k in range(2):
                bild.rechteck(PX - 8 - 3 * k, 3 + 3 * k - (f // 4) % 2, 2, 1, (255, 235, 140))
    elif f < DRUNTER:                                   # plumps, und quer durchs Zimmer
        if f < FAELLT + 10:
            u = f - FAELLT
            dreh = [z[::-1] for z in PAPAGEI[::-1]]
            mal(bild, PX - 0.6 * u, min(13, STANGE + 1 - 2 + 0.4 * u), dreh, PF)
        else:
            p = (f - FAELLT - 10) / (DRUNTER - FAELLT - 10)
            x = PX - 8 - (PX - 8 - DX - 9) * p
            mal(bild, x, 13 - (f // 3) % 2, PAPAGEI, PF)
        for k in range(3):                              # Federn fliegen
            u = f - FAELLT
            bild.setze(PX + 4 - 3 * k + math.sin(u * 0.3 + k) * 2, 2 + u * 0.3 + k, ((240, 50, 60), (80, 210, 100), (70, 140, 255))[k])
    # der Hund und die Decke
    drunter = None
    for t0, t1 in ((RUFT1 + 6, RAUS1), (RUFT2 + 6, RAUS2), (KNALL + 1, 999)):
        if t0 <= f < t1:
            drunter = f - t0
    if drunter is None:
        decke(bild, f, ())
        stell(bild, "hund", DX, 11, "sitzt")
        if (f // 6) % 2:
            bild.setze(DX - 5, 10, (240, 230, 206))
    elif drunter < 6:                                   # Satz in die Höhe, dann kopfüber hinein
        p = drunter / 6
        y = 11 - 3 * math.sin(math.pi * p) + 4 * max(0, p - 0.5) * 2
        stell(bild, "hund", DX, y, "sitzt")
        decke(bild, f, ((DX, 9, 3 + 3 * p),))
    elif f < DRUNTER:
        schaut = drunter > 20 and f < KNALL
        decke(bild, f, ((DX, 9, 7),), ((DX - 1, 9),) if schaut else (), zittert=not schaut)
    else:                                               # zwei Beulen, zwei Augenpaare
        u = f - DRUNTER
        beulen = ((DX - 5, 6.5, 7), (DX + 6, 5.5, 6))
        augen = ((DX - 7, 8), (DX + 4, 9)) if u > 14 and u % 44 > 4 else ()
        decke(bild, f, beulen, augen, zittert=u < 14 or any(0 <= f - t < 12 for t in (KNALL + 44, KNALL + 66)))
        if u > 10:                                      # sein Schwanz schaut noch heraus
            bild.rechteck(DX + 11, 12, 3, 1, PF["b"])
            bild.rechteck(DX + 11, 11, 2, 1, PF["g"])


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 236)
