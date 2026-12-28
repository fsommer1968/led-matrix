"""Die große Standuhr nimmt ihre beiden langen Zeiger als Stricknadeln und strickt einen langen bunten Schal, der Streifen für Streifen über den Boden wächst. Er deckt die frierende Maus zu und dann den Kater, und als es Mitternacht schlägt, ist er fertig, und vor dem Fenster beginnt das Feuerwerk."""
import math

from szene import szene
from _buehne import scheibe
from _form import mal, strich
from _krimskrams import wegpunkt
from _neubau import KATERF, WEISS, maus
from _raffen import gerafft
from _rappelkiste import stube
from _setzkasten import herzchen

NAME = "strickuhr"
TITEL = "Die Uhr strickt einen Schal"
MODELL = "Opus 5.6"

WAND, NACHT, HOLZ, HOLZ_D = (70, 80, 170), (14, 20, 70), (206, 128, 76), (150, 84, 60)
BLATT, ZAHL, ZEIGER = (255, 250, 232), (110, 80, 130), (240, 130, 40)
STREIFEN = ((255, 214, 60), (90, 200, 255), (255, 110, 170), (120, 230, 120))
STRICKT, MAUS_, KATER_, FERTIG, SCHLAEGT, ENDE = 26, 74, 126, 152, 164, 232
UX, UY = 7, 6
LIEGT = ["o....o.........", "oo..oo.........", "oooooo.........", "oddoddooooooo..", "owwnwwoooooooo.", ".wwwwoooooooooo", "..oooooooooooo."]


def uhr(b, f):
    """Standuhr aus Holz: großes Zifferblatt mit Strichen, darunter schwingt das goldene Pendel."""
    b.rechteck(UX - 6, 0, 13, 14, HOLZ)
    b.rechteck(UX - 7, 13, 15, 1, HOLZ_D)
    scheibe(b, UX, UY, 5, BLATT)
    for dx, dy in ((0, -5), (0, 5), (-5, 0), (5, 0)):   # die Striche für zwölf, drei, sechs und neun
        b.setze(UX + dx, UY + dy, ZAHL)
    for dx in (-1, 1):
        for dy in (-1, 1):
            b.setze(UX + 3 * dx, UY + 4 * dy, ZAHL)
            b.setze(UX + 4 * dx, UY + 3 * dy, ZAHL)
    b.rechteck(UX - 3 + round(2 * math.sin(f * 0.2)) + 2, 12, 3, 2, (255, 206, 50))


def fenster(b, f):
    b.rechteck(39, 0, 21, 7, WEISS)
    b.rechteck(40, 0, 19, 6, NACHT)
    if f >= SCHLAEGT + 8:
        for t, x, c in ((0, 44, (255, 90, 110)), (12, 54, (255, 214, 60)), (26, 44, (110, 220, 255)), (38, 54, (255, 130, 220))):
            u = f - SCHLAEGT - 8 - t
            if 0 <= u < 22:
                r = min(3, 1 + u // 4)
                for q in range(8):
                    w = q * math.pi / 4
                    px, py = round(x + r * math.cos(w)), round(2.6 + r * 0.9 * math.sin(w))
                    if 40 <= px < 59 and 0 <= py < 6:
                        b.setze(px, py, c)
    else:
        b.setze(44, 2, (190, 200, 250))
        b.setze(54, 3, (190, 200, 250))


def extra(bild, f, leer):
    stube(bild, leer, WAND)
    fenster(bild, f)
    fenster(leer, 0)
    uhr(leer, 0)
    ruck = (0, 1, 0, -1)[(f // 2) % 4] if SCHLAEGT <= f < SCHLAEGT + 20 else 0
    uhr(bild, f)
    # die beiden frieren im Schlaf, bis der Schal sie zudeckt
    warm_m, warm_k = f >= MAUS_, f >= KATER_
    zm = (f // 2) % 2 if not warm_m and (f // 10) % 2 else 0
    zk = (f // 2) % 2 if not warm_k and (f // 10) % 2 == 0 else 0
    froh = f >= SCHLAEGT + 8
    maus(bild, 32 + zm, 13, f, links=True, zu_=not froh, froh=froh)
    z = list(LIEGT)
    if froh and (f // 9) % 2:
        z[3] = "okgokgooooooo.."
    mal(bild, 52.5 + zk, 13, z, {**KATERF, "k": (24, 14, 36), "g": (180, 255, 150)})
    for x, y, an in ((25, 3, not warm_m), (37, 9, not warm_k)):          # Zitterstriche
        if an and (f // 5) % 2:
            bild.setze(x, y, (190, 226, 255))
            bild.setze(x + 1, y + 1, (190, 226, 255))
            bild.setze(x, y + 2, (190, 226, 255))
    # der Schal wächst über den Boden, über Maus und Kater hinweg
    ende = 0 if f < STRICKT + 10 else wegpunkt(f, ((STRICKT + 10, 22), (MAUS_, 37), (MAUS_ + 12, 39), (KATER_, 57), (FERTIG, 62)))
    for x in range(17, round(ende)):
        h = 5 if 27 <= x <= 36 else 4 if 47 <= x <= 60 else 3
        bild.rechteck(x, 14 - h, 1, h, STREIFEN[(x // 4) % 4])
    if ende:
        for y in (11, 13):                              # weiße Fransen
            bild.setze(round(ende), y, WEISS)
    # die Zeiger klappern wie Stricknadeln, von ihren Spitzen hängt der Schal herunter
    p = wegpunkt(f, ((10, 0), (STRICKT, 1), (FERTIG, 1), (SCHLAEGT, 0)))
    if p > 0.95:
        unten = min(13, 8 + (f - STRICKT) // 3)
        for y in range(8, unten + 1):
            bild.rechteck(17, y, 5, 1, STREIFEN[((y - (f - STRICKT) // 6) // 2) % 4])
        oben, tief = ((2, 8), (4, 7), (6, 5), (4, 7))[(f // 3) % 4]      # auf und zu, klipp, klapp
        for y in (oben, tief):
            strich(bild, [(UX, UY), (22, y)], ZEIGER)
            bild.rechteck(23, y - (y < 5), 2, 2, BLATT)              # ein Knopf an jeder Nadel
    else:                                               # sonst zeigen sie ganz normal die Zeit
        for w0, w1, l0 in ((-0.35, 1.45, 4), (0.0, 1.62, 5) if f < FERTIG else (0.0, 1.62, 4)):
            if f >= FERTIG:
                w0 = 0
            w, lang = w0 + (w1 - w0) * p, l0 + (15 - l0) * p
            strich(bild, [(UX + ruck, UY), (UX + ruck + lang * math.sin(w), UY - lang * math.cos(w))], ZEIGER)
    bild.setze(UX, UY, (90, 20, 60))
    if SCHLAEGT <= f < SCHLAEGT + 24 and (f // 4) % 2:  # gong
        for dy in (-3, 0, 3):
            bild.rechteck(16 + (dy == 0), 4 + dy, 3, 1, (255, 226, 90))
    if froh:
        herzchen(bild, 25, 1 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 174)
