"""Eine goldene Gans watschelt durchs Dorf, das Kind will sie nur einmal streicheln und bleibt an ihr kleben, der Hund will das Kind wegziehen und klebt auch fest, dann noch der Kater. So läuft eine lange Kette am traurigen Schneemann vorbei, da muss er lachen, dass der Bauch wackelt, und alle purzeln frei in den Schnee."""
from szene import szene
from _beiwerk import ausruf
from _buehne import draussen, huepft, weich
from _figurinen import kind
from _manege import GANS, GANSF, funkeln, herzen, schneemann, tier
from _raffen import gerafft
from _truhe import hund, kater

NAME = "goldgans"
TITEL = "Wer die goldene Gans berührt"
MODELL = "Opus 5.6"

HIMMEL = (40, 84, 186)
KLEBT_K, KLEBT_H, KLEBT_C, LACHT, FREI, ENDE = 34, 80, 122, 156, 178, 254
ABSTAND = (0, 9, 19, 32)                                # Gans, Kind, Hund, Kater
FARBEN = {"r": (255, 90, 150), "b": (120, 90, 220)}


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL)


def gans_x(f):
    if f < KLEBT_K:
        return 6 + 15 * weich(f, 0, 24)
    if f < KLEBT_H:
        return 21 + 10 * weich(f, KLEBT_K + 8, KLEBT_H - 10)
    if f < KLEBT_C:
        return 31 + 11 * weich(f, KLEBT_H + 10, KLEBT_C - 8)
    return 42


def extra(bild, f, leer):
    g = gans_x(f)
    lacht = f >= LACHT
    schneemann(bild, 56, 13, f, froh=lacht, traurig=not lacht, wackelt=1 if LACHT <= f < FREI + 14 or lacht and (f // 20) % 2 else 0)
    if LACHT <= f < FREI + 6:
        for k in range(3):                              # er lacht laut
            if (f // 4 + k) % 3:
                bild.setze(48 - k, 3 + 2 * k, (255, 240, 170))
    frei = f >= FREI
    p = min(1, max(0, (f - FREI) / 16))
    bogen = round(5 * 4 * p * (1 - p)) if frei else 0
    geht = not frei and (f < 24 or KLEBT_K + 8 < f < KLEBT_H - 10 or KLEBT_H + 10 < f < KLEBT_C - 8 or f > KLEBT_C + 8)
    takt = 1 if geht and (f // 5) % 2 else 0
    froh = f > FREI + 16

    def hoch(k):
        return huepft(f + 6 * k, 2, 8) if froh else bogen

    # der Kater
    if f > KLEBT_H + 14:
        x = 42 - ABSTAND[3] if f >= KLEBT_C else -10 + (42 - ABSTAND[3] + 10) * weich(f, KLEBT_H + 14, KLEBT_C)
        x -= 3 * weich(f, FREI, FREI + 16)
        kater(bild, x, 13 - (takt if f > KLEBT_C else 0) - hoch(3), f, geht=geht or f < KLEBT_C, augen="weit" if KLEBT_C <= f < KLEBT_C + 14 else "zu" if froh and (f // 9) % 2 else "auf")
    # der Hund
    if f > KLEBT_K + 10:
        x = g - ABSTAND[2] if f >= KLEBT_H else -8 + (31 - ABSTAND[2] + 8) * weich(f, KLEBT_K + 10, KLEBT_H - 6)
        if KLEBT_H - 6 <= f < KLEBT_H + 10:             # er zieht mit aller Kraft
            x -= (f // 3) % 2
        x -= 2 * weich(f, FREI, FREI + 16)
        hund(bild, x, 13 - (takt if f > KLEBT_H else 0) - hoch(2), f, geht=geht or f < KLEBT_H - 8, froh=froh)
    # das Kind
    x = g - ABSTAND[1] if f >= KLEBT_K else -6 + (21 - ABSTAND[1] + 6) * weich(f, 6, KLEBT_K - 2)
    x -= 1 * weich(f, FREI, FREI + 16)
    y = 13 - (takt if f > KLEBT_K else 0) - hoch(1)
    kind(bild, x, y, f, geht=geht or f < KLEBT_K - 6, froh=froh, farben=FARBEN)
    if not frei:                                        # der Arm nach vorn
        bild.rechteck(round(x) + 3, y - 2, 2, 1, (245, 200, 165))
    # die Gans
    tier(bild, g + p, 13 - (1 - takt if geht else 0) - hoch(0), f, GANS, GANSF, geht=geht, haut="y")
    for t, d in ((KLEBT_K, 1), (KLEBT_H, 2), (KLEBT_C, 3)):
        if t <= f < t + 16:                             # klebt!
            funkeln(bild, f, g - (5, 14, 25)[d - 1], 9)
            ausruf(bild, round(g - ABSTAND[d]), 0)
    if FREI <= f < FREI + 16:
        for d in (5, 14, 25):
            funkeln(bild, f, 42 - d, 7, weit=3)
    if froh:
        herzen(bild, f, FREI + 18, ((37, 3), (14, 3)))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 194)
