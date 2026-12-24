"""Die Maus wirft dem Weihnachtsmann einen Keks nach dem anderen in den Mund, und mit jedem wird sein Bauch ein Stück dicker. Beim dritten spannt der Gürtel, und die goldene Sternschnalle springt ab. Sie fliegt im hohen Bogen durch die Stube und landet genau auf der Spitze vom Christbaum, dem noch der Stern gefehlt hat."""
from szene import szene
from _beiwerk import ausruf
from _form import mal, oval, tannenbaum
from _fundgrube import kleinkeks
from _gestalten import huepft, maus, wurf
from _krimskrams import puffchen
from _raffen import gerafft
from _rumpelkammer import lampen
from _setzkasten import herzchen
from _stell import platzer, zimmer, zu
from _wunderkammer import keks4

NAME = "knopf_wird_stern"
TITEL = "Der geplatzte Gürtel"
MODELL = "Opus 5.6"

WAND, ROT, GOLD, GURT = (46, 66, 140), (232, 36, 56), (255, 214, 60), (52, 36, 76)
SX, TX = 33, 55
WIRFT = (30, 62, 94)                                    # wann die Kekse fliegen
FLUG, SPANNT, PLATZT, OBEN, FROH, ENDE = 16, 122, 144, 168, 182, 246
KOPF = ["..rrrr.ww", ".rrrrrrww", ".wwwwwww.", ".hkhhhkh.", ".hhhnhhh.", "wwwwwwwww", ".wwwwwww.", "..wwwww.."]
KF = {"r": ROT, "w": (255, 255, 255), "h": (245, 200, 165), "k": (40, 28, 56), "n": (250, 120, 110)}
LAMPEN = ((54, 7), (57, 8), (52, 10), (56, 11), (59, 11), (50, 12), (54, 12))
SCHNALLE = ["..s..", "sssss", ".sss.", ".s.s."]


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, (176, 116, 80), (110, 70, 62))


def extra(bild, f, leer):
    froh = f >= FROH
    tannenbaum(bild, TX, 5, 12)
    lampen(bild, LAMPEN, f, an=f >= OBEN)
    # der Bauch wächst mit jedem Keks und federt dabei
    satt = sum(1 for t in WIRFT if f >= t + FLUG)
    seit = f - max([t + FLUG for t in WIRFT if f >= t + FLUG] or [-99])
    rx = (4.4, 5.8, 7.4, 9.4)[satt] + (0.9 if seit < 4 else -0.4 if seit < 8 else 0)
    if SPANNT <= f < PLATZT and (f // 2) % 2:
        rx += 0.8
    if f >= PLATZT:
        rx = 8.4
    hop = huepft(f, 1, 9) if froh else 0
    for s in (-3, 1):
        bild.rechteck(SX + s, 13, 3, 1, (40, 28, 56))
    oval(bild, SX, 9.5 - hop, rx, 3.4, ROT)
    oval(bild, SX - rx * 0.3, 8 - hop, rx * 0.25, 0.6, (255, 100, 110))
    if f < PLATZT:                                      # der Gürtel mit der Sternschnalle
        for y in (10, 11):
            for x in range(SX - 12, SX + 13):
                if bild.hole(x, y) in (ROT, (255, 100, 110)):
                    bild.setze(x, y, GURT)
        mal(bild, SX + 0.5, 12, SCHNALLE, {"s": GOLD})
    for s in (-1, 1):                                   # Fäustlinge auf dem Bauch
        bild.rechteck(round(SX + s * (rx - 1.5)) - (s < 0), 8 - hop, 2, 2, (70, 190, 100))
    # der Kopf
    kaut = 0 <= seit < 14
    offen = any(t + 4 <= f < t + FLUG for t in WIRFT)
    z = list(KOPF)
    if zu(f, 50, 20) and not PLATZT <= f < FROH or froh and (f // 9) % 2:
        z[3] = ".hhhhhhh."
    mal(bild, SX + 0.5, 7 - hop, z, KF)
    if offen:
        bild.rechteck(SX - 1, 5, 3, 2, (150, 20, 50))
    elif kaut and (f // 3) % 2 or PLATZT <= f < FROH:
        bild.rechteck(SX - 1, 5, 3, 1, (150, 20, 50))
    else:
        bild.rechteck(SX - 1, 5 - hop, 3, 1, (226, 60, 80))
    # der Teller links; die Maus holt sich einen Keks nach dem anderen auf den Kopf und wirft ihn
    bild.rechteck(0, 13, 10, 1, (220, 232, 255))
    wurfhop = 0
    holt = False
    for k, t in enumerate(WIRFT):
        tx, ty = ((5, 7), (7, 11), (3, 11))[k]          # so liegen sie auf dem Teller
        if f < t - 16:
            keks4(bild, tx, ty)
        elif f < t - 6:
            holt = True
            x, y = wurf((f - t + 16) / 10, tx, ty, 15, 7, 2)
            keks4(bild, x, max(2, y))
        elif f < t:
            keks4(bild, 15, 7)
        elif f < t + FLUG:
            x, y = wurf((f - t) / FLUG, 17, 5, SX, 6, 2.5)
            if f < t + FLUG - 4:
                keks4(bild, x, max(2, y))
            else:                                       # und verschwindet im Mund
                kleinkeks(bild, SX, 6)
        if t <= f < t + 10:
            wurfhop = huepft(f - t, 3, 10)
    # die Schnalle springt ab
    if f >= PLATZT:
        p = (f - PLATZT) / (OBEN - PLATZT)
        platzer(bild, f, PLATZT, SX, 10, (255, 240, 170), 9, 12)
        if p < 1:
            x, y = wurf(p, SX, 12, TX, 5, 4.5)
        else:
            x, y = TX, 5
        mal(bild, x + 0.5, max(4, y), SCHNALLE, {"s": GOLD})
        if OBEN <= f < OBEN + 12:
            puffchen(bild, TX, 4, f - OBEN, (255, 240, 170), 7)
    # die Maus
    maus(bild, 15, 13 - (huepft(f, 2, 9) if froh else wurfhop), f, links=holt, schal=(120, 230, 120))
    if SPANNT + 4 <= f < PLATZT + 12:
        ausruf(bild, 16, 2)
    if f > FROH + 10:
        herzchen(bild, 6, 3 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)
