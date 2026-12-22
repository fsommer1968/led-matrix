"""Der Elefant spritzt mit dem Rüssel einen hohen Wasserstrahl in die Luft, da ist es so kalt, dass der ganze Bogen gefriert. Verdutzt hängt er mit dem Rüssel daran fest, und die Mäuse rutschen jubelnd darauf hinunter."""
from szene import eff, szene
from _buehne import draussen, huepft, weich
from _form import glanz, mal, strich
from _gestalten import maus
from _raffen import gerafft
from _stell import zu

NAME = "eisbogen"
TITEL = "Der Eisbogen"
MODELL = "Opus 5.6"

HIMMEL = (26, 40, 124)
ELEFANT = [".....bbbbbbb.....", "..bbbbbbbbbbbbbb.", "bbbbbbbbeeeebbkbb", "bbbbbbbbeeeebbbbb", "bbbbbbbbeeeebbbzz", "dbbbbbbbbeebbbbz.", "dbbbbbbbbbbbbb...", ".bbb...bbb.......", ".ddd...ddd......."]
EF = {"b": (150, 166, 212), "e": (236, 160, 190), "k": (20, 16, 40), "d": (104, 118, 172), "z": (250, 250, 240)}
WASSER, WASSER_H, EIS, EIS_H, EIS_D = (50, 130, 250), (150, 210, 255), (190, 232, 255), (255, 255, 255), (110, 170, 235)
EX = 9                                                  # Mitte des Elefanten
RX, RY = 20, 6                                          # Rüsselspitze
SPRITZT, VOLL, FRIERT, FEST, RUTSCHT, ENDE = 28, 58, 74, 104, 128, 254


def _bogen():
    """Wasserbogen von der Rüsselspitze bis in den Schnee, Pixel für Pixel."""
    p = []
    for k in range(121):
        q = k / 120
        x = RX + 1 + 38 * q
        y = RY - 8 * q + 15 * q * q
        o = (round(x), round(y))
        if not p or o != p[-1]:
            p.append(o)
    return p


BOGEN = _bogen()


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL)
    for b in (bild, leer):
        for x, y in ((3, 1), (61, 3)):
            b.setze(x, y, (160, 175, 235))


def ruessel(bild, f, spannt):
    """Dicker Rüssel von der Stirn hinauf zum Strahl."""
    dx = (1 if (f // 2) % 2 else 0) if spannt else 0
    strich(bild, [(EX + 7 - dx, 8), (EX + 9, 9), (EX + 11, 8), (EX + 11, RY)], EF["b"], 2)
    bild.rechteck(EX + 11, RY - 1, 2, 1, EF["d"])


def extra(bild, f, leer):
    n = len(BOGEN)
    # der Strahl wächst, dann gefriert er von hinten nach vorn
    laenge = int(n * weich(f, SPRITZT, VOLL)) if f >= SPRITZT else 0
    eis = int(n * weich(f, FRIERT, FEST)) if f >= FRIERT else 0
    for k, (x, y) in enumerate(BOGEN[:laenge]):
        if k >= n - eis:
            bild.setze(x, y, EIS_H if (k // 4) % 3 == 0 else EIS)
            bild.setze(x, y + 1, EIS_D)
        else:
            hell = (k - f) % 7 < 2
            bild.setze(x, y, WASSER_H if hell else WASSER)
            bild.setze(x, y + 1, WASSER)
    if SPRITZT + 20 < f < FRIERT:                       # unten spritzt es
        for k in range(5):
            u = (f + 3 * k) % 9
            bild.setze(58 + (k - 2) * u * 0.6, 12 - u * 0.5, WASSER_H)
    if eis >= n:
        for x, y in ((36, 6), (50, 8)):
            glanz(bild, f, x, y, EIS_H)
    # der Elefant
    spannt = FEST <= f < RUTSCHT and (f // 8) % 2 == 0
    z = list(ELEFANT)
    if zu(f, 55, 12) or f > RUTSCHT + 60 and (f // 12) % 2 or spannt:
        z[2] = z[2].replace("k", "b")
    kommt = weich(f, 0, 18)
    x = EX - 20 * (1 - kommt) - (1 if spannt and (f // 2) % 2 else 0)
    mal(bild, x, 13 - (1 if f < 18 and (f // 4) % 2 else 0), z, EF)
    if f >= 18:
        ruessel(bild, f, spannt)
    else:
        strich(bild, [(round(x) + 8, 8), (round(x) + 9, 10), (round(x) + 9, 12)], EF["b"], 2)
    # drei Mäuse: über seinen Rücken hinauf und den Bogen hinunter
    for m in range(3):
        t = RUTSCHT + 26 * m
        if f < t - 20:
            continue
        if f < t:                                       # läuft auf dem Rücken nach vorn
            q = (f - t + 20) / 20
            maus(bild, -4 + 24 * q, 4, f, versatz=5 * m)
        elif f < t + 34:                                # hui
            q = ((f - t) / 34) ** 1.4
            i = min(n - 1, int(q * n))
            bx, by = BOGEN[i]
            maus(bild, bx, by - 1, f, versatz=5 * m)
        else:                                           # steht unten im Schnee und hüpft
            zx = (31, 38, 45)[m]
            q = weich(f, t + 34, t + 48)
            maus(bild, 58 + (zx - 58) * q, 13 - huepft(f + 4 * m, 2, 7), f, links=q < 1, versatz=5 * m)


bilder = gerafft(szene("kammer", [], [eff("ausruf", FEST + 2, 14, 25, 0), eff("herz", ENDE - 40, 24, 12, 3)], ende=ENDE, hinten=hinten, extra=extra), 220)
