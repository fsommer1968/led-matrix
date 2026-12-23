"""Das winzige Entenküken ist ganz allein, da sieht es eine große gelbe Ente auf dem Wasser schwimmen und kuschelt sich an sie. Es quietscht, denn es ist eine Quietscheente, und das Küken hüpft vor Freude auf ihr herum, bis die echte Mama kommt, und da nimmt es die Quietscheente einfach an der Schnur mit."""
import math

from szene import szene
from _beiwerk import ausruf, frage, herz
from _buehne import weich
from _form import mal
from _manege import note
from _raffen import gerafft
from _stell import zu

NAME = "quietscheente"
TITEL = "Die Ente, die quietscht"
MODELL = "Opus 5.6"

HIMMEL, UFER = (96, 164, 232), (164, 192, 236)
WASSER, WELLE = (0, 84, 176), (70, 160, 236)
GUMMI = ["........yyyyy..", ".......yyyyyyy.", ".......yywkyyy.", ".......yykkyrrr", ".......yyyyyrr.", "h.......yyyyy..", "yy..yyyyyyyyyy.", "yyyyyyyyhhhhyyy", "yyyyyyyyyhhhyyy", ".yyyyyyyyyyyyy."]
GF = {"y": (255, 206, 0), "h": (255, 240, 130), "w": (255, 255, 255), "k": (20, 14, 40), "r": (255, 70, 60)}
MAMA = [".....www..", "....wwwkw.", "....wwwwoo", "w...www...", "wwwwwwww..", "wwwgggwww.", ".wwwwwww.."]
MF = {"w": (250, 250, 255), "k": (20, 14, 40), "o": (255, 150, 30), "g": (196, 210, 240)}
KUEKEN = ["..bbb.", "..bkbo", "b.ccb.", "bbbccb", ".bbbb."]
KF = {"b": (196, 112, 50), "c": (255, 214, 150), "k": (20, 14, 40), "o": (255, 160, 40)}
EX = 35                                                 # die Quietscheente
SIEHT, HIN, KUSCHELT, QUIETSCHT, AUFRAUF, TANZT, MAMAKOMMT, DA, HOLT, ZIEHT, ENDE = 22, 34, 62, 74, 92, 104, 146, 176, 190, 206, 254


def wasser(b, f):
    b.rechteck(0, 12, 64, 4, WASSER)
    for k in range(6):
        b.rechteck((k * 11 + (f // 8) % 11) % 66 - 2, 12 if k % 2 else 14, 4, 1, WELLE)


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 12, HIMMEL)
        b.rechteck(0, 10, 64, 2, UFER)                  # verschneites Ufer
        wasser(b, 0 if b is leer else f)


def extra(bild, f, leer):
    wiegt = 1 if (f // 13) % 2 else 0
    fahrt = 40 * weich(f, ZIEHT, ENDE + 16)             # am Ende schwimmen alle nach links davon
    # die Quietscheente, beim Quietschen wird sie platt
    huepfer = TANZT <= f < MAMAKOMMT
    takt = (f - TANZT) % 14 if huepfer else 99
    platt = QUIETSCHT <= f < QUIETSCHT + 8 or takt < 4
    ex = EX - fahrt
    z = GUMMI[:7] + GUMMI[8:] if platt else GUMMI
    mal(bild, ex, 12 + wiegt * (0 if huepfer else 1), z, GF, links=f >= ZIEHT + 2)
    # Töne beim Quietschen
    for t in [QUIETSCHT] + [TANZT + 14 * k for k in range(4)]:
        u = f - t
        if 0 <= u < 16:
            note(bild, 46 + u // 3, 4 - u // 4, (190, 20, 90))
            if u < 12:
                note(bild, 53 + u // 4, 6 - u // 5, (90, 30, 150))
    # das Küken
    links, ky = False, 12
    if f < HIN:
        kx = 6
    elif f < KUSCHELT:
        kx = 6 + 17 * weich(f, HIN, KUSCHELT)
    elif f < AUFRAUF:
        kx = 23 if f < QUIETSCHT else 23 - 3 * weich(f, QUIETSCHT, QUIETSCHT + 5)
        ky = 12 - (2 if QUIETSCHT <= f < QUIETSCHT + 5 else 0)
    elif f < TANZT:                                     # hinauf auf den Rücken
        p = (f - AUFRAUF) / (TANZT - AUFRAUF)
        kx, ky = 20 + 10 * p, 12 - 4 * p - 4 * math.sin(math.pi * p)
    elif f < MAMAKOMMT + 10:
        kx = 30
        ky = 8 + (1 if takt < 4 else 0) - (round(3.4 * math.sin(math.pi * (takt - 4) / 10)) if 4 <= takt < 14 else 0)
    elif f < MAMAKOMMT + 22:
        p = (f - MAMAKOMMT - 10) / 12
        kx, ky, links = 30 - 11 * p, 8 + 4 * p - 4 * math.sin(math.pi * p), True
    else:
        kx, links = 19 - fahrt, True
    schwimmt = ky >= 12
    zf = list(KUEKEN)
    if zu(f, 44, 6) or huepfer and takt < 5:
        zf[1] = "..bbbo"
    mal(bild, kx, ky + (wiegt if schwimmt and f < MAMAKOMMT else 0), zf, KF, links)
    # die Schnur
    if f >= HOLT + 6:
        q = weich(f, HOLT + 6, ZIEHT - 2)
        xa, xe = kx + 2, ex - 8
        for x in range(round(xa), round(xa + (xe - xa) * q) + 1):
            bild.setze(x, 11, (220, 30, 80))
    # die Mama
    if f >= MAMAKOMMT:
        mx = -8 + 15 * weich(f, MAMAKOMMT, DA) - fahrt
        dreht = f >= HOLT + 4
        zm = list(MAMA)
        if zu(f, 50, 10):
            zm[1] = "....wwwww."
        mal(bild, mx, 12 + (wiegt if f < DA else 0), zm, MF, links=dreht)
    wasserzeile(bild, f)
    if SIEHT <= f < HIN:
        ausruf(bild, 6, 2, (200, 20, 60))
    if QUIETSCHT + 8 <= f < AUFRAUF:
        frage(bild, 18, 2, (200, 20, 60))
    if DA <= f < ZIEHT + 6:
        herz(bild, 16, 2 + (f // 10) % 2, (230, 30, 80))


def wasserzeile(b, f):
    """Der untere Rand der Schwimmer verschwindet im Wasser."""
    b.rechteck(0, 13, 64, 3, WASSER)
    for k in range(6):
        if k % 2 == 0:
            b.rechteck((k * 11 + (f // 8) % 11) % 66 - 2, 14, 4, 1, WELLE)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)
