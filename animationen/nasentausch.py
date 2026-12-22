"""Das Rentier rutscht auf dem Eis aus und prallt mit dem Schneemann zusammen, und als sich der Schnee legt, trägt der Schneemann die leuchtende rote Nase und das Rentier die Möhre. Da wird eben der Schneemann vor den Schlitten gespannt und fliegt los, und das Rentier sitzt hinten und knabbert."""
import math

from szene import szene
from _beiwerk import ausruf, frage
from _buehne import scheibe, weich
from _form import mal, strich
from _raffen import gerafft
from _stell import zu

NAME = "nasentausch"
TITEL = "Die vertauschten Nasen"
MODELL = "Opus 5.6"

NACHT, EIS, EIS_H = (20, 30, 100), (150, 205, 250), (235, 246, 255)
RENTIER = ["....g.g.g..g", ".....gg.g.gg", "......g.ggg.", ".....bbbb...", "....bbbwk...", "....bbbbbb..", "....bbbbbb..", "bbbbbbbbmm..", "wbbbbbb.....", ".bbbbbb.....", ".b.b.b.b....", ".d.d.d.d...."]
RF = {"g": (240, 214, 150), "b": (206, 132, 68), "w": (255, 255, 255), "k": (24, 14, 34), "m": (240, 200, 150), "d": (120, 72, 50)}
MANN = ["..zzzz...", "..zzzz...", ".zzzzzz..", "..wwww...", ".wkwwkw..", ".wwwwww..", "..wmmw...", ".wwwwww..", "wwwwwwww.", "wwwwwwww.", "wwwwwwww.", ".wwwwww.."]
SF = {"z": (70, 74, 140), "w": (250, 252, 255), "k": (24, 14, 34), "m": (90, 90, 130)}
ROT, MOEHRE = (255, 30, 50), (255, 140, 30)
MX = 47                                                 # Schneemann
RUTSCHT, PRALLT, LEGT, SCHNITT, ENDE = 34, 54, 78, 140, 254


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, NACHT)
        for x, y in ((6, 2), (24, 1), (60, 4)):
            b.setze(x, y, (180, 190, 240))
    boden(leer)
    if f < SCHNITT:
        boden(bild)


def boden(b):
    b.rechteck(0, 14, 64, 1, EIS_H)
    b.rechteck(0, 15, 64, 1, EIS)


