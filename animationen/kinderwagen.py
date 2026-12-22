"""Das alte Jahr mit dem langen weißen Bart schiebt mühsam das kleine neue Jahr im Kinderwagen durch den Schnee und kann nicht mehr, da schlägt es Mitternacht. Das Baby hüpft heraus, setzt den Alten in den Wagen, steckt ihm den Schnuller in den Mund und saust mit ihm durch das Feuerwerk davon."""
import math

from szene import szene
from _beiwerk import herz, tropfen
from _buehne import draussen, huepft, scheibe, weich
from _figurinen import bogen
from _form import mal, strich
from _raffen import gerafft
from _stell import zu
from _strahlen import strahlen

NAME = "kinderwagen"
TITEL = "Das alte und das neue Jahr"
MODELL = "Opus 5.6"

NACHT = (22, 28, 100)
ALT = ["..www..", ".wwwww.", ".whhhh.", ".hhkhk.", ".hhhhnn", ".wwwww.", ".vwwww.", "vvwwwv.", "vvvwwv.", "vvvwvv.", "vvvvvv.", ".vvvvv.", ".kk.kk."]
AF = {"w": (245, 247, 255), "h": (244, 200, 165), "k": (30, 22, 50), "n": (255, 150, 130), "v": (150, 110, 230), "s": (255, 90, 120)}
BABY = ["..gg...", ".hhhh..", "hhkhkh.", "hhhhhh.", ".hssh..", ".wwww..", "hwwwwh.", ".h..h.."]
BF = {"g": (255, 205, 80), "h": (255, 212, 180), "k": (30, 22, 50), "s": (255, 80, 120), "w": (255, 255, 255)}
UX, UY = 50, 5                                          # die Uhr
SCHIEBT, MUEDE, SITZT, SCHLAEGT, HOPS, HILFT, DRIN, NUCKEL, LOS, ENDE = 8, 66, 80, 92, 104, 118, 136, 146, 156, 254


def hinten(bild, f, leer):
    draussen(bild, leer, NACHT)
    for b in (bild, leer):
        for x, y in ((5, 2), (20, 4), (34, 1), (61, 9)):
            b.setze(x, y, (180, 190, 240))
    for n in range(7):
        strahlen(bild, f, LOS - 4 + 12 * n, (12, 34, 56, 22, 46, 8, 30)[n], (4, 4, 5, 5, 4, 5, 4)[n],
                 ((255, 250, 210), ((255, 90, 120), (110, 190, 255), (255, 205, 60), (225, 120, 255), (120, 240, 140))[n % 5]), 4, NACHT, 26)


