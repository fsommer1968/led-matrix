"""Der Wichtel sticht mit langen Ausstechern Formen aus dem dunklen Abendhimmel wie aus einem Teig, einen Stern, einen Mond und noch einen Stern, und durch jedes Loch leuchtet es golden. Zuletzt sticht er einen Hirsch aus, da blinzelt der, springt golden zu ihm herunter, und der Wichtel reitet auf ihm davon."""
from szene import szene
from _beiwerk import ausruf
from _buehne import draussen, weich
from _figurinen import wichtel
from _form import mal
from _manege import funkeln
from _raffen import gerafft
from _truhe import Ausschnitt
from _werkbank import wichtelsitzt

NAME = "himmelsteig"
TITEL = "Der ausgestochene Himmel"
MODELL = "Opus 5.6"

HIMMEL, TEIG, TEIG_H = (22, 40, 130), (84, 124, 230), (150, 184, 255)
LICHT, SILBER = (255, 214, 80), (230, 240, 255)
STERN = ["...x...", "..xxx..", "xxxxxxx", ".xxxxx.", ".xx.xx.", ".x...x."]
MOND = ["..xxx.", ".xxx..", "xxx...", "xxx...", ".xxx..", "..xxx."]
HIRSCH = ["x.x.x.......", ".xxx........", "..xx........", "xxkxx.......", "xxxxxxxxxxxx", "...xxxxxxxx.", "...xxxxxxxx.", "...x.x..x.x.", "...x.x..x.x."]
LAEUFT = HIRSCH[:-2] + ["..x..x..x..x", ".x...x..x..x"]
FORMEN = ((STERN, 55, 14), (MOND, 43, 56), (STERN, 31, 96), (HIRSCH, 9, 138))    # Form, Mitte, Beginn
ORTE = (47, 36, 23, 23)                                 # dort steht der Wichtel
OBEN = 0
BLINZELT, SPRINGT, DA, SITZT, LOS, ENDE = 172, 184, 196, 208, 216, 254


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL)


def form(b, zeilen, x, y, farbe, auge=None):
    mal(b, x, y + len(zeilen) - 1, zeilen, {"x": farbe, "k": auge or farbe})


def rand(b, zeilen, x, y, farbe):
    """Umriss der Form: der Ausstecher."""
    x0 = round(x - max(map(len, zeilen)) / 2)
    da = {(x0 + c, round(y) + r) for r, z in enumerate(zeilen) for c, q in enumerate(z) if q != "."}
    for px, py in da:
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            if (px + dx, py + dy) not in da:
                b.setze(px + dx, py + dy, farbe)


def extra(bild, f, leer):
    wx, geht = 70, False
    for k, (z, x, t) in enumerate(FORMEN):
        fertig = t + 26
        if f >= t - 14:
            geht = f < t and ORTE[k] != wx
            wx += (ORTE[k] - wx) * min(1, (f - t + 14) / 14)
        if fertig <= f and k < 3:                       # das Loch im Himmel, dahinter ist es hell
            form(bild, z, x, OBEN, LICHT)
            if f < fertig + 24:
                funkeln(bild, f, x, OBEN + 3, (255, 245, 190), 6)
        if fertig <= f < fertig + 22:                   # das ausgestochene Stück plumpst in den Schnee
            u = f - fertig
            y = OBEN + 1 + 0.06 * u * u
            form(Ausschnitt(bild, 0, 0, 63, 13), z, x, y, TEIG, TEIG_H)
            if y > 6:
                for q in range(5):
                    bild.setze(x - 6 + 3 * q, 13 - (u + 2 * q) % 4, (240, 246, 255))
        if t <= f < fertig:                             # der Ausstecher am langen Stiel
            y = OBEN + 5 * (1 - weich(f, t + 2, t + 16))
            rand(bild, z, x, y, SILBER)
            bild.linie(ORTE[k] + (3 if k < 3 else -3), 10, x - 1 if k < 3 else x + 5, round(y) + len(z), SILBER)
    # der goldene Hirsch
    t = FORMEN[3][2] + 26
    reitet = f >= SITZT
    if f >= t:
        x, y, z = 9, OBEN, HIRSCH
        auge = (60, 30, 40) if f >= BLINZELT and (f - BLINZELT) % 40 > 5 else None
        if f >= SPRINGT:
            p = min(1, (f - SPRINGT) / (DA - SPRINGT))
            y = OBEN + 5 * p * p
            if f >= LOS:
                u = f - LOS
                x = 9 - 0.03 * u * u - 0.2 * u
                y = 5 - round(1.5 * abs(((f % 12) - 6) / 6))
                z = LAEUFT if (f // 4) % 2 else HIRSCH
        if reitet:
            wichtelsitzt(bild, x + 1, y + 3, f, links=True, froh=True)
        form(bild, z, x, y, LICHT, auge)
        if f < SPRINGT:
            funkeln(bild, f, 9, 4, (255, 245, 190), 8)
        elif f >= LOS:
            for q in range(5):
                bild.setze(round(x) + 9 + 4 * q + (f // 2) % 3, 9 + (q + f // 3) % 4, (255, 245, 190))
    if BLINZELT <= f < DA:
        ausruf(bild, 23, 0)
    if not reitet:
        if f >= DA:                                     # hinauf mit einem Satz
            p = (f - DA) / (SITZT - DA)
            wichtelsitzt(bild, 23 - 13 * p, 13 - 5 * p - 12 * p * (1 - p), f, links=True, froh=True)
        else:
            wichtel(bild, wx, 13, f, links=True if geht or f > 150 else False, geht=geht)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
