"""Der Pinguin schaut der Möwe nach und möchte auch so gern fliegen, er schlägt mit den Flügeln, springt hoch und plumpst auf den Bauch. Traurig rutscht er vom Eis ins Wasser, und dort unten fliegt er auf einmal, schneller und schöner als jeder Vogel, und die Fische fliegen ihm hinterher. Die Möwe steckt den Kopf ins Wasser und staunt, da schießt er heraus und segelt in hohem Bogen zurück auf das Eis."""
import math

from szene import szene
from _form import mal
from _krimskrams import wegpunkt
from _raffen import gerafft
from _schwenk import Blick
from _setzkasten import herzchen
from _stell import zu
from _werkbank import gedreht

NAME = "unterwasserflug"
TITEL = "Fliegen unter Wasser"
MODELL = "Opus 5.6"

HIMMEL, WASSER, TIEF, EIS, EISD = (96, 166, 244), (34, 116, 214), (22, 88, 186), (236, 244, 255), (176, 200, 240)
K = (22, 24, 74)
PINGU = ["..kkkk.", ".kkkkk.", ".kwkwoo", "kkwwwk.", "kwwwwwk", "kwwwwwk", ".wwwww.", ".oo.oo."]
FLUEGEL = ["..kkkk.", ".kkkkk.", "kkwkwook", "kkwwwkk", ".wwwwwk", ".wwwwww", ".wwwww.", ".oo.oo."]
SCHWIMMT = ["....kk.....", ".....kk.kkk.", "o.kkkkkkkwkoo", "okkkkkkkkkwo.", "o.wwwwwwww...", "....kk......."]
SCHWIMMT2 = ["............", "........kkk.", "o.kkkkkkkwkoo", "okkkkkkkkkwo.", "o.wwwwwwww...", "...kkk......."]
PF = {"k": K, "w": (255, 255, 255), "o": (255, 160, 30)}
MOEWE_AUF = ["w.....w...", ".w...w....", "..wwwwkw..", "...wwwwoo."]
MOEWE_AB = ["..........", "..wwwwkw..", ".w.wwwwoo.", "w.........", ]
KOPF = ["....www", "....www", "..wwwww", ".wwwwww", "oowkwww", ".owwwww", "...www."]
SITZT = ["..ww......", ".wkww.....", "oowww.....", "..wwwwwwgg", "..wwwwwgg.", "...wwww..."]
STEISS = ["......gg", "...wwwgg", ".wwwwww.", "wwwwww.."]
MW = {"w": (255, 255, 255), "k": (20, 16, 44), "o": (255, 170, 40), "g": (190, 206, 240)}
FISCH = ["f.ffff.", "fffffkf", "f.ffff."]
KANTE = 25                                              # so weit reicht das Eis
TRAUM, SPRUNG1, SPRUNG2, BAUCH, RUTSCHT, PLATSCH, TAUCHT, KUCKT, RAUS, OBEN, LANDET, ENDE = 14, 34, 54, 72, 90, 104, 120, 168, 216, 226, 246, 288
TIEFE = 9                                               # so weit taucht der Blick mit hinunter
MX = 55                                                 # hier landet die Möwe auf dem Wasser


def hinten(bild, f, leer):
    b = Blick(leer, 0, 0)
    welt(b, 0)
    welt(Blick(bild, 0, kamera(f)), f)


