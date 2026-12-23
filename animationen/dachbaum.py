"""Die Maus gießt das winzige Bäumchen in ihrem Haus, und es wächst und wächst, bis es an die Decke stößt. Da hebt es einfach das ganze Dach hoch und trägt es auf der Spitze wie einen Hut, viel höher als alle anderen Häuser, und die Maus sitzt ganz oben darauf neben dem Mond."""
import math

from szene import szene
from _beiwerk import herz
from _buehne import scheibe, weich
from _gestalten import maus
from _naehkaestchen import Welt, blick_auf
from _raffen import gerafft
from _sammelsurium import mond

NAME = "dachbaum"
TITEL = "Der Baum mit dem Dach als Hut"
MODELL = "Opus 5.6"

HIMMEL, SCHNEE, SCHATTEN = (20, 30, 100), (225, 232, 250), (120, 136, 192)
HAUS, HOCH = 26, 27                                     # Mitte des Hauses, Höhe des fertigen Baumes
GIESST, WAECHST, STOESST, HEBT, OBEN, WEIT, ENDE = 14, 40, 76, 90, 156, 200, 254
STUFE = (0, 1, 2, 3, 2, 4, 5, 6, 4, 6, 8, 9, 7, 9, 10, 10, 8)
LICHT = ((255, 70, 80), (255, 215, 60), (90, 180, 255), (255, 120, 220))
NACHBARN = ((-48, 1), (-34, 0), (-8, 2), (50, 0), (63, 1), (78, 2), (93, 0), (107, 1))
FARBEN = (((110, 190, 255), (90, 90, 190)), ((255, 160, 190), (150, 70, 160)), ((255, 214, 130), (60, 140, 130)))


def hoehe(f):
    """Höhe des Baumes in Zeilen."""
    return 3 + 5.4 * weich(f, WAECHST, STOESST) + (HOCH - 8.4) * weich(f, HEBT, OBEN)


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, HIMMEL)
        b.rechteck(0, 14, 64, 1, SCHNEE)
        b.rechteck(0, 15, 64, 1, SCHATTEN)


def nachbar(b, x, art):
    """Nachbarhaus, 11 breit und 9 hoch."""
    wand, dach = FARBEN[art]
    b.rechteck(x - 4, 9, 9, 5, wand)
    for k in range(4):
        b.rechteck(x - 2 - k, 5 + k, 5 + 2 * k, 1, dach)
    b.rechteck(x - 2, 10, 2, 2, (255, 236, 130))
    b.rechteck(x + 1, 10, 2, 2, (255, 236, 130))


