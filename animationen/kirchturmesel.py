"""Der Wichtel bindet seinen Esel im tiefen Schnee an einen kleinen Pfosten und schläft daneben ein, da taut es, und der Schnee sinkt und sinkt. Als er ganz unten aufwacht, zappelt der Esel hoch oben an der Kirchturmspitze, denn die war der Pfosten, da schneit es wieder, bis der Esel vergnügt im Schnee steht."""
from szene import szene
from _beiwerk import ausruf, frage
from _buehne import huepft, weich
from _figurinen import wichtel
from _form import mal
from _manege import ESEL, ESELF, herzen
from _raffen import gerafft
from _schwenk import Blick
from _stell import zu
from _werkbank import WICHTELSITZT, WSF
from _zutaten import zett

NAME = "kirchturmesel"
TITEL = "Der Esel am Kirchturm"
MODELL = "Opus 5.6"

HIMMEL, SCHNEE, SCHNEE_D = (110, 176, 246), (255, 255, 255), (176, 200, 240)
DACH, DACH_D, MAUER, MAUER_D, GOLD = (226, 70, 66), (170, 40, 56), (250, 226, 180), (216, 180, 130), (255, 205, 50)
PX = 31                                                 # Mitte des Turms
OBEN, UNTEN = 14, 41                                    # Schneehöhe am Anfang und nach dem Tauen (Weltzeile)
SCHLAEFT, TAUT, HAENGT, UNTEN_AN, WACHT, SCHAUT, HOCH, SCHNEIT, STEHT, ENDE = 22, 40, 64, 100, 112, 128, 142, 168, 214, 254


def schnee(f):
    return round(OBEN + (UNTEN - OBEN) * weich(f, TAUT, UNTEN_AN) - (UNTEN - OBEN) * weich(f, SCHNEIT, STEHT))


def kamera(f):
    return round(27 * weich(f, HAENGT, UNTEN_AN + 4) - 27 * weich(f, SCHAUT + 4, HOCH + 6))


def hinten(bild, f, leer):
    leer.rechteck(0, 0, 64, 14, HIMMEL)
    leer.rechteck(0, 14, 64, 1, SCHNEE)
    leer.rechteck(0, 15, 64, 1, SCHNEE_D)
    bild.rechteck(0, 0, 64, 16, HIMMEL)


def turm(b):
    """Spitze mit goldenem Knauf, rotes Dach, Turm mit Uhr und Tür."""
    b.rechteck(PX, 6, 2, 9, (150, 96, 60))              # der Pfosten
    b.rechteck(PX, 5, 2, 1, GOLD)
    for k in range(13):                                 # das Dach
        h = 1 + k // 2
        b.rechteck(PX + 1 - h, 14 + k, 2 * h, 1, DACH)
        b.rechteck(PX + 1, 14 + k, h, 1, DACH_D)
    b.rechteck(PX - 5, 27, 12, 14, MAUER)
    b.rechteck(PX + 5, 27, 2, 14, MAUER_D)
    b.rechteck(PX - 1, 29, 4, 4, (255, 255, 255))       # die Uhr
    b.rechteck(PX + 1, 29, 1, 2, (40, 40, 100))
    b.setze(PX + 2, 30, (40, 40, 100))
    b.rechteck(PX - 1, 36, 4, 5, (150, 84, 50))


def haus(b, x):
    b.rechteck(x, 35, 11, 6, (250, 190, 120))
    b.rechteck(x - 1, 34, 13, 1, DACH_D)
    b.rechteck(x + 1, 33, 9, 1, DACH)
    b.rechteck(x + 3, 32, 5, 1, DACH)
    b.rechteck(x + 2, 36, 3, 2, (90, 130, 220))
    b.rechteck(x + 7, 36, 3, 2, (90, 130, 220))


def esel(b, x, y, f, haengt=False, froh=False):
    z = list(ESEL)
    if zu(f, 50, 8) or froh and (f // 10) % 2:
        z[3] = z[3].replace("k", "g")
    if haengt:                                          # er zappelt mit den Beinen
        z[8], z[9] = ("g.gg...gg....", "g..g...g.g...") if (f // 4) % 2 else (".gg.g..gg....", "..g.g.g.g....")
    mal(b, x, y, z, ESELF, links=True)


def extra(bild, f, leer):
    welt = Blick(bild, 0, kamera(f))
    s = schnee(f)
    # Sonne, solange es taut
    if TAUT - 14 <= f < SCHNEIT:
        y = -6 + 9 * weich(f, TAUT - 14, TAUT) - 10 * weich(f, HAENGT, HAENGT + 14) + 10 * weich(f, HOCH - 6, HOCH + 6) - 10 * weich(f, SCHNEIT - 10, SCHNEIT)
        for dx, dy in ((-4, 0), (4, 0), (0, 4), (-3, 3), (3, 3)):
            bild.setze(9 + dx * 1.2, y + dy * 1.2, (255, 190, 40))
        bild.kreis(9, y, 2.2, (255, 220, 60))
    if f >= TAUT + 6:
        haus(welt, 1)
        haus(welt, 47)
    turm(welt)
    # der Schnee
    for y in range(s, 60):
        welt.rechteck(0, y, 64, 1, SCHNEE if y - s < 1 else SCHNEE_D)
    # der Esel am Strick: hängt oben, wenn der Schnee fort ist
    haengt = s > OBEN + 1
    ey = 13 + (1 if haengt else 0)
    if haengt and f > HAENGT - 10:
        ex = 41 + (1 if (f // 9) % 2 else 0)
    else:
        ex = 41
    esel(welt, ex, ey, f, haengt, froh=f > STEHT)
    welt.linie(PX + 2, 7, 36, 9 if not haengt else 8, (255, 240, 150))
    # der Wichtel
    wy = s - 1
    wx = 18
    if f < SCHLAEFT:
        wichtel(welt, wx + 8 * (1 - weich(f, 8, SCHLAEFT)), wy, f, links=True, geht=8 < f < SCHLAEFT)
    elif f < WACHT:                                     # er sitzt da und schläft
        z = list(WICHTELSITZT)
        z[3] = ".hhhh."
        mal(welt, wx, wy, z, WSF)
        zett(bild, f, 20, 4)
    elif f < SCHAUT:
        wichtel(welt, wx, wy, f, links=(f // 6) % 2 == 0)
        frage(bild, 23, 2, (50, 60, 170))
    else:
        froh = f > STEHT + 4
        wichtel(welt, wx, wy - (huepft(f, 2, 9) if froh else 0), f, froh=froh)
        if f < HOCH - 6:
            ausruf(bild, 23, 1, (220, 40, 60))
    if HOCH <= f < SCHNEIT:                             # der Esel wundert sich
        ausruf(bild, 52, 1, (220, 40, 60))
    if SCHNEIT - 12 <= f < STEHT + 4:                   # dicke Flocken
        for k in range(16):
            y = (f * 0.5 + 5 * k) % 18 - 1
            x = (k * 13 + 5) % 64
            if y < s - kamera(f):
                bild.rechteck(x, round(y), 1, 1, SCHNEE)
    if f > STEHT + 8:
        herzen(bild, f, STEHT + 8, ((25, 3),), farbe=(240, 40, 100))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)
