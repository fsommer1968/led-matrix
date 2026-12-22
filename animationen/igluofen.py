"""Im Iglu klappert dem Pinguin der Schnabel, da schiebt ihm sein Freund einen Ofen hinein, es wird herrlich warm und rot, doch das Iglu tropft und tropft und wird immer niedriger, bis nur noch der Rand übrig ist. Und nun sitzen sie im warmen Schmelzwasser wie in der Badewanne, und die Robbe kommt dazu."""
import math

from basis import mischen
from szene import szene
from _beiwerk import ausruf, herz
from _buehne import draussen, huepft, weich
from _figurinen import pinguin, zittern
from _form import mal
from _gestalten import wurf
from _raffen import gerafft

NAME = "igluofen"
TITEL = "Ein Ofen im Iglu"
MODELL = "Opus 5.6"

NACHT, KALT, WARM = (8, 12, 52), (44, 104, 200), (176, 74, 50)
EIS, FUGE = (206, 230, 255), (140, 176, 240)
WASSER, WASSER_H = (50, 150, 235), (150, 220, 255)
CX, RX, RY = 30, 17, 13
ROBBE = [".sssss.", "sssssss", "sksssks", "ssnknss", "swwwwws", ".sssss.", "sssssss"]
RF = {"s": (150, 170, 222), "k": (20, 16, 44), "n": (220, 228, 250), "w": (220, 228, 250)}
SCHIEBT, DA, HEISS, TAUT, WANNE, SCHAUT, ROBBT, DRIN, ENDE = 22, 60, 74, 88, 164, 176, 184, 204, 254


def hinten(bild, f, leer):
    draussen(bild, leer, NACHT)
    for b in (bild, leer):
        for x, y in ((4, 3), (52, 2), (60, 6)):
            b.setze(x, y, (180, 190, 240))
    grenze = 11 * weich(f, TAUT, WANNE)                 # bis zu dieser Zeile ist das Iglu schon geschmolzen
    warm = round(weich(f, DA, HEISS + 6) * 6) / 6
    innen = mischen(KALT, WARM, warm)
    for y in range(1, 14):
        for x in range(CX - RX, CX + RX + 1):
            r = math.hypot((x - CX) / RX, (13.5 - y) / RY)
            if r <= 1.02 and y >= grenze:
                wand = r > 0.84
                if wand:
                    bild.setze(x, y, FUGE if (y % 4 == 0 or (x + (y // 4) * 3) % 6 == 0) and y > 1 else EIS)
                else:
                    bild.setze(x, y, innen)
            elif r <= 0.9 and grenze - y < 3 and f < WANNE:       # warme Luft über dem Rand
                bild.setze(x, y, mischen(NACHT, innen, 0.35))


def ofen(b, x, f, an):
    """Kleiner Ofen mit Rohr, 6 breit und 9 hoch."""
    x = round(x)
    b.rechteck(x - 3, 8, 6, 5, (86, 84, 130))
    b.rechteck(x - 3, 8, 6, 1, (150, 150, 200))
    b.rechteck(x - 2, 10, 4, 2, ((255, 170, 40) if (f // 5) % 2 else (255, 120, 30)) if an else (60, 40, 70))
    b.rechteck(x - 3, 13, 1, 1, (86, 84, 130))
    b.rechteck(x + 2, 13, 1, 1, (86, 84, 130))
    b.rechteck(x, 5, 2, 3, (110, 108, 160))


def extra(bild, f, leer):
    taut = TAUT <= f < WANNE
    # der frierende Pinguin
    ax = 20
    kalt = f < DA + 6
    froh = f >= DA + 10
    y = 13 - (huepft(f, 1, 10) if f > WANNE else 0)
    pinguin(bild, ax + (zittern(f) if kalt else 0), y, f, froh=froh and not taut)
    # der Freund schiebt den Ofen herein (die Tür ist rechts)
    ox = 78 - 52 * weich(f, 4, DA)
    if f < DA:
        for yy in range(6, 14):                         # offene Tür
            for xx in range(CX + RX - 5, CX + RX + 1):
                if math.hypot((xx - CX) / RX, (13.5 - yy) / RY) <= 1.02:
                    bild.setze(xx, yy, KALT)
    bx = ox + 8
    pinguin(bild, bx, 13 - (huepft(f + 5, 1, 10) if f > WANNE else 0), f, links=True, geht=f < DA, froh=froh and not taut, versatz=8)
    ofen(bild, ox, f, an=f >= DA - 4)
    if f > DA:                                          # Wärme
        for k in range(2):
            u = (f + 14 * k) % 28
            if u < 20:
                bild.setze(ox + (1 if (u // 5) % 2 else 0) + k, 4 - u // 6, (255, 190, 120) if f < WANNE else (220, 236, 255))
    # Tropfen fallen von der Decke
    if HEISS <= f < WANNE:
        grenze = 11 * weich(f, TAUT, WANNE)
        for k in range(5):
            tx = CX - 12 + 6 * k
            oben = max(grenze, 13.5 - 0.84 * RY * math.sqrt(max(0, 1 - ((tx - CX) / RX / 0.84) ** 2)))
            u = (f * 0.7 + 5 * k) % 14
            if oben + u < 13:
                bild.setze(tx, oben + u, WASSER_H)
    # das Schmelzwasser steigt
    pegel = 3 * weich(f, TAUT + 26, WANNE)
    if pegel >= 0.6:
        n = round(pegel)
        for x in range(CX - RX + 3, CX + RX - 2):
            for yy in range(14 - n, 14):
                if bild.hole(x, yy) not in ((86, 84, 130), (255, 170, 40), (255, 120, 30)) or yy > 11:
                    bild.setze(x, yy, WASSER_H if yy == 14 - n and (x + f // 6) % 5 < 2 else WASSER)
    if f >= WANNE:                                      # der Rand aus Eis bleibt stehen
        for x0 in (CX - RX, CX + RX - 2):
            bild.rechteck(x0, 11, 3, 3, EIS)
            bild.setze(x0 + 1, 12, FUGE)
    # die Robbe rutscht heran und platscht hinein
    if f >= ROBBT:
        if f < DRIN:
            p = (f - ROBBT) / (DRIN - ROBBT)
            x, y = wurf(max(0, p * 1.6 - 0.6), 56, 13, 43, 14, 4) if p > 0.375 else (70 - 14 * p / 0.375, 13)
        else:
            x, y = 43, 13 - (huepft(f + 3, 1, 10) if f > DRIN + 8 else 0)
        z = list(ROBBE)
        if f > DRIN and (f // 11) % 3 == 1:
            z[2] = "sssssss"
        mal(bild, x, y, z, RF)
        if f >= DRIN:
            bild.rechteck(39, 11, 6, 3, WASSER)
            bild.rechteck(39, 11, 6, 1, WASSER_H)
        u = f - DRIN + 2
        if 0 <= u < 12:                                 # Platsch
            for k in range(6):
                bild.setze(36 + 2 * k, 10 - (u * (3 - abs(k - 2.5)) * 0.5) + u * u * 0.12, WASSER_H)
    if f < DA - 20 and (f // 12) % 2:
        bild.setze(27, 5, (220, 236, 255))
    if WANNE - 6 <= f < SCHAUT + 6:
        ausruf(bild, 20, 1)
        ausruf(bild, 35, 1)
    if f > DRIN + 10:
        herz(bild, 50, 3 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 214)
