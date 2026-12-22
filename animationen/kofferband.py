"""Am Gepäckband wartet der Weihnachtsmann auf seinen Sack, vorbei fahren ein Koffer, ein Kaktus und ein schlafender Pinguin, er nickt im Stehen ein, und genau da fährt der Sack an ihm vorüber. Er rennt hinterher, verschwindet durch den Vorhang und kommt auf der anderen Seite vergnügt auf dem Sack sitzend wieder herein."""
from szene import szene
from _beiwerk import ausruf, herz, tropfen
from _figurinen import PINGU, PINGUF
from _form import mal
from _raffen import gerafft
from _requisiten import SANTA, SANTAF, santa
from _stell import zimmer, zu
from _truhe import Ausschnitt
from _zutaten import zett

NAME = "kofferband"
TITEL = "Der Sack auf dem Gepäckband"
MODELL = "Opus 5.6"

WAND = (58, 44, 120)
L0, L1, R0, R1 = 0, 7, 39, 46                           # linker und rechter Vorhang
TEMPO = 0.72
LOS = (2, 36, 72, 108)                                  # Koffer, Kaktus, Pinguin, Sack
NICKT, WACH, RENNT, WEG, KOMMT, ENDE = 100, 164, 174, 186, 188, 254
SX = 53
SACK = ["..gg.bbb..", "..grgbwb..", ".yyyyyyyy.", "..ssssss..", ".ssssssss.", "ssssssssss", "sssssdssss", ".sssddsss."]
SACKF = {"s": (214, 136, 72), "y": (255, 215, 80), "d": (160, 92, 48), "g": (90, 220, 110), "r": (255, 70, 90), "b": (80, 160, 255), "w": (255, 255, 255)}
SITZT = ["..rrww..", ".rrrrrw.", ".wwwwww.", ".hhkhkh.", ".hhhhnn.", ".wwwwww.", "rrwwwwrr"]


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, (150, 160, 200), (90, 98, 146))
    for b in (bild, leer):
        b.rechteck(4, 12, 39, 1, (60, 66, 104))         # das Band
        b.rechteck(4, 13, 39, 1, (232, 184, 70))
    for x in range(0, 48, 8):
        px = (x + round(f * TEMPO)) % 48
        if 7 < px < 39:
            bild.rechteck(px, 12, 2, 1, (130, 140, 190))


def koffer(b, x):
    b.rechteck(x - 5, 5, 11, 7, (60, 150, 255))
    b.rechteck(x - 5, 8, 11, 1, (190, 225, 255))
    b.rechteck(x - 1, 8, 3, 2, (255, 215, 80))
    b.rechteck(x - 2, 3, 5, 1, (190, 225, 255))
    b.rechteck(x - 2, 4, 1, 1, (190, 225, 255))
    b.rechteck(x + 2, 4, 1, 1, (190, 225, 255))


def kaktus(b, x):
    g, h = (40, 190, 90), (170, 255, 170)
    b.rechteck(x - 1, 1, 3, 8, g)
    b.rechteck(x - 4, 3, 1, 3, g)
    b.rechteck(x - 4, 5, 3, 1, g)
    b.rechteck(x + 4, 2, 1, 3, g)
    b.rechteck(x + 2, 4, 3, 1, g)
    for dx, y in ((0, 2), (0, 5), (1, 7)):
        b.setze(x + dx, y, h)
    b.setze(x, 0, (255, 110, 190))
    b.rechteck(x - 3, 9, 7, 1, (255, 150, 90))
    b.rechteck(x - 2, 10, 5, 2, (226, 100, 60))


def sack(b, x, platt=0):
    z = SACK if not platt else SACK[3:]
    mal(b, x, 11, z, SACKF)


def vorhang(b, x0, x1, f, weht):
    """Kasten mit Gummistreifen davor."""
    b.rechteck(x0, 0, x1 - x0 + 1, 14, (190, 200, 235))
    for x in range(x0 + 1, x1):
        n = x - x0
        w = 1 if weht and (f // 3 + n) % 3 == 0 else 0
        b.rechteck(x, 2, 1, 10 - w, (40, 44, 88) if n % 3 == 0 else (84, 92, 150))


def extra(bild, f, leer):
    band = Ausschnitt(bild, L0 + 2, 0, R1 - 2, 11)
    orte = [-7 + (f - t) * TEMPO for t in LOS]
    if f >= LOS[0]:
        koffer(band, round(orte[0]))
    if f >= LOS[1]:
        kaktus(band, round(orte[1]))
    if f >= LOS[2]:
        z = list(PINGU)
        z[2] = ".kwwwoo"
        mal(band, orte[2], 11, z, {**PINGUF, "k": (70, 96, 200)})
        if 12 < orte[2] < 34:
            zett(bild, f, round(orte[2]) + 4, 2)
    if f >= LOS[3] and orte[3] < 60:
        sack(band, orte[3])
    rx = -9 + 33 * (f - KOMMT) / (40)
    if f >= KOMMT:                                      # von links fährt er auf dem Sack wieder herein
        rx = round(min(rx, 24))
        w = (f // 8) % 2
        sack(band, rx + 1, 1)
        z = list(SITZT)
        if zu(f, 30, 10) or (f // 10) % 3 == 2:
            z[3] = ".hhhhhh."
        mal(band, rx, 6, z, SANTAF)
        for dx in (-3, 1):
            band.rechteck(rx + dx, 7, 2, 2, SANTAF["r"])
            band.rechteck(rx + dx + (w if dx > 0 else 0), 9, 2, 1, SANTAF["k"])
        if w:
            band.rechteck(rx + 4, 3, 1, 3, SANTAF["r"])
            band.setze(rx + 4, 2, SANTAF["h"])
    for x0, x1, dinge in ((L0, L1, 4), (R0, R1, 43)):
        vorhang(bild, x0, x1, f, any(abs(o - dinge) < 9 for o in orte) or f >= KOMMT and abs(rx - dinge) < 9)
    # der Weihnachtsmann wartet
    if f < RENNT:
        schlaeft = NICKT <= f < WACH
        if schlaeft:
            schlafend(bild, 1 if (f // 14) % 2 else 0)
        else:
            santa(bild, SX, 13, f, links=True)
        if 60 <= f < NICKT and (f // 5) % 2:            # er tippt mit dem Fuß
            bild.rechteck(SX - 5, 13, 2, 1, SANTAF["k"])
        if 66 <= f < NICKT:
            tropfen(bild, f, SX + 5, 3)
        if NICKT + 6 <= f < WACH:
            zett(bild, f, 58, 3)
        if f >= WACH:
            ausruf(bild, 61, 1)
    elif f < WEG:
        x = SX - 13 * (f - RENNT) / (WEG - RENNT)
        rand = Ausschnitt(bild, R1 + 1, 0, 63, 15)      # er verschwindet hinter dem Kasten
        santa(rand, x, 13 - (f // 3) % 2, f, links=True, geht=True, blinzelt=False)
    if f >= KOMMT + 22:
        herz(bild, 54, 4 + (f // 10) % 2)


def schlafend(b, nick):
    """Im Stehen eingenickt: Augen zu, der Kopf sinkt und hebt sich."""
    z = list(SANTA)
    z[4] = z[4].replace("k", "h")
    leib, kopf = z[7:], z[:7]
    mal(b, SX, 13, leib, SANTAF, True)
    mal(b, SX, 8 + nick, kopf, SANTAF, True)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 228)
