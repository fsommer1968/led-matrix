"""Die weiß geschminkte Maus tastet auf der Bühne eine unsichtbare Wand ab, der Kater lacht sie aus und spaziert los, da rennt er mit der Nase dagegen, denn die Wand ist wirklich da. Und um Mitternacht bleibt oben darauf das Konfetti liegen."""
import math

from szene import szene
from _beiwerk import herz
from _buehne import weich
from _form import mal
from _raffen import gerafft
from _requisiten import katerkopf
from _stell import zu

NAME = "pantomime"
TITEL = "Die unsichtbare Wand"
MODELL = "Opus 5.6"

HINTEN, BODEN, BODEN_D, VORHANG, VORHANG_D, LICHT = (36, 44, 110), (214, 142, 84), (140, 86, 54), (214, 34, 60), (140, 14, 50), (58, 70, 150)
# Maus mit Baskenmütze, weißem Gesicht und Ringelhemd
MAUS = ["...rrr..", ".aarrrr.", ".awwwww.", "..wkwwka"[:8], "..wwwww.", "..bwbwb.", "..wbwbw.", "..bbbbb.", "..k...k."]
MF = {"r": (230, 40, 70), "a": (255, 130, 165), "w": (255, 255, 255), "k": (24, 16, 40), "b": (50, 70, 170)}
KATER = ["oooooo..", "oooooooo", "oooooooo", "oooooooo", ".oo..oo."]
OF = {"o": (255, 140, 40), "w": (255, 245, 230)}
WAND = 32                                               # Spalte der unsichtbaren Wand
MX = 23                                                 # die Maus steht links davon
TASTET, LACHT, LOS, BUMM, SITZT, KONFETTI, ENDE = 14, 62, 92, 126, 140, 170, 254
BUNT = ((255, 80, 120), (255, 215, 60), (90, 200, 255), (120, 235, 130), (255, 150, 230))
HAENDE = (6, 9, 4, 8, 11, 5, 7, 10)                     # hier drücken die Hände gegen die Luft


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, HINTEN)
        b.rechteck(0, 14, 64, 1, BODEN)
        b.rechteck(0, 15, 64, 1, BODEN_D)
        for k in range(7):                              # Scheinwerfer
            b.rechteck(24 - 2 * k, 2 * k, 12 + 4 * k, 2, LICHT)
        for x in (0, 58):                               # roter Vorhang
            b.rechteck(x, 0, 6, 14, VORHANG)
            b.rechteck(x + 2, 0, 1, 14, VORHANG_D)
            b.rechteck(x + 5 - x // 58 * 5, 0, 1, 14, VORHANG_D)


def kater(bild, x, y, f, links=True, haltung="steht", platt=False, lacht=False):
    """Großer Kater von der Seite: Leib, Schwanz und ein Kopf, der zu uns schaut."""
    x, y = round(x), round(y)
    s = -1 if links else 1
    z = list(KATER)
    if haltung == "geht" and (f // 4) % 2:
        z[-1] = "..oooo.."
    if haltung == "sitzt":
        z = ["..oooo..", ".oooooo.", "oooooooo", "oooooooo"]
    mal(bild, x - 3 * s, y, z, OF)
    for k in range(4):                                  # Schwanz
        bild.setze(x - s * (8 + (1 if k > 1 and (f // 6) % 2 else 0)), y - 2 - k, OF["o"])
    kopf_y = y - 3 - (1 if lacht and (f // 4) % 2 else 0)
    katerkopf(bild, x + 2 * s + 0.5, kopf_y, blick=-1 if links else 1, zu_=platt or lacht and (f // 4) % 2 == 0, zunge=lacht)


def extra(bild, f, leer):
    # die Wand: nur wo etwas dagegenstößt, blitzt sie auf
    if BUMM <= f < BUMM + 8:
        for y in range(3, 14):
            if (y + f) % 3:
                bild.setze(WAND, y, (190, 230, 255))
    # die Maus tastet, zeigt, verbeugt sich
    froh = f >= KONFETTI + 30
    links = LACHT + 6 <= f < LACHT + 18
    z = list(MAUS)
    if zu(f, 46, 12) or froh and (f // 9) % 2:
        z[3] = "..wwwwwa"
    x = MX - 14 * (1 - weich(f, 0, 12)) if f < 12 else MX
    y = 13
    if f >= KONFETTI + 30:                              # sie lehnt lässig an der Wand
        x = MX + 3
    elif BUMM + 20 <= f < BUMM + 34:                    # verbeugt sich
        z = z[1:]
        z[0] = ".aarrrr."
    mal(bild, x, y, z, MF, links)
    if f >= TASTET:                                     # ihre Abdrücke bleiben mitten in der Luft zu sehen
        for n in range(min(8, (f - TASTET) // 7)):
            bild.rechteck(WAND, HAENDE[n], 1, 2, (120, 146, 232))
    if TASTET <= f < BUMM and not links:                # die Hände drücken gegen die Luft
        n = (f - TASTET) // 7
        for k in (0, 1):
            hy = HAENDE[(n + 3 * k) % 8]
            bild.rechteck(WAND - 2, hy, 2, 2, (255, 255, 255))
            for q in range(3):                          # der Arm dorthin
                bild.setze(MX + 4 + q, round(9 + (hy - 9) * (q + 1) / 3), (150, 176, 255))
            if (f - TASTET) % 7 < 3:                    # ein Fingerabdruck in der Luft
                bild.rechteck(WAND, hy, 1, 2, (150, 190, 255))
    elif f >= KONFETTI + 30:
        bild.rechteck(WAND - 2, 8, 2, 1, (150, 176, 255))
        bild.setze(WAND - 1, 8, (255, 255, 255))
    # der Kater
    if f < LOS:
        kx = 78 - 29 * weich(f, 34, 52)
        if f >= 34:
            kater(bild, kx, 13, f, haltung="geht" if f < 52 else "steht", lacht=f >= LACHT)
        if f >= LACHT:
            for k in range(2):                          # ha, ha
                bild.rechteck(40 - 3 * k, 3 + 2 * k - (f // 4) % 2, 2, 1, (255, 235, 140))
    elif f < BUMM:
        p = (f - LOS) / (BUMM - LOS)
        kater(bild, 49 - 11 * p, 13, f, haltung="geht")
    elif f < SITZT:                                     # platt gedrückt, dann rutscht er herunter
        u = f - BUMM
        kater(bild, 38 + (4 * weich(u, 4, 14)), 13, 0, haltung="steht" if u < 6 else "sitzt", platt=True)
        for k in range(6):
            w = k * math.pi / 3 + 0.2
            r = 2 + u * 0.4
            bild.setze(WAND + r * math.cos(w), 7 + r * math.sin(w), (255, 235, 110))
    else:
        kater(bild, 43, 13, f if f > KONFETTI + 20 else 0, haltung="sitzt", platt=f < SITZT + 14)
        if f < KONFETTI + 6:                            # Sternchen kreisen um seinen Kopf
            for k in range(3):
                w = f * 0.25 + k * 2.1
                bild.setze(41 + 5 * math.cos(w), 3 + 1.4 * math.sin(w), (255, 230, 90))
    # Konfetti fällt, und auf der Wand bleibt es liegen
    if f >= KONFETTI - 4:
        for k in range(14):
            x0 = 8 + (k * 19) % 48
            u = (f - KONFETTI + 4 + 5 * k) * 0.45
            y0 = u % 17 - 2
            if (20 <= x0 <= 31 or 36 <= x0 <= 54) and y0 > 4:   # Gesichter und Leiber bleiben frei
                continue
            if abs(x0 - WAND) > 3 and y0 < 14 and u - 2 >= 0 and (f - KONFETTI + 4) * 0.45 > y0:
                bild.setze(x0, y0, BUNT[k % 5])
        n = min(9, max(0, (f - KONFETTI - 6) // 4))
        for k in range(n):                              # ein bunter Streifen mitten in der Luft
            bild.setze(WAND + (0, -1, 1, 0, 1, -1, 0, 2, -2)[k], (2, 2, 2, 1, 1, 1, 0, 2, 2)[k], BUNT[k % 5])
        for k in range(2):                              # dieses hier landet gerade darauf
            u = (f + 9 * k) % 18
            if u < 5:
                bild.setze(WAND, u // 2 - 1, BUNT[(f // 18 + k) % 5])
    if f >= KONFETTI + 40:
        herz(bild, 14, 3 - (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 220)
