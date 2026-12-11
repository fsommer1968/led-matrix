"""Ein Maulwurf bricht durch die Schneedecke, bibbert vor Kälte und verschwindet wieder. Ein Stück weiter kommt er zurück – jetzt mit Mütze und Schal."""
from basis import ROT, WEISS
from szene import eff, szene, zwischen

NAME = "maulwurf"
TITEL = "Dem Maulwurf ist kalt"
MODELL = "Opus 5.5"

TIER = ["...fffff...", "..fffffff..", "..fkfffkf..", "..fffpfff..", "..ffpppff..", ".fffwwwfff.", "ppfffffffpp", "ppfffffffpp", ".fffffffff.", ".fffffffff."]
WARM = ["....www....", "...rrrrr...", "..wwwwwww..", "..fkfffkf..", "..fffpfff..", "..ffpppff..", ".rrrrrrrrr.", "pprrwrwrrpp", "ppfffrrffpp", ".ffffwwfff.", ".fffffffff."]
FARBEN = {"f": (95, 80, 130), "k": (0, 0, 0), "p": (255, 110, 130), "w": WEISS, "r": ROT}
ERDE = (95, 42, 8)


def huegel(bild, cx, hoch):
    for dy in range(hoch):
        halb = 8 - dy * 2 + (dy == 0)
        bild.rechteck(cx - halb, 13 - dy, halb * 2 + 1, 1, ERDE if dy % 2 == 0 else (120, 56, 12))


def krumen(bild, cx, u):
    if 0 <= u < 22:
        for k in range(7):
            vx, hoch = (k - 3) * 0.5, 3 + k * 5 % 4
            bild.setze(cx + vx * u / 1.6, 11 - hoch * 4 * (u / 22) * (1 - u / 22) * 1.3, ERDE)


def maulwurf(bild, cx, hoch, zeilen, dx=0, spiegeln=False):
    """hoch Zeilen schauen über den Rand des Hügels (Zeile 10)."""
    bild.figur(cx - 5 + dx, 11 - hoch, zeilen[:max(0, round(hoch))], FARBEN, spiegeln)


def extra(bild, f, leer):
    if f < 24:                                  # der Boden bebt
        for k in range(3):
            if (f // 3 + k) % 3 == 0:
                bild.setze(19 + k * 4, 13, ERDE)
    if f >= 24:
        huegel(bild, 22, round(zwischen(f, 24, 38, 1, 3)))
        for t in (24, 31):
            krumen(bild, 22, f - t)
    hoch = zwischen(f, 40, 52, 0, 9) - zwischen(f, 116, 122, 0, 9)
    if hoch > 0.5:
        kalt = 74 <= f < 116
        maulwurf(bild, 22, round(hoch), TIER, dx=f // 2 % 2 if kalt else 0)
        if kalt:
            for k, (x, y) in enumerate(((14, 3), (30, 4), (13, 8), (31, 8))):
                if (f // 4 + k) % 2:
                    bild.setze(x, y, (120, 190, 255))
                    bild.setze(x + (-1 if x < 22 else 1), y - 1, (120, 190, 255))
    if 128 <= f < 152:                          # der Gang wandert unter dem Schnee weiter
        for x in range(30, round(zwischen(f, 128, 152, 30, 42)) + 1):
            bild.setze(x, 13, (170, 185, 225) if x % 3 else ERDE)
    if f >= 152:
        huegel(bild, 46, round(zwischen(f, 152, 164, 1, 3)))
        krumen(bild, 46, f - 152)
        krumen(bild, 46, f - 158)
    hoch = zwischen(f, 168, 180, 0, 10)
    if hoch > 0.5:
        wipp = 1 if f >= 190 and f // 6 % 2 else 0
        maulwurf(bild, 46, round(hoch) - wipp, WARM)


bilder = szene("schneefeld", [], [eff("frage", 56, 16, 33, 1), eff("herz", 192, 28, 58, 5), eff("herz", 224, 28, 34, 5)], wetter="schnee", extra=extra)
