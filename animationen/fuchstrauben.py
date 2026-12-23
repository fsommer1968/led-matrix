"""Für Mitternacht will der Fuchs die Trauben, die hoch am Ast hängen, er springt einmal, zweimal, dreimal und kommt nicht heran, beleidigt dreht er sich um und tut, als wolle er sie gar nicht. Da fängt es an zu schneien, der Schnee drückt den Ast tiefer und tiefer, und die Trauben hängen dem Fuchs genau vor der Nase."""
from szene import szene
from _beiwerk import ausruf
from _buehne import draussen, huepft, weich
from _form import mal
from _manege import FUCHSF, herzen
from _raffen import gerafft
from _strahlen import strahlen

NAME = "fuchstrauben"
TITEL = "Der Fuchs und die Trauben"
MODELL = "Opus 5.6"

NACHT = (28, 48, 140)
STAMM, STAMM_H, SCHNEE = (150, 96, 74), (196, 136, 100), (246, 250, 255)
TRAUBE, TRAUBE_H, BLATT = (200, 70, 235), (245, 180, 255), (90, 200, 90)
FUCHS = [".......f.f.", "w......fff.", "wff...ffkfn", ".fffffffww.", "..fffffff..", "..f.f..f.f."]
SPRUNG = ["........f.f", ".......fff.", "......ffkfn", "w.fffffffw.", "wfffffff...", ".ff..f....."]
SITZT = ["...f.f..", "...fff..", "...fkfn.", "...ffww.", "f..fww..", "ff.fff..", ".fffff..", "..ff.ff."]
TX = 33                                                 # hier hängen die Trauben
SPRUENGE = (30, 52, 74)
BELEIDIGT, SCHNEIT, UNTEN, MERKT, FRISST, KNALL, ENDE = 96, 112, 164, 172, 190, 204, 254
BEEREN = ((0, 1), (2, 1), (-2, 1), (1, 3), (-1, 3))


def hinten(bild, f, leer):
    draussen(bild, leer, NACHT)
    if f >= KNALL:
        for n in range(4):
            strahlen(bild, f, KNALL + 12 * n, (7, 17, 6, 15)[n], (4, 4, 5, 3)[n], ((255, 250, 210), ((255, 215, 70), (255, 100, 160), (110, 200, 255))[n % 3]), 4, NACHT, 28)


def last(f):
    return weich(f, SCHNEIT + 10, UNTEN)


def astzeile(x, f):
    """Der Ast wächst rechts aus dem Stamm; je weiter links, desto tiefer sinkt er unter der Last."""
    q = max(0, (57 - x) / 20)
    return q ** 1.4 * 5.6 * last(f)


def extra(bild, f, leer):
    # Schneefall
    if SCHNEIT <= f < UNTEN + 10:
        for k in range(10):
            y = f * 0.45 + k * 5.9
            if (f - SCHNEIT) * 0.45 > y % 14:
                bild.setze((k * 11 + 4 + (f // 9 + k) % 2) % 57, y % 14, (220, 232, 255))
    # Baum, Ast mit Schnee und Trauben
    for x in range(32, 58):
        y = round(astzeile(x, f))
        bild.rechteck(x, y, 1, 2 if x > 44 else 1, STAMM_H)
        dick = round(3.2 * last(f) * min(1, (x - 31) / 4))
        if dick:
            bild.rechteck(x, y - dick, 1, dick, SCHNEE)
    bild.rechteck(57, 0, 7, 14, STAMM)
    bild.rechteck(58, 0, 1, 14, STAMM_H)
    ty = round(astzeile(TX, f))
    weg = min(5, max(0, (f - FRISST) // 8 + 1)) if f >= FRISST else 0
    bild.rechteck(TX - 1, ty + 1 if ty > 0 else 1, 4, 1, BLATT)
    for dx, dy in BEEREN[: 5 - weg]:
        bild.rechteck(TX + dx, ty + dy, 2, 2, TRAUBE)
        bild.setze(TX + dx, ty + dy, TRAUBE_H)
    # der Fuchs
    sprung = next((t for t in SPRUENGE if t <= f < t + 14), None)
    if f < SPRUENGE[0] - 8:
        x = -9 + 37 * weich(f, 2, SPRUENGE[0] - 8)
        mal(bild, x, 13, FUCHS[:-1] + ["...ff...ff."] if (f // 4) % 2 else FUCHS, FUCHSF)
    elif f < BELEIDIGT:
        if sprung is not None:                          # er kommt fast heran, aber eben nur fast
            p = (f - sprung) / 14
            mal(bild, 28, 13 - round(1.9 * 4 * p * (1 - p)), SPRUNG, FUCHSF)
        else:
            mal(bild, 28, 13, FUCHS, FUCHSF)
        if sprung is None and f > SPRUENGE[0] + 14 and f % 22 in range(3, 12):
            bild.setze(37, 6 + (f % 22) // 4, (170, 220, 255))
    elif f < MERKT:                                     # er dreht sich beleidigt weg
        z = list(SITZT)
        if (f // 24) % 3 != 1:                          # Augen zu, Nase hoch
            z[1], z[2] = "...fffn.", "...fff.."
        x = 28 - 7 * weich(f, BELEIDIGT, BELEIDIGT + 12)
        if f < BELEIDIGT + 12:
            mal(bild, x, 13, FUCHS[:-1] + ["...ff...ff."] if (f // 4) % 2 else FUCHS, FUCHSF, True)
        else:
            mal(bild, x, 13, z, FUCHSF, True)
            if f < SCHNEIT + 14 and (f // 6) % 3:       # hmpf
                bild.rechteck(12, 5, 2, 1, (230, 240, 255))
                bild.rechteck(11, 7, 2, 1, (230, 240, 255))
    else:
        z = list(SITZT)
        x = 21 + 5 * weich(f, MERKT + 8, FRISST - 4)
        if f >= FRISST:
            if (f // 5) % 2 and f < FRISST + 40:        # er schmatzt
                z[3] = "...fffw."
            if (f // 9) % 2:
                z[2] = "...fffn."
        mal(bild, x, 13 - (huepft(f, 1, 8) if f > FRISST + 42 else 0), z, FUCHSF)
        if f < FRISST - 4:
            ausruf(bild, 17, 2)
    if f >= FRISST + 24:
        herzen(bild, f, FRISST + 24, ((27, 2),))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
