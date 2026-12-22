"""Eine goldene Kutsche mit einem Schimmel fährt durch die Silvesternacht, da schlägt die Turmuhr zwölf, und es macht puff. Im Schnee liegt nur noch ein Kürbis, und das Mäuschen, das eben noch ein Schimmel war, zuckt mit den Achseln und rollt ihn nach Hause."""
import math

from szene import blume, eff, gestalt, szene
from _pfad import pfad

NAME = "kuerbiskutsche"
TITEL = "Die Kürbiskutsche"
MODELL = "Opus 5.6"

HIMMEL, STERN, SCHNEE, SCHATTEN = (5, 7, 38), (150, 150, 190), (235, 241, 255), (118, 134, 192)
GOLD, HELL, DUNKEL, FENSTER, ROT = (255, 176, 0), (255, 236, 130), (170, 84, 0), (90, 190, 255), (220, 20, 50)
MAUER, ZIFFER, UHR, KANTE = (74, 74, 112), (20, 20, 40), (255, 240, 190), (235, 241, 255)
ORANGE, RIPPE, STIEL = (255, 104, 0), (176, 44, 0), (40, 200, 60)
GRAU, ROSA, BAUCH, AUGE = (150, 152, 175), (255, 110, 150), (225, 225, 238), (10, 10, 20)
FAHRT, STEHT, ZWOELF, PUFF, WEG, ZUCKT, ROLLT, ENDE = 4, 60, 80, 104, 122, 146, 178, 240
KUTSCHE = [".....h.h.h.....", ".....ghghg.....", "...ggggggggg...", "..gdggdddggdg..", ".gdggdfffdggdg.", ".gdggdfffdggdg.", ".gdggdfffdggdg.", ".gdggdddddggdg.", "..gdggdrdggdg..", "...ggggggggg..."]
KFARBE = {"g": GOLD, "h": HELL, "d": DUNKEL, "f": FENSTER, "r": ROT}
SF, SCHIMMEL = gestalt("schimmel")[1], [gestalt("schimmel", "geht", k)[0] for k in range(4)]
STAND = gestalt("schimmel", "geht", 1)[0]
MF = {"g": GRAU, "o": ROSA, "b": BAUCH, "k": AUGE}
VORN = ["..oo...oo..", "..ogggggo..", "...gkgkg...", "...ggogg...", "....ggg....", "...gbbbg...", "..ogbbbgo..", "....o.o...."]
ACHSEL = ["..oo...oo..", "..ogggggo..", "...gkgkg...", "o..ggogg..o", "gg.ggggg.gg", ".gggbbbggg.", "...gbbbg...", "....o.o...."]
SCHIEBT = (["...oo...", ".ggggoo.", "okggggg.", "oogggggo", "..ggggg.", "..o..o.."], ["...oo...", ".ggggoo.", "okggggg.", "oogggggo", "..ggggg.", "...oo..."])
KX = 11                                                 # linke Kante der stehenden Kutsche
TX = 56                                                 # Mitte des Turms


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 13, HIMMEL)
        for x, y in ((4, 2), (25, 1)):
            b.setze(x, y, STERN)
        b.rechteck(0, 13, 64, 1, SCHNEE)
        b.rechteck(0, 14, 64, 2, SCHATTEN)
        b.rechteck(TX - 5, 1, 11, 13, MAUER)            # der Turm mit der großen Uhr
        b.rechteck(TX - 6, 0, 13, 1, KANTE)
        schlag = b is bild and ZWOELF <= f < PUFF and (f - ZWOELF) % 8 < 4      # die Glocke schlägt, die Uhr blinkt
        b.kreis(TX, 6, 4, (255, 200, 40) if schlag else UHR)
        if schlag:
            for dx in (-7, 7):
                b.rechteck(TX + dx, 5, 1, 3, GOLD)
            b.rechteck(TX - 9, 4, 1, 5, GOLD)
        zeiger(b, f if b is bild else 0)


def zeiger(b, f):
    p = min(1, max(0, (f - 4) / (ZWOELF - 4)))
    w = math.radians(-100 + 100 * p)
    b.linie(TX, 6, TX, 4, ROT if f >= ZWOELF else ZIFFER)
    b.linie(TX, 6, round(TX + 3.2 * math.sin(w)), round(6 - 3.4 * math.cos(w)), ROT if f >= ZWOELF else ZIFFER)