def nase(bild, x, y, art, f, s=1):
    """Rote Leuchtnase (2×2 mit Schein) oder Möhre (3 lang); s = Blickrichtung."""
    x, y = round(x), round(y)
    if art == "rot":
        if (f // 7) % 2:                                # sie blinkt
            for dx, dy in ((-1, 0), (-1, 1), (2, 0), (2, 1), (0, -1), (1, -1), (0, 2), (1, 2)):
                bild.setze(x + dx, y + dy, (190, 40, 90))
        bild.rechteck(x, y, 2, 2, ROT)
        bild.setze(x, y, (255, 150, 150))
    else:
        for k in range(4):
            bild.rechteck(x + s * k, y, 1, 2 if k < 2 else 1, MOEHRE)


def rentier(bild, x, y, f, art, beine=0, zu_=False):
    z = list(RENTIER)
    if zu_ or zu(f, 48, 14):
        z[4] = "....bbbbb..."
    if beine == 1:
        z[-2], z[-1] = "b..b..b.b...", "d..d..d.d..."
    elif beine == 2:                                    # alle viere von sich
        z[-2], z[-1] = "bb.b..b.bb..", "d.........d."
    mal(bild, x, y, z, RF)
    nase(bild, x + 4, round(y) - 6, art, f)


def mann(bild, x, y, f, art, links=True, weit=False, lacht=False):
    z = list(MANN)
    if zu(f, 52, 30):
        z[4] = ".wwwwww.."
    if lacht:
        z[6] = "..kmmk..."
    mal(bild, x, y, z, SF)
    if art == "rot":
        nase(bild, round(x) - 1 - (1 if links else -1), round(y) - 7, art, f)
    else:
        nase(bild, round(x) - (2 if links else 0), round(y) - 7, art, f, -1 if links else 1)


def wolke(bild, u):
    """Der Schnee stiebt beim Aufprall: eine dicke Wolke, die sich langsam legt."""
    for k in range(11):
        w = k * 2 * math.pi / 11
        p = min(1, u / 8)
        x, y = 40 + 11 * p * math.cos(w), 8 + 5 * p * math.sin(w)
        r = 3.6 - max(0, u - 10) * 0.25
        if r > 0.4:
            scheibe(bild, x, min(y, 13 - r), r, (240, 246, 255) if k % 3 else (190, 206, 246))
    if u < 14:
        scheibe(bild, 40, 8, 5, (240, 246, 255))


def extra(bild, f, leer):
    if f >= SCHNITT:
        flug(bild, f - SCHNITT)
        return
    if f < RUTSCHT:                                     # trabt heran
        x = -8 + 22 * f / RUTSCHT
        mann(bild, MX, 13, f, "moehre")
        rentier(bild, x, 13 - (f // 4) % 2, f, "rot", beine=(f // 4) % 2)
    elif f < PRALLT:                                    # und rutscht aus
        x = 14 + 21 * (f - RUTSCHT) / (PRALLT - RUTSCHT)
        mann(bild, MX, 13, f, "moehre")
        rentier(bild, x + (f // 2) % 2, 13, f, "rot", beine=2)
        ausruf(bild, 54, 1)
        for k in range(3):
            bild.setze(x - 8 - 3 * k, 13 - k % 2, EIS_H)
    else:
        u = f - PRALLT
        zurueck = 5 * weich(u, 0, 14)
        wackelt = (f // 2) % 2 if u < 24 else 0
        froh = f > LEGT + 34
        mann(bild, MX + 1 + wackelt, 13, f, "rot", lacht=froh)
        rentier(bild, 31 - zurueck, 13, f, "moehre")
        if u < 24:
            wolke(bild, u)
        if LEGT + 6 <= f < LEGT + 34:                   # beide schielen auf ihre Nasen
            if (f // 8) % 2:
                frage(bild, 37, 1)
            else:
                frage(bild, 54, 1)


def flug(bild, u):
    """Hoch über den Hügeln: vorn leuchtet der Schneemann, hinten knabbert das Rentier."""
    for k in range(5):                                  # verschneite Hügel ziehen vorbei
        x = (k * 20 - u * 0.6) % 90 - 16
        for d, h in ((0, 1), (2, 2)):
            bild.rechteck(round(x) + d, 16 - h, 14 - 2 * d, 1, (190, 208, 246))
    p = weich(u, 0, 26)
    y = round(1.2 * math.sin(u * 0.13))
    x = -30 + 34 * p
    sx = x + 11                                         # Schlitten
    boden_ = 12 - y
    # das Rentier sitzt im Schlitten
    z = [r for r in RENTIER[:10]]
    if (u // 5) % 2:
        z[7] = "bbbbbbbmm..."
    if zu(u, 44, 14):
        z[4] = "....bbbbb..."
    mal(bild, sx - 1, boden_ - 2, z, RF)
    rest = max(0, 4 - u // 26)                          # und knabbert seine Nase auf
    for k in range(rest):
        bild.rechteck(round(sx + 3 + k), boden_ - 6, 1, 2 if k < 2 else 1, MOEHRE)
    bild.rechteck(round(sx) - 8, boden_ - 4, 15, 4, (220, 40, 70))
    bild.rechteck(round(sx) - 8, boden_ - 4, 15, 1, (255, 210, 80))
    bild.rechteck(round(sx) - 9, boden_ - 6, 2, 3, (220, 40, 70))
    bild.rechteck(round(sx) - 8, boden_ + 1, 17, 1, (255, 210, 80))
    bild.setze(round(sx) + 9, boden_, (255, 210, 80))
    # der Schneemann zieht
    mx = x + 45
    strich(bild, [(sx + 7, boden_ - 2), (mx - 4, 9 - y)], (255, 210, 80))
    ym = 13 - y - (1 if (u // 6) % 2 else 0)
    mann(bild, mx, min(13, ym), u, "rot", links=False, lacht=True)
    bild.rechteck(round(mx) - 4, min(13, ym) - 4, 7, 1, (255, 210, 80))
    for k in range(3):                                  # Glitzerspur
        if (u // 3 + k) % 3 == 0:
            bild.setze(sx - 11 - 3 * k, boden_ - 1 + k % 2, (255, 240, 160))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 232)
