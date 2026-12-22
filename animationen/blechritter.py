"""Ein großer Ritter aus Blech stapft scheppernd durch den Schnee, und die Hasen verstecken sich zitternd hinter dem Hügel, da rutscht er auf dem Eis aus, fällt in lauter Einzelteile, und mittendrin steht eine winzige frierende Maus. Die Hasen legen ihr einen Schal um, und auf dem Blech rodeln alle zusammen."""
import math

from szene import szene
from _beiwerk import ausruf, frage, herz
from _buehne import huepft, weich
from _figurinen import bogen, hase, zittern
from _form import mal
from _gestalten import maus
from _raffen import gerafft
from _werkbank import gedreht

NAME = "blechritter"
TITEL = "Der furchtbare Ritter"
MODELL = "Opus 5.6"

HIMMEL, SCHNEE, SCHATTEN, EIS = (36, 66, 150), (226, 234, 250), (120, 136, 192), (110, 190, 255)
HELM = [".rrr..", "..rr..", ".gggg.", "gwgggg", "gkkkkk", "gggdgd", ".dddd."]
RUMPF = ["gwrrgg", "grrrrg", "gwrrgd", ".dyyd."]
BEIN = ["gg", "gd", "ggg"]
ARM = ["gw", "gg", "dd"]
SCHILD = ["bbybb", "bbybb", "yyyyy", "bbybb", ".byb.", "..b.."]
BF = {"g": (186, 200, 232), "d": (100, 112, 176), "k": (14, 12, 40), "r": (240, 50, 70), "w": (255, 255, 255), "b": (60, 130, 255), "y": (255, 215, 70)}
GX = 27                                                 # hier rutscht er aus
STAPFT, RUTSCHT, KRACH, STILL, KOMMEN, SCHAL, HOLT, RODELT, ENDE = 6, 84, 96, 112, 136, 156, 180, 196, 254
# wohin die Teile fallen: Helm, Rumpf, Beine, Arme
TEILE = ((40, 13, "helm"), (17, 13, "schild"), (10, 13, "bein"), (34, 13, "bein"), (4, 13, "rumpf"), (47, 13, "arm"))


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, HIMMEL)
        b.rechteck(0, 14, 64, 1, SCHNEE)
        b.rechteck(0, 15, 64, 1, SCHATTEN)
        b.rechteck(21, 14, 13, 1, EIS)                  # die Eisplatte
        for x, y in ((5, 2), (19, 1), (38, 3), (59, 1)):
            b.setze(x, y, (190, 205, 250))


