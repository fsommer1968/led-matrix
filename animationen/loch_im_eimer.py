"""Der Bär trägt Wasser vom Brunnen zum Trog, doch der Eimer hat ein Loch, und wenn er ankommt, ist kein Tropfen mehr darin. In der kalten Nacht gefriert die nasse Spur, und als er am Morgen wieder losgeht, zieht es ihm die Füße weg, und er saust auf dem Bauch die ganze Eisbahn entlang, und die Maus rutscht jubelnd hinterher."""
import math

from szene import szene
from _beiwerk import frage
from _buehne import weich
from _form import mal
from _gestalten import maus
from _kabinett import BSF, baerseit
from _raffen import gerafft
from _stell import mischen

NAME = "loch_im_eimer"
TITEL = "Ein Loch ist im Eimer"
MODELL = "Opus 5.6"

TAG, NACHT, SCHNEE, SCHATTEN = (72, 138, 232), (22, 28, 88), (226, 234, 252), (124, 140, 200)
WASSER, EIS = (40, 120, 240), (170, 236, 255)
LIEGT = [".........bb.bb", ".........bbbbb", "bb.bbbbbbbbkbb", "bbbbbbbbbbbbnn", ".bbbbbbbbbbbnk", "..bbooobbbbbb."]
LOS, DA, KIPPT, HEIM, DUNKEL, HELL, KOMMT, RUTSCHT, BUMM, MAUS, ENDE = 14, 68, 74, 96, 116, 150, 158, 176, 198, 190, 254


def stand(f):
    """Wie dunkel ist es? 0 = Tag, 1 = Nacht (sechs Stufen)."""
    return round(6 * (weich(f, DUNKEL - 12, DUNKEL + 4) - weich(f, HELL - 8, HELL + 6))) / 6


def bach(f):
    """Bis zu welcher Spalte ist der Weg nass?"""
    return 18 + 35 * weich(f, LOS, DA) if f < DA else 53


