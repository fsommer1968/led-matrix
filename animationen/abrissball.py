"""Der Kran lässt eine große graue Kugel an der Kette hin und her schwingen, und Maus, Hase und Bär halten sie für eine Abrissbirne und ducken sich. Da geht das Licht an, und die Kugel glitzert in allen Farben, denn sie ist eine Discokugel, und alle tanzen."""
import math

from szene import szene
from _beiwerk import ausruf, note
from _buehne import draussen, scheibe, weich
from _figurinen import zittern
from _fundus import faden
from _gestalten import huepft, maus
from _raffen import gerafft
from _sammelsurium import baerchen
from _spielkiste import haeschen
from _truhe import Ausschnitt

NAME = "abrissball"
TITEL = "Die Kugel am Kran"
MODELL = "Opus 5.6"

HIMMEL = (18, 26, 92)
KRAN, KRAN_D = (255, 190, 40), (214, 120, 30)
AX, LANG = 25, 5.6                                      # Spalte der Kranspitze, Länge der Kette
SCHWINGT, DUCKT, RUHIG, LICHT, TANZT, ENDE = 14, 46, 112, 128, 146, 254
FARBEN = ((255, 80, 100), (255, 220, 70), (90, 230, 130), (90, 180, 255), (230, 110, 255))
WER = ((41, 0), (49, 1), (58, 2))


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL)


def winkel(f):
    stark = 0.95 * weich(f, SCHWINGT, SCHWINGT + 20) * (1 - weich(f, RUHIG - 14, LICHT - 4))
    return stark * math.sin((f - SCHWINGT) * 2 * math.pi / 42)


def kran(b):
    for y in range(2, 14):                              # Turm als Gitter
        b.setze(5, y, KRAN)
        b.setze(8, y, KRAN)
        b.rechteck(6, y, 2, 1, KRAN_D if y % 2 else HIMMEL)
    b.rechteck(2, 0, AX - 1, 1, KRAN)
    b.rechteck(2, 1, AX - 1, 1, KRAN_D)
    b.rechteck(2, 1, 3, 3, (150, 164, 224))             # Gegengewicht
    b.rechteck(9, 2, 4, 4, (90, 170, 255))              # Kabine
    b.rechteck(10, 3, 2, 2, (220, 240, 255))
    b.rechteck(3, 13, 8, 1, KRAN_D)


def extra(bild, f, leer):
    an = f >= LICHT
    # Lichtflecken wandern über Himmel und Schnee
    if an:
        stark = weich(f, LICHT, LICHT + 10)
        for k in range(12):
            w = f * 0.035 + k * math.pi / 6
            x = 32 + 36 * math.cos(w) * (1 if k % 2 else 0.72)
            y = (2, 6, 10, 4, 8, 12)[k % 6]
            c = FARBEN[k % 5]
            if stark > 0.5 and (x < 34 or y < 3):       # nie auf den Gesichtern der Tänzer
                bild.rechteck(round(x), y, 2, 1, tuple(v * 3 // 4 for v in c))
        for k in range(10):
            x = (k * 7 + f * 0.4) % 64
            bild.rechteck(round(x), 14, 2, 1, FARBEN[k % 5])
    kran(bild)
    w = winkel(f)
    kx, ky = AX + (LANG + 3) * math.sin(w), 0.5 + (LANG + 2.5) * math.cos(w)
    faden(bild, AX, 1, kx, ky - 2, (200, 210, 240))
    x, y = round(kx), round(ky)
    if not an:
        scheibe(bild, x, y, 3.3, (120, 128, 158))
        bild.rechteck(x - 2, y - 2, 2, 1, (176, 184, 214))
        bild.rechteck(x - 1, y + 3, 3, 1, (84, 90, 122))
    else:
        for py in range(y - 4, y + 5):                  # Spiegelplättchen, die sich mitdrehen
            for px in range(x - 4, x + 5):
                if math.hypot(px - x, py - y) <= 3.5:
                    k = (px + py * 2 + f // 4) % 7
                    bild.setze(px, py, (255, 255, 255) if k == 0 else FARBEN[k % 5] if k < 5 else (190, 200, 240))
        if (f // 5) % 2:
            for dx, dy in ((5, -3), (-5, -2), (5, 4), (-5, 4)):
                bild.setze(x + dx, y + dy, (255, 250, 200))
    if LICHT - 9 <= f < LICHT + 14:                     # aus der Kabine geht ein Scheinwerfer an
        for q in range(12, x - 3):
            breit = 1 + (q - 12) // 6
            yy = round(4 + (y - 4) * (q - 12) / max(1, x - 15))
            bild.rechteck(q, yy, 1, breit, (255, 240, 150))
    # die drei hinter dem Schneehaufen: ducken sich, dann tanzen sie
    duck = weich(f, DUCKT, DUCKT + 8) * (1 - weich(f, LICHT + 6, TANZT))
    buehne = Ausschnitt(bild, 0, 0, 63, 13)
    tanzt = f >= TANZT
    for n, (wx, art) in enumerate(WER):
        z = zittern(f) if SCHWINGT + 6 <= f < LICHT and duck > 0.5 else 0
        gx = wx + z + (round(0.9 * math.sin(f / 5 + 2 * n)) if tanzt else 0)
        lugt = 3 * weich(f, 84, 90) * (1 - weich(f, 102, 106)) if art == 1 else 0      # der Hase lugt einmal vorsichtig hervor
        y0 = 13 + round((4, 6, 5)[art] * duck - lugt) - (huepft(f, 1 if art else 2, 10, 4 * n) if tanzt else 0)
        if art == 0:
            maus(buehne, gx, y0, f, links=True, zu_=tanzt and (f // 9) % 2 == 0)
        elif art == 1:
            haeschen(buehne, gx, y0, f, froh=tanzt)
        else:
            baerchen(buehne, gx, y0, f, froh=tanzt, zu_=duck > 0.8 and (f // 14) % 2 == 0)
    for px in range(37, 64):                            # ein Schneewall, hinter dem sie sich verstecken können
        q = 2 if px >= 38 else 1
        bild.rechteck(px, 14 - q, 1, q, (236, 242, 255))
        if (px * 3) % 11 == 0:
            bild.setze(px, 13, (176, 190, 232))
    if DUCKT - 16 <= f < DUCKT + 12:
        ausruf(bild, 46, 0)
    if tanzt:
        note(bild, f, 37, 2, (255, 235, 120))
        note(bild, f + 10, 53, 1, (150, 230, 255))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 180)
