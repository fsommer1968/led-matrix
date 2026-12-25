"""Der Bär schläft in seiner Höhle, und draußen schneit es. Draußen blühen die Blumen, und er schläft, die Sonne scheint, und er schläft, die Blätter werden bunt und fallen, und er schläft immer noch. Da wacht er endlich auf, geht hinaus und steht mitten im Schnee, denn es ist schon wieder Winter, und er legt sich wieder hin."""
from szene import szene
from _beiwerk import ausruf
from _buehne import scheibe
from _form import mal
from _fundgrube import baerliegt
from _krimskrams import baersitzt, wegpunkt
from _raffen import gerafft
from _stell import mischen
from _wunderkammer import schaubaer
from _zettelkasten import schlafz

NAME = "noch_immer_winter"
TITEL = "Schon wieder Winter?"
MODELL = "Opus 5.6"

FELS, FELS_D, HOEHLE = (112, 104, 150), (82, 74, 120), (44, 36, 74)
#          Beginn, Himmel, Boden, Krone, Farbe der Früchte oder Blüten
ZEITEN = ((0, (96, 124, 190), (240, 244, 255), None),
          (44, (120, 200, 255), (96, 206, 100), (255, 150, 200)),
          (80, (90, 180, 255), (60, 180, 80), (24, 150, 70)),
          (116, (150, 170, 220), (190, 160, 80), (240, 130, 40)),
          (154, (96, 124, 190), (240, 244, 255), None))
WACH, HINAUS, STEHT, HEIM, LIEGT, ENDE = 172, 184, 206, 228, 250, 274
STAMM = (110, 70, 80)
FLOCKEN = ((33, 0), (39, 7), (43, 3), (55, 9), (59, 5), (62, 11))


def draussen(b, f):
    k = max(i for i, z in enumerate(ZEITEN) if f >= z[0])
    t0, himmel, boden, krone = ZEITEN[k]
    p = round(min(1, (f - t0) / 8) * 4) / 4 if k else 1     # sanfter Übergang in vier Stufen
    if p < 1:
        himmel, boden = mischen(ZEITEN[k - 1][1], himmel, p), mischen(ZEITEN[k - 1][2], boden, p)
    b.rechteck(26, 0, 38, 13, himmel)
    b.rechteck(26, 13, 38, 1, boden)
    b.rechteck(26, 14, 38, 2, mischen(boden, (60, 70, 130), 0.3))
    # der Baum
    mal(b, 48.5, 13, ["g..g..g", ".g.g.g.", "..ggg..", "...g...", "...g...", "...g...", "...g..."], {"g": STAMM})
    if p < 0.5:                                         # erst wenn der Himmel gewechselt hat, wechselt der Baum
        krone, k = ZEITEN[k - 1][3], k - 1
    if krone:
        for dx, dy, r in ((-3, 5, 2.3), (3, 5, 2.3), (0, 4, 3.0)):
            scheibe(b, 48 + dx, dy, r, krone)
        hell = mischen(krone, (255, 255, 255), 0.5)
        for dx, dy in ((-3, 4), (1, 3), (3, 6), (-1, 6)):
            b.setze(48 + dx, dy, hell if k != 2 else (240, 60, 70))
    if k in (0, 4):                                     # Schnee auf den Ästen und in der Luft
        for dx in (-3, 0, 3):
            b.setze(48 + dx, 6, (244, 247, 255))
        for x, versatz in FLOCKEN:
            b.setze(x - (f // 9 + versatz) % 3, (f * 0.26 + versatz) % 13, (250, 252, 255))
    elif k == 1:                                        # Blumen
        for x, c in ((36, (255, 90, 120)), (42, (255, 214, 60)), (56, (255, 120, 220)), (61, (255, 90, 120))):
            b.rechteck(x - 1, 11, 3, 1, c)
            b.setze(x, 10, c)
            b.setze(x, 11, (255, 250, 200))
            b.setze(x, 12, (30, 140, 60))
    elif k == 2:                                        # die Sonne
        scheibe(b, 59, 3, 2.3, (255, 226, 70))
        for dx, dy in ((-4, 0), (0, 4), (-3, 3), (3, 3), (-3, -3), (4, 0)):
            b.setze(59 + dx, 3 + dy, (255, 190, 50))
    elif k == 3:                                        # bunte Blätter fallen
        for x, versatz in ((40, 0), (45, 5), (53, 9), (57, 3)):
            y = 5 + (f * 0.22 + versatz) % 8
            b.rechteck(round(x + (1 if int(y) % 2 else 0)), int(y), 2, 1, (240, 90, 40) if versatz % 2 else (255, 190, 50))


def extra(bild, f, leer):
    for b in (bild, leer):
        draussen(b, f if b is bild else 0)
        for x in range(33):                             # der Felsen mit der Höhle darin
            oben = 0 if x < 25 else (x - 25) // 2
            b.rechteck(x, oben, 1, 14 - oben, FELS)
            b.rechteck(x, oben, 1, 1, (240, 244, 255) if b is leer or f < 44 or f >= 158 else FELS)
        for x in range(4, 33):
            hoch = min(9, 5 + (x - 4)) if x < 10 else 9
            b.rechteck(x, 14 - hoch, 1, hoch, HOEHLE)
        b.rechteck(0, 14, 33, 1, FELS_D)
        b.rechteck(0, 15, 33, 1, FELS_D)
    # der Bär
    if f < WACH or f >= LIEGT:
        baerliegt(bild, 14, 13, f)
        if WACH - 8 > f or f >= LIEGT + 4:
            schlafz(bild, f, 21, 7)
    elif f < WACH + 5 or LIEGT - 6 <= f:                # er setzt sich auf
        baersitzt(bild, 15, 13, f, zu_=f % 4 < 2)
    elif f < HINAUS:                                    # er reckt sich
        schaubaer(bild, 15, 13 - (1 if f % 6 < 3 else 0), f, staunt=f < HINAUS - 4)
    else:
        x = wegpunkt(f, ((HINAUS, 15), (STEHT, 38), (HEIM, 38), (LIEGT - 6, 15)))
        geht = HINAUS <= f < STEHT or f >= HEIM
        friert = (f // 2) % 2 if STEHT + 10 <= f < HEIM - 2 else 0
        schaubaer(bild, x + friert, 13 - ((f // 4) % 2 if geht else 0), f, blick=1 if f < STEHT else -1 if f >= HEIM else 0, staunt=STEHT <= f < STEHT + 12)
        if STEHT + 2 <= f < HEIM - 6:
            ausruf(bild, 38, 0)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 214)
