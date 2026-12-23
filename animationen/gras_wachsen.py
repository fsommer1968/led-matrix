"""Der Hase legt das lange Ohr in den Schnee und horcht, denn er hört das Gras wachsen, tief unten in der Erde streckt sich ein Samenkorn und schiebt einen grünen Trieb nach oben. Die Maus schaut ungläubig zu, da kitzelt ihn etwas im Ohr, und mitten im Schnee steht ein grüner Halm und geht als blaue Blume auf."""
from szene import szene
from _beiwerk import ausruf, frage
from _buehne import huepft, weich
from _figurinen import hase
from _form import mal
from _gestalten import maus
from _manege import note
from _raffen import gerafft
from _stell import zu

NAME = "gras_wachsen"
TITEL = "Der Hase hört das Gras wachsen"
MODELL = "Opus 5.6"

HIMMEL, SCHNEE, SCHNEE_D = (62, 112, 222), (255, 255, 255), (200, 216, 250)
ERDE, ERDE_H = (104, 60, 92), (140, 88, 116)
LAUSCHT = ["..www.........", ".wwwwwww......", "wwwwwwwkww....", "wwwwwwwwwwwwww", ".ww..ww.wppppw"]
HF = {"w": (246, 246, 255), "p": (255, 150, 180), "k": (20, 15, 40)}
GRUEN, GRUEN_H = (70, 220, 90), (190, 255, 150)
KX, HX = 34, 26                                         # Samenkorn und Hase
LEGT, WACHT, WAECHST, KITZELT, SPRINGT, BLUEHT, ENDE = 20, 48, 70, 142, 152, 180, 252


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 8, HIMMEL)
        b.rechteck(0, 8, 64, 1, SCHNEE)
        b.rechteck(0, 9, 64, 1, SCHNEE_D)
        b.rechteck(0, 10, 64, 6, ERDE)
        for x, y in ((5, 12), (14, 14), (21, 11), (45, 13), (53, 11), (60, 14)):
            b.rechteck(x, y, 2, 1, ERDE_H)


def extra(bild, f, leer):
    # das Samenkorn mit Gesicht
    wach = f >= WACHT
    reckt = 1 if WACHT <= f < WAECHST and (f // 5) % 2 else 0
    bild.rechteck(KX - 2, 13 - reckt, 5, 2 + reckt, (255, 205, 90))
    bild.rechteck(KX - 1, 12 - reckt, 3, 1, (255, 205, 90))
    k = (70, 30, 50)
    if wach and not zu(f, 40, 16):
        bild.setze(KX - 1, 13 - reckt, k)
        bild.setze(KX + 1, 13 - reckt, k)
    else:
        bild.rechteck(KX - 2, 13, 2, 1, k)
        bild.rechteck(KX + 1, 13, 2, 1, k)
    # der Trieb: erst durch die Erde, dann durch den Schnee
    oben = 12 - round(5 * weich(f, WAECHST, KITZELT)) - round(4 * weich(f, SPRINGT, BLUEHT))
    if f >= WAECHST:
        bild.rechteck(KX, oben, 1, 12 - oben, GRUEN)
        bild.setze(KX, oben, GRUEN_H)
        if oben <= 10:
            bild.setze(KX - 1, 11, GRUEN)
        if oben <= 4:                                   # zwei Blätter über dem Schnee
            for s in (-1, 1):
                bild.setze(KX + s, 6, GRUEN)
                bild.rechteck(KX + (2 if s > 0 else -3), 5, 2, 1, GRUEN)
    if f >= BLUEHT:
        r = min(3, 1 + (f - BLUEHT) // 5)
        y = 2
        for dx, dy, q in ((0, -1, 1), (0, 1, 1), (-1, 0, 1), (1, 0, 1), (-1, -1, 2), (1, -1, 2), (-1, 1, 2), (1, 1, 2), (-2, 0, 3), (2, 0, 3), (0, -2, 3), (0, 2, 3)):
            if q <= r:
                bild.setze(KX + dx, y + dy, (120, 190, 255) if q < 3 else (200, 230, 255))
        bild.setze(KX, y, (255, 225, 80))
    # es wächst so laut, dass es klingt
    if WACHT + 4 <= f < KITZELT - 6:
        for k, dx in enumerate((-9, 7)):
            if (f // 14 + k) % 2:
                note(bild, KX + dx, 11 + (f // 7) % 2, (255, 235, 150))
    # der Hase
    if f < LEGT:
        hase(bild, HX - 2, 7, f)
    elif f < SPRINGT:
        z = list(LAUSCHT)
        if zu(f, 44, 6) or (f // 16) % 3 == 1:
            z[2] = z[2].replace("k", "p")
        tippt = f >= KITZELT and (f // 2) % 2
        if tippt:                                       # das Ohr zuckt
            z[3], z[4] = "wwwwwwwwwwwwpw", ".ww..ww.wpppw."
        mal(bild, HX, 7, z, HF)
    else:
        hase(bild, HX - 7 * weich(f, SPRINGT, SPRINGT + 10), 7, f, froh=f > BLUEHT)
    # die Maus schaut zu
    mx = 70 - 21 * weich(f, 30, 58)
    y = 7 - ((f // 4) % 2 if f < 58 else huepft(f, 1, 8) if f > BLUEHT + 6 else 0)
    maus(bild, mx, y, f, links=True, zu_=f > BLUEHT and (f // 10) % 2)
    if 64 <= f < 100:
        frage(bild, 56, 0, (255, 235, 110))
    if SPRINGT + 6 <= f < BLUEHT:
        ausruf(bild, 57, 0, (255, 235, 110))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
