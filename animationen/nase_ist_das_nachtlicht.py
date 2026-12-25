"""Die kleine Maus liegt im Bett und fürchtet sich, denn es ist stockdunkel, und man sieht nur ihre Augen. Da taucht vor dem Fenster ein großer Kopf auf, und seine rote Nase geht an und macht das ganze Zimmer warm und hell. Es ist das Rentier, und nun schläft die Maus beruhigt ein, und die Nase leuchtet leise weiter."""
import math

from szene import szene
from _form import mal
from _knopfdose import mausvorne
from _kramkiste import schlafz5
from _krimskrams import wegpunkt
from _raffen import gerafft
from _stell import mischen, zu

NAME = "nase_ist_das_nachtlicht"
TITEL = "Die Nase ist das Nachtlicht"
MODELL = "Opus 5.6"

FINSTER = (14, 12, 44)
WAND, BODEN, BODEN_D = (176, 84, 116), (150, 84, 60), (96, 52, 48)
HOLZ, KISSEN, DECKE, DECKE_H = (206, 134, 76), (250, 246, 255), (70, 130, 230), (150, 200, 255)
RAHMEN, NACHT = (250, 226, 176), (22, 34, 104)
FELL, OHR, SCHNAUZE, GEWEIH, K, WEISS = (206, 132, 68), (240, 190, 140), (246, 208, 160), (250, 226, 170), (36, 18, 40), (255, 255, 255)
KOPF = ["gg.g.......g.gg", ".gggg.....gggg.", "....fffffff....", "oofffffffffffoo", ".offfffffffffo.", "...fffffffff...", "..sssssssssss..", "..sssssssssss..", "..sssssssssss..", "..sssssssssss..", "...sssssssss..."]
KOMMT, DA, AN, SCHLAF, ENDE = 46, 84, 92, 176, 272
FX, FY = 47, 9                                          # Mitte vom Fenster, Zeile der Nase


def zimmer(b, f, tief, hell):
    """Das ganze Zimmer in vollen Farben; tief = so viele Zeilen steht das Rentier noch unter dem Fenster."""
    b.rechteck(0, 0, 64, 14, WAND)
    b.rechteck(0, 14, 64, 1, BODEN)
    b.rechteck(0, 15, 64, 1, BODEN_D)
    b.rechteck(35, 0, 25, 13, RAHMEN)                   # Fenster
    b.rechteck(36, 1, 23, 11, NACHT)
    for x, y in ((38, 2), (57, 5)):
        b.setze(x, y, (190, 200, 250))
    if tief < 12:
        schmal = MASKE
        schmal.px = [[None] * 64 for _ in range(16)]
        mal(schmal, FX + 0.5, 11 + tief, KOPF, {"g": GEWEIH, "f": FELL, "o": OHR, "s": SCHNAUZE})
        for s in (-1, 1):
            x0 = FX + 3 * s - 1
            if zu(f, 56, 20) or f >= SCHLAF + 30:
                schmal.rechteck(x0, 6 + tief, 3, 1, (110, 58, 40))
            else:
                schmal.rechteck(x0, 4 + tief, 3, 3, WEISS)
                schmal.rechteck(x0, 5 + tief, 1, 2, K)
        nase = (255, 60, 60) if hell < 0.5 or (f // 8) % 4 else (255, 110, 100)
        schmal.rechteck(FX - 1, 7 + tief, 3, 1, nase)
        schmal.rechteck(FX - 2, 8 + tief, 5, 2, nase)
        schmal.rechteck(FX - 1, 11 + tief, 3, 1, (160, 80, 70))
        schmal.setze(FX - 1, 8 + tief, (255, 220, 200))
        for y in range(1, 12):
            for x in range(36, 59):
                if schmal.px[y][x]:
                    b.setze(x, y, schmal.px[y][x])
    b.rechteck(34, 12, 27, 1, RAHMEN)
    b.rechteck(2, 5, 2, 9, HOLZ)                        # Bett
    b.rechteck(29, 9, 2, 5, HOLZ)
    b.rechteck(4, 11, 25, 2, HOLZ)
    b.rechteck(4, 8, 9, 3, KISSEN)


from basis import Bild  # noqa: E402

MASKE, VOLL = Bild(), Bild()


def extra(bild, f, leer):
    leer.rechteck(0, 0, 64, 16, FINSTER)
    tief = round(wegpunkt(f, ((KOMMT, 12), (DA, 0))))
    weit = 9 + 62 * min(1, max(0, (f - AN) / 34)) if f >= AN else 9     # so weit reicht der Schein der Nase
    hell = min(1, max(0, (f - AN) / 34))
    voll = 0.8 if f >= SCHLAF + 20 else 1
    schlaeft = f >= SCHLAF
    zimmer(VOLL, f, tief, hell)
    if schlaeft:                                        # sie liegt auf dem Kissen
        mausvorne(VOLL, 10, 11, f, zu_=True)
        VOLL.rechteck(8, 8, 2, 1, (130, 126, 170))
        VOLL.rechteck(12, 8, 2, 1, (130, 126, 170))
    else:
        bang = (f // 2) % 2 if 16 <= f < KOMMT + 20 else 0
        mausvorne(VOLL, 10 + bang, 10, f, froh=f >= AN + 36, staunt=AN + 14 <= f < AN + 36)
    VOLL.rechteck(4, 10, 25, 2, DECKE)
    VOLL.rechteck(5, 9, 23, 1, DECKE_H)
    for x in range(7, 28, 5):
        VOLL.setze(x, 11, WEISS)
    # Dunkelheit: je heller die Nase, desto weniger davon
    for y in range(16):
        for x in range(64):
            c = VOLL.px[y][x]
            innen = 36 <= x < 59 and 1 <= y < 12
            p = 0.45 if innen else 0.2
            d = math.hypot(x - FX, (y - FY - tief) * 1.5) if tief < 9 else 99
            if d < weit:                                # draußen am Fenster zuerst, dann das ganze Zimmer
                p = 1 if d < weit - 5 or innen else 0.6
            if innen and tief < 12 and MASKE.px[y][x]:
                p = 1
            bild.px[y][x] = mischen(FINSTER, c, min(p, voll) if p > 0.5 else p)
    if hell < 0.7 and not schlaeft:                     # nur die Augen leuchten
        bang = (f // 2) % 2 if 16 <= f < KOMMT + 20 else 0
        if not zu(f, 36, 12):
            for dx in (-3, 2):
                bild.rechteck(10 + bang + dx, 5, 2, 2, WEISS)
    if f >= SCHLAF + 14:
        schlafz5(bild, f, 17, 3, (255, 236, 210))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 206)
