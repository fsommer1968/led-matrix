"""Die Maus würfelt in der Silvesternacht immer nur eine Eins und lässt den Kopf hängen, da kommen fünf Marienkäfer geflogen und setzen sich als Punkte auf den Würfel. Es ist eine Sechs, und das Glück funkelt über den ganzen Himmel."""
import math

from szene import eff, szene
from _buehne import draussen, weich
from _stell import bluete, stell

NAME = "wuerfelkaefer"
TITEL = "Die Würfelkäfer"
MODELL = "Opus 5.6"

HIMMEL = (18, 26, 100)
WEISS, KANTE, SCHWARZ, ROT = (250, 250, 255), (165, 175, 215), (15, 15, 30), (240, 25, 45)
WX, WY = 27, 1                                          # linke obere Ecke des Würfels, 13×13
WURF = (14, 58)
FLIEGEN, SITZT, SECHS, FREUT, ENDE = 104, 158, 166, 172, 244
# Plätze der sechs Punkte (linke obere Ecke, 3×3); der letzte gehört der Eins
PLATZ = [(1, 1), (9, 1), (1, 5), (9, 5), (1, 9), (9, 9)]
VON = [(70, -4), (74, 6), (68, 8), (-6, 0), (72, 2)]


def hinten(bild, f, leer):
    draussen(bild, leer, himmel=HIMMEL)


def kaefer(bild, x, y, offen=False, f=0):
    """Marienkäfer 3×3 mit schwarzem Kopf oben; offen = Flügel ausgebreitet."""
    x, y = round(x), round(y)
    bild.rechteck(x, y, 3, 3, ROT)
    bild.setze(x + 1, y, SCHWARZ)
    bild.setze(x + (0 if (x + y) % 2 else 2), y + 2, SCHWARZ)
    bild.setze(x + (2 if (x + y) % 2 else 0), y + 1, SCHWARZ)
    if offen:
        h = (f // 2) % 2
        bild.setze(x - 1, y + 1 - h, (255, 150, 160))
        bild.setze(x + 3, y + 1 - h, (255, 150, 160))


AUGEN = {2: (0, 5), 3: (0, 6, 5), 4: (0, 1, 4, 5), 5: (0, 1, 6, 4, 5)}      # welche Plätze ein Wurf zeigt; 6 = Mitte


def wuerfel(bild, x, y, zahl=0):
    x, y = round(x), round(y)
    bild.rechteck(x, y, 13, 13, WEISS)
    bild.rechteck(x, y + 12, 13, 1, KANTE)
    bild.rechteck(x + 12, y, 1, 13, KANTE)
    for dx, dy in ((0, 0), (12, 0), (0, 12), (12, 12)):
        bild.setze(x + dx, y + dy, HIMMEL)
    for k in AUGEN.get(zahl, ()):                       # beim Rollen blitzen andere Zahlen auf
        px, py = (*PLATZ, (5, 5))[k]
        bild.rechteck(x + px, y + py, 3, 3, SCHWARZ)


def rollt(f):
    """(x, gezeigte Augen – 0 heißt: er liegt) des Würfels."""
    t = WURF[0] if f < WURF[1] else WURF[1]
    u = f - t
    if u < 0:
        return 12, 0
    if u < 22:
        p = u / 22
        q = 1 - (1 - p) ** 2
        return (12 if t == WURF[0] else 27) + ((WX - 12) * q if t == WURF[0] else 0), (3, 5, 2, 4)[u // 5 % 4]
    return WX, 0


def extra(bild, f, leer):
    for t, x, y, c in ((SECHS, 8, 4, (255, 90, 120)), (SECHS + 6, 53, 4, (255, 225, 80)), (SECHS + 26, 5, 3, (90, 230, 255)), (SECHS + 32, 47, 4, (190, 130, 255)), (SECHS + 50, 57, 5, (110, 240, 130))):
        bluete(bild, f, t, x, y, c, HIMMEL, 5)
    x, zahl = rollt(f)
    hub = 0
    if zahl:                                            # er holpert dahin
        hub = (f // 3) % 2
    if f >= FREUT:
        hub = (f // 8) % 2
    sechs = f >= SITZT + 6
    wuerfel(bild, x, WY - hub, zahl)
    if not zahl:
        if f < FLIEGEN + 30:                            # die ewige Eins
            bild.rechteck(round(x) + 5, WY + 5 - hub, 3, 3, SCHWARZ if f < FLIEGEN + 20 or (f // 2) % 2 else ROT)
        else:                                           # auch der Punkt ist ein Käfer und rückt zur Seite
            p = weich(f, FLIEGEN + 32, SITZT)
            zx, zy = PLATZ[5]
            kaefer(bild, WX + 5 + (zx - 5) * p, WY + 5 + (zy - 5) * p - hub)
    for n in range(5):                                  # fünf Käfer landen
        t = FLIEGEN + 8 * n
        if f < t:
            continue
        p = weich(f, t, t + 24)
        zx, zy = WX + PLATZ[n][0], WY + PLATZ[n][1]
        vx, vy = VON[n]
        kx, ky = vx + (zx - vx) * p, vy + (zy - vy) * p - 6 * math.sin(math.pi * p) * (1 if n % 2 else -0.6)
        kaefer(bild, kx, ky - (hub if p >= 1 else 0), p < 1, f)
    if sechs and f < SITZT + 20:                        # Glanz über dem Würfel
        for k in range(8):
            w = k * math.pi / 4
            r = 9 + (f - SITZT - 6) * 0.4
            bild.setze(WX + 6 + r * math.cos(w), WY + 6 + r * math.sin(w) * 0.8, (255, 240, 130))
    # die Maus
    mx, h, my, links = 8, "steht", 13, False
    if f < WURF[0]:
        mx = 5 + (f // 4) % 2                           # sie schiebt ihn an
    if WURF[1] - 10 <= f < WURF[1]:                     # zweiter Versuch
        mx = 8 + 12 * weich(f, WURF[1] - 10, WURF[1] - 2)
    elif WURF[1] <= f < WURF[1] + 14:
        mx = 20 - 10 * weich(f, WURF[1], WURF[1] + 14)
    elif f >= WURF[1] + 14:
        mx = 10
    if FLIEGEN + 24 <= f < FLIEGEN + 40 or SECHS - 4 <= f < FREUT:
        h = "schreck"
    if f >= FREUT:
        my -= round(3 * abs(math.sin((f - FREUT) * 0.26)))
    elif WURF[1] + 24 <= f < FLIEGEN + 10:              # traurig lässt sie den Kopf hängen
        links = True
    stell(bild, "maeuschen", mx, my, h, 0, links)
    if WURF[1] + 28 <= f < FLIEGEN + 8:
        bild.setze(6, 11 + (f // 5) % 3, (150, 210, 255))


bilder = szene("kammer", [], [eff("frage", WURF[0] + 26, 12, 14, 1), eff("ausruf", FLIEGEN + 24, 14, 17, 1), eff("herz", FREUT + 6, 30, 20, 7)], ende=ENDE, hinten=hinten, extra=extra)