def huegel(b):
    for k, br in enumerate((17, 15, 13, 9)):
        b.rechteck(55 - br // 2, 13 - k, br, 1, SCHNEE)
    b.rechteck(44, 14, 20, 1, SCHNEE)                   # was unter dem Boden wäre, verschwindet
    b.rechteck(44, 15, 20, 1, SCHATTEN)


def ritter(b, x, y, f, geht):
    """Der ganze Ritter, 8 breit und 13 hoch (Füße auf y)."""
    x, y = round(x), round(y)
    s = (f // 6) % 2 if geht else 0
    for k, dx in enumerate((-2, 1)):
        hoch = 1 if geht and k == s else 0
        mal(b, x + dx + 1, y - hoch, BEIN, BF)
    mal(b, x + 0.5, y - 2, RUMPF, BF)
    mal(b, x - 3.5, y - 2 + (1 if geht and s else 0), ARM, BF)
    mal(b, x + 0.5, y - 6 + (1 if geht and (f // 3) % 4 == 0 else 0), HELM, BF)
    mal(b, x + 5.5, y - 1 + (1 if geht and not s else 0), SCHILD, BF)     # der Schild vor dem Arm


def extra(bild, f, leer):
    # die Hasen
    if f < KOMMEN:
        for k, x in enumerate((52, 59)):
            y = 12 if f < 24 else 12 + 4 * weich(f, 24, 32)
            if STILL + 8 < f:
                y = 16 - 4 * weich(f, STILL + 8, STILL + 16)
            hase(bild, x + (zittern(f + k) if 30 < f < STILL else 0), y - (huepft(f + 5 * k, 1, 8) if f < 22 else 0), f, links=True, versatz=9 * k)
        huegel(bild)
        if 20 < f < 36:
            ausruf(bild, 46, 1)
        if STILL + 12 < f < KOMMEN:
            frage(bild, 45, 2)
    else:
        huegel(bild)
    # der Ritter stapft heran
    if f < RUTSCHT:
        x = -8 + (GX + 8) * min(1, (f - STAPFT) / (RUTSCHT - STAPFT)) if f > STAPFT else -8
        ritter(bild, x, 13, f, True)
        if (f // 6) % 2:                                # es scheppert
            for dx, dy in ((7, 3), (8, 2), (7, 7), (8, 8)):
                bild.setze(x + dx, dy, (255, 225, 110))
        return
    if f < KRACH:                                       # er rudert auf dem Eis
        p = (f - RUTSCHT) / (KRACH - RUTSCHT)
        ritter(bild, GX + (2 if (f // 2) % 2 else -2), 13 - (1 if (f // 2) % 2 else 0), f, True)
        ausruf(bild, GX + 9, 0)
        return
    # die Teile fliegen auseinander und liegen dann herum
    p = min(1, (f - KRACH) / (STILL - KRACH))
    rodeln = f >= RODELT
    for k, (x1, y1, art) in enumerate(TEILE):
        if art == "schild" and f >= HOLT:               # der Schild wird der Schlitten
            continue
        z = {"helm": HELM[1:], "rumpf": RUMPF, "bein": BEIN, "arm": ARM, "schild": SCHILD}[art]
        hoch = len(z)
        x, y = bogen(p, GX, 9, x1, y1, 5 + k % 3)
        if art == "helm" and f >= HOLT:                 # ein Hase setzt sich den Helm auf
            continue
        if p < 1:
            gedreht(bild, x, y - hoch / 2, z, BF, p * (6.28 if k % 2 else -6.28))
        else:
            quer = ["".join(r[q] if q < len(r) else "." for r in reversed(z)) for q in range(max(map(len, z)))] if art in ("bein", "arm") else z
            mal(bild, x1, y1, quer, BF)
    # mittendrin die winzige Maus
    if not rodeln:
        friert = f < SCHAL + 6
        maus(bild, GX + (zittern(f) if friert else 0), 13 - (huepft(f, 1, 8) if f > SCHAL + 8 else 0), f, schal=(240, 60, 80) if f >= SCHAL else None)
        if STILL < f < SCHAL and (f // 6) % 2:
            for dx in (-5, 5):
                bild.setze(GX + dx, 9, (170, 220, 255))
                bild.setze(GX + dx, 11, (170, 220, 255))
        if f < STILL:
            for k in range(6):
                u = f - KRACH
                bild.setze(GX + (k - 2.5) * (1 + u * 0.4), 11 - u * 0.5 + (k % 3), (255, 240, 170))
    # die Hasen kommen herüber
    if KOMMEN <= f < RODELT:
        for k, (von, nach) in enumerate(((52, 34), (59, 42))):
            q = weich(f, KOMMEN + 5 * k, SCHAL - 2 + 4 * k)
            x = von + (nach - von) * q
            if k == 1 and f >= HOLT:
                x = 42 - 1 * weich(f, HOLT, HOLT + 8)
            hase(bild, x, 13 - (huepft(f, 2, 7) if 0 < q < 1 else 0), f, links=True, froh=f > SCHAL)
            if k == 0 and f < SCHAL:                    # er bringt den roten Schal
                bild.rechteck(round(x) - 5, 10, 3, 1, (240, 60, 80))
                bild.setze(round(x) - 5, 11, (240, 60, 80))
            if k == 1 and f >= HOLT:
                mal(bild, x + 0.5, 13 - 4, HELM[1:5], BF)
        if SCHAL + 4 < f < HOLT + 6:
            herz(bild, 30, 2 + (f // 10) % 2)
        if f >= HOLT:                                   # der Schild liegt bereit
            bild.rechteck(12, 13, 11, 1, BF["b"])
            bild.setze(23, 12, BF["y"])
            bild.setze(11, 12, BF["y"])
    if rodeln:                                          # auf dem Blech fahren alle hin und her
        u = f - RODELT
        x = 30 - 12 * math.sin(u * 0.085)
        links = math.cos(u * 0.085) > 0
        s = -1 if links else 1
        for q in range(23):
            bild.setze(round(x) - 11 + q, 13, BF["y"] if q % 11 == 0 else BF["b"])
        bild.setze(round(x) + (-12 if links else 12), 12, BF["b"])
        bild.setze(round(x) + (-12 if links else 12), 11, BF["y"])
        maus(bild, x + 8 * s, 12, f, links=links, schal=(240, 60, 80))
        hase(bild, x + 1 * s, 12, f, links=links, froh=True)
        hase(bild, x - 7 * s, 12, f + 6, links=links, froh=False)
        mal(bild, x - 7 * s + 0.5, 8, HELM[1:5], BF, links=links)
        for k in range(3):
            if (f + k) % 3:
                bild.setze(x - s * (13 + 2 * k), 12 - (f + k) % 2, (255, 255, 255))
        herz(bild, round(x + 2), 1 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
