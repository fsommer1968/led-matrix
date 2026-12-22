"""In das winzige Vogelhaus schlüpft ein kleiner Vogel nach dem anderen, bis es sich ausbeult und wackelt. Da quetscht sich auch noch die dicke Eule durch die Tür, und alle kleinen Vögel schießen oben zum Dach heraus."""
import math

from szene import eff, szene
from _buehne import draussen, huepft, weich
from _figurinen import bogen
from _form import mal

NAME = "spatzenhotel"
TITEL = "Das Spatzenhotel"
MODELL = "Opus 5.6"

HIMMEL = (24, 40, 122)
HOLZ, HOLZ_D, DACH, SCHNEE, LOCH = (214, 140, 70), (160, 92, 44), (225, 60, 70), (245, 248, 255), (30, 16, 50)
VOGEL = [["v....", "vvkv.", ".vvvo", ".vbb."], [".....", ".vkv.", "vvvvo", "vvbb."]]
FARBEN = ((250, 90, 80), (90, 180, 255), (255, 210, 60), (110, 225, 120), (235, 130, 240))
EULE = [["e.......e", "eeeeeeeee", "ewweeewwe", "ewkeeekwe", "eeewowee.", "fefefefef", "eeeeeeeee", "fefefefef", ".eeeeeee.", "..o...o.."],
        ["e.......e", "eeeeeeeee", "ewweeewwe", "ewkeeekwe", "eeeeoeeee", "fefefefef", "eeeeeeeee", "fefefefef", ".eeeeeee.", "..o...o.."]]
EF = {"e": (178, 128, 210), "f": (225, 190, 245), "w": (255, 245, 190), "k": (25, 15, 45), "o": (255, 170, 50)}
HX = 32
KOMMT = (6, 26, 46, 66, 86)                             # jede Ankunft dauert 16 Bilder
EULE_T, DRUECKT, KNALL, SITZT, ENDE = 108, 128, 156, 182, 248


def hinten(bild, f, leer):
    draussen(bild, leer, himmel=HIMMEL)
    for b in (bild, leer):
        for x, y in ((5, 2), (14, 5), (59, 3)):
            b.setze(x, y, (180, 195, 245))


