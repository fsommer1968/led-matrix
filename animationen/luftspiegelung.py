"""Der frierende Pinguin sieht am Horizont eine Palme in der Sonne, er rennt hin, und sie zerflimmert, dann eine dampfende Badewanne, und auch die zerflimmert. Da steht ein Eisbär mit einem Tablett Kakao vor ihm, er winkt müde ab, doch der tippt ihm auf die Schulter und ist wirklich da."""
import math

from basis import Bild
from szene import szene
from _beiwerk import ausruf, herz, tropfen
from _buehne import huepft, scheibe, weich
from _figurinen import pinguin
from _form import mal
from _raffen import gerafft
from _stell import zu

NAME = "luftspiegelung"
TITEL = "Nur eine Luftspiegelung"
MODELL = "Opus 5.6"

HIMMEL, EIS, EIS_D = (72, 116, 204), (238, 245, 255), (164, 192, 240)
BAER = [".ww....ww.", "wwwwwwwwww", "wwkwwwwkww", "wwwwggwwww", ".wwgkkgww.", ".wwwggwww.", "wwwwwwwwww", "wwwsssswww", "wwwsssswww", ".wwsssswww", "www....www"]
BF = {"w": (255, 252, 240), "k": (24, 18, 48), "g": (214, 216, 236), "s": (226, 228, 244)}
LEER = (1, 2, 3)
RENNT1, WEG1, RENNT2, WEG2, SETZT, BAER0, BAER1, WINKT, TIPPT, ECHT, ENDE = 34, 62, 94, 122, 134, 134, 160, 166, 188, 204, 254
PALME, WANNE = 48, 14


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, HIMMEL)
        b.rechteck(0, 14, 64, 1, EIS)
        b.rechteck(0, 15, 64, 1, EIS_D)
        b.rechteck(24, 11, 9, 3, EIS_D)                 # ein paar Eisschollen
        b.rechteck(26, 10, 5, 1, EIS_D)


def palme(b):
    x = PALME
    b.rechteck(x - 8, 12, 17, 2, (255, 214, 110))
    b.rechteck(x - 6, 11, 13, 1, (255, 230, 150))
    for k in range(7):
        b.rechteck(x - 1 + (1 if k < 3 else 0), 4 + k, 2, 1, (190, 116, 60) if k % 2 else (226, 150, 84))
    g = (40, 200, 90)
    for s in (-1, 1):
        for dx, dy in ((1, 0), (2, 0), (3, 1), (4, 1), (5, 2), (5, 3), (1, 1), (2, 2), (3, 3)):
            b.setze(x + s * dx + (1 if s > 0 else 0), 3 + dy, g)
    b.rechteck(x, 2, 2, 2, g)
    b.setze(x - 1, 5, (150, 80, 50))
    scheibe(b, 60, 3, 2.4, (255, 226, 70))