def welt(b, f):
    b.rechteck(0, -2, 64, 14, HIMMEL)
    b.rechteck(0, 12, 64, 10, WASSER)
    b.rechteck(0, 22, 64, 8, TIEF)
    for k in range(5):                                  # helle Wellen an der Oberfläche
        b.rechteck((5 + 14 * k + f // 8) % 64, 12, 6, 1, (130, 190, 250))
    b.rechteck(0, 11, KANTE, 1, EIS)
    b.rechteck(0, 12, KANTE - 1, 2, EISD)
    b.rechteck(0, 14, KANTE - 5, 2, EISD)


def kamera(f):
    return wegpunkt(f, ((PLATSCH, 0), (TAUCHT, TIEFE), (RAUS - 4, TIEFE), (OBEN, 0)))


def bahn(u):
    """Ort und Richtung des schwimmenden Pinguins (Bühne): eine liegende Acht mit Schleifen, u in Runden."""
    w = 2 * math.pi * u
    return 25 + 15 * math.sin(w), 18.6 + 2.6 * math.sin(2 * w)


def spritzer(b, x, u):
    """Wasser spritzt an der Oberfläche auf; u = Bilder seit dem Aufprall."""
    if 0 <= u < 12:
        for k in range(6):
            w = math.pi * (k + 0.5) / 6
            b.setze(x + 6 * math.cos(w) * (0.4 + u / 14), 12 - 6 * math.sin(w) * math.sin(math.pi * u / 12), (230, 244, 255))


def extra(bild, f, leer):
    b = Blick(bild, 0, kamera(f))
    # die Möwe kreist über dem Wasser, setzt sich und steckt den Kopf hinein
    if f < PLATSCH:
        w = f * 0.06 + 2.6
        mal(b, 44 + 13 * math.cos(w), 5 + 1.5 * math.sin(w), MOEWE_AUF if (f // 6) % 2 else MOEWE_AB, MW, links=math.sin(w) > 0)
    elif KUCKT <= f < OBEN - 2:
        z = list(KOPF)
        if zu(f, 44, 40):
            z[4] = "oowwwww"
        mal(b, MX - 1, 13 + round(5 * min(1, (f - KUCKT) / 10)), z, MW)
        mal(b, MX, 11, STEISS, MW)
    elif f >= OBEN - 2:
        z = list(SITZT)
        if zu(f, 44, 20):
            z[1] = ".wwww....."
        mal(b, MX, 12, z, MW)
    # der Pinguin auf dem Eis: flattert, hüpft, plumpst
    if f < RUTSCHT:
        def huepfer(t):
            return 2.4 * math.sin(math.pi * (f - t) / 14) if t <= f < t + 14 else 0
        h = huepfer(SPRUNG1) + huepfer(SPRUNG2)
        x = wegpunkt(f, ((SPRUNG2, 9), (SPRUNG2 + 14, 13)))
        if f < SPRUNG2 + 14:
            z = list(PINGU)
            if h > 0 or TRAUM + 6 <= f < SPRUNG1:
                z = list(FLUEGEL if (f // 3) % 2 else PINGU)
            if zu(f, 52, 10):
                z[2] = ".kwwwoo"
            mal(b, x, 10 - round(h), z, PF)
        else:                                           # auf dem Bauch
            mal(b, x + 1, 10, SCHWIMMT2[1:5], PF)
            if f >= BAUCH and (f // 6) % 3 < 2:         # eine Träne
                b.rechteck(x + 6, 9 + (f // 6) % 3, 1, 1, (20, 70, 200))
    elif f < PLATSCH:
        p = (f - RUTSCHT) / (PLATSCH - RUTSCHT)
        gedreht(b, 14 + 20 * p, 9 + 5 * p * p, SCHWIMMT2[1:5], PF, 0.7 * p)
    elif f < RAUS:
        u = (f - PLATSCH) / 56
        x, y = bahn(u + 0.22)
        if f < TAUCHT:
            q = (f - PLATSCH) / (TAUCHT - PLATSCH)
            x, y = 34 + (x - 34) * q, 14 + (y - 14) * q
        x2, y2 = bahn(u + 0.23)
        links = x2 < x and f >= TAUCHT
        neigung = max(-0.6, min(0.6, (y2 - y) / max(0.35, abs(x2 - x)) * (0.9 if f >= TAUCHT else 0.6)))
        for k, c in enumerate(((255, 150, 60), (255, 120, 180))):  # die Fische fliegen ihm hinterher
            v = u + 0.22 - (0.3, 0.71)[k]
            (fx, fy), (gx, _) = bahn(v), bahn(v + 0.01)
            ein = max(0, 1 - (f - PLATSCH - 14 - 20 * k) / 24)
            if ein < 1:
                mal(b, fx + 30 * ein, fy + 1, FISCH, {"f": c, "k": (20, 14, 40)}, gx < fx or ein > 0.3)
        gedreht(b, x, y, SCHWIMMT if (f // 4) % 2 else SCHWIMMT2, PF, -neigung if links else neigung, links)
        if f < PLATSCH + 12:                            # platsch
            spritzer(b, 34, f - PLATSCH)
    elif f < LANDET:                                    # er schießt heraus und fliegt in hohem Bogen auf das Eis
        p = (f - RAUS) / (LANDET - RAUS)
        x = 38 - 26 * p
        y = 20 - 17 * math.sin(math.pi * min(1, p * 1.12) * 0.62) if p < 0.8 else 3.6 + 3 * (p - 0.8) / 0.2
        gedreht(b, x, y, SCHWIMMT if (f // 3) % 2 else SCHWIMMT2, PF, 0.7 - 1.3 * p, True)
        spritzer(b, 36, f - RAUS - 5)
    else:
        z = list(FLUEGEL if (f // 5) % 2 else PINGU)
        if (f // 10) % 3 == 1:
            z[2] = z[2].replace("kwk", "www")
        mal(b, 11, 10 - (1 if (f // 5) % 2 else 0), z, PF)
        if f >= LANDET + 8:
            herzchen(b, 27, 2 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 210)