def haus(bild, f):
    """Vogelhaus auf einem Pfahl; wird mit jedem Gast breiter. Liefert seine Mitte."""
    drin = sum(f >= t + 16 for t in KOMMT)
    if f < KNALL:
        halb = 5 + 0.5 * drin + 2 * weich(f, DRUECKT + 6, KNALL)
    else:
        halb = 7.5 - 0.5 * weich(f, KNALL, KNALL + 8)
    ruck = any(t + 16 <= f < t + 24 for t in KOMMT) or DRUECKT <= f < KNALL
    dx = (1 if (f // 2) % 2 else -1) if ruck and (f // 2) % 3 else 0
    hub = 0
    if f >= KNALL:
        u = f - KNALL
        hub = max(0, round(6 * math.sin(min(1, u / 26) * math.pi)))
    h = round(halb)
    x = HX + dx
    bild.rechteck(HX - 1, 12, 3, 2, HOLZ_D)
    for y in range(5, 12):
        b = h - (0 if 6 <= y <= 10 and drin > 2 else 1)
        bild.rechteck(x - b, y, 2 * b + 1, 1, HOLZ if y != 11 else HOLZ_D)
    bild.rechteck(x - 2, 6, 5, 4, LOCH)                 # das Flugloch
    bild.rechteck(x - 2, 10, 5, 1, HOLZ_D)
    for k, b in enumerate((1, 3, 5, h + 1)):            # das spitze Dach
        bild.rechteck(x - b, 1 + k - hub, 2 * b + 1, 1, SCHNEE if k < (2 if f < KNALL else 1) else DACH)
    return x


def vogel(bild, x, y, f, n, links=False, fliegt=True):
    z = VOGEL[(f // 3 + n) % 2 if fliegt else 1]
    mal(bild, x, y, z, {"v": FARBEN[n], "k": (20, 15, 40), "o": (255, 160, 40), "b": (255, 250, 240)}, links)


def extra(bild, f, leer):
    x = haus(bild, f)
    drin = sum(f >= t + 16 for t in KOMMT)
    for n, t in enumerate(KOMMT):
        if f < t:
            continue
        s = -1 if n % 2 else 1
        if f < t + 16:                                  # fliegt vor das Loch und schlüpft hinein
            p = (f - t) / 14
            vx, vy = bogen(p, HX - s * 38, 5 + n, HX, 9, 2)
            if f < t + 14:
                vogel(bild, vx, vy, f, n, s < 0)
            else:
                bild.rechteck(HX - 1, 7, 3, 2, FARBEN[n])
        elif f >= KNALL:                                # oben heraus und im Bogen aufs Dach oder in den Schnee
            p = min(1, (f - KNALL) / 24)
            zx, zy = ((HX - 21, 13), (HX + 21, 13), (HX - 14, 13), (HX + 14, 13), (HX, 1 + 1))[n]
            if n == 4:
                zx, zy = HX - 27, 13
            vx, vy = bogen(p, HX, 1, zx, zy, 7)
            y = max(3, vy)
            if p >= 1:
                y -= huepft(f + 4 * n, 1, 7) if f < SITZT + 30 else 0
            vogel(bild, vx, y, f, n, zx > HX, p < 1)
    if 0 < drin and f < DRUECKT:                        # aus dem Loch schauen Augenpaare
        for k in range(min(2, drin)):
            if (f // 9 + k) % 5:
                bild.setze(x - 1 + 2 * k, 7 + k, (255, 255, 255))
    # die Eule
    if f >= EULE_T:
        if f < DRUECKT:
            p = weich(f, EULE_T, DRUECKT - 4)
            mal(bild, 72 - 24 * p, 13 - 4 * math.sin(math.pi * p) * 0.5, EULE[(f // 6) % 2], EF, True)
        elif f < KNALL:                                 # steckt kopfüber in der Tür, nur der Po schaut heraus
            p = weich(f, DRUECKT, DRUECKT + 8)
            if p < 1:
                mal(bild, 48 - 12 * p, 13 - 3 * p, EULE[0], EF, True)
            else:
                w = (f // 3) % 2
                bild.rechteck(x - 3, 6 - 0, 7, 6, EF["e"])
                bild.rechteck(x - 2, 12, 5, 1, EF["e"])
                for k in range(3):
                    bild.setze(x - 2 + 2 * k, 8, EF["f"])
                    bild.setze(x - 2 + 2 * k, 10, EF["f"])
                bild.rechteck(x - 3 - w, 11 + w, 2, 1, EF["o"])
                bild.rechteck(x + 2 + w, 12 - w, 2, 1, EF["o"])
        else:                                           # drinnen: nur die zufriedenen Augen
            p = f - KNALL
            bild.rechteck(x - 2, 6, 5, 4, EF["e"])
            zu = f > SITZT + 8 or p % 40 < 3
            for s in (-2, 1):
                bild.rechteck(x + s, 7, 2, 2, (255, 245, 190) if not zu else EF["e"])
                bild.setze(x + s + (1 if s < 0 else 0), 8, (25, 15, 45))
                if zu:
                    bild.rechteck(x + s, 8, 2, 1, (90, 50, 120))
            bild.setze(x, 9, EF["o"])
    if KNALL <= f < KNALL + 10:                         # Federn stieben
        u = f - KNALL
        for k in range(8):
            w = math.pi * (k + 0.5) / 8
            bild.setze(HX + (3 + 1.6 * u) * math.cos(w), 4 - (1 + 0.5 * u) * math.sin(w), (255, 255, 255))


bilder = szene("kammer", [], [eff("ausruf", DRUECKT - 10, 12, 55, 0), eff("herz", SITZT + 14, 26, 43, 4)], ende=ENDE, hinten=hinten, extra=extra)
