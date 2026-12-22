"""Der Pinguin wandert schwitzend durch die heiße Wüste und trägt einen Kühlschrank auf dem Rücken, wenn er es nicht mehr aushält, macht er die Tür auf und lässt sich anpusten. Da liegt ein erschöpftes Kamel, er reißt die Tür ganz weit auf, ein Schneesturm fegt heraus, und das Kamel rutscht vergnügt die weiße Düne hinunter."""
import math

from szene import szene
from _beiwerk import herz, tropfen
from _buehne import huepft, scheibe, weich
from _figurinen import pinguin
from _form import mal
from _raffen import gerafft
from _stell import zu

NAME = "kuehlrucksack"
TITEL = "Mit dem Kühlschrank durch die Wüste"
MODELL = "Opus 5.6"

HIMMEL, SAND, SAND_D, WEISS, WEISS_D = (70, 150, 215), (232, 170, 60), (190, 120, 40), (246, 250, 255), (170, 192, 240)
KAMEL = ["..........nn..", "...cc.cc.nckn.", "..ccccccc.cccc", ".cccccccccccc.", "ccccccccccc...", "c.cccccccc....", "..cc...cc.....", "..cc...cc....."]
KF = {"c": (244, 200, 130), "n": (190, 120, 60), "k": (30, 16, 40), "z": (255, 110, 140)}
RASTET, AUF1, ZU1, WEITER, SIEHT, STELLT, STURM, WEISS_T, KLETTERT, RUTSCHT, ENDE = 34, 42, 70, 76, 106, 114, 126, 166, 172, 200, 254


def duene(x):
    """Oberste Sandzeile in Spalte x: links flach, rechts eine Düne."""
    if x < 44:
        return 14
    return round(14 - 4.4 * math.sin(min(1, (x - 44) / 14) * math.pi / 2))


def hinten(bild, f, leer):
    front = -8 + 80 * weich(f, STURM, WEISS_T)          # bis zu dieser Spalte ist die Wüste schon weiß
    for b, fr in ((bild, front), (leer, -8)):
        b.rechteck(0, 0, 64, 16, HIMMEL)
        scheibe(b, 28, 4, 3, (255, 225, 60))
        for x in range(64):
            y = duene(x)
            w = x < fr
            b.rechteck(x, y, 1, 16 - y, WEISS_D if w else SAND_D)
            b.rechteck(x, y, 1, 1, WEISS if w else SAND)


def schrank(b, x, y, offen=0):
    """Kühlschrank, 7 breit und 10 hoch, Mitte bei x, unterste Zeile y; offen = Breite der aufgeklappten Tür."""
    x = round(x)
    b.rechteck(x - 3, y - 9, 7, 10, (236, 242, 255))
    b.rechteck(x - 3, y - 6, 7, 1, (150, 170, 220))
    b.rechteck(x + 2, y - 8, 1, 1, (90, 100, 160))
    b.rechteck(x + 2, y - 4, 1, 2, (90, 100, 160))
    if offen:                                           # innen leuchtet es eisblau
        b.rechteck(x - 2, y - 8, 6, 8, (90, 190, 255))
        b.rechteck(x - 2, y - 5, 6, 1, (220, 240, 255))
        b.rechteck(x + 4, y - 9, offen, 10, (200, 214, 246))
        b.rechteck(x + 4, y - 9, offen, 1, (236, 242, 255))


def extra(bild, f, leer):
    # der Weg des Pinguins
    if f < RASTET:
        px, geht = -10 + 22 * weich(f, -6, RASTET), True
    elif f < WEITER:
        px, geht = 12, False
    elif f < SIEHT:
        px, geht = 12 + 8 * weich(f, WEITER, SIEHT), True
    else:
        px, geht = 20, False
    traegt = f < RASTET or WEITER <= f < STELLT
    hoch = (f // 5) % 2 if geht else 0
    if traegt:                                          # auf dem Rücken, mit Gurt
        sx = px - 6
        schrank(bild, sx, 11 - hoch)
        pinguin(bild, px, 13, f, geht=geht)
        bild.rechteck(round(px) - 3, 9, 5, 1, (230, 50, 80))
        tropfen(bild, f, round(px) + 4, 4)
        tropfen(bild, f + 4, round(px) - 1, 3, weit=-1)
    elif f < WEITER:                                    # er stellt ihn ab, macht auf und lässt sich anpusten
        offen = 2 if AUF1 <= f < ZU1 else 0
        schrank(bild, 6, 13, offen)
        pinguin(bild, 17 if offen else 14, 13, f, links=True, froh=bool(offen))
        if offen:
            for k in range(6):
                u = (f * 0.6 + 2.6 * k) % 12
                bild.setze(11 + u, 5 + (k * 5) % 8 + math.sin(u + k), (255, 255, 255))
    else:
        offen = 2 if f >= STURM - 6 else 0
        schrank(bild, 6, 13, offen)
        pinguin(bild, 20, 13 - (huepft(f, 2, 8) if f > WEISS_T else 0), f, links=False, froh=f > STURM)
        if STURM - 4 <= f < WEISS_T + 6:                # der Schneesturm
            for k in range(26):
                u = (f * 2.1 + 11 * k) % 56
                bild.setze(11 + u, 1 + (k * 7) % 13 + 1.5 * math.sin(u * 0.2 + k), (255, 255, 255))
        elif f >= WEISS_T:
            for k in range(8):
                bild.setze((k * 9 + 14 + f // 6) % 64, (k * 5 + f * 0.25) % 13, (255, 255, 255))
    # das Kamel
    z = list(KAMEL)
    schlapp = f < STURM + 14
    froh = f >= WEISS_T
    kx, ky, links = 41, 13, True
    if schlapp:                                         # liegt da, die Zunge hängt heraus
        z = ["...cc.cc......", "..ccccccc..nn.", ".ccccccccccckn", "ccccccccccccccc", "c.cccccccc..z.."]
        if (f // 16) % 2:
            z[4] = "c.cccccccc..zz."
        if zu(f, 44, 6) or (f // 22) % 3 == 0:
            z[2] = ".cccccccccccnn"
    else:
        if zu(f, 44, 6) or froh and (f // 9) % 2:
            z[1] = "...cc.cc.nccn."
        z[4] = "cccccccccrrr.." if froh else z[4]
        z[5] = "c.ccccccccr..." if froh else z[5]
        if f < KLETTERT:
            ky = 13 - (huepft(f, 2, 7) if f > WEISS_T - 10 else 0)
        else:                                           # hinauf und auf dem Bauch wieder herunter
            u = (f - KLETTERT) % 42
            if u < 20:
                q = u / 20
                kx, links = 41 + 15 * q, False
                ky = duene(kx) - 1
                if (f // 4) % 2:
                    z[-2], z[-1] = "...cc.cc......", "..cc...cc....."
            else:
                q = (u - 20) / 22
                kx = 56 - 15 * q * q
                ky = min(13, duene(kx))
                z = z[:6]
    mal(bild, kx, ky, z, {**KF, "r": (240, 60, 90)}, links)
    if froh:
        herz(bild, 14, 0 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 210)
