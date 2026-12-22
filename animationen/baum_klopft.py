"""Das Kind sitzt traurig in der Stube ohne Christbaum, da klopft es an der Tür. Draußen steht eine kleine Tanne, hüpft herein, stellt sich in die leere Ecke und knipst ihre Lichter selbst an."""
import math

from szene import eff, gestalt, szene
from _buehne import weich

NAME = "baum_klopft"
TITEL = "Der Baum klopft an"
MODELL = "Opus 5.6"

WAND, DIELE, FUGE, TUER, RAHMEN, KLINKE = (70, 24, 34), (130, 66, 16), (76, 36, 6), (150, 80, 24), (200, 130, 50), (255, 210, 60)
NACHT, SCHNEE, WOLKE = (10, 24, 88), (235, 241, 255), (206, 218, 250)
TANNE, TANNE_H, STAMM, AUGE = (0, 135, 60), (30, 180, 90), (150, 84, 30), (12, 8, 16)
BUNT = ((255, 40, 60), (255, 210, 0), (80, 180, 255), (255, 90, 210), (255, 140, 0), (140, 240, 120))
KIND, KF = {"steht": gestalt("kind_rot", "steht")[0], "geht": gestalt("kind_rot", "geht", 1)[0], "jubelt": gestalt("kind_rot", "jubelt")[0]}, gestalt("kind_rot")[1]
TX, TB, ECKE = 48, 13, 30                               # linke Kante und Breite der Tür, Platz des Baums
KLOPFT, HOERT, GEHT, OEFFNET, HEREIN, STEHT, SCHUETTELT, LICHT, STERN, FROH, ENDE = 32, 40, 62, 80, 98, 134, 142, 156, 186, 194, 246
KUGELN = ((0, 5), (-2, 7), (2, 8), (-3, 10), (1, 11), (4, 11))


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, WAND)
        b.rechteck(0, 14, 64, 1, DIELE)
        b.rechteck(0, 15, 64, 1, FUGE)
        b.rechteck(TX - 1, 0, TB + 2, 14, RAHMEN)
        b.rechteck(TX, 1, TB, 13, TUER)
        b.setze(TX + 2, 8, KLINKE)


def tuer(bild, f):
    """Die Tür geht nach innen auf, dahinter liegt die Winternacht."""
    p = weich(f, OEFFNET, OEFFNET + 10) - weich(f, STEHT - 4, STEHT + 6)
    if p <= 0.02:
        bebt = KLOPFT <= f < KLOPFT + 22 and (f - KLOPFT) % 8 < 3
        if bebt:                                        # poch, poch, poch
            for k, y in enumerate((3, 6, 9)):
                bild.rechteck(TX - 4 - k % 2, y, 2, 1, KLINKE)
        return
    offen = round(TB * p)
    bild.rechteck(TX + TB - offen, 1, offen, 13, NACHT)
    bild.rechteck(TX + TB - offen, 12, offen, 2, SCHNEE)
    for k in range(3):
        y = (f * 0.2 + 4 * k) % 11
        if TX + 3 + 4 * k >= TX + TB - offen:
            bild.setze(TX + 3 + 4 * k, 1 + y, SCHNEE)


