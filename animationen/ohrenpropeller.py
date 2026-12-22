"""Der Fuchs hat den Hasen fast eingeholt, da lässt der Hase seine langen Ohren kreisen, schneller und schneller wie einen Propeller, und hebt ab. Er schwebt über den Tannen davon, und der Fuchs landet mit der Nase im Schnee."""
import math

from szene import eff, szene
from _buehne import draussen, weich
from _form import mal
from _stell import stell

NAME = "ohrenpropeller"
TITEL = "Der Ohrenpropeller"
MODELL = "Opus 5.6"

HIMMEL = (24, 40, 124)
WEISS_, ROSA, AUGE, TANNE, TANNE_H = (248, 248, 255), (255, 140, 175), (25, 15, 45), (0, 120, 60), (225, 235, 255)
RUMPF = [["....wwww", "...wwkww", "wwwwwwwp", "wwwwwww.", "w.w..w.w"], ["....wwww", "...wwkww", "wwwwwwwp", "wwwwwww.", ".ww..ww."]]
FLIEGT = ["....wwww", "...wwkww", "wwwwwwwp", "wwwwwww.", ".w.w...."]
ZWEITE, DREHT, HEBT, SPRUNG, KOPF, RAUS, ENDE = 56, 92, 106, 112, 126, 200, 250


def hinten(bild, f, leer):
    draussen(bild, leer, himmel=HIMMEL)
    for b in (bild, leer):
        for x, hoch in ((7, 8), (57, 9)):
            for k in range(hoch):
                halb = k // 3 + k % 3
                b.rechteck(x - halb, 14 - hoch + k, 2 * halb + 1, 1, TANNE)
                if k % 3 == 2:
                    b.setze(x - halb, 14 - hoch + k, TANNE_H)
                    b.setze(x + halb, 14 - hoch + k, TANNE_H)


def hasenort(f):
    if f < ZWEITE:
        return -8 + 86 * f / ZWEITE, 13
    if f < HEBT:
        p = (f - ZWEITE) / (HEBT - ZWEITE)
        return -8 + 40 * p, 13
    # steigt, kreist über den Tannen und landet zuletzt neben dem Fuchs
    x = 32 + 11 * weich(f, HEBT, HEBT + 16) + 12 * math.sin((f - HEBT) * 0.04) * weich(f, HEBT + 10, HEBT + 30) - 11 * weich(f, RAUS - 34, RAUS - 6)
    y = 13 - 5.6 * weich(f, HEBT, HEBT + 12) + 0.5 * math.sin(f * 0.3)
    return x, y


def hase(bild, x, y, f):
    laeuft = f < HEBT
    links = f > HEBT + 40 and math.cos((f - HEBT) * 0.04) < 0
    z = RUMPF[(f // 3) % 2] if laeuft else FLIEGT
    if laeuft and (f // 6) % 2:
        y -= 1
    mal(bild, x, y, z, {"w": WEISS_, "k": AUGE, "p": ROSA}, links)
    x, y = round(x), round(y)
    ox = x + (1 if not links else -2)                   # Ansatz der Ohren
    oben = y - 5
    if f < DREHT:                                       # wehen nach hinten
        for k in range(4):
            bild.setze(ox - k, oben - (k + 1) // 2, WEISS_)
            bild.setze(ox + 2 - k, oben - 1 - (k + 1) // 2, ROSA if 0 < k < 3 else WEISS_)
        return
    bild.rechteck(ox, oben - 1, 2, 2, WEISS_)
    u = f - DREHT
    winkel = u * u * 0.02 if u < 16 else u * 1.35       # wird immer schneller
    lang = round(5 * math.cos(winkel))
    if u < 16:
        for k in range(0, 5):                           # man sieht jedes Ohr einzeln
            bild.setze(ox + 0.5 + math.copysign(k, lang if lang else 1) * abs(math.cos(winkel)) + 0.01, oben - 2 - (1 if k > 2 else 0), WEISS_)
            bild.setze(ox + 0.5 - math.copysign(k, lang if lang else 1) * abs(math.cos(winkel)), oben - 2 - (1 if k > 2 else 0), WEISS_)
    else:                                               # Propeller: zwei Blätter und Wischspur
        for k in range(-6, 8):
            hell = abs(k - 0.5) <= abs(lang) + 0.5
            bild.setze(ox + k, oben - 2, WEISS_ if hell else (110, 130, 205))
        for s in (-1, 1):
            if abs(lang) > 2:
                bild.setze(ox + 0.5 + s * abs(lang), oben - 2, ROSA)


def extra(bild, f, leer):
    # der Fuchs
    if f < ZWEITE + 6:
        fx = -26 + 86 * f / ZWEITE
        if f < ZWEITE:
            stell(bild, "fuchs", fx, 13, "geht", f // 3)
    if ZWEITE <= f < SPRUNG:
        p = (f - ZWEITE) / (SPRUNG - ZWEITE)
        stell(bild, "fuchs", -20 + 38 * p, 13, "geht", f // 3)
    elif SPRUNG <= f < KOPF:                            # springt und greift ins Leere
        p = (f - SPRUNG) / (KOPF - SPRUNG)
        stell(bild, "fuchs", 18 + 18 * p, 13 - 14 * p * (1 - p), "flug" if p < 0.7 else "sturz", 0)
    elif KOPF <= f < RAUS:                              # steckt kopfüber im Schnee
        stell(bild, "fuchs", 36, 14, "strampelt" if (f // 14) % 2 else "strampelt", f // 5)
        bild.rechteck(31, 13, 11, 1, (225, 232, 250))
        bild.rechteck(33, 12, 2, 1, (225, 232, 250))
        bild.rechteck(39, 12, 2, 1, (225, 232, 250))
    elif f >= RAUS:                                     # taucht mit Schneehaube wieder auf
        stell(bild, "fuchs", 36, 13, "haube", 0, links=False)
    if KOPF <= f < KOPF + 10:
        u = f - KOPF
        for s in (-1, 1):
            for k in range(2):
                bild.setze(36 + s * (4 + u * 0.6 + 2 * k), 12 - u * 0.7 + u * u * 0.08 - k, (255, 255, 255))
    x, y = hasenort(f)
    hase(bild, x, y, f)
    if HEBT <= f < HEBT + 14 and (f // 2) % 2:          # Schnee wirbelt unter ihm
        for k in range(4):
            bild.setze(x - 6 + 4 * k, 13 - k % 2, (255, 255, 255))


bilder = szene("kammer", [], [eff("ausruf", DREHT - 14, 14, 30, 2), eff("frage", RAUS + 8, 24, 47, 4)], ende=ENDE, hinten=hinten, extra=extra)