def extra(bild, f, leer):
    v = Welt(-52, -30, 170, 60, HIMMEL)
    v.rechteck(-52, 14, 170, 1, SCHNEE)
    v.rechteck(-52, 15, 170, 20, SCHATTEN)
    for x, y in ((6, 3), (47, 1), (58, 0), (12, -8), (38, -4), (1, -14), (60, -3), (-20, -12), (-38, -4), (76, -9), (92, -2), (-30, -20), (70, -22), (100, -17), (8, -24)):
        v.setze(x, y, (150, 164, 224))
    h = hoehe(f)
    spitze = 13 - round(h) + 1
    for x, art in NACHBARN:
        nachbar(v, x, art)
    if f < WEIT - 12:
        mond(v, 51, -13, 5, f, blick=-1)
    # das Haus im Schnitt: helle Wände, dunkle Stube
    v.rechteck(HAUS - 11, 7, 23, 7, (255, 198, 110))
    v.rechteck(HAUS - 10, 7, 21, 7, (150, 74, 90))
    # der Baum
    for k in range(round(h)):
        halb = STUFE[k] if k < len(STUFE) else 8 + k % 3
        if h < 8:
            halb = min(halb, 1 + k // 2 + k % 2)
        y = spitze + k
        if y > 12:
            break
        v.rechteck(HAUS - halb, y, 2 * halb + 1, 1, (0, 136, 60))
        v.setze(HAUS - halb, y, (60, 200, 100))
        v.setze(HAUS + halb, y, (60, 200, 100))
        if f >= OBEN - 26 and k % 3 == 2 and k > 1:
            for q in range(-halb + 1, halb, 5):
                c = LICHT[(k + q) % 4]
                v.setze(HAUS + q, y, c if (f // 9 + k + q) % 3 else tuple(w // 2 for w in c))
                if f >= WEIT - 14:                      # von weitem brauchen die Lichter mehr Platz
                    v.setze(HAUS + q + 1, y, v.hole(HAUS + q, y))
                    v.setze(HAUS + q, y + 1, v.hole(HAUS + q, y))
    v.rechteck(HAUS - 1, 13, 3, 1, (240, 150, 70))
    # das Dach liegt auf den Wänden, bis die Spitze es hochhebt
    ruck = (f // 3) % 2 if STOESST <= f < HEBT else 0
    ydach = min(6, spitze) - ruck
    wiegt = round(1.2 * math.sin(f / 7) * weich(f, HEBT, HEBT + 16) * (1 - weich(f, OBEN - 6, OBEN + 8)))
    for k in range(5):
        halb = 3 + 2 * k + (k > 3)
        for x in range(-halb, halb + 1):
            v.setze(HAUS + x + wiegt, ydach - 4 + k, (250, 80, 80) if k < 4 else (255, 240, 235))
    v.rechteck(HAUS + 6 + wiegt, ydach - 5, 2, 2, (255, 190, 130))
    # die Maus gießt, läuft hinaus und springt aufs Dach
    if f < STOESST:
        maus(v, HAUS - 8, 13, f)
        if GIESST <= f < WAECHST + 8:                   # die Gießkanne in ihren Pfoten: Bauch, Henkel und Tülle
            v.rechteck(HAUS - 5, 10, 3, 3, (90, 180, 255))
            v.rechteck(HAUS - 5, 9, 2, 1, (170, 224, 255))
            v.setze(HAUS - 2, 10, (90, 180, 255))
            v.setze(HAUS - 1, 9, (90, 180, 255))
            for k in range(3):
                v.setze(HAUS + k % 2, 9 + (f // 2 + k) % 3, (190, 232, 255))
    elif f < HEBT:
        maus(v, HAUS - 8 - 10 * weich(f, STOESST, HEBT - 2), 13 - (f // 3) % 2, f, links=True)
    else:
        p = min(1, (f - HEBT) / 13)
        zx, zy = HAUS - 1 + wiegt, ydach - 5
        x = HAUS - 18 + (zx - HAUS + 18) * p
        y = 13 + (zy - 13) * p - 4 * 1.0 * p * (1 - p)
        maus(v, x, y, f)
        if f >= OBEN + 6 and (f // 6) % 2:              # sie winkt dem Mond
            v.setze(x + 3, y - 3, (206, 210, 232))
            v.setze(x + 3, y - 4, (206, 210, 232))
    # die Kamera folgt der Maus und fährt dann weit zurück
    q = weich(f, WEIT - 12, WEIT + 18)
    my = 7.5 - 5 * weich(f, HEBT - 3, HEBT + 9) - (HOCH - 8.4) * weich(f, HEBT, OBEN)
    p = 1 - 0.6 * q
    if q > 0:                                           # die Maus oben bleibt beim Zurückfahren immer im Bild
        my = -23.6 + 7.5 / p
    blick_auf(bild, v, 31.5 - 3 * q, my, p)
    if f >= WEIT - 12:                                  # der Mond wird beim Zurückfahren kleiner, bleibt aber rund
        scheibe(bild, 31.5 + (51 - 31.5 + 3 * q) * p, 7.5 + (-13 - my) * p, max(2.6, 5 * p), (255, 238, 176))
    if q >= 1:                                          # auch von weitem funkeln die Lichter
        for k, (x, y) in enumerate(((31, 6), (29, 8), (32, 8), (30, 10), (33, 10), (28, 12), (31, 12), (29, 14), (33, 13))):
            c = LICHT[k % 4]
            bild.setze(x, y, c if (f // 9 + k) % 3 else tuple(w // 2 for w in c))
        bild.rechteck(30, 0, 2, 2, (206, 210, 232))     # und die winzige Maus sitzt noch oben
        bild.setze(29, 0, (255, 120, 160))
        bild.setze(32, 0, (255, 120, 160))
    if OBEN + 12 <= f < WEIT - 14:
        herz(bild, 42, 2 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 190)
