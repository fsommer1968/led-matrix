"""Die Maus wandert im Abendlicht über drei steile rote Berge, jeder mit einem weißen runden Gipfel. Da wackelt der Boden, und die Berge heben sich, denn es sind die Zipfelmützen von drei riesigen Wichteln, die im Schnee geschlafen haben, und die Maus sitzt ganz oben auf dem Bommel."""
import math

from szene import szene
from _beiwerk import ausruf
from _buehne import scheibe, weich
from _gestalten import maus
from _naehkaestchen import Welt, blick_auf
from _raffen import gerafft

NAME = "muetzenberge"
TITEL = "Drei rote Berge"
MODELL = "Opus 5.6"

HIMMEL, SONNE, SCHNEE, SCHNEE_D = (104, 60, 176), (255, 206, 80), (238, 242, 255), (176, 190, 240)
# ein Wichtel im letzten Bild; auf der Bühne ist jeder Punkt zwei Punkte groß
WICHTEL = ["....www....", "....www....", "....rrd....", "...rrrrd...", "...rrrrd...", "..rrrrrrd..", ".rrrrrrrrd.", "wwwwwwwwwww", ".hhhhhhhhh.", ".hkhhhhhkh.", ".hhhnnnhhh.", ".wwwnnnwww.", ".wwwwwwwww.", "..wwwwwww.."]
FB = {"w": (255, 255, 255), "r": (236, 40, 60), "d": (180, 20, 60), "h": (250, 206, 170), "k": (30, 18, 50), "n": (255, 130, 110), "e": (120, 66, 70)}
MITTEN = (21, 63, 105)                                  # Mitten der drei Mützen auf der Bühne
GRUND = 32                                              # Zeile des Schnees auf der Bühne
FUSS = 7                                                # so viele Musterzeilen der Mütze schauen anfangs aus dem Schnee
RUCK, HOCH, OBEN, AUGEN, ENDE = 140, 160, 186, 200, 254


def baue(hebt, wach, froh, ruck):
    """Die ganze Bühne; hebt = um so viele Bühnenzeilen sind die Wichtel aufgestanden."""
    w = Welt(-32, -14, 190, 64, HIMMEL)
    scheibe(w, 42, 5, 4.3, SONNE)
    for n, m in enumerate(MITTEN):
        z = list(WICHTEL)
        if not wach[n]:
            z[9] = ".heehhheeh."
        oben = GRUND - 2 * FUSS - hebt
        for r, zeile in enumerate(z):
            for c, art in enumerate(zeile):
                if art != ".":
                    w.rechteck(m - 11 + 2 * c + ruck, oben + 2 * r, 2, 2, FB[art])
    w.rechteck(-32, GRUND, 190, 2, SCHNEE)
    w.rechteck(-32, GRUND + 2, 190, 20, SCHNEE_D)
    return w


def zeile_bei(x):
    """Bühnenzeile, auf der die Maus bei der Spalte x steht (Mützen noch im Schnee)."""
    y = GRUND - 1
    for m in MITTEN:
        c = math.floor((x - m + 11) / 2)
        if 0 <= c < 11:
            for r in range(FUSS):
                if WICHTEL[r][c] != ".":
                    y = min(y, GRUND - 2 * FUSS + 2 * r - 1)
                    break
    return y


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, HIMMEL)


def extra(bild, f, leer):
    ruck = 1 if RUCK <= f < HOCH and (f // 2) % 2 else 0
    hebt = round(14 * weich(f, HOCH, OBEN))
    wach = [f >= AUGEN + 7 * n and (f + 17 * n) % 48 > 4 for n in range(3)]
    welt = baue(hebt, wach, False, ruck)
    # die Maus wandert bis auf den Gipfel des mittleren Bergs, den ersten überquert sie ganz
    x = -8 + (MITTEN[1] + 8) * min(1, max(0, f - 2) / (RUCK - 14))
    y = zeile_bei(x) if f < RUCK else zeile_bei(MITTEN[1]) - hebt
    if f >= RUCK:
        x = MITTEN[1]
    q = weich(f, HOCH, OBEN + 8)                        # der Blick geht zurück, bis alle drei zu sehen sind
    p = 1 / (1 + q)
    # nah: der Blick folgt der Maus sanft hinauf und hinunter
    hoehe = min(sum(zeile_bei(x + d + e) for e in range(-6, 7)) / 13 for d in (-4, 0, 4))
    mx, my = max(24, x), min(GRUND - 5, hoehe + 1, y + 3)
    mx, my = mx + (63 - mx) * q, my + (14 - my) * q
    mx, my = round(mx * 2) / 2, round(my * 2) / 2
    blick_auf(bild, welt, mx, my, p)
    sx, sy = 31.5 + (x - mx) * p, 7.5 + (y + 0.5 - my) * p
    if p > 0.62:
        maus(bild, round(sx), round(sy), f)
    else:                                               # von weitem ist sie winzig
        sx, sy = round(sx), max(2, math.ceil(sy))
        bild.rechteck(sx - 1, sy - 1, 3, 2, (150, 158, 206))
        bild.setze(sx - 1, sy - 2, (255, 120, 160))
        bild.setze(sx + 1, sy - 2, (255, 120, 160))
        if (f // 10) % 4:
            bild.setze(sx + 1, sy - 1, (18, 12, 34))
    if RUCK + 4 <= f < HOCH + 6:
        ausruf(bild, 40, 1)
    if f >= AUGEN + 22:                                 # Herzen steigen zu ihr auf
        hy = 1 + (f // 10) % 2
        for dx, dy in ((0, 0), (2, 0), (0, 1), (1, 1), (2, 1), (1, 2)):
            bild.setze(41 + dx, hy + dy, (255, 80, 130))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 180)