def baum(bild, f):
    if f < OEFFNET:
        return
    if f < HEREIN:
        x, y = TX + 6, 13
    elif f < STEHT:                                     # drei Hüpfer bis in die Ecke
        p = (f - HEREIN) / (STEHT - HEREIN)
        x, y = TX + 6 - (TX + 6 - ECKE) * p, 13 - round(2.6 * abs(math.sin(p * 3 * math.pi)))
    else:
        x, y = ECKE, 13
        if f >= FROH:
            y -= round(1.4 * abs(math.sin((f - FROH) * 0.27)))
    if SCHUETTELT <= f < SCHUETTELT + 10:
        x += (f % 2) * 2 - 1
    x = round(x)
    zeilen = ((0, 1), (1, 1), (2, 2), (3, 3), (4, 2), (5, 3), (6, 4), (7, 5), (8, 6))
    oben = y - 10
    for k, h in zeilen:
        for dx in range(-h, h + 1):
            px = x + dx
            if f < HEREIN and not (TX + TB - round(TB * weich(f, OEFFNET, OEFFNET + 10)) <= px < TX + TB):
                continue
            bild.setze(px, oben + k, TANNE_H if dx == -h else TANNE)
        if f < SCHUETTELT + 4 and k in (0, 3, 8) and f >= HEREIN:
            bild.rechteck(x - h, oben + k, 2 * h + 1 if k == 0 else 3, 1, SCHNEE)
    if f >= HEREIN or f >= OEFFNET + 8:
        bild.rechteck(x - 2, y - 1, 2, 2, STAMM)        # auf zwei Beinen
        bild.rechteck(x + 1, y - 1, 2, 2, STAMM)
        zu = f % 47 < 3 or f >= FROH and f % 30 < 14
        for ax in (x - 2, x + 1):
            if zu:
                bild.rechteck(ax, oben + 5, 2, 1, AUGE)
            else:
                bild.rechteck(ax, oben + 4, 2, 2, (255, 255, 255))
                bild.setze(ax + (0 if f < STEHT + 40 else 0), oben + 5, AUGE)
        bild.rechteck(x - 1, oben + 7, 3, 1, (200, 40, 50))
    if SCHUETTELT <= f < SCHUETTELT + 14:               # der Schnee stiebt herunter
        u = f - SCHUETTELT
        for k in range(8):
            s = -1 if k % 2 else 1
            bild.setze(x + s * (4 + 0.5 * u + k * 0.4), 4 + k + 0.03 * u * u, SCHNEE)
    if f >= LICHT:                                      # klick, klick, klick
        for k, (dx, dy) in enumerate(KUGELN):
            if f >= LICHT + 5 * k and (dx, dy) not in ((-2, 7), (2, 8)) or f >= LICHT + 5 * k and dy > 8:
                bild.setze(x + dx, oben + dy - 3, BUNT[(k + (f // 10 if f >= FROH else 0)) % 6])
        for k, (dx, dy) in enumerate(((-5, 7), (5, 7), (-6, 8), (6, 8), (0, 8), (-3, 8), (3, 8), (0, 1))):
            if f >= LICHT + 4 * k:
                bild.setze(x + dx, oben + dy, BUNT[(k + 2 + (f // 10 if f >= FROH else 0)) % 6])
    if f >= STERN:
        for a, b in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)):
            bild.setze(x + a, oben - 1 + b, (255, 225, 60))


def kind(bild, f):
    if f < GEHT:
        x, z = 14, KIND["steht"]
    elif f < OEFFNET + 4:
        x, z = 14 + 26 * weich(f, GEHT, OEFFNET), KIND["geht"] if (f // 3) % 2 else KIND["steht"]
    else:
        x, z = 40 - 26 * weich(f, HEREIN - 6, HEREIN + 14), KIND["steht"]
    laeuft = HEREIN - 6 <= f < HEREIN + 14
    froh = f >= LICHT
    hopp = round(2.2 * abs(math.sin((f - LICHT) * 0.27))) if froh else 0
    if froh and (f // 6) % 2:
        z = KIND["jubelt"]
    links = laeuft
    traurig = f < KLOPFT
    y = 6 - hopp
    if traurig:                                         # es denkt an einen Christbaum und weint
        if f >= 6:
            bild.setze(18, 6, WOLKE)
            bild.rechteck(20, 4, 2, 2, WOLKE)
        if f >= 10:
            bild.rechteck(23, 1, 13, 7, WOLKE)
            bild.rechteck(24, 0, 11, 9, WOLKE)
            for k in range(6):
                h = (0, 1, 1, 2, 3, 4)[k]
                bild.rechteck(29 - h, 1 + k, 2 * h + 1, 1, TANNE)
            bild.rechteck(29, 7, 1, 1, STAMM)
            for k, (dx, dy) in enumerate(((0, 2), (-1, 4), (2, 5), (-3, 6), (1, 6))):
                bild.setze(29 + dx, dy, BUNT[k])
        if (f // 4) % 6 < 3:
            bild.setze(17, 10 + (f // 4) % 6, (120, 210, 255))
    bild.figur(round(x) - 2, y, z, KF, spiegeln=links)


def extra(bild, f, leer):
    tuer(bild, f)
    baum(bild, f)
    kind(bild, f)


bilder = szene("kammer", [], [eff("frage", HOERT, 16, 22, 0), eff("ausruf", OEFFNET + 8, 12, 41, 0), eff("herz", FROH + 2, 26, 22, 3)], ende=ENDE, hinten=hinten, extra=extra)
