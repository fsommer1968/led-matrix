"""Eine 3 und eine 2 leuchten in der Silvesternacht, doch die 1 fehlt, und niemand kann zu Ende zählen. Der Bär schaut ratlos auf die Lücke, und die Maus setzt sich auf die gelbe Bank. Da schaut sie hinunter und merkt, dass die Bank die 1 ist, die umgefallen im Schnee liegt. Sie hüpft herunter, die 1 springt an ihren Platz, 3, 2, 1 leuchten der Reihe nach auf, und das Feuerwerk platzt."""
import math

from szene import szene
from _beiwerk import ausruf, frage
from _form import mal, strich
from _fundstuecke import DREI, ZWEI
from _gestalten import huepft, maus
from _krimskrams import dreh, schneestaub, wegpunkt
from _kramkiste import winternacht
from _raffen import gerafft
from _strahlen import strahlen
from _wunderkammer import schaubaer

NAME = "bank_ist_die_eins"
TITEL = "Wo ist die Eins?"
MODELL = "Opus 5.6"

GELB, HIMMEL = (255, 214, 60), (14, 22, 84)
EINS = ["..yy..", ".yyy..", "yyyy..", "yyyy..", "..yy..", "..yy..", "..yy..", "..yy..", "yyyyyy", "yyyyyy"]
LAUF, SITZT, SCHAUT, HOPP, HEBT, STEHT, ZAEHLT, KNALL, ENDE = 14, 62, 88, 112, 128, 146, 156, 186, 262
XD, XZ, XE, BANK = 18, 29, 40, 52                       # 3, 2, Lücke für die 1, Bank


def hinten(bild, f, leer):
    winternacht(bild, leer, ((11, 2), (47, 1), (62, 4)))


def extra(bild, f, leer):
    froh = f >= KNALL
    # beim Zählen leuchten sie der Reihe nach auf
    dran = (f - ZAEHLT) // 10 if ZAEHLT <= f < KNALL else -1
    for k, (z, x) in enumerate(((DREI, XD), (ZWEI, XZ))):
        hop = 2 if dran == k else huepft(f + 5 * k, 1, 9) if froh else 0
        mal(bild, x + 0.5, 13 - hop, z, {"y": (255, 250, 200) if dran == k else GELB})
    # die Lücke: ein blasser Schatten der 1 blinkt
    if f < HEBT + 6 and (f // 12) % 3:
        mal(bild, XE, 13, EINS, {"y": (54, 66, 150)})
    # die Bank steht auf und ist die 1
    if f < HEBT:
        dreh(bild, BANK + 0.5, 10.5, EINS, {"y": GELB}, -math.pi / 2)
    elif f < STEHT:
        p = (f - HEBT) / (STEHT - HEBT)
        p = p * p * (3 - 2 * p)
        x = BANK + 0.5 + (XE - 0.5 - BANK - 0.5) * p
        y = 10.5 - 2 * p - 1.6 * math.sin(p * math.pi)
        w = -math.pi / 2 * (1 - p)                      # im Kippen ist sie nur ein dicker Balken
        c, s = math.cos(w), math.sin(w)
        y = min(9, max(5.5, y))
        for (ax, ay), (ex, ey) in (((0, -4), (0, 4)), ((-1, -4), (-1, 4))):
            strich(bild, [(x - 0.5 + ax * c - ay * s, y - 0.5 + ax * s + ay * c), (x - 0.5 + ex * c - ey * s, y - 0.5 + ex * s + ey * c)], GELB, 2)
        for r in (14, 15):
            bild.px[r] = list(leer.px[r])
    else:
        hop = 2 if dran == 2 else huepft(f + 10, 1, 9) if froh else 0
        mal(bild, XE, 13 - hop, EINS, {"y": (255, 250, 200) if dran == 2 else GELB})
        schneestaub(bild, XE, 13, f - STEHT, 4)
    # der Bär steht ratlos vor der Lücke
    schaubaer(bild, 6, 13 - (huepft(f, 2, 9) if froh else 0), f, blick=0 if froh else 1, froh=froh, staunt=HEBT <= f < STEHT)
    if 24 <= f < SCHAUT:
        frage(bild, 5, 1)
    # die Maus sitzt auf der Bank, schaut hinunter und springt herab
    if f < SITZT:
        p = max(0, (f - LAUF) / (SITZT - LAUF))
        mx = 70 - 18 * min(1, p * 1.15)
        my = 13 if p < 0.24 else 9
        links, hop = True, (f // 3) % 2 if p < 0.87 else 0
    elif f < HOPP:
        mx, my, links, hop = BANK, 9, True, 0
    else:
        p = min(1, (f - HOPP) / 12)
        mx, my, links = BANK + 8 * p, 9 + 4 * p - 6 * p * (1 - p), True
        hop = huepft(f + 4, 1, 9) if froh else 0
    if SCHAUT <= f < HOPP:                              # sie beugt sich vor und staunt
        hop = 2 if SCHAUT + 6 <= f < SCHAUT + 12 else 0
        if f >= SCHAUT + 6:
            ausruf(bild, BANK - 6, 2)
        if (f // 5) % 2:
            for x in range(BANK - 5, BANK + 6):         # die Bank glänzt auf
                for y in range(8, 14):
                    if bild.hole(x, y) == GELB:
                        bild.setze(x, y, (255, 246, 180))
    maus(bild, mx, round(my) - hop, f, links=links, schal=(255, 90, 110))
    strahlen(bild, f, KNALL, 50, 4, ((255, 250, 210), (255, 90, 120)), 4, HIMMEL, 20)
    strahlen(bild, f, KNALL + 19, 50, 4, ((255, 250, 210), (110, 236, 130)), 4, HIMMEL, 20)
    strahlen(bild, f, KNALL + 38, 50, 4, ((255, 250, 210), (110, 200, 255)), 4, HIMMEL, 20)
    strahlen(bild, f, KNALL + 57, 50, 4, ((255, 250, 210), (255, 214, 60)), 4, HIMMEL, 20)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
