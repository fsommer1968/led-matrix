"""Die Maus läuft auf dem Ast rund um die Eule herum, und die dreht den Kopf mit, einmal, zweimal, dreimal, immer im Kreis, bis ihr Hals verdreht ist wie eine Schraube. Da macht es surr, der Kopf wirbelt zurück, und die Eule hebt ab wie ein Hubschrauber, und die Maus hängt an ihren Füßen."""
import math

from szene import szene
from _beiwerk import ausruf
from _buehne import weich
from _form import mal
from _gestalten import MAUS, MF, maus
from _manege import herzen
from _raffen import gerafft
from _stell import zu

NAME = "eulenschraube"
TITEL = "Die Eule schraubt sich hoch"
MODELL = "Opus 5.6"

NACHT, AST, AST_H, SCHNEE = (26, 38, 122), (150, 96, 70), (190, 130, 96), (238, 244, 255)
EF = {"e": (188, 130, 80), "f": (255, 214, 150), "w": (255, 250, 225), "k": (20, 14, 40), "o": (255, 170, 50), "g": (255, 215, 60), "d": (140, 90, 62)}
VORN = ["e.......e", "eeeeeeeee", "egggeggge", "egkgegkge", "egggoggge", ".eeeoeee."]
SEITE = ["..e...e..", "eeeeeeeee", "eeeeegggg", "eeeeeggkg", "eeeeegggo", ".eeeeeee."]       # schaut nach rechts
HINTEN = ["e.......e", "eeeeeeeee", "eedeeedee", "eeeedeeee", "eedeeedee", ".eeeeeee."]
LEIB = [".eefffee.", "eefdfdfee", "eeffdffee", ".eefffee.", "..oo.oo.."]
EX = 32
RUNDE = 34                                              # Bilder je Runde
LOS, RUNDEN = 14, 3
HALT = LOS + RUNDE * RUNDEN                              # 116
SURR, HEBT, OBEN, WEG, ENDE = 132, 146, 176, 220, 254


def hinten(bild, f, leer):
    for b, g in ((bild, f), (leer, 0)):
        b.rechteck(0, 0, 64, 16, NACHT)
        for x, y in ((6, 3), (17, 1), (50, 2), (59, 6)):
            b.setze(x, y, (200, 208, 250))
        # im Flug bleibt der Ast unten zurück, zum Schluss kommt er wieder
        ay = 14 + round(3 * weich(g, HEBT, HEBT + 16) - 3 * weich(g, ENDE - 14, ENDE - 6))
        b.rechteck(0, ay, 64, 2, AST)
        b.rechteck(0, ay, 64, 1, AST_H)
        for x, w in ((0, 9), (14, 5), (44, 8), (57, 7)):
            b.rechteck(x, ay, w, 1, SCHNEE)


def eule(b, x, y, f, blick, hals, zu_=False, luft=False):
    """y = Zeile der Füße; blick = Winkel (0 vorn, wächst nach rechts); hals = Zahl der Windungen."""
    x, y = round(x), round(y)
    z = list(LEIB)
    if luft and (f // 5) % 2:
        z[1], z[2] = "eefdfdfee", ".effdffe."
    mal(b, x + 0.5, y, z, EF)
    h = round(hals)
    for k in range(h):                                  # der Hals dreht sich wie eine Schraube
        for dx in range(-2, 3):
            b.setze(x + dx, y - 5 - k, EF["f"] if (dx + k * 2 + (f // 2 if luft else 0)) % 4 < 2 else EF["d"])
    w = blick % (2 * math.pi)
    if w < 0.75 or w > 2 * math.pi - 0.75:
        k, links = list(VORN), False
        if zu_:
            k[3] = "eeeeeeeee"
    elif w < 2.3:
        k, links = list(SEITE), False
    elif w < 2 * math.pi - 2.3:
        k, links = list(HINTEN), False
    else:
        k, links = list(SEITE), True
    mal(b, x + 0.5, y - 5 - h, k, EF, links)
    return y - 5 - h - 5


def extra(bild, f, leer):
    if f < HALT:
        w = 2 * math.pi * max(0, f - LOS) / RUNDE - math.pi / 2     # 0 = vor der Eule; los geht es links
        mx = EX + 15 * math.sin(w)
        vorn = math.cos(w) >= 0
        rechts = math.cos(w) >= 0
        hals = max(0, (f - LOS) / RUNDE) * 1.0
        if not vorn:
            maus(bild, mx, 12, f, links=not rechts)
        eule(bild, EX, 13, f, w, hals, zu_=f < LOS and zu(f, 30, 6))
        if vorn:
            maus(bild, mx, 13 - ((f // 3) % 2 if f > LOS else 0), f, links=not rechts)
    elif f < SURR:                                      # ganz verdreht hält sie still
        z = (f // 2) % 2 if f > HALT + 8 else 0
        eule(bild, EX + z, 13, f, 0, 3)
        maus(bild, EX - 15, 13, f)
        ausruf(bild, EX + 9, 2)
        ausruf(bild, EX - 9, 2)
    else:                                               # surr!
        hals = 3 * (1 - weich(f, SURR, HEBT + 14))
        p = weich(f, HEBT, OBEN)
        x = EX + 13 * math.sin((f - HEBT) * 0.045) * weich(f, HEBT, OBEN) - 62 * weich(f, WEG, ENDE - 2) if f > HEBT else EX
        y = 13 - 2 * p - (1 if f > HEBT and (f // 9) % 2 else 0)
        fuss = y - max(0, 0 if hals > 1 else 0)
        # im Flug hängt die Maus an ihren Füßen, dafür muss die Eule hoch genug sein
        fuss = 13 - 2.6 * p
        oben = eule(bild, x, fuss, f, (f - SURR) * 1.6, hals, luft=True)
        breit = 6 + (f // 2) % 3
        for s in (-1, 1):                               # der Wirbel um den Kopf
            bild.rechteck(round(x) + (6 if s > 0 else -5 - breit), oben + 2 + (f // 2) % 2, breit, 1, (200, 214, 255))
        if f < HEBT:
            maus(bild, EX - 15 + 15 * weich(f, SURR, HEBT), 13 - (f // 3) % 2, f)
        else:
            z = list(MAUS)
            z[0] = "b.aa.b" if (f // 5) % 2 else "b.aa.b"
            if (f // 9) % 2:
                z[2] = ".bbbba"
            mal(bild, x + 0.5, min(15, round(fuss) + 5) if p > 0.4 else 13, z, MF)
        if f > OBEN + 10:
            herzen(bild, f, OBEN + 10, ((8, 9), (54, 10)))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