def wanne(b, f):
    x = WANNE
    b.rechteck(x - 8, 7, 17, 1, (255, 255, 255))
    b.rechteck(x - 7, 8, 15, 4, (255, 150, 190))
    b.rechteck(x - 6, 12, 13, 1, (255, 150, 190))
    b.rechteck(x - 6, 13, 2, 1, (255, 210, 80))
    b.rechteck(x + 5, 13, 2, 1, (255, 210, 80))
    for k in range(5):                                  # Schaum
        b.rechteck(x - 6 + 3 * k, 6 - k % 2, 2, 2, (240, 250, 255))
    for k in range(3):                                  # Dampf
        u = (f + 10 * k) % 30
        b.setze(x - 4 + 4 * k + round(math.sin(u * 0.4)), 4 - u // 7, (230, 240, 255))


def flimmern(bild, f, zeichne, staerke):
    """Zeichnet erst auf ein leeres Blatt und überträgt es Zeile für Zeile verschoben; staerke 0 = klar, 1 = weg."""
    blatt = Bild(LEER)
    zeichne(blatt)
    for y in range(14):
        dx = round((0.6 + 3 * staerke) * math.sin(f * 0.35 + y * 0.9))
        if staerke > 0 and ((y * 7 + f // 2 * 3) % 10) / 10 < staerke * 1.15:
            continue
        for x in range(64):
            c = blatt.px[y][x]
            if c != LEER:
                bild.setze(x + dx, y, c)


def extra(bild, f, leer):
    if 10 <= f < WEG1 + 14:
        s = max(1 - weich(f, 10, 20), weich(f, WEG1 - 4, WEG1 + 14))
        flimmern(bild, f, palme, s)
    if WEG1 + 18 <= f < WEG2 + 14:
        s = max(1 - weich(f, WEG1 + 18, WEG1 + 28), weich(f, WEG2 - 4, WEG2 + 14))
        flimmern(bild, f, lambda b: wanne(b, f), s)
    # der Eisbär ist echt
    if f >= BAER0:
        bx = 74 - 26 * weich(f, BAER0, BAER1)
        z = list(BAER)
        froh = f >= ECHT
        if zu(f, 44, 10) or froh and (f // 9) % 2:
            z[2] = "wwwwwwwwww"
        if froh:
            z[5] = ".wwkkkwww."
        by = 13 - ((f // 5) % 2 if f < BAER1 else huepft(f, 1, 9) if froh else 0)
        mal(bild, bx, by, z, BF)
        x = round(bx)
        tippt = TIPPT <= f < ECHT and (f // 4) % 2
        genommen = f >= ECHT + 6
        bild.rechteck(x - 11, by - 4, 9, 1, (255, 200, 80))      # das Tablett
        bild.rechteck(x - 4, by - 5, 2, 2, BF["w"])
        for k in range(2):
            if k == 0 and genommen:
                continue
            tx = x - 11 + 4 * k
            bild.rechteck(tx, by - 7, 3, 3, (240, 60, 90))
            bild.rechteck(tx, by - 7, 3, 1, (150, 84, 50))
            if (f // 6 + k) % 2:
                bild.setze(tx + 1, by - 9, (240, 245, 255))
        if TIPPT <= f < ECHT:
            bild.rechteck(x - 14 - (2 if tippt else 0), by - 2, 9 + (2 if tippt else 0), 2, BF["w"])
    # der Pinguin
    x, links, geht, y = 14, False, False, 13
    if f < RENNT1:
        x = 13 + (f // 2) % 2                           # er bibbert
    elif f < WEG1:
        x, geht = 13 + 23 * (f - RENNT1) / (WEG1 - RENNT1), True
    elif f < RENNT2:
        x, links = 36, f >= WEG1 + 18
    elif f < WEG2:
        x, links, geht = 36 - 8 * (f - RENNT2) / (WEG2 - RENNT2), True, True
    else:
        x, links = 28, True
        if WINKT <= f < TIPPT:                          # nein, darauf fällt er nicht mehr herein
            links = (f // 5) % 2 == 0 if f < WINKT + 14 else True
        if f >= ECHT:
            links = False
            y = 13 - huepft(f, 1, 8)
    pinguin(bild, x, y, f, links=links, geht=geht, froh=f >= ECHT + 10)
    if 4 < f < 12:
        tropfen(bild, f, x + 4, 4)
    if 20 <= f < RENNT1 + 6:
        ausruf(bild, 21, 2)
    if WEG1 + 28 <= f < RENNT2 + 8:
        ausruf(bild, 42, 2)
    if WEG1 + 2 <= f < WEG1 + 18 or WEG2 + 4 <= f < SETZT + 14:
        tropfen(bild, f, round(x) + 4, 4)
    if ECHT <= f < ECHT + 12:
        ausruf(bild, 28, 0)
    if f >= ECHT + 6:                                   # er nimmt sich eine Tasse
        tx = round(x) + 4
        bild.rechteck(tx, y - 4, 3, 3, (240, 60, 90))
        bild.rechteck(tx, y - 4, 3, 1, (150, 84, 50))
        bild.setze(tx - 1, y - 3, (52, 62, 122))
    if f >= ECHT + 16:
        herz(bild, 19, 2 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 218)
