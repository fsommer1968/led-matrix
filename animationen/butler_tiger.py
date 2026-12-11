"""Der Butler serviert und stolpert jedes Mal über das Tigerfell. Beim dritten Mal hat das Fell genug."""
from basis import GELB, ROT, WEISS
from szene import L, P, R, eff, fig, gestalt, szene, zwischen

NAME = "butler_tiger"
TITEL = "Der Butler und das Tigerfell"
MODELL = "Opus 5.5"

GANG = [(6, 58, -8, 72), (76, 128, 72, -8), (146, 190, -8, 24)]
WACH = 186
BUTLER = ["hhh", "hsa", "sss", "wkk", "kkk", "kkk", "kkk", "k.k", "k.k", "k.k"]
FB = {"h": (150, 150, 165), "s": (225, 175, 140), "a": (40, 20, 10), "w": WEISS, "k": (70, 70, 110)}
FELL = [".................b...b", "bb...............bbbbb", ".abbabbabbabbabbbbxbxb", "bbbabbabbabbabbbbbbbpb", ".abbabbabbabbabb..ddd.", "bb...bb....bb..bb....."]
FF = {"a": (110, 30, 0), "b": (255, 110, 0), "x": (40, 14, 0), "d": (235, 235, 245), "p": (255, 90, 120)}


def extra(bild, f, leer):
    if f < WACH:
        bild.figur(21, 9, FELL, FF)
    else:                                       # das Fell steht auf und geht
        z, farben = gestalt("tiger", "geht" if f > WACH + 20 else "steht", 0)
        x = round(zwischen(f, WACH + 22, 246, 25, 70))
        k = f // 5 % 2 if f > WACH + 22 else 0
        bild.figur(x, 14 - len(z) - k, z, farben, spiegeln=f < WACH + 22)
    for n, (t0, t1, x0, x1) in enumerate(GANG):
        if n < 2 and not t0 <= f < t1 or n == 2 and f < t0:
            continue
        x = zwischen(f, t0, t1, x0, x1)
        rechts = x1 > x0
        # wo der Kopf des Fells liegt, hebt es ihn aus
        mitte = t0 + (t1 - t0) * (40 - x0) / (x1 - x0)
        u = f - round(mitte)
        fliegt = n < 2 and 0 <= u < 18
        hoch = round(5 * 4 * (u / 18) * (1 - u / 18) * 0.6) if fliegt else 0
        if fliegt and 3 <= u < 15:              # waagerecht in der Luft
            z = ["".join(r[k] for r in reversed(BUTLER)) for k in range(3)]
            bild.figur(round(x) - 4, 8 - hoch, z, FB, spiegeln=rechts is False)
        else:
            zitter = f // 2 % 2 if n == 2 and f >= WACH + 4 and f < WACH + 40 else 0
            y = 4 - hoch
            z = BUTLER if not (f // 4 % 2 and f < t1) else BUTLER[:7] + [".k.", ".k.", ".k."]
            bild.figur(round(x) - 1 + zitter, y, z, FB, spiegeln=not rechts)
        s = 1 if rechts else -1                 # Tablett und Glas
        tx = round(x) + 4 * s
        if n < 2 and u >= 0:
            wurf = min(u, 30)
            gx, gy = round(40 + s * (4 + wurf * 0.9)), round(6 - wurf * 0.9 + wurf * wurf * 0.045)
            if gy < 13:
                bild.rechteck(gx - 1, gy - 2, 2, 2, ROT)
                bild.setze(gx, gy, (200, 210, 230))
            elif u < 44:
                bild.rechteck(gx - 2, 13, 4, 1, ROT)
            if not fliegt:
                bild.rechteck(min(tx - 2, tx + 2), 8, 5, 1, (190, 195, 215))
        else:
            bild.rechteck(tx - 2, 7, 5, 1, (190, 195, 215))
            bild.rechteck(tx, 4, 2, 2, ROT)
            bild.setze(tx, 6, (200, 210, 230))


bilder = szene("kammer", [], [eff("ausruf", 34, 14, 46, 0), eff("ausruf", 96, 14, 34, 0), eff("ausruf", WACH + 2, 22, 22, 0), eff("frage", WACH + 46, 18, 22, 0)], ende=250, extra=extra)
