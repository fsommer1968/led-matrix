"""Der kleine Vulkan ist vor langer Zeit eingeschlafen und trägt eine Schneemütze, da wecken ihn die Raketen. Er will mitmachen, bläst erst nur ein Rauchwölkchen, dann rumpelt es, und heraus fliegen lauter bunte Sterne."""
import math

from szene import eff, schnarchen, szene
from _buehne import draussen, rakete, weich

NAME = "vulkanfest"
TITEL = "Das Vulkanfest"
MODELL = "Opus 5.6"

HIMMEL = (16, 22, 84)
BERG, BERG_H, BERG_D, SCHNEE, SCHNEE_S, GLUT, AUGE, WEISS, MUND, WANGE = (140, 92, 128), (176, 124, 160), (108, 66, 102), (245, 248, 255), (195, 208, 242), (255, 130, 30), (24, 14, 34), (255, 255, 255), (110, 20, 50), (235, 130, 150)
FARBEN = [(255, 80, 90), (255, 220, 60), (90, 220, 255), (255, 130, 220), (130, 245, 130)]
MX, SPITZE = 32, 4                                      # Mitte, Zeile des Kraters
WACHT, SCHAUT, PUFF, TRAURIG, RUMPELT, BRICHT, MUETZE, ENDE = 40, 52, 78, 92, 112, 134, 208, 248


def hinten(bild, f, leer):
    draussen(bild, leer, himmel=HIMMEL)
    for t, x, y, c in ((16, 9, 4, FARBEN[0]), (28, 55, 4, FARBEN[2]), (52, 10, 5, FARBEN[1]), (64, 54, 5, FARBEN[3])):
        rakete(bild, f, t, x, y, c, 4)


def halb(y):
    """Halbe Breite des Bergs in Zeile y."""
    return round(4 + (y - SPITZE) * 1.25)


def berg(bild, f, dx):
    for y in range(SPITZE, 14):
        h = halb(y)
        bild.rechteck(MX - h + dx, y, 2 * h + 1, 1, BERG)
        bild.rechteck(MX - h + dx, y, 2, 1, BERG_H)
        bild.rechteck(MX + h - 1 + dx, y, 2, 1, BERG_D)
    glueht = weich(f, RUMPELT, BRICHT) if f < BRICHT else 1 - weich(f, MUETZE - 16, MUETZE - 2)
    if f >= PUFF - 6:
        c = GLUT if glueht > 0.4 and (f // 4) % 3 else (255, 200, 60) if glueht > 0.4 else (70, 30, 60)
        bild.rechteck(MX - 3 + dx, SPITZE, 7, 1, c)


def schneemuetze(bild, f, dx):
    """Der Schnee auf dem Gipfel; beim Ausbruch fliegt er hoch und landet am Ende schief wieder oben."""
    y, x, schief = 0, 0, 0
    if PUFF - 6 <= f < PUFF + 16:                       # beim ersten Puff hüpft sie nur
        y = -round(3 * math.sin(math.pi * (f - PUFF + 6) / 22))
    elif f >= BRICHT:
        if f < BRICHT + 10:
            y = -round(1.2 * (f - BRICHT))
        elif f < MUETZE - 14:
            return
        elif f < MUETZE:
            y = -round(10 * (1 - (f - MUETZE + 14) / 14))
        x, schief = (1, 1) if f >= MUETZE - 14 else (0, 0)
    for k, h in enumerate((3, 5, 6)):
        yy = SPITZE - 2 + k + y
        bild.rechteck(MX - h + dx + x + (schief if k == 0 else 0), yy, 2 * h + 1, 1, SCHNEE)
    for q in (-5, -2, 1, 4):
        bild.setze(MX + q + dx + x, SPITZE + 1 + y, SCHNEE_S)


def gesicht(bild, f, dx):
    y = 8
    schlaeft = f < WACHT
    froh = f >= BRICHT
    for s in (-1, 1):
        ax = MX + dx + (-5 if s < 0 else 3)
        if schlaeft or froh and (f // 20) % 2:
            bild.rechteck(ax, y + 1, 3, 1, AUGE)
        elif RUMPELT <= f < BRICHT:                     # er kneift die Augen zu und drückt
            bild.setze(ax + (0 if s < 0 else 2), y, AUGE)
            bild.rechteck(ax, y + 1, 3, 1, AUGE)
        else:
            bild.rechteck(ax, y - 1, 3, 3, WEISS)
            blick = 0
            if SCHAUT <= f < PUFF - 6:
                blick = -1 if f < 66 else 1
            hoch = 0 if SCHAUT <= f < PUFF or froh else 1
            bild.rechteck(ax + (0 if blick < 0 else 1), y - 1 + hoch, 2, 2, AUGE)
        bild.setze(MX + dx + s * 7, y + 3, WANGE)
    if schlaeft:
        bild.rechteck(MX - 1 + dx, y + 4, 2, 1, MUND)
    elif TRAURIG <= f < RUMPELT:
        bild.rechteck(MX - 1 + dx, y + 3, 3, 1, MUND)
        bild.setze(MX - 2 + dx, y + 4, MUND)
        bild.setze(MX + 2 + dx, y + 4, MUND)
    elif RUMPELT <= f < BRICHT:
        bild.rechteck(MX - 2 + dx, y + 4, 5, 1, WEISS if (f // 2) % 2 else MUND)
    elif froh:
        bild.rechteck(MX - 2 + dx, y + 3, 5, 1, MUND)
        bild.rechteck(MX - 1 + dx, y + 4, 3, 1, (255, 90, 110))
    else:
        bild.rechteck(MX - 1 + dx, y + 3, 3, 1, MUND)


def sterne(bild, f):
    """Bunte Sterne steigen aus dem Krater und fallen zu beiden Seiten herunter."""
    if not BRICHT <= f < MUETZE - 10:
        return
    for k in range(10):
        u = f - BRICHT - 5 * k
        if u < 0:
            continue
        runde, v = divmod(u, 50)
        if BRICHT + 5 * k + 50 * runde > MUETZE - 48:   # keine neuen mehr kurz vor Schluss
            continue
        p = v / 40
        if p > 1:
            continue
        s = -1 if k % 2 else 1
        weit = 9 + (k * 7) % 20
        x = MX + s * weit * p
        y = SPITZE - 1 - 14 * p * (1 - p) * (0.7 + 0.1 * (k % 4)) + 9 * p * p
        c = FARBEN[k % 5]
        for ax, ay in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)):
            if y + ay < 14:
                bild.setze(round(x) + ax, round(y) + ay, c)
        bild.setze(round(x), round(y), WEISS)


def extra(bild, f, leer):
    dx = 0
    if RUMPELT <= f < BRICHT:
        dx = (0, 1, 0, -1)[(f // 2) % 4]
    berg(bild, f, dx)
    sterne(bild, f)
    schneemuetze(bild, f, dx)
    gesicht(bild, f, dx)
    if f < WACHT - 4:
        schnarchen(bild, f + 6, 42, 5, (180, 195, 255))
    u = f - PUFF
    if 0 <= u < 26:                                     # nur ein kleines Wölkchen
        y = SPITZE - 3 - u // 7
        x = MX + 9 + u // 5
        for a, b, w in ((0, 0, 4), (-1, 1, 6), (0, 2, 4)):
            bild.rechteck(x + a, y + b, w, 1, (170, 172, 200) if u < 16 else (110, 112, 150))


bilder = szene("kammer", [], [eff("ausruf", WACHT, 14, 45, 3), eff("herz", MUETZE + 4, 28, 48, 5)], ende=ENDE, hinten=hinten, extra=extra)