def hinten(bild, f, leer):
    p = stand(f)
    for b, q in ((bild, p), (leer, 0)):
        b.rechteck(0, 0, 64, 14, mischen(TAG, NACHT, q))
        b.rechteck(0, 14, 64, 1, mischen(SCHNEE, (120, 136, 210), q))
        b.rechteck(0, 15, 64, 1, mischen(SCHATTEN, (60, 70, 150), q))
    if p > 0.6:                                         # Mond und Sterne
        bild.rechteck(30, 1, 3, 5, (255, 240, 180))
        bild.rechteck(29, 2, 5, 3, (255, 240, 180))
        bild.rechteck(32, 1, 2, 3, mischen(TAG, NACHT, p))
        for x, y in ((12, 3), (22, 6), (44, 2), (57, 5)):
            bild.setze(x, y, (220, 226, 255))
    # die nasse Spur, die in der Nacht gefriert
    if f > LOS:
        eis = weich(f, DUNKEL + 6, HELL - 14)
        c = mischen(WASSER, EIS, round(eis * 5) / 5)
        bild.rechteck(18, 14, round(bach(f)) - 18, 1, c)
        if eis > 0.9:
            bild.rechteck(18, 15, 35, 1, (110, 190, 246))
            for x in (22, 31, 40, 48):
                if (f // 4 + x) % 5 < 2:
                    bild.setze(x, 14, (255, 255, 255))
    if DUNKEL + 6 <= f < HELL - 4:                      # Eiskristalle
        for k, x in enumerate((20, 27, 40, 47)):
            if (f // 6 + k) % 3:
                for dx, dy in ((0, 0), (1, 1), (-1, -1), (1, -1), (-1, 1)):
                    bild.setze(x + dx, 10 + k % 2 + dy, (200, 240, 255))
    # Brunnen und Trog
    bild.rechteck(1, 9, 9, 5, (160, 166, 204))
    bild.rechteck(1, 9, 9, 1, (214, 220, 246))
    for x, y in ((3, 11), (7, 11), (5, 13), (1, 13), (9, 13)):
        bild.setze(x, y, (116, 122, 170))
    bild.rechteck(1, 3, 1, 6, (150, 90, 60))
    bild.rechteck(9, 3, 1, 6, (150, 90, 60))
    bild.rechteck(0, 1, 11, 2, (226, 80, 80))
    bild.rechteck(3, 0, 5, 1, (226, 80, 80))
    bild.rechteck(55, 10, 9, 1, (214, 140, 84))
    bild.rechteck(56, 11, 7, 3, (170, 100, 60))


def eimer(b, x, y, voll):
    """Eimer, 5 breit und 5 hoch, Mitte unten bei (x, y)."""
    x, y = round(x), round(y)
    b.rechteck(x - 2, y - 4, 5, 3, (214, 222, 246))
    b.rechteck(x - 1, y - 1, 3, 2, (214, 222, 246))
    b.rechteck(x - 1, y - 4, 3, 1, (70, 160, 255) if voll else (90, 96, 140))
    b.setze(x + 1, y - 1, (90, 96, 140))


def extra(bild, f, leer):
    if f < HEIM + 24:                                   # der erste Weg
        x = 16 + 26 * weich(f, LOS, DA)
        zurueck = f >= HEIM
        x -= 58 * weich(f, HEIM, HEIM + 24) if zurueck else 0
        baerseit(bild, x, 13, f, links=zurueck, geht=LOS <= f < DA or zurueck)
        s = -1 if zurueck else 1
        if KIPPT <= f < HEIM:                           # er kippt ihn über dem Trog, und nichts kommt heraus
            mal(bild, x + 9, 9, ["eeed.", "eeedd", "eeedd", "eeed."], {"e": (214, 222, 246), "d": (90, 96, 140)})
            if f >= KIPPT + 4:
                frage(bild, round(x) + 9, 0, (255, 235, 110))
        else:
            voll = f < LOS + 30
            eimer(bild, x + s * 8, 12, voll)
        if LOS <= f < DA:                               # es tropft
            u = f % 6
            bild.setze(x + 9, 12 + u // 3, (40, 100, 230))
    if f >= KOMMT:                                      # am nächsten Morgen
        if f < RUTSCHT:
            x = -16 + 30 * weich(f, KOMMT, RUTSCHT)
            baerseit(bild, x, 13, f, geht=True)
            eimer(bild, x + 8, 12, True)
        elif f < BUMM:
            u = f - RUTSCHT
            x = 14 + 27 * u / (BUMM - RUTSCHT)
            mal(bild, x + 5, 13 - (round(2 * math.sin(math.pi * u / 6)) if u < 6 else 0), LIEGT, BSF)
            ex, ey = x + 11, 6 - 6 * math.sin(math.pi * min(1, u / 16)) + 1
            eimer(bild, ex, max(4, ey), False)
        else:
            z = list(LIEGT)
            if (f // 10) % 2:
                z[2] = "bb.bbbbbbbbnbb"
            mal(bild, 46, 13, z, BSF)
            for k, r in enumerate(("eeeee", "eeeee", "ddddd")):   # der Eimer sitzt ihm auf dem Kopf
                bild.rechteck(48, 4 + k + 1, 5, 1, (214, 222, 246) if r[0] == "e" else (150, 160, 200))
    if f >= MAUS:                                       # die Maus rutscht hinterher, immer wieder
        u = (f - MAUS) % 32
        if u < 24:
            mx = 20 + 15 * u / 24
            maus(bild, mx, 13, f, zu_=(f // 5) % 2 == 0)
            for k in range(2):
                bild.rechteck(round(mx) - 6 - 3 * k, 10 + 2 * k, 2, 1, (240, 250, 255))
        else:
            mx = 35 - 15 * weich(u, 24, 32)
            maus(bild, mx, 13 - (f // 2) % 2 * 2, f, links=True)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
