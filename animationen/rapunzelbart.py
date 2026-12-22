"""Der hohe Turm hat keine Tür, und die Maus steht mit ihrem Päckchen ratlos davor, da lässt der Weihnachtsmann oben aus dem Fenster seinen langen weißen Bart hinunter, und sie klettert daran hinauf. In dem Päckchen ist eine Strickleiter, und so kommt auch er endlich wieder herunter."""
import math

from szene import szene
from _beiwerk import ausruf, frage, herz
from _buehne import huepft, weich
from _figurinen import paket
from _form import mal
from _gestalten import maus
from _raffen import gerafft
from _requisiten import santa
from _schwenk import Blick
from _stell import zu

NAME = "rapunzelbart"
TITEL = "Lass deinen Bart herunter"
MODELL = "Opus 5.6"

NACHT, SCHNEE, SCHATTEN = (22, 32, 104), (226, 234, 252), (124, 142, 204)
STEIN, FUGE, DACH, DACH_D = (150, 146, 196), (112, 106, 164), (226, 60, 76), (160, 36, 66)
KOPF = ["....ww...", "..rrrrw..", ".rrrrrrr.", ".wwwwwww.", ".hhkhkhh.", ".hhhnhhh.", ".wwwmwww."]
KF = {"w": (255, 255, 255), "r": (235, 40, 55), "h": (245, 200, 165), "k": (30, 20, 50), "n": (250, 130, 110), "m": (190, 60, 70)}
BART, BART_D = (255, 255, 255), (184, 196, 236)
TX, BX = 40, 40                                         # Mitte des Turms, Mitte des Bartes
FENSTER, SIMS, BODEN = 7, 14, 35                        # Zeilen auf der hohen Bühne
KOMMT, HOCH, RUFT, FAELLT, UNTEN, KLETTERT, OBEN, OEFFNET, LEITER, STEIGT, STEHT, ENDE = 0, 26, 46, 56, 76, 84, 122, 132, 146, 172, 214, 254


def blick_y(f):
    y = 20 * (1 - weich(f, HOCH, HOCH + 16))
    y += 20 * weich(f, FAELLT + 2, UNTEN)
    y -= 20 * weich(f, KLETTERT + 4, OBEN)
    return y + 20 * weich(f, LEITER, LEITER + 20) - 20 * (weich(f, STEIGT - 4, STEIGT + 6) - weich(f, STEIGT + 10, STEHT - 4))