def kutsche(bild, f):
    x = round(pfad(f, [(FAHRT, -34, 0), (STEHT, KX, 0)])[0])
    faehrt = f < STEHT
    hopp = (f // 4) % 2 if faehrt else 0
    bild.linie(x + 14, 10, x + 20, 10, DUNKEL)          # die Deichsel
    pferd = SCHIMMEL[(f // 3) % 4] if faehrt else STAND
    bild.figur(x + 18, 4 - (1 if faehrt and (f // 6) % 2 else 0), pferd, SF)
    bild.figur(x, 1 - hopp, KUTSCHE, KFARBE)
    for rx in (3, 11):                                  # zwei Räder, die Speichen drehen sich mit
        bild.kreis(x + rx, 11, 1.6, (40, 22, 0))
        for dx, dy in ((-1, -2), (0, -2), (1, -2), (2, -1), (2, 0), (2, 1), (1, 2), (0, 2), (-1, 2), (-2, 1), (-2, 0), (-2, -1)):
            bild.setze(x + rx + dx, 11 + dy, HELL)
        quer = (x // 2) % 2
        for s in (1, -1):
            bild.setze(x + rx + s * quer, 11 + s * (1 - quer), GOLD)
        bild.setze(x + rx, 11, ROT)


def kuerbis(bild, x, dreht):
    """Ein Kürbis, Mitte bei (x, 8.5), um dreht gekippt."""
    y = 8.5
    c, s = math.cos(dreht), math.sin(dreht)
    for k in (5, 6):                                    # der Stiel
        bild.setze(x + k * s, y - k * c, STIEL)
    if abs(math.sin(dreht)) < 0.7:
        bild.setze(x + 6 * s + 1, y - 6 * c, STIEL)
    for yy in range(3, 14):
        for xx in range(round(x) - 7, round(x) + 8):
            u, v = (xx - x) * c + (yy - y) * s, -(xx - x) * s + (yy - y) * c
            if (u / 5.8) ** 2 + (v / 4.9) ** 2 <= 1:
                breit = math.sqrt(max(0.05, 1 - (v / 4.9) ** 2))
                q = abs(u) / (5.8 * breit)
                bild.setze(xx, yy, RIPPE if 0.36 < q < 0.56 else ORANGE)


def wolke(bild, f):
    u = f - PUFF
    if not 0 <= u < WEG - PUFF:
        return
    for k, (x, y, r) in enumerate(((15, 8, 5), (22, 5, 5), (24, 10, 4), (31, 8, 5), (38, 5, 4), (38, 10, 4), (10, 11, 3), (43, 9, 3))):
        g = r * min(1, 0.4 + u * 0.2) * (1 if u < 8 else max(0, 1 - (u - 8) / 9))
        if g > 0.6:
            bild.kreis(x, y - max(0, u - 8) * 0.25, g, ((255, 255, 255), (205, 210, 240), (255, 214, 235))[k % 3])
    for k in range(10):
        w = k * 0.63 + 0.3
        bild.setze(26 + (8 + u * 1.3) * math.cos(w) * 1.3, 7 + (4 + u * 0.5) * math.sin(w), HELL)


def extra(bild, f, leer):
    if f < PUFF + 5:
        kutsche(bild, f)
    else:
        for t, x, y, farbe in ((WEG + 4, 7, 4, (255, 40, 90)), (WEG + 14, 45, 5, (60, 200, 255)), (WEG + 34, 6, 5, (60, 255, 90)), (WEG + 60, 45, 5, (255, 200, 0)), (WEG + 78, 31, 5, (255, 40, 160))):
            blume(bild, f, t, x, y, farbe, 4)
        weit = max(0, f - ROLLT) * 0.62
        x = 19 - weit
        kuerbis(bild, x, -weit / 5.2)
        if f < ROLLT - 8:                               # das Mäuschen: schaut, zuckt mit den Achseln
            zuckt = ZUCKT <= f < ZUCKT + 8 or ZUCKT + 13 <= f < ZUCKT + 20
            form = ACHSEL if zuckt else VORN
            bild.figur(30, 14 - len(form), form, MF)
        else:                                           # und schiebt den Kürbis nach Hause
            mx = 32 - 7 * min(1, (f - ROLLT + 8) / 8) - weit
            bild.figur(round(mx), 14 - 6, SCHIEBT[(f // 3) % 2], MF)
    wolke(bild, f)


bilder = szene("kammer", [], [eff("frage", WEG + 4, 18, 35, 0)], ende=ENDE, hinten=hinten, extra=extra)
