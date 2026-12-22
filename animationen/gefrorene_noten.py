"""Der kleine Vogel singt in der klirrenden Kälte, doch jede Note gefriert in der Luft und plumpst als Eisklotz in den Schnee, und traurig schweigt er. Da kommt die Sonne heraus, und alle Noten tauen auf und klingen bunt auf einmal."""
import math

from basis import mischen
from szene import eff, szene
from _buehne import huepft, scheibe, weich
from _form import mal
from _stell import zu

NAME = "gefrorene_noten"
TITEL = "Die gefrorenen Noten"
MODELL = "Opus 5.6"

NACHT, TAG = (18, 32, 98), (50, 104, 176)
SCHNEE, SCHATTEN = (225, 232, 250), (120, 136, 192)
VOGEL = ["..oooo..", ".ooookw.", "booooonn", "bbrrrrr.", "bbbrrrr.", ".bbbrr..", "...g.g.."]
OFFEN = ["..oooo.n", ".ooookn.", "boooo...", "bbrrrrnn", "bbbrrrr.", ".bbbrr..", "...g.g.."]
VF = {"o": (255, 140, 50), "r": (255, 90, 60), "b": (90, 150, 235), "n": (255, 220, 70), "k": (20, 15, 30), "w": (255, 140, 50), "g": (255, 200, 80)}
NOTE = ["..n", ".nn", ".n.", "nn.", "nn."]
FARBEN = ((255, 90, 130), (255, 210, 60), (110, 240, 120), (90, 210, 255), (200, 140, 255))
EIS, EIS_H = (130, 200, 245), (225, 245, 255)
ORTE = (18, 25, 32, 39, 46)
SINGT, JE, TRAURIG, SONNE, TAUT, KLINGT, ENDE = 14, 24, 136, 154, 176, 194, 252


def himmel(f):
    return mischen(NACHT, TAG, round(weich(f, SONNE, TAUT + 6) * 6) / 6)


def hinten(bild, f, leer):
    for b, c in ((bild, himmel(f)), (leer, NACHT)):
        b.rechteck(0, 0, 64, 14, c)
        b.rechteck(0, 14, 64, 1, SCHNEE)
        b.rechteck(0, 15, 64, 1, SCHATTEN)
    if f > SONNE:                                       # die Sonne steigt hinten herauf
        y = 13 - 8.5 * weich(f, SONNE, KLINGT)
        scheibe(bild, 58, y, 3.2, (255, 215, 70))
        bild.setze(57, round(y), (150, 80, 20))
        bild.setze(59, round(y), (150, 80, 20))
        bild.rechteck(57, round(y) + 2, 3, 1, (240, 110, 60))
        if f > TAUT:
            for k in range(8):
                w = k * math.pi / 4 + f * 0.04
                bild.setze(58 + 5 * math.cos(w), y + 5 * math.sin(w), (255, 225, 110))
        for b in (bild,):
            b.rechteck(0, 14, 64, 1, SCHNEE)
            b.rechteck(0, 15, 64, 1, SCHATTEN)
    for b in (bild, leer):                              # der Pfahl, auf dem er sitzt
        b.rechteck(5, 9, 5, 5, (150, 92, 50))
        b.rechteck(4, 8, 7, 1, (240, 244, 255))


def note(bild, x, y, farbe):
    """Eine Note, 3 breit und 5 hoch, unterste Zeile y."""
    bild.figur(round(x) - 1, round(y) - 4, NOTE, {"n": farbe})


def klotz(bild, x, y, farbe, voll=1.0):
    """Die Note im Eisblock."""
    x, y = round(x), round(y)
    h = round(7 * voll)
    bild.rechteck(x - 2, y - h + 1, 6, h, EIS)
    bild.rechteck(x - 2, y - h + 1, 6, 1, EIS_H)
    bild.rechteck(x - 2, y - h + 1, 1, h, EIS_H)
    if voll > 0.75:
        note(bild, x + 0.4, y - 1, mischen(farbe, (30, 60, 130), 0.55))


def extra(bild, f, leer):
    mund = False
    for n, zx in enumerate(ORTE):
        t = SINGT + JE * n
        u = f - t
        c = FARBEN[n]
        if u < 0:
            continue
        if u < 6:
            mund = True
        if u < 12:                                      # sie steigt aus dem Schnabel
            p = u / 12
            note(bild, 14 + (zx - 14) * p, 6 - 1.5 * p + math.sin(p * 9) * 0.6, c)
        elif u < 16:                                    # gefriert …
            klotz(bild, zx, 6, c, 1)
        elif f < TAUT + 4 * n:                          # … und plumpst
            v = u - 16
            klotz(bild, zx, min(13, 6 + v * v * 0.25), c)
        else:                                           # taut auf und steigt klingend empor
            q = weich(f, TAUT + 4 * n, TAUT + 18 + 4 * n)
            if q < 0.95:
                klotz(bild, zx, 13, c, 1 - q)
                note(bild, zx, 12 - 2 * q, mischen(mischen(c, (30, 60, 130), 0.55), c, q))
            else:
                r = weich(f, TAUT + 18 + 4 * n, TAUT + 34 + 4 * n)
                y = 10 - 2.4 * r + 2.2 * r * math.sin(f * 0.22 + n * 1.3)
                xx = zx + r * math.sin(f * 0.1 + n)
                note(bild, xx, y, c)
                if n < 4:                               # eine zweite Fahne: jetzt klingt es zweistimmig
                    bild.setze(round(xx) + 2, round(y) - 3, c)
    if f > KLINGT + 10:
        mund = (f // 7) % 2 == 0
    z = list(OFFEN if mund else VOGEL)
    if TRAURIG <= f < SONNE + 14:                       # die Augen zu, der Schnabel hängt
        z = ["........", "..oooo..", ".oookok.", "booooow.", "bbrrrnn.", "bbbrrr..", "...g.g.."]
        z[2] = ".oooeeo."
        if (f // 9) % 3 == 0:
            bild.setze(12, 6, (150, 215, 255))
    elif zu(f, 44, 8):
        z[1] = z[1].replace("k", "o")
    hoch = huepft(f, 2, 9) if f > KLINGT + 10 else (f // 2) % 2 * (1 if TRAURIG - 14 <= f < TRAURIG else 0)
    mal(bild, 8, 7 - hoch, z, {**VF, "e": (120, 50, 20)})
    for n, zx in enumerate(ORTE):                       # Kling, wenn der Klotz aufschlägt
        t = SINGT + JE * n + 22
        if t <= f < t + 6:
            bild.setze(zx - 3, 11, (255, 255, 255))
            bild.setze(zx + 4, 11, (255, 255, 255))


bilder = szene("kammer", [], [eff("frage", SINGT + 24, 12, 3, -1), eff("ausruf", SONNE + 14, 14, 16, 1)], ende=ENDE, hinten=hinten, extra=extra)