def turm(b):
    b.rechteck(0, 0, 64, BODEN - 1, NACHT)
    b.rechteck(0, BODEN - 1, 64, 1, SCHNEE)
    b.rechteck(0, BODEN, 64, 1, SCHATTEN)
    for x, y in ((8, 3), (22, 8), (57, 5), (13, 17), (60, 20)):
        b.setze(x, y, (180, 190, 235))
    b.rechteck(TX - 8, 5, 17, BODEN - 6, STEIN)
    for y in range(17, BODEN - 2, 5):                   # ein paar Fugen
        for x in ((-7, 5) if (y // 5) % 2 else (-5, 4)):
            b.rechteck(TX + x, y, 3, 1, FUGE)
    for k in range(5):
        b.rechteck(TX - 4 - 2 * k, k, 9 + 4 * k if k < 4 else 21, 1, DACH if k % 2 == 0 else DACH_D)
    b.rechteck(TX - 5, FENSTER - 1, 11, SIMS - FENSTER + 1, (40, 28, 80))
    b.rechteck(TX - 6, SIMS, 13, 1, (232, 228, 255))


def bart(b, laenge, schwingt=0):
    """Geflochtener Bart, 5 breit, hängt vom Fenster laenge Zeilen hinunter."""
    for k in range(round(laenge)):
        w = round(schwingt * math.sin(k * 0.3) * k / 20)
        b.rechteck(BX - 2 + w, SIMS + k, 5, 1, BART)
        d = (k // 2) % 4
        b.setze(BX - 1 + (d if d < 3 else 1) + w, SIMS + k, BART_D)
    if laenge > 2:
        b.rechteck(BX - 2, SIMS + round(laenge) - 2, 5, 1, (235, 40, 55))    # rote Schleife unten


def leiter(b, laenge):
    x = TX - 3
    for k in range(round(laenge)):
        b.setze(x, SIMS + k, (255, 200, 80))
        b.setze(x + 6, SIMS + k, (255, 200, 80))
        if k % 3 == 1:
            b.rechteck(x, SIMS + k, 7, 1, (255, 170, 60))


def hinten(bild, f, leer):
    turm(Blick(leer, 0, 20))
    b = Blick(bild, 0, blick_y(f))
    turm(b)
    offen = f >= HOCH + 6
    lang = 0
    if f >= FAELLT:
        lang = 20 * weich(f, FAELLT, UNTEN)
    if f >= OBEN + 4:
        lang = 20 - 20 * weich(f, OBEN + 4, OEFFNET)
    # der Weihnachtsmann im Fenster
    if offen and f < STEIGT:
        z = list(KOPF)
        hoch = round(6 * (1 - weich(f, HOCH + 6, HOCH + 16)))
        if zu(f, 44, 12) or f >= OBEN and (f // 10) % 2:
            z[4] = ".hhhhhhh."
        mal(b, TX + 0.5, SIMS - 1, z[:7 - hoch], KF)
        b.rechteck(TX - 6, SIMS, 13, 1, (232, 228, 255))
    if lang:
        bart(b, lang, 1.2 * math.sin(f * 0.25) if UNTEN <= f < OBEN else 0)
    if f >= LEITER:
        leiter(b, 20 * weich(f, LEITER, LEITER + 20))
    # die Maus mit ihrem Päckchen
    traegt = f < OEFFNET
    if f < KLETTERT:
        mx, my = -6 + 34 * weich(f, KOMMT, 24), BODEN - 2 - ((f // 3) % 2 if f < 22 else 0)
        if f >= UNTEN:
            mx = 28 + 6 * weich(f, UNTEN, KLETTERT)
        maus(b, mx, my, f, schal=(70, 200, 110))
        if traegt:
            paket(b, mx - 5, my, 5, 4, (90, 160, 255), (255, 220, 90))
    elif f < OBEN:
        p = (f - KLETTERT) / (OBEN - KLETTERT)
        my = BODEN - 2 - (BODEN - 2 - SIMS + 1) * p
        zug = (f // 4) % 2
        klettert(b, BX + 0.5, my - zug, f)
        paket(b, BX - 5, my + 1 - zug, 5, 4, (90, 160, 255), (255, 220, 90))
    elif f < STEIGT:                                    # sie sitzt auf dem Sims
        mx = BX - 11 * weich(f, OBEN, OBEN + 8)
        b.rechteck(TX - 13, SIMS, 7, 1, (232, 228, 255))
        maus(b, mx + 1, SIMS - 1, f, schal=(70, 200, 110), zu_=f >= LEITER and (f // 9) % 2 == 1)
        if traegt:
            paket(b, mx + 6, SIMS - 1, 5, 4, (90, 160, 255), (255, 220, 90))
        elif f < OEFFNET + 14:                          # auf damit
            u = f - OEFFNET
            for k in range(6):
                w = k * math.pi / 3
                b.setze(TX - 5 + (1 + u * 0.5) * math.cos(w), 10 + (1 + u * 0.4) * math.sin(w), (255, 225, 90))
            b.rechteck(TX - 7, SIMS - 2, 7, 2, (255, 200, 80))
            b.rechteck(TX - 7, SIMS - 1, 7, 1, (255, 170, 60))
    if f >= STEIGT:                                     # beide steigen die Leiter hinunter
        p = weich(f, STEIGT, STEHT - 6)
        y = SIMS - 1 + (BODEN - 1 - SIMS) * p
        if f < STEHT:
            y -= (f // 4) % 2
            santa(b, TX + 1, y, f, geht=True)
            maus(b, TX - 1, y - 11, f, schal=(70, 200, 110))
        else:
            q = weich(f, STEHT, STEHT + 14)
            santa(b, TX + 1 - 14 * q, BODEN - 2 - huepft(f, 1, 9), f, froh=f > STEHT + 14, geht=f < STEHT + 14, links=True)
            maus(b, TX - 2 - 22 * q, BODEN - 2 - round((11 * (1 - q))) - (huepft(f, 2, 8) if q == 1 else 0), f, schal=(70, 200, 110), links=q < 1, zu_=q == 1 and (f // 9) % 2 == 1)
            if q == 1:
                herz(b, 21, 21 - (f // 10) % 2)
    if 24 <= f < HOCH + 8:
        frage(b, 31, 22)
    if RUFT <= f < FAELLT + 2:
        ausruf(b, TX + 12, 6)


def klettert(b, x, y, f):
    """Die Maus von hinten am Bart: runde Ohren oben, Schwanz unten."""
    z = [".aa.aa.", ".bbbbb.", "bbbbbbb", ".sssss.", ".bbbbb.", "..bab..", "...a..."]
    if (f // 4) % 2:
        z[2], z[4] = ".bbbbbb", "bbbbb.."
    mal(b, x, y + 1, z, {"a": (255, 120, 160), "b": (150, 153, 184), "s": (70, 200, 110)})


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten), 224)
