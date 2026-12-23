"""Der Rabe hat Durst, doch das Wasser steht so tief im Krug, dass er mit dem Schnabel nicht hinkommt, da wirft er einen Stein nach dem anderen hinein, und das Wasser steigt und steigt. Als es endlich oben ist, springt ein Frosch mit Schwimmring hinein und schlürft es ihm mit dem Strohhalm weg, bis es wieder ganz unten steht."""
from szene import szene
from _beiwerk import ausruf, tropfen
from _buehne import draussen, huepft, weich
from _figurinen import bogen
from _form import mal
from _raffen import gerafft
from _stell import platzer, zu

NAME = "rabenkrug"
TITEL = "Der durstige Rabe"
MODELL = "Opus 5.6"

HIMMEL = (120, 180, 246)
GLAS, GLAS_H, WASSER, WASSER_H = (232, 244, 255), (255, 255, 255), (30, 100, 220), (120, 200, 255)
STEIN, STEIN_H = (112, 112, 140), (176, 180, 206)
RABE = ["..rrrr....", ".rrrwrg...", ".rrrrrrggg", "rrrrrr....", "rrrrrrr...", "rrrrrrr...", "dd.rrr....", "...g.g...."]
STAUNT = ["..rrrr..gg", ".rrrwrgg..", ".rrrrrr...", "rrrrrrgg..", "rrrrrrr.gg", "rrrrrrr...", "dd.rrr....", "...g.g...."]
RF = {"r": (40, 36, 74), "w": (255, 255, 255), "g": (255, 170, 40), "d": (80, 74, 124)}
FROSCH = [".gg..gg.", "gwkggwkg", "gggggggg", "grrrrrrg", ".gggggg."]
FF = {"g": (60, 190, 80), "w": (255, 255, 255), "k": (16, 20, 44), "r": (230, 60, 90)}
X0, X1 = 29, 44                                         # Innenraum des Krugs
STUMPF = 14
PICKT, WUERFE = 14, (44, 70, 96, 122)              # hier fliegt je ein Stein
OBEN_, KOMMT, DRIN, SCHLUERFT, LEER, ENDE = 140, 146, 160, 172, 222, 254


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL)
    for b in (bild, leer):
        b.rechteck(STUMPF - 6, 10, 11, 4, (170, 104, 66))   # Baumstumpf
        b.rechteck(STUMPF - 6, 10, 11, 1, (244, 248, 255))


def spiegel(f):
    """Zeile des Wasserspiegels: 12 (unten) bis 6 (oben)."""
    y = 12.0
    for t in WUERFE:
        y -= 1.5 * weich(f, t + 14, t + 20)
    return y + 6 * weich(f, SCHLUERFT, LEER)


def rabe(b, x, y, f, staunt=False, neigt=0, stein=False):
    z = list(STAUNT if staunt else RABE)
    if zu(f, 46, 9):
        z[1] = z[1].replace("w", "r")
    if neigt:                                           # beugt sich über den Rand
        z = [".........."] * neigt + z[: 8 - neigt - 1] + z[7:]
        z = z[:8]
    mal(b, x, y, z, RF)
    if stein:
        kiesel(b, x + 6, y - 4 + neigt)


def kiesel(b, x, y):
    x, y = round(x), round(y)
    b.rechteck(x - 1, y - 1, 3, 2, STEIN)
    b.rechteck(x - 1, y - 1, 2, 1, STEIN_H)


