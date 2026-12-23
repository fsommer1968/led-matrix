"""Der Maus ist am Silvesterabend langweilig, da zieht sie die alte Tapete ab, und darunter sind lauter Fische, der Kater leckt sich das Maul, springt hinein und stößt sich die Nase. Sie zieht auch diese Tapete ab, und darunter ist ein ganzer Nachthimmel mit Feuerwerk, das sich wirklich bewegt, und die beiden setzen sich davor und staunen."""
from szene import szene
from _beiwerk import frage
from _buehne import weich
from _figurinen import bogen
from _gestalten import huepft, maus
from _kramladen import benommen
from _raffen import gerafft
from _strahlen import strahlen
from _truhe import katersitzt

NAME = "tapetenwechsel"
TITEL = "Der Tapetenwechsel"
MODELL = "Opus 5.6"

ALT, ALT_D = (104, 92, 130), (88, 76, 114)
MEER, NACHT = (24, 100, 180), (8, 10, 50)
ZIEHT1, AB1, LECKT, SPRINGT, KNALLT, ZIEHT2, AB2, SITZT, ENDE = 26, 52, 58, 82, 92, 128, 154, 170, 254
FISCH = ["...ff...f", ".ffffff.f", "fkffffff.", ".ffffff.f", "...ff...f"]
FISCHE = ((33, 4, (255, 224, 80), 0), (25, 11, (130, 240, 170), 1), (42, 11, (255, 130, 190), 0), (46, 4, (120, 230, 255), 1), (4, 11, (120, 230, 255), 1))
MX = 55


def hinten(bild, f, leer):
    for b in (bild, leer):
        for x in range(0, 64, 4):
            b.rechteck(x, 0, 4, 14, ALT if (x // 4) % 2 else ALT_D)
        b.rechteck(0, 14, 64, 1, (232, 160, 116))
        b.rechteck(0, 15, 64, 1, (156, 90, 96))
    # eine Tapete nach der anderen rutscht herunter, darunter kommt die nächste zum Vorschein
    t1, t2 = round(15 * weich(f, ZIEHT1, AB1)), round(15 * weich(f, ZIEHT2, AB2))
    if t1:
        for y in range(min(14, t1)):
            bild.rechteck(0, y, 64, 1, MEER)
        for x, y, c, links in FISCHE:
            for dy, z in enumerate(FISCH):
                for dx, q in enumerate(z[::-1] if links else z):
                    if q != "." and y - 2 + dy < min(14, t1) and 0 <= x - 4 + dx < 64:
                        bild.setze(x - 4 + dx, y - 2 + dy, c if q == "f" else (20, 20, 50))
        if t1 < 15:
            bild.rechteck(0, max(0, t1 - 2), 64, min(3, 15 - t1), (196, 186, 214))
            bild.rechteck(0, max(0, t1 - 1), 64, 1, ALT)
    if t2:
        bild.rechteck(0, 0, 64, min(14, t2), NACHT)
        for x, y in ((3, 4), (24, 2), (61, 12)):
            if y < t2:
                bild.setze(x, y, (255, 236, 160))
        if t2 < 15:
            bild.rechteck(0, max(0, t2 - 2), 64, min(3, 15 - t2), (190, 226, 250))
            bild.rechteck(0, max(0, t2 - 1), 64, 1, MEER)
        for t, x, y, farben in ((156, 54, 5, ((255, 240, 150), (255, 90, 90))), (174, 39, 5, ((220, 255, 255), (90, 200, 255))), (192, 55, 6, ((255, 255, 200), (120, 240, 130))),
                                (208, 40, 6, ((255, 230, 250), (255, 100, 210))), (222, 53, 5, ((255, 250, 190), (255, 190, 50)))):
            strahlen(bild, f, t, x, y, farben, r=5, grund=NACHT, dauer=34)


def extra(bild, f, leer):
    # der Kater
    hopst = 0
    if f < SPRINGT:
        kx, ky, augen, maul = 14, 13, "weit" if LECKT <= f else "auf", "zunge" if LECKT <= f else "zu"
        hopst = 1 if LECKT + 10 <= f and (f // 4) % 2 else 0
    elif f < KNALLT:
        (kx, ky), augen, maul = bogen((f - SPRINGT) / (KNALLT - SPRINGT), 14, 13, 31, 11, 0), "weit", "auf"
    elif f < KNALLT + 8:                                # platt an der Wand
        kx, ky, augen, maul = 31, 11, "zu", "zu"
    else:
        kx, ky, augen, maul = 31 - 17 * weich(f, KNALLT + 8, KNALLT + 18), 13, "zu" if f < ZIEHT2 - 6 else "auf", "zu"
    if f >= AB2 - 6:
        augen, maul = "weit" if f < SITZT + 20 else "auf", "auf" if f < SITZT else "zu"
    katersitzt(bild, kx, ky - hopst, f, augen=augen, maul=maul)
    if KNALLT + 8 <= f < ZIEHT2 - 4:
        benommen(bild, f, round(kx), 1, weit=6)
        bild.rechteck(round(kx), 6, 1, 1, (255, 40, 60))
    # die Maus zieht an der Schnur
    mx = MX - 31 * weich(f, AB2, SITZT + 4)
    zieht = ZIEHT1 - 8 <= f < ZIEHT1 + 6 or ZIEHT2 - 8 <= f < ZIEHT2 + 6
    maus(bild, mx, 13 - (huepft(f, 2, 7) if zieht else (f // 3) % 2 if AB2 <= f < SITZT + 4 else 0), f, links=f < SITZT + 4)
    for t in (ZIEHT1, ZIEHT2):
        if t - 14 <= f < t + 24:
            y = 15 * weich(f, t, t + 26)
            if y < 7:
                bild.rechteck(MX, round(y), 1, 8 - round(y), (255, 230, 120))
    if 4 <= f < ZIEHT1 - 14:
        frage(bild, 49, 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 190)
