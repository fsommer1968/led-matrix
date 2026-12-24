"""Der große Kater sitzt draußen und schaut den Flocken zu, da bleibt der Schnee an ihm hängen, erst als weiße Augenbrauen und dann als langer weißer Bart. Die Maus wirft ihm eine rote Mütze auf den Kopf, und nun sieht er aus wie der Weihnachtsmann. Da muss er niesen, der ganze Schnee fliegt davon, und die Maus ist weiß von oben bis unten."""
from szene import szene
from _beiwerk import ausruf
from _form import mal, oval
from _gestalten import huepft, maus, wurf
from _raffen import gerafft
from _rumpelkammer import brocken, maus_verschneit
from _schatulle import grosskater
from _setzkasten import herzchen
from _kramkiste import winternacht

NAME = "kater_mit_schneebart"
TITEL = "Der Kater mit dem weißen Bart"
MODELL = "Opus 5.6"

W, D, ROT = (250, 252, 255), (182, 200, 246), (236, 36, 56)
X = 38
BRAUEN, BART1, BART2, WIRFT, SITZT, HOHO, KRIBBELT, HATSCHI, WEISSMAUS, ENDE = 34, 54, 72, 98, 118, 126, 158, 178, 192, 256
MUETZE = ["....rrrrr......", "..rrrrrrrrrr...", ".rrrrrrrrrrrrww", ".rrrrrrrrrrr.ww", "wwwwwwwwwwwww..", "wwwwwwwwwwwww.."]
FLOCKEN = ((3, 0), (12, 5), (21, 9), (25, 2), (31, 12), (38, 7), (44, 0), (50, 10), (57, 4), (62, 12), (17, 14), (54, 15))


def hinten(bild, f, leer):
    winternacht(bild, leer, ())


def extra(bild, f, leer):
    schnee = f < HATSCHI
    niest = HATSCHI <= f < HATSCHI + 14
    holt = KRIBBELT <= f < HATSCHI
    dx = (1 if (f // 2) % 2 else 0) if holt else (-2 if niest else 0)
    augen = "zu" if niest else "schielt" if holt else "froh" if HOHO <= f < KRIBBELT or f >= WEISSMAUS + 12 else "auf"
    mund = "o" if holt and (f // 5) % 2 or niest else "lacht" if HOHO <= f < KRIBBELT or f >= WEISSMAUS + 12 else "zu"
    blick = 0 if f >= HOHO and f < HATSCHI else -1 if f >= WIRFT - 14 else (1, 0, -1, 0)[(f // 12) % 4]
    x = X + dx
    grosskater(bild, x, 9, augen=augen, mund=mund, blick=blick)
    if schnee:
        if f >= BRAUEN:                                 # dicke weiße Augenbrauen
            breit = min(7, 2 + (f - BRAUEN) // 3)
            for s in (-1, 1):
                bild.rechteck(x + s * 6 - breit // 2, 4, breit, 2, W)
        if f >= BART1:                                  # Schnurrbart, dann der lange Bart
            for s in (-1, 1):
                oval(bild, x + s * 5, 12, min(5, 1 + (f - BART1) / 3), 1.3, W)
            bild.rechteck(x - 1, 11, 3, 1, (255, 90, 130))
        if f >= BART2:
            p = min(1, (f - BART2) / 16)
            for y in range(12, 16):
                h = round((11 - (y - 12) * 1.6) * min(1, p * 1.4))
                if y - 12 <= 3.4 * p:
                    bild.rechteck(x - h, y, 2 * h + 1, 1, W)
            offen = mund != "zu"
            bild.rechteck(x - 2, 13, 5, 2 if offen else 1, (196, 30, 70))
            if offen:
                bild.rechteck(x - 1, 14, 3, 1, (255, 130, 160))
            bild.rechteck(x - 1, 11, 3, 1, (255, 90, 130))
            for s in (-1, 1):
                bild.rechteck(x + s * 4 - (s > 0), 14, 2, 1, D)
    # die Mütze
    mf = {"r": ROT, "w": W}
    mm = 7
    hop = huepft(f, 2, 9)
    if f < WIRFT:
        mal(bild, 9, 13, MUETZE, mf)
    elif f < SITZT:
        mx, my = wurf((f - WIRFT) / (SITZT - WIRFT), 9, 10, X, 3, 2)
        mal(bild, mx, max(5, my), MUETZE, mf)
    elif f < HATSCHI:
        mal(bild, x + 1, 3, MUETZE, mf)
    else:                                               # beim Niesen hüpft sie kurz hoch
        mal(bild, x + 1, 3 - (2 if f < HATSCHI + 10 else 1 if f < HATSCHI + 14 else 0), MUETZE, mf)
    # die Maus
    if f < WIRFT:
        maus(bild, 20, 13 - (hop if f > WIRFT - 24 else 0), f, schal=(90, 210, 255), links=WIRFT - 26 < f < WIRFT - 8)
    elif f < HATSCHI + 8:
        maus(bild, 9 + 11 * max(0, 1 - (f - WIRFT) / 14), 13 - (hop if f < KRIBBELT else 0), f, schal=(90, 210, 255))
    else:
        maus_verschneit(bild, 9, 13 - (hop if f >= WEISSMAUS + 14 else 0), f)
    if niest or HATSCHI <= f < HATSCHI + 24:
        brocken(bild, f - HATSCHI, 13, [(X - 8 - k % 4, 8 + k % 6) for k in range(14)], (9, 10, 4), 3)
        brocken(bild, f - HATSCHI - 2, 13, [(X - 12 - k % 3, 6 + k % 8) for k in range(10)], (12, 12, 4), 2)
    if WEISSMAUS <= f < WEISSMAUS + 14:
        ausruf(bild, 10, 2)
    if f >= WEISSMAUS + 26:
        herzchen(bild, 9, 1 + (f // 10) % 2)
    # ruhiger Schneefall, solange der Bart wächst
    if f < WIRFT:
        for k, (fx, fy) in enumerate(FLOCKEN):
            y = (fy + f * 0.22) % 17 - 1
            if y < 13 and not (abs(fx - X) < 13 and y > 4):
                bild.rechteck(fx + round(0.8 * ((f // 14 + k) % 2)), round(y), 2, 2, W) if k % 3 == 0 else bild.setze(fx, round(y), W)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 204)