def extra(bild, f, leer):
    # der Krug mit Wasser und Steinen
    sy = round(spiegel(f))
    bild.rechteck(X0, sy, X1 - X0 + 1, 14 - sy, WASSER)
    bild.rechteck(X0, sy, X1 - X0 + 1, 1, WASSER_H)
    liegen = ((31, 13), (35, 13), (39, 13), (43, 13))
    for n, t in enumerate(WUERFE):
        if f >= t + 14:                                 # er sinkt auf den Grund
            zx, zy = liegen[n]
            p = min(1, (f - t - 14) / 8)
            kiesel(bild, zx, 7 + (zy - 7) * p)
    # der Frosch im Schwimmring
    if KOMMT <= f < DRIN:
        x, y = bogen((f - KOMMT) / (DRIN - KOMMT), 74, 12, 37, 5, 1.5)
        frosch(bild, x, y, f)
    elif f >= DRIN:
        y = spiegel(f) - 1
        frosch(bild, 37, y, f, halm=f >= SCHLUERFT - 6, saugt=SCHLUERFT <= f < LEER, froh=f >= LEER)
        if f < DRIN + 12:
            platzer(bild, f, DRIN, 37, 6, WASSER_H, 7, 12)
    # die Wände des Krugs
    bild.rechteck(X0 - 1, 5, 1, 9, GLAS)
    bild.rechteck(X1 + 1, 5, 1, 9, GLAS)
    bild.rechteck(X0 - 1, 14, X1 - X0 + 3, 1, GLAS)
    bild.rechteck(X0 - 2, 4, 2, 1, GLAS_H)
    bild.rechteck(X1 + 1, 4, 2, 1, GLAS_H)
    for x, y, h in ((X1 + 2, 6, 1), (X1 + 3, 6, 5), (X1 + 2, 10, 1)):
        bild.rechteck(x, y, 1, h, GLAS)                 # der Henkel
    if (f // 12) % 2 == 0:
        bild.rechteck(X0 + 1, 7, 1, 2, GLAS_H)
    # der Rabe
    if f < PICKT:
        rabe(bild, STUMPF, 9, f)
    elif f < WUERFE[0] - 8:                             # er kommt nicht hinunter
        n = 2 if (f // 6) % 2 else 1
        rabe(bild, STUMPF + 6, 9, f, neigt=n)
        tropfen(bild, f, 12, 2, (60, 110, 230), -1)
    elif f < WUERFE[-1] + 14:
        stein = False
        x, n = STUMPF, 0
        for t in WUERFE:
            if t - 8 <= f < t:
                stein, n = True, 0
                x = STUMPF + 2
        rabe(bild, x, 9 - (1 if any(t <= f < t + 6 for t in WUERFE) else 0), f, stein=stein)
        for t in WUERFE:
            if t <= f < t + 14:
                bx, by = bogen((f - t) / 14, STUMPF + 7, 5, 36, 7, 1.2)
                kiesel(bild, bx, by)
    else:
        froh = f < DRIN - 4
        rabe(bild, STUMPF, 9 - (huepft(f, 1, 7) if froh else 0), f, staunt=not froh)
        if DRIN <= f < DRIN + 26:
            ausruf(bild, 24, 0, (255, 90, 30))
    # die übrigen Steine neben dem Stumpf
    rest = sum(f < t - 8 for t in WUERFE)
    for k in range(rest):
        kiesel(bild, (1, 5, 3, 3)[k], (13, 13, 11, 9)[k])


def frosch(b, x, y, f, halm=False, saugt=False, froh=False):
    x, y = round(x), round(y)
    z = list(FROSCH)
    if zu(f, 40, 6) or froh and (f // 9) % 2:
        z[1] = "gggggggg"
    if halm:
        z[3] = "ggggggkg"
    mal(b, x, y, z, FF)
    for q in range(-6, 7):                              # der Schwimmring
        b.setze(x + q, y + 1, (255, 60, 90) if (q // 2) % 2 else (255, 255, 255))
    if halm:
        b.linie(x + 2, y - 1, x + 5, y - 3, (255, 230, 90))
        b.linie(x + 5, y - 2, x + 5, y + 2, (255, 230, 90))
        if saugt and (f // 3) % 2:
            b.setze(x + 5, y - 1, WASSER_H)
            b.setze(x + 4, y - 3 + 1, WASSER_H)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
