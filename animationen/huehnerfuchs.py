"""Der Fuchs schleicht in der eisigen Nacht in den Hühnerstall und reibt sich schon die Pfoten, doch die Hennen zittern vor Kälte, und eine nach der anderen kuschelt sich an seinen warmen Pelz. Da kann er sich nicht mehr rühren, und auf seinem Kopf schläft das Küken."""
from szene import szene
from _beiwerk import ausruf, herz, zzz
from _figurinen import bogen
from _form import mal
from _raffen import gerafft
from _stell import zu

NAME = "huehnerfuchs"
TITEL = "Der Fuchs im Hühnerstall"
MODELL = "Opus 5.6"

WAND, BALKEN, STROH, STROH_D = (62, 48, 106), (190, 116, 66), (240, 200, 90), (180, 136, 60)
HENNE = [".r......", "rww.....", "wkw...ww", "owwwwwww", "rwwwwwww", ".wwwwww.", "..wwww..", "...o.o.."]
KUEKEN = [".yy.", "ykyo", "yyyy", ".yy."]
HF = {"r": (240, 40, 60), "w": (250, 248, 255), "k": (24, 14, 34), "o": (255, 165, 40), "y": (255, 225, 80)}
SCHLEICHT = ["..............f..f.", "...............ffff", "ww...........ffkffk", "wffff...ffffffffwww", ".ffffffffffffffww..", "...fffffffffff.....", "...ff.f....ff.f...."]
SCHLEICHT2 = SCHLEICHT[:6] + ["....f.ff....f.ff..."]
LIEGT = ["...............f..f.", "...............ffff.", ".............fffkffk", "ww..ffffffffffffwwww", "wfffffffffffffffwww.", "ffffffffffffffff....", ".ffffffffffffwwff..."]
FF = {"f": (255, 122, 32), "w": (255, 250, 240), "k": (24, 14, 34)}
FX = 20                                                 # hier legt er sich hin
KOMMT, REIBT, H1, H2, H3, KUEK, RUHE, ENDE = 34, 40, 74, 104, 134, 162, 190, 254
STANGE = 7                                              # Zeile der Sitzstange
SITZ = (43, 51, 59)


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, WAND)
        b.rechteck(39, STANGE + 1, 25, 1, BALKEN)       # Sitzstange
        b.rechteck(62, STANGE + 1, 2, 6, BALKEN)
        b.rechteck(0, 14, 64, 1, STROH)
        b.rechteck(0, 15, 64, 1, STROH_D)
        b.rechteck(0, 0, 9, 6, BALKEN)                # Fenster in die Schneenacht
        b.rechteck(0, 0, 8, 5, (10, 14, 60))
        b.setze(6, 1, (255, 240, 160))
        b.rechteck(0, 4, 8, 1, (225, 232, 250))
    for k in range(3):
        bild.setze(1 + 3 * k, (f // 5 + 2 * k) % 4, (225, 232, 250))


def extra(bild, f, leer):
    # der Fuchs
    if f < KOMMT:
        x = -12 + (FX + 12) * f / KOMMT
        mal(bild, x, 13, SCHLEICHT2 if (f // 5) % 2 else SCHLEICHT, FF)
    elif f < H1 + 16:
        z = list(SCHLEICHT)
        reibt = REIBT <= f < H1
        if reibt and (f // 4) % 2:
            z[6] = "...ff.f....f.ff...."
        mal(bild, FX, 13, z, FF)
        if reibt and (f // 7) % 2:                      # leckt sich das Maul
            bild.rechteck(FX + 9, 11, 1, 2, (255, 110, 150))
        if f >= H1 + 4:
            ausruf(bild, FX + 5, 1)
    else:
        z = list(LIEGT)
        schlaeft = f >= RUHE + 20
        if zu(f, 44, 6) or schlaeft:
            z[2] = z[2].replace("k", "w", 1)
        mal(bild, FX, 13, z, FF)
        for k in range(2):                              # warm ist es bei ihm
            u = (f + 20 * k) % 40
            if u < 18 and f < RUHE:
                bild.setze(FX - 9 + 3 * k, 8 - u // 5, (255, 170, 120))
    # die drei Hennen: sitzen bibbernd auf der Stange, dann hüpfen sie zu ihm
    ziele = ((FX + 1, 9.6, H1), (FX - 6, 9.6, H2), (FX + 15, 13, H3))
    for n in (0, 1, 2):
        zx, zy, t = ziele[n]
        z = list(HENNE)
        if f < t:
            x, y = SITZ[n] + ((f // 2 + n) % 2 if (f + 9 * n) % 40 < 26 else 0), STANGE
            links = True
            if (f + 9 * n) % 40 < 26 and (f // 3) % 2:  # weißer Atem vor Kälte
                bild.setze(x - 5, 2, (190, 205, 250))
        elif f < t + 16:
            x, y = bogen((f - t) / 16, SITZ[n], STANGE, zx, zy, 2)
            links = True
            y = max(7, y)
        else:
            x, y, links = zx, zy, n != 1
            y = round(y)
            z = z[:7]
            if f > t + 26 and not (f < RUHE and f % 60 < 20):
                z[2] = z[2].replace("k", "r")
                z[2] = z[2].replace("wrw", "wdw")
        mal(bild, x, y, z, {**HF, "d": (200, 150, 190)}, links=not links)
    if f >= KUEK:                                       # das Küken klettert ihm auf den Kopf
        t = KUEK
        kx, ky = bogen((f - t) / 14, 66, 13, FX + 7.5, 6, 1) if f < t + 14 else (FX + 7.5, 6)
        z = list(KUEKEN)
        if f > RUHE:
            z[1] = "yyyo"
        mal(bild, kx, ky, z, HF, links=True)
    if RUHE <= f < RUHE + 24:
        herz(bild, 48, 3 - min(3, (f - RUHE) // 7))
    if f >= RUHE + 20:
        zzz(bild, f, 47, 4)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 236)
