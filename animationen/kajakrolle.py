"""Der Pinguin paddelt im roten Kajak zwischen den Eisschollen, kippt um und kommt mit einem Fisch im Schnabel wieder hoch, beim zweiten Mal sitzt ihm ein Krebs auf dem Kopf. Beim dritten Mal sitzt auf einmal die Robbe im Kajak und paddelt vergnügt davon, und der Pinguin schaut ihr aus dem Wasser nach."""
import math

from basis import mischen
from szene import szene
from _beiwerk import ausruf, frage
from _buehne import weich
from _form import mal
from _manege import herzen
from _raffen import gerafft
from _stell import zu

NAME = "kajakrolle"
TITEL = "Einmal rundherum im Kajak"
MODELL = "Opus 5.6"

HIMMEL, WASSER, WELLE, EIS, EIS_D = (120, 180, 240), (20, 84, 200), (90, 160, 240), (246, 250, 255), (180, 206, 246)
WZ = 10                                                 # Wasserlinie
BOOT = ["rrrrrrrrrrrrrrrrrrr", ".wwwwwwwwwwwwwwwww.", "...rrrrrrrrrrrrr..."]
PIN = ["......kkkkk........", ".....kkkkkkk.......", ".....kwkwkoo.......", ".....kwwwwwk.......", ".....kwwwwwk.......", ".....kwwwwwk......."]
ROB = ["......ggggg........", ".....ggggggg.......", ".....gkggkgg.......", "....gmmmnmmmg......", "....ggmmmmmgg......", "....ggggggggg......"]
F = {"r": (235, 45, 60), "w": (255, 255, 255), "k": (44, 50, 104), "o": (255, 150, 30), "g": (140, 150, 190), "m": (205, 212, 238), "n": (30, 24, 50), "f": (255, 110, 170), "c": (255, 90, 60)}
ROLLEN = ((40, 66), (96, 122), (152, 180))
WEG, ENDE = 204, 254


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, WZ, HIMMEL)
        b.rechteck(0, WZ, 64, 16 - WZ, WASSER)
        b.rechteck(0, WZ, 64, 1, WELLE)
        for x, w in ((0, 9), (57, 7)):                  # Eisschollen
            b.rechteck(x, WZ - 2, w, 3, EIS)
            b.rechteck(x, WZ + 1, w - 1 if x == 0 else w, 2, EIS_D)
        b.rechteck(20, 1, 9, 2, (225, 240, 255))


def besatzung(robbe, blick, schaut):
    z = list(ROB if robbe else PIN)
    if blick:
        z[2] = z[2].replace("w", "k") if not robbe else ".....gggggg........"
        if not robbe:
            z[2] = ".....kkkkkoo......."
    return z


def kajak(b, x, f, winkel, robbe=False, paddelt=True, augen_zu=False):
    """Kajak samt Insasse, um die Wasserlinie gedreht; was unter Wasser ist, schimmert blau."""
    oben = besatzung(robbe, augen_zu, 0)
    teile = oben + BOOT + ["." * 19] * 5                # die Bootsmitte liegt genau in der Mitte (Zeile 7 von 0 bis 13)
    hoch, breit = len(teile), 19
    c, s = math.cos(winkel), math.sin(winkel)
    for py in range(0, 16):
        for px in range(round(x) - 12, round(x) + 13):
            u, v = px - round(x), py - WZ
            ix, iy = round(c * u + s * v + 9), round(-s * u + c * v + 7)
            if 0 <= iy < hoch and 0 <= ix < breit and teile[iy][ix] != ".":
                farbe = F[teile[iy][ix]]
                b.setze(px, py, mischen(WASSER, farbe, 0.42) if py > WZ + 1 else farbe)
    if not winkel and paddelt:                          # das gelbe Paddel
        h = round(2 * math.sin(f * 0.3))
        b.linie(round(x) - 8, 7 + h, round(x) + 9, 7 - h, (255, 215, 80))
        for dx, dy in ((-8, h), (9, -h)):
            b.rechteck(round(x) + dx - 1, 7 + dy, 2, 2, (255, 215, 80))
            if dy > 1:
                b.setze(round(x) + dx, WZ - 1, (255, 255, 255))


def fisch(b, x, y):
    b.rechteck(x, y, 4, 2, F["f"])
    b.setze(x + 4, y - 1, F["f"])
    b.setze(x + 4, y + 2, F["f"])
    b.setze(x + 1, y, (30, 20, 40))


def krebs(b, x, y, f):
    b.rechteck(x - 2, y, 5, 2, F["c"])
    b.setze(x - 1, y, (30, 20, 40))
    b.setze(x + 1, y, (30, 20, 40))
    s = (f // 6) % 2                                    # er klappert mit den Scheren
    b.setze(x - 3, y, F["c"])
    b.setze(x + 3, y, F["c"])
    b.rechteck(x - 4, y - 1, 1 + s, 1, F["c"])
    b.rechteck(x + 4 - s, y - 1, 1 + s, 1, F["c"])


def ort(f):
    x = 20 + 6 * weich(f, 8, 38) + 6 * weich(f, 72, 94) + 4 * weich(f, 126, 150)
    if f >= WEG:
        x += 50 * weich(f, WEG, ENDE + 6)
    return x


def extra(bild, f, leer):
    x = ort(f)
    robbe = f >= ROLLEN[2][0] + 14
    winkel = 0
    for t0, t1 in ROLLEN:
        if t0 <= f < t1:
            winkel = 2 * math.pi * weich(f, t0, t1)
    rollt = winkel != 0
    zu_ = zu(f, 46, 10)
    kajak(bild, x, f, winkel, robbe, paddelt=not rollt and (f < ROLLEN[2][0] or f > WEG), augen_zu=zu_)
    rx = round(x)
    if rollt:                                           # es spritzt
        for k in range(6):
            if (f // 2 + k) % 3 == 0:
                bild.setze(rx - 11 + 4 * k + (k > 2) * 2, WZ - 2 - (k * 2) % 4, (255, 255, 255))
    if ROLLEN[0][1] <= f < ROLLEN[1][0] - 2:            # ein Fisch im Schnabel
        fisch(bild, rx + 3, 5)
        bild.setze(rx + 2, 5, F["o"])
    if ROLLEN[1][1] <= f < ROLLEN[2][0]:                # ein Krebs auf dem Kopf
        krebs(bild, rx - 1, 1, f)
    for t0, t1 in ROLLEN[:2]:
        if t1 <= f < t1 + 14:
            ausruf(bild, rx + 9, 0)
    if ROLLEN[2][1] - 4 <= f:                           # und wo ist der Pinguin?
        px = 14
        y = WZ + 1 - round(4 * weich(f, ROLLEN[2][1] - 4, ROLLEN[2][1] + 6)) + (f // 10) % 2
        z = [r[5:13] for r in PIN[:4]]
        if zu_:
            z[2] = "kkkkkoo."
        mal(bild, px, y + 3 if y > WZ - 2 else WZ + (f // 10) % 2, z, F)
        bild.rechteck(px - 6, WZ + 1, 12, 1, WELLE)
        if f < WEG + 4:
            frage(bild, px - 8, 0)
            ausruf(bild, rx + 10, 0)
        else:
            herzen(bild, f, WEG + 6, ((rx - 12, 4),))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
