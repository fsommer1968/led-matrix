"""Hinter dem hohen Bretterzaun bellt es so gewaltig, dass die Latten wackeln, der Kater rennt davon, und auch der Bär rennt davon, nur die Maus bleibt neugierig stehen. Sie macht das Türchen auf, da sitzt ein winziges Hündchen vor einem riesigen Trichter, und es freut sich so sehr über den Besuch, dass es mit dem ganzen Körper wedelt."""
import math

from szene import szene
from _beiwerk import ausruf
from _buehne import draussen, huepft, weich
from _form import mal
from _gestalten import maus
from _kabinett import baerseit
from _manege import herzen
from _raffen import gerafft
from _stell import zu
from _truhe import kater

NAME = "grosses_gebell"
TITEL = "Das große Gebell"
MODELL = "Opus 5.6"

HIMMEL = (84, 154, 240)
LATTE, LATTE_D, LATTE_H = (196, 112, 60), (140, 72, 44), (244, 176, 110)
WELPE = ["...bhh..", "...bkhn.", "h.bhhhh.", ".hhhh...", ".hhhh...", ".h..h..."]
WF = {"h": (255, 236, 196), "b": (200, 104, 50), "k": (24, 14, 36), "n": (50, 30, 60), "z": (255, 90, 130)}
KATER, KATER_WEG, BAER, BAER_WEG, MAUS, TUER, RAUS, ENDE = 10, 40, 60, 90, 112, 146, 184, 254
TX, TB = 36, 15                                         # das Türchen


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL)


def bellt(f):
    """Wie weit sind die Schallwellen des Gebells? None = gerade still."""
    if f > TUER - 14:
        return None
    u = f % 24
    return u if u < 12 else None


def extra(bild, f, leer):
    laut = bellt(f)
    wackelt = 1 if laut is not None and laut < 8 and (f // 2) % 2 else 0
    offen = weich(f, TUER, TUER + 10)
    # hinter dem Türchen: das Hündchen mit dem Trichter
    draussen_ = f >= RAUS
    if offen > 0:
        bild.rechteck(TX, 3, TB, 11, (150, 196, 250))
        # Trichter, die große Öffnung zeigt nach links
        for k in range(6):
            h = 4 - (k * 4) // 6
            bild.rechteck(TX + 2 + k, 9 - h, 1, 2 * h + 1, (255, 200, 50) if k else (255, 236, 150))
        if not draussen_:
            z = list(WELPE)
            if zu(f, 40, 5):
                z[1] = z[1].replace("k", "h")
            mal(bild, TX + 11, 13, z, WF, links=True)
    # der Zaun
    for x in range(TX - 3, 64):
        if TX <= x < TX + TB:
            continue
        k = (x - TX) % 4
        oben = 3 if k in (1, 2) else 4
        bild.rechteck(x + wackelt * (x > TX), oben, 1, 14 - oben, LATTE_D if k == 3 else LATTE)
    if offen < 1:                                       # das Türchen, beim Öffnen immer schmaler
        breit = round(TB * (1 - offen))
        for x in range(breit):
            bild.rechteck(TX + wackelt + x, 4, 1, 10, LATTE_D if x % 4 == 3 else LATTE_H)
        bild.rechteck(TX + 2 + wackelt, 9, 1, 1, (255, 235, 90)) if breit > 3 else None
    else:
        bild.rechteck(TX + TB, 4, 2, 10, LATTE_H)
    bild.rechteck(TX - 3 + wackelt, 6, 3, 1, LATTE_H)
    bild.rechteck(TX + TB + wackelt, 6, 64, 1, LATTE_H)
    # das Gebell: Schallwellen über den Zaun nach links
    if laut is not None:
        for k in range(3):
            r = 3 + laut - 4 * k
            if r > 2:
                for w in range(-5, 6):
                    a = math.pi + w * 0.13
                    bild.setze(TX + 3 + r * 1.5 * math.cos(a), 5 + r * math.sin(a), (255, 240, 100) if k % 2 == 0 else (255, 150, 60))
    # Kater und Bär nehmen Reißaus
    for t0, t1, wer in ((KATER, KATER_WEG, "kater"), (BAER, BAER_WEG, "baer")):
        if t0 <= f < t1 + 16:
            hin, her = weich(f, t0, t1 - 12), weich(f, t1, t1 + 12)
            x = -10 + 24 * hin - 26 * her
            geht = f < t1 - 12 or f >= t1
            y = 13 - (huepft(f, 1, 3) if f >= t1 else 0)
            if wer == "kater":
                kater(bild, x, y, f, links=f >= t1, geht=geht, augen="weit" if f >= t1 - 12 else "auf")
            else:
                baerseit(bild, x, y, f, links=f >= t1, geht=geht)
            if t1 - 12 <= f < t1:
                ausruf(bild, 23, 0, (255, 70, 80))
    # die Maus
    mx = -4 + 26 * weich(f, MAUS, TUER - 14) + 9 * weich(f, TUER - 12, TUER - 4) - 14 * weich(f, TUER, TUER + 10)
    if f >= MAUS:
        froh = f > RAUS + 10
        maus(bild, mx, 13 - (huepft(f, 1, 7) if froh else 0), f, zu_=froh and (f // 9) % 2 == 0)
    if TUER + 10 <= f < RAUS - 6:
        ausruf(bild, 23, 2, (255, 235, 120))
    # das Hündchen springt heraus und wedelt mit dem ganzen Körper
    if draussen_:
        q = weich(f, RAUS, RAUS + 12)
        x = TX + 11 - 20 * q
        z = list(WELPE)
        w = (f // 2) % 2 if q >= 1 else 0
        if q >= 1:
            z[2] = "h.bhzhh." if w else ".hbhzhh."
            z[3] = ".hhhh..." if w else "hhhh...."
        mal(bild, x, 13 - round(3 * math.sin(math.pi * q)) - (huepft(f, 1, 6) if q >= 1 else 0), z, WF, links=True)
    if f >= RAUS + 18:
        herzen(bild, f, RAUS + 18, ((21, 2),), farbe=(255, 50, 110))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)