def uhr(b, f):
    """Die Turmuhr rechts: gleich ist Mitternacht."""
    b.rechteck(UX - 5, 9, 11, 5, (104, 84, 150))
    b.rechteck(UX - 5, 0, 11, 9, (104, 84, 150))
    scheibe(b, UX, UY, 4, (255, 240, 190))
    p = weich(f, 10, SCHLAEGT)
    w = -0.9 * (1 - p)
    strich(b, [(UX, UY), (UX + 3.2 * math.sin(w), UY - 3.2 * math.cos(w))], (120, 40, 60))
    strich(b, [(UX, UY), (UX, UY - 2)], (120, 40, 60))
    if SCHLAEGT <= f < LOS and (f // 4) % 2:
        for dx, dy in ((-7, -3), (-8, 0), (-7, 3), (7, -3), (8, 0), (7, 3)):
            b.setze(UX + dx, UY + dy, (255, 235, 120))


def wagen(b, x, y, links=False, f=0, dreht=0):
    """Kinderwagen, 13 breit: Korb, halbes Verdeck, Räder und Griff (hinten)."""
    x, y = round(x), round(y)
    s = -1 if links else 1
    c, d = (80, 200, 230), (40, 140, 190)
    for k, (von, br) in enumerate(((-4, 9), (-4, 9), (-3, 7))):
        b.rechteck(x + von, y - 4 + k, br, 1, c if k < 2 else d)
    for k in range(4):                                  # Verdeck vorn
        for q in range(k + 1):
            b.setze(x + s * (4 - q), y - 8 + k, d if q == k else c)
    for dx in (-3, 3):                                  # Räder
        for ax, ay in ((0, -1), (1, 0), (-1, 0), (0, 1)):
            b.setze(x + dx + ax, y - 1 + ay, (240, 240, 255))
        b.setze(x + dx, y - 1, (255, 120, 150) if (dreht // 3) % 2 else (130, 130, 180))
    strich(b, [(x - s * 4, y - 4), (x - s * 6, y - 7)], (240, 240, 255))


def alter(b, x, y, f, links=False, geht=False, muede=False, zeilen=None, schnuller=False, froh=False):
    z = list(ALT)
    if zu(f, 50, 14) or froh and (f // 9) % 2:
        z[3] = ".hhhhh."
    if muede:
        z[3] = ".hhhhh." if (f // 10) % 2 else z[3]
    if geht and (f // 6) % 2:
        z[-1] = "..kkk.."
    if schnuller:
        z[4] = ".hhhhss"
    if zeilen:
        z = z[:zeilen]
    mal(b, x, y, z, AF, links)


def baby(b, x, y, f, links=False, geht=False, froh=False, schnuller=True, zeilen=None):
    z = list(BABY)
    if zu(f, 44, 20) or froh and (f // 9) % 2:
        z[2] = "hhhhhh."
    if not schnuller:
        z[4] = ".hssh.." if froh else ".hhhh.."
    if geht and (f // 3) % 2:
        z[-1] = "h....h."
    if zeilen:
        z = z[:zeilen]
    mal(b, x, y, z, BF, links)


def extra(bild, f, leer):
    if f < LOS + 26:
        uhr(bild, f)
    # der Alte schiebt den Wagen mit dem Baby
    if f < HILFT:
        wx = -10 + 40 * min(1, max(0, (f - SCHIEBT) / (MUEDE - SCHIEBT)))
        ruckt = 0 if f >= MUEDE else (1 if (f // 9) % 2 else 0)
        wx = wx - ruckt
        if f < HOPS:
            baby(bild, wx - 1, 9 - (huepft(f, 1, 6) if f > SCHLAEGT else 0), f, zeilen=6, froh=f > SCHLAEGT)
        wagen(bild, wx, 13, f=f, dreht=f if f < MUEDE else 0)
        ax = wx - 11
        if f < SITZT:
            alter(bild, ax, 13, f, geht=f < MUEDE, muede=True)
            if f > 24:
                tropfen(bild, f, ax + 4, 3)
        else:                                           # er setzt sich erschöpft in den Schnee
            q = weich(f, SITZT, SITZT + 6)
            alter(bild, ax, 13, f, muede=True, zeilen=13 - round(3 * q))
            tropfen(bild, f, ax + 4, 5)
    if HOPS <= f < DRIN:
        x, y = bogen((f - HOPS) / 12, 29, 9, 26, 13, 4)
        if f < HILFT:
            baby(bild, x, y, f, links=True, froh=True)
        else:                                           # das Baby lupft den Alten hoch in den Wagen
            p = (f - HILFT) / (DRIN - HILFT)
            wagen(bild, 30, 13, f=f)
            ax, ay = bogen(p, 19, 13, 29, 12, 3)
            alter(bild, ax, max(10, ay), f, zeilen=10)
            if p > 0.6:
                wagen(bild, 30, 13, f=f)
            baby(bild, 24 - 5 * p, 13, f, links=False, froh=True)
    if f >= DRIN:
        u = max(0, f - LOS)
        # erst Anlauf, dann saust er im Kreis über die Bühne: rechts hinaus, links wieder herein
        x = 30 + (0.02 * u * u if u < 35 else 24.5 + 1.4 * (u - 35))
        weit = 92
        while x > 74:
            x -= weit
        if f > LOS + 66 and x > 31:                     # zuletzt bleiben sie in der Mitte stehen
            x = 31
        if halt(f):
            x = 31
        y = 13 - (1 if u and (f // 3) % 2 and not halt(f) else 0)
        sch = f >= NUCKEL
        alter(bild, x - 1, y - 3, f, zeilen=9, schnuller=sch, froh=f > LOS)
        wagen(bild, x, y, f=f, dreht=f if u else 0)
        hop = huepft(f, 2, 8) if halt(f) else 0
        baby(bild, x - 10, y - hop, f, geht=u > 0 and not halt(f), froh=f > NUCKEL, schnuller=not sch)
        if DRIN + 2 <= f < NUCKEL:                      # der Schnuller fliegt hinüber
            q = (f - DRIN - 2) / (NUCKEL - DRIN - 2)
            sx, sy = bogen(q, x - 8, 8, x + 2, 6, 2)
            bild.rechteck(round(sx), round(sy), 2, 1, AF["s"])
        if u and not halt(f):                           # Schnee stiebt
            for k in range(4):
                if (f + k) % 3:
                    bild.setze(x - 15 - 2 * k, 13 - (f + k) % 3, (255, 255, 255))
        if halt(f):
            herz(bild, 45, 2 + (f // 10) % 2)


def halt(f):
    return f > 236


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
